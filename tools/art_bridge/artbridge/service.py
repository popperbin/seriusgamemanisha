"""Lógica del puente, independiente del transporte MCP. Cada operación de escritura queda auditada."""
import base64
import contextvars
import io
import json
import time
import uuid
import zipfile

import numpy as np

from . import providers as prov
from .imaging import ArtError, decode_png, encode_png, master_measure, metrics, tolerances, ROOT
from .poses import FRAMES, ORDER, resolve
from .process import stage_b
from .store import Conflict, Store, canonical, sha
from .validate import blocking, scale_from_dial, scale_from_reference, stage_a, stage_c

current_actor = contextvars.ContextVar("art_bridge_actor", default="local")
MAX_B64 = 16_000_000
STRUCTURAL = {"silueta_vacia", "fondo_no_separable", "escala_desconocida", "silueta_cortada"}


def b64(data):
    return base64.b64encode(data).decode("ascii")


class Bridge:
    def __init__(self, config, automatic=None):
        self.config = config
        self.store = Store(str(config.db_path))
        self.automatic = {"google-flow": prov.GoogleFlowAdapter(), **(automatic or {})}
        self.recover_interrupted_jobs()

    # consultas
    def list_art_jobs(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute("SELECT id,actor,provider,status,version FROM jobs_v2 ORDER BY created DESC")]

    def get_character_master(self, actor):
        meta = metrics().get(actor)
        if meta is None:
            raise ArtError("Actor desconocido")
        raw = (ROOT / meta["ruta"]).read_bytes()
        if sha(raw) != meta["sha256"]:
            raise ArtError("El maestro difiere del registrado")
        from PIL import Image
        im = Image.open(io.BytesIO(raw))
        big = io.BytesIO()
        im.resize((im.width * 8, im.height * 8), Image.Resampling.NEAREST).save(big, format="PNG")
        out = {**meta, "png": b64(raw), "nearest_8x": b64(big.getvalue()), "fotogramas": list(FRAMES.get(actor, {}))}
        if actor in FRAMES:
            out["tolerancias"] = tolerances()
        return out

    def get_art_tolerances(self):
        return tolerances()

    def get_generation_status(self, job_id):
        with self.store.connect() as db:
            row = self.store.job(db, job_id)
            frames = {}
            for r in db.execute("SELECT pose, MAX(revision) rev FROM frame_revisions WHERE job=? GROUP BY pose", (job_id,)):
                v = db.execute("SELECT verdict FROM frame_revisions WHERE job=? AND pose=? AND revision=?", (job_id, r["pose"], r["rev"])).fetchone()
                frames[r["pose"]] = {"revision": r["rev"], "veredicto": v[0]}
            return {"status": row["status"], "version": row["version"], "poses": sorted(frames), "fotogramas": frames}

    def get_frame_history(self, job_id, pose):
        pose, _ = resolve(self._actor(job_id), pose)
        with self.store.connect() as db:
            return [{k: (json.loads(r[k]) if k.startswith("report_") else r[k]) for k in r.keys()}
                    for r in db.execute("SELECT * FROM frame_revisions WHERE job=? AND pose=? ORDER BY revision", (job_id, pose))]

    def get_audit_log(self, limit=50):
        with self.store.connect() as db:
            rows = [dict(r) for r in db.execute("SELECT * FROM audit ORDER BY id DESC LIMIT ?", (max(1, min(limit, 500)),))]
        return {"cadena": self.store.verify_audit(), "entradas": rows}

    def get_quota_status(self):
        with self.store.connect() as db:
            used = {(r["provider"], r["day"]): dict(r) for r in db.execute("SELECT * FROM quota")}
        day = prov.today()
        out = {}
        for name, p in self.config.providers.items():
            u = used.get((name, day), {"used": 0, "halted": 0, "halted_reason": None})
            out[name] = {"habilitado": p.enabled, "limite_diario": p.daily_limit, "usado_hoy": u["used"],
                         "detenido": bool(u["halted"]), "motivo": u["halted_reason"], "autorizado_por": p.authorized_by}
        out["manuales"] = sorted(prov.MANUAL)
        return out

    def _actor(self, job_id):
        with self.store.connect() as db:
            return self.store.job(db, job_id)["actor"]

    # ciclo de vida
    def prepare_generation(self, actor, provider, prompt, idempotency_key=None):
        if actor not in metrics():
            raise ArtError("Actor desconocido")
        if provider not in prov.MANUAL and provider not in self.automatic:
            raise ArtError("Proveedor desconocido")
        if not prompt.strip() or len(prompt) > 8000:
            raise ArtError("Prompt requerido, máximo 8000 caracteres")
        request = {"actor": actor, "provider": provider, "prompt": prompt}
        with self.store.tx() as db:
            prior = self.store.idem_get(db, idempotency_key, "prepare_generation", request)
            if prior is not None:
                return prior
            ident = uuid.uuid4().hex
            now = time.time()
            db.execute("INSERT INTO jobs_v2(id,actor,provider,prompt,status,created,updated) VALUES(?,?,?,?,?,?,?)",
                       (ident, actor, provider, prompt, "prepared", now, now))
            self.store.idem_put(db, idempotency_key, "prepare_generation", request, ident)
            self.store.audit(db, current_actor.get(), "prepare_generation", ident, request)
        return ident

    def submit_generation(self, job_id):
        with self.store.tx() as db:
            row = self.store.job(db, job_id)
            if row["status"] == "prepared":
                self.store.transition(db, job_id, row["version"], status="awaiting_upload")
                self.store.audit(db, current_actor.get(), "submit_generation", job_id, {"provider": row["provider"]})
            manual = prov.MANUAL.get(row["provider"])
            if manual is None:
                return {"provider": row["provider"], "instruction": "Proveedor automático: usar run_provider_generation"}
            return manual.instructions(row)

    def import_generated_image(self, job_id, pose, png_base64, source, crop=None, scale_reference=None,
                               declared_step=False, idempotency_key=None, _origin="manual"):
        if len(png_base64) > MAX_B64 or not 0 < len(source.strip()) <= 1024:
            raise ArtError("Imagen o procedencia fuera de límites")
        try:
            raw = base64.b64decode(png_base64, validate=True)
        except Exception:
            raise ArtError("Base64 inválido") from None
        actor = self._actor(job_id)
        pose, pose_type = resolve(actor, pose)
        request = {"job": job_id, "pose": pose, "sha": sha(raw), "source": source, "crop": crop,
                   "scale_reference": scale_reference, "declared_step": declared_step}
        with self.store.connect() as db:
            prior = self.store.idem_get(db, idempotency_key, "import_generated_image", request)
            if prior is not None:
                return prior
            version = self.store.job(db, job_id)["version"]
            status = self.store.job(db, job_id)["status"]
        if status not in ("awaiting_upload", "generating"):
            raise ArtError("Trabajo cerrado o pendiente de entrega")
        # Etapas fuera de la transacción: el control optimista detecta cambios concurrentes.
        scale, scale_note, ref_h = self._scale(raw, crop, scale_reference, actor)
        report_a = stage_a(raw, crop, scale, pose_type, actor, ref_h)
        report_b, result, report_c = {}, None, {"medidas": {}, "defectos": []}
        # B y C se ejecutan también tras un rechazo anatómico en A, para que la revisión vea el resultado;
        # el veredicto es siempre el de la primera etapa que falla.
        structural = {d["codigo"] for d in blocking(report_a)} & STRUCTURAL
        if not structural:
            try:
                result, report_b = stage_b(raw, crop, scale, actor)
                report_b["escala_origen"] = scale_note
            except ArtError as exc:
                report_b = {"error": str(exc)}
            if result is not None:
                report_c = stage_c(result, pose_type, actor, declared_step)
        if blocking(report_a):
            verdict = "rechazado_a"
        elif result is None:
            verdict = "rechazado_b"
        else:
            verdict = "rechazado_c" if blocking(report_c) else "apto_revision_humana"
        with self.store.tx() as db:
            row = self.store.job(db, job_id)
            if row["version"] != version:
                raise Conflict(f"El trabajo {job_id} cambió durante la importación; repetir con los datos actuales")
            if row["status"] not in ("awaiting_upload", "generating"):
                raise ArtError("Trabajo cerrado durante la importación")
            original = self.store.put_blob(db, raw)
            result_sha = self.store.put_blob(db, result) if result else None
            revision = self.store.next_revision(db, job_id, pose)
            db.execute("INSERT INTO frame_revisions VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
                       (job_id, pose, revision, source, canonical(crop), original, result_sha, verdict,
                        canonical(report_a), canonical(report_b), canonical(report_c), time.time()))
            self.store.transition(db, job_id, row["version"], status="awaiting_upload")
            response = {"pose": pose, "revision": revision, "veredicto": verdict, "source_sha256": original,
                        "sprite_sha256": result_sha, "defectos_a": report_a["defectos"], "procesamiento": report_b,
                        "defectos_c": report_c["defectos"], "aprobacion": "pendiente_mateo"}
            self.store.idem_put(db, idempotency_key, "import_generated_image", request, response)
            self.store.audit(db, current_actor.get(), "import_generated_image", job_id,
                             {"pose": pose, "revision": revision, "veredicto": verdict, "original": original,
                              "resultado": result_sha, "origen": _origin})
        return response

    def _scale(self, raw, crop, ref, actor):
        if ref is None or ref == "celda":
            w = (crop[2] - crop[0]) if crop else decode_png(raw).shape[1]
            cell = tolerances()["celda"]["ancho"]
            if w % cell:
                raise ArtError("Sin referencia de escala: entregar celda nativa 56×66 o múltiplo entero, o indicar scale_reference")
            return w // cell, "celda", None
        if ref == "manometro":
            s, err = scale_from_dial(raw, crop, actor)
            return s, f"manometro (error {err:.2f})", None
        if isinstance(ref, dict) and "box" in ref:
            s, exact = scale_from_reference(raw, ref["box"], actor)
            if abs(exact / s - 1) > tolerances()["escala"]["desvio_max_escala_entera"]:
                raise ArtError(f"La hoja no admite escala entera: reposo a {exact:.2f}×")
            from .validate import crop as crop_fn
            from .imaging import background_mask
            fg = ~background_mask(crop_fn(decode_png(raw), ref["box"]))
            ys = np.nonzero(fg)[0]
            return s, f"reposo de la hoja {ref['box']} ({exact:.2f}×)", int(ys.max() - ys.min() + 1)
        raise ArtError("scale_reference: 'celda', 'manometro' o {'box': [x0,y0,x1,y1]}")

    def validate_sprite(self, job_id, pose):
        """Revalida el resultado guardado con la etapa C, sin volver a procesar el original."""
        actor = self._actor(job_id)
        pose, pose_type = resolve(actor, pose)
        with self.store.connect() as db:
            row = db.execute("SELECT * FROM frame_revisions WHERE job=? AND pose=? ORDER BY revision DESC LIMIT 1", (job_id, pose)).fetchone()
            if row is None:
                raise ArtError("Falta la pose")
            result = self.store.blob(db, row["result_sha"]) if row["result_sha"] else None
        if result is None:
            return {"valid": False, "veredicto": row["verdict"], "revision": row["revision"], "identity": "no_aplica",
                    "defectos": json.loads(row["report_a"])["defectos"] + [{"codigo": "sin_resultado", "detalle": json.loads(row["report_b"]).get("error", "")}]}
        c = stage_c(result, pose_type, actor)
        return {"valid": not blocking(c), "veredicto": row["verdict"], "revision": row["revision"], "pivot": tolerances()["celda"]["pivote"],
                "bbox": c["medidas"].get("bbox"), "sha256": row["result_sha"], "defectos": c["defectos"],
                "identity": "revision_visual_pendiente_mateo"}

    def _latest_ok(self, db, job_id):
        frames = {}
        for pose in ORDER[1:]:
            row = db.execute("SELECT * FROM frame_revisions WHERE job=? AND pose=? ORDER BY revision DESC LIMIT 1", (job_id, pose)).fetchone()
            if row is None or row["verdict"] != "apto_revision_humana":
                raise ArtError(f"{pose}: sin revisión apta (última: {row['verdict'] if row else 'ninguna'})")
            frames[pose] = row
        return frames

    def build_sprite_atlas(self, job_id):
        with self.store.tx() as db:
            job = self.store.job(db, job_id)
            if job["actor"] not in FRAMES:
                raise ArtError("Actor sin fotogramas autorizados")
            rows = self._latest_ok(db, job_id)
            cell = tolerances()["celda"]
            master = decode_png((ROOT / metrics()[job["actor"]]["ruta"]).read_bytes())
            cells = [master] + [decode_png(self.store.blob(db, rows[p]["result_sha"])) for p in ORDER[1:]]
            self._consistency(cells, job["actor"])
            atlas = np.concatenate(cells, axis=1)
            data = encode_png(atlas)
            h = self.store.put_blob(db, data)
            if job["status"] == "awaiting_upload":
                self.store.transition(db, job_id, job["version"], status="assembled", atlas_sha=h)
                self.store.audit(db, current_actor.get(), "build_sprite_atlas", job_id, {"atlas": h})
            elif job["atlas_sha"] != h:
                raise ArtError("El trabajo ya tiene otro atlas; abrir un trabajo nuevo")
        return {"png": b64(data), "sha256": h, "celda": [cell["ancho"], cell["alto"]], "orden": list(ORDER)}

    @staticmethod
    def _consistency(cells, actor):
        from .imaging import measure
        ms = [measure(c, actor) for c in cells]
        dials = [m["manometro"]["ancho"] for m in ms if m.get("manometro")]
        tol = tolerances()
        if len(dials) != len(ms) or max(dials) - min(dials) > tol["escala_corporal_manometro"]["max_diferencia_entre_fotogramas_px"]:
            raise ArtError(f"Escala corporal incoherente entre fotogramas: manómetro {dials}")
        if len({m["fila_base"] for m in ms}) != 1:
            raise ArtError("Fila de apoyo distinta entre fotogramas")

    def publish_art_candidate(self, job_id):
        """Paquete de revisión. La aprobación queda en pending_mateo."""
        with self.store.tx() as db:
            job = self.store.job(db, job_id)
            if job["candidate_sha"]:
                data = self.store.blob(db, job["candidate_sha"])
                return {"filename": job_id + ".zip", "sha256": job["candidate_sha"], "zip_base64": b64(data)}
            if job["status"] != "assembled":
                raise ArtError("Construir primero el atlas")
            rows = self._latest_ok(db, job_id)
            cell = tolerances()["celda"]
            w, h = cell["ancho"], cell["alto"]
            tres = ['[gd_resource type="SpriteFrames" load_steps=5 format=3]', '[ext_resource type="Texture2D" path="atlas.png" id="atlas"]']
            anims = []
            for i, pose in enumerate(ORDER):
                tres += [f'[sub_resource type="AtlasTexture" id="{pose}"]', 'atlas = ExtResource("atlas")', f"region = Rect2({i * w}, 0, {w}, {h})"]
                anims.append('{"name": &"%s", "loop": false, "speed": 1.0, "frames": [{"duration": 1.0, "texture": SubResource("%s")}]}' % (pose, pose))
            tres += ["[resource]", "animations = [" + ", ".join(anims) + "]", ""]
            manifest = {"id": job_id, "actor": job["actor"], "provider": job["provider"], "prompt": job["prompt"],
                        "master_sha256": metrics()[job["actor"]]["sha256"], "pivot": cell["pivote"], "atlas_sha256": job["atlas_sha"],
                        "tolerancias_sha256": sha((ROOT / "docs/art-bridge-02/tolerancias.json").read_bytes()),
                        "approval": "pending_mateo", "reposo": "maestro aprobado, sin regenerar", "frames": []}
            buf = io.BytesIO()
            with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
                def put(name, payload):
                    info = zipfile.ZipInfo(name, date_time=(2026, 12, 11, 0, 0, 0))
                    info.compress_type = zipfile.ZIP_DEFLATED
                    z.writestr(info, payload)
                put("atlas.png", self.store.blob(db, job["atlas_sha"]))
                put("poses.tres", "\n".join(tres))
                for pose in ORDER[1:]:
                    r = rows[pose]
                    put(pose + ".png", self.store.blob(db, r["result_sha"]))
                    manifest["frames"].append({"pose": pose, "revision": r["revision"], "source": r["source"], "crop": json.loads(r["crop"]),
                                               "source_sha256": r["original_sha"], "sprite_sha256": r["result_sha"],
                                               "etapa_a": json.loads(r["report_a"]), "etapa_b": json.loads(r["report_b"]), "etapa_c": json.loads(r["report_c"])})
                put("manifest.json", json.dumps(manifest, indent=2, ensure_ascii=False))
            data = buf.getvalue()
            h2 = self.store.put_blob(db, data)
            self.store.transition(db, job_id, job["version"], status="pending_mateo", candidate_sha=h2)
            self.store.audit(db, current_actor.get(), "publish_art_candidate", job_id, {"candidate": h2})
        return {"filename": job_id + ".zip", "sha256": h2, "zip_base64": b64(data)}

    # proveedores automáticos
    def run_provider_generation(self, job_id, pose, crop=None, scale_reference=None, idempotency_key=None):
        with self.store.connect() as db:
            job = self.store.job(db, job_id)
        name = job["provider"]
        provider = self.automatic.get(name)
        if provider is None:
            raise ArtError("Proveedor manual: generar fuera y usar import_generated_image")
        policy = self.config.providers.get(name)
        if policy is None or not policy.enabled:
            raise prov.NotAuthorized(f"{name} no tiene autorización explícita en ART_BRIDGE_PROVIDERS")
        resolve(job["actor"], pose)
        day = prov.today()
        with self.store.tx() as db:
            if idempotency_key:
                prior = db.execute("SELECT response FROM idempotency WHERE key=?", (idempotency_key,)).fetchone()
                if prior:
                    return json.loads(prior[0])
            db.execute("INSERT OR IGNORE INTO quota(provider,day) VALUES(?,?)", (name, day))
            q = db.execute("SELECT * FROM quota WHERE provider=? AND day=?", (name, day)).fetchone()
            if q["halted"]:
                raise prov.ResourceExhausted(f"{name} detenido: {q['halted_reason']}; requiere rearme manual del operador")
            if q["used"] >= policy.daily_limit:
                self.store.audit(db, current_actor.get(), "cuota_agotada", job_id, {"provider": name, "limite": policy.daily_limit})
                raise prov.ResourceExhausted(f"Cuota diaria de {name} agotada ({policy.daily_limit})")
            db.execute("UPDATE quota SET used=used+1 WHERE provider=? AND day=?", (name, day))
            j = self.store.job(db, job_id)
            if j["status"] not in ("awaiting_upload", "prepared"):
                raise ArtError("Trabajo cerrado")
            self.store.transition(db, job_id, j["version"], status="generating", lease_until=time.time() + self.config.lease_seconds)
            self.store.audit(db, current_actor.get(), "run_provider_generation", job_id, {"provider": name, "pose": pose})
        try:
            png = provider.generate(dict(job))
        except prov.ResourceExhausted as exc:
            with self.store.tx() as db:
                db.execute("UPDATE quota SET halted=1, halted_reason=? WHERE provider=? AND day=?", ("RESOURCE_EXHAUSTED: " + str(exc), name, day))
                self._release(db, job_id)
                self.store.audit(db, current_actor.get(), "resource_exhausted", job_id, {"provider": name})
            raise
        except Exception:
            with self.store.tx() as db:
                self._release(db, job_id)
            raise
        return self.import_generated_image(job_id, pose, b64(png), f"{name} job:{job_id}", crop=crop,
                                           scale_reference=scale_reference, idempotency_key=idempotency_key, _origin=name)

    def _release(self, db, job_id):
        j = self.store.job(db, job_id)
        if j["status"] == "generating":
            self.store.transition(db, job_id, j["version"], status="awaiting_upload", lease_until=None)

    def recover_interrupted_jobs(self):
        with self.store.tx() as db:
            stale = db.execute("SELECT id, version FROM jobs_v2 WHERE status='generating' AND (lease_until IS NULL OR lease_until < ?)", (time.time(),)).fetchall()
            for r in stale:
                self.store.transition(db, r["id"], r["version"], status="awaiting_upload", lease_until=None)
                self.store.audit(db, "sistema", "recover_interrupted_jobs", r["id"], {"motivo": "plazo de generación vencido"})
        return [r["id"] for r in stale]
