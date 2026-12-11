"""Registro, historial inmutable, idempotencia, concurrencia, cuotas, auditoría, recuperación y configuración."""
import base64
import io
import json
import os
import sqlite3
import threading
import time
import zipfile

import pytest

from artbridge import config as cfg
from artbridge import providers as prov
from artbridge.imaging import ArtError
from artbridge.service import Bridge
from artbridge.store import Conflict, IdempotencyMismatch, Store
from conftest import b64, cell_sheet, master, sheet

P = "confinado_preparacion_01"
C = "confinado_ataque_contacto_01"


def test_reposo_no_se_regenera(bridge, job):
    with pytest.raises(ArtError, match="no se regenera"):
        bridge.import_generated_image(job, "reposo", b64(cell_sheet(master())), "x", scale_reference="celda")


def test_cartografo_sin_tolerancias(bridge):
    j = bridge.prepare_generation("cartografo_sur", "flow-manual", "p")
    bridge.submit_generation(j)
    with pytest.raises(ArtError, match="sin tolerancias"):
        bridge.import_generated_image(j, "preparacion", b64(sheet(master())), "x")


def test_ciclo_completo_y_paquete_pending_mateo(bridge, job):
    for pose in (P, C):
        r = bridge.import_generated_image(job, pose, b64(sheet(master())), "simulado", scale_reference="manometro")
        assert r["veredicto"] == "apto_revision_humana", r
    assert bridge.validate_sprite(job, P)["valid"]
    atlas = bridge.build_sprite_atlas(job)
    cand = bridge.publish_art_candidate(job)
    assert bridge.publish_art_candidate(job)["sha256"] == cand["sha256"]
    with zipfile.ZipFile(io.BytesIO(base64.b64decode(cand["zip_base64"]))) as z:
        man = json.loads(z.read("manifest.json"))
        assert set(z.namelist()) == {"atlas.png", "poses.tres", "manifest.json", P + ".png", C + ".png"}
    assert man["approval"] == "pending_mateo" and man["atlas_sha256"] == atlas["sha256"]
    assert bridge.get_generation_status(job)["status"] == "pending_mateo"


def test_atlas_exige_validacion(bridge, job):
    bridge.import_generated_image(job, P, b64(cell_sheet(master())), "ok", scale_reference="celda")
    bad = master()[:, ::-1].copy()
    r = bridge.import_generated_image(job, C, b64(cell_sheet(bad)), "invertido", scale_reference="celda")
    assert r["veredicto"].startswith("rechazado")
    with pytest.raises(ArtError, match="sin revisión apta"):
        bridge.build_sprite_atlas(job)


def test_sin_sobrescritura(bridge, job):
    r1 = bridge.import_generated_image(job, P, b64(cell_sheet(master())), "primera", scale_reference="celda")
    r2 = bridge.import_generated_image(job, P, b64(cell_sheet(master()[:, ::-1].copy())), "segunda", scale_reference="celda")
    hist = bridge.get_frame_history(job, P)
    assert [h["revision"] for h in hist] == [1, 2]
    assert hist[0]["original_sha"] == r1["source_sha256"] and hist[1]["original_sha"] == r2["source_sha256"]
    with bridge.store.connect() as db:
        for sql in ("UPDATE frame_revisions SET verdict='x'", "DELETE FROM frame_revisions", "DELETE FROM blobs", "UPDATE blobs SET size=0"):
            with pytest.raises(sqlite3.IntegrityError):
                db.execute(sql)


def test_idempotencia(bridge):
    a = bridge.prepare_generation("confinado_maestro", "flow-manual", "p", idempotency_key="k1")
    assert bridge.prepare_generation("confinado_maestro", "flow-manual", "p", idempotency_key="k1") == a
    with pytest.raises(IdempotencyMismatch):
        bridge.prepare_generation("confinado_maestro", "flow-manual", "otro", idempotency_key="k1")
    bridge.submit_generation(a)
    r1 = bridge.import_generated_image(a, P, b64(cell_sheet(master())), "s", scale_reference="celda", idempotency_key="i1")
    r2 = bridge.import_generated_image(a, P, b64(cell_sheet(master())), "s", scale_reference="celda", idempotency_key="i1")
    assert r1 == r2 and len(bridge.get_frame_history(a, P)) == 1


def test_concurrencia_optimista(bridge, job):
    with bridge.store.tx() as db:
        v = bridge.store.job(db, job)["version"]
        bridge.store.transition(db, job, v, status="awaiting_upload")
    with pytest.raises(Conflict):
        with bridge.store.tx() as db:
            bridge.store.transition(db, job, v, status="assembled")


def test_importaciones_simultaneas_no_pierden_revisiones(bridge, job):
    errors, raw = [], b64(cell_sheet(master()))

    def worker():
        for _ in range(3):
            try:
                bridge.import_generated_image(job, P, raw, "hilo", scale_reference="celda")
            except Conflict:
                errors.append("conflict")
    threads = [threading.Thread(target=worker) for _ in range(3)]
    [t.start() for t in threads]
    [t.join() for t in threads]
    revs = [h["revision"] for h in bridge.get_frame_history(job, P)]
    assert revs == list(range(1, len(revs) + 1))
    assert len(revs) + len(errors) == 9


def make_auto(tmp_path, limit, fail=None, images=3):
    env = {"ART_BRIDGE_DB": str(tmp_path / "auto.sqlite"),
           "ART_BRIDGE_PROVIDERS": json.dumps({"mock": {"enabled": True, "daily_limit": limit, "authorized_by": "pruebas"}})}
    mock = prov.MockProvider([cell_sheet(master())] * images, fail_with=fail)
    b = Bridge(cfg.load(env), automatic={"mock": mock})
    j = b.prepare_generation("confinado_maestro", "mock", "p")
    b.submit_generation(j)
    return b, j, mock


def test_cuota_agotada(tmp_path):
    b, j, mock = make_auto(tmp_path, limit=1)
    assert b.run_provider_generation(j, P, scale_reference="celda")["veredicto"] == "apto_revision_humana"
    with pytest.raises(prov.ResourceExhausted, match="Cuota"):
        b.run_provider_generation(j, C, scale_reference="celda")
    assert mock.calls == 1


def test_resource_exhausted_detiene(tmp_path):
    b, j, mock = make_auto(tmp_path, limit=5, fail=prov.ResourceExhausted("RESOURCE_EXHAUSTED"))
    with pytest.raises(prov.ResourceExhausted):
        b.run_provider_generation(j, P, scale_reference="celda")
    mock.fail_with = None
    with pytest.raises(prov.ResourceExhausted, match="detenido"):
        b.run_provider_generation(j, P, scale_reference="celda")
    assert mock.calls == 1 and b.get_quota_status()["mock"]["detenido"]
    assert b.get_generation_status(j)["status"] == "awaiting_upload"


def test_proveedor_sin_autorizacion(bridge):
    j = bridge.prepare_generation("confinado_maestro", "google-flow", "p")
    bridge.submit_generation(j)
    with pytest.raises(prov.NotAuthorized):
        bridge.run_provider_generation(j, P)


def test_recuperacion_de_trabajos_interrumpidos(bridge, job):
    with bridge.store.tx() as db:
        v = bridge.store.job(db, job)["version"]
        bridge.store.transition(db, job, v, status="generating", lease_until=time.time() - 1)
    again = Bridge(bridge.config)  # reinicio del servidor
    assert again.get_generation_status(job)["status"] == "awaiting_upload"
    assert any(e["tool"] == "recover_interrupted_jobs" for e in again.get_audit_log()["entradas"])


def test_auditoria_encadenada(bridge, job):
    log = bridge.get_audit_log()
    assert log["cadena"]["ok"] and log["cadena"]["entradas"] >= 2
    with bridge.store.connect() as db:
        with pytest.raises(sqlite3.IntegrityError):
            db.execute("UPDATE audit SET actor='otro'")


def test_configuracion_segura(tmp_path):
    with pytest.raises(cfg.ConfigError, match="no está definido"):
        cfg.load({})
    with pytest.raises(cfg.ConfigError, match="absoluta"):
        cfg.load({"ART_BRIDGE_DB": "relativa.sqlite"})
    with pytest.raises(cfg.ConfigError, match="No existe"):
        cfg.load({"ART_BRIDGE_DB": str(tmp_path / "falta" / "x.sqlite")})
    from artbridge.imaging import ROOT
    with pytest.raises(cfg.ConfigError, match="dentro del repositorio"):
        cfg.load({"ART_BRIDGE_DB": str(ROOT / "x.sqlite")})
    loose = tmp_path / "abierta.sqlite"
    loose.write_bytes(b"")
    os.chmod(loose, 0o644)
    with pytest.raises(cfg.ConfigError, match="chmod 600"):
        cfg.load({"ART_BRIDGE_DB": str(loose)})
    with pytest.raises(cfg.ConfigError, match="daily_limit"):
        cfg.load({"ART_BRIDGE_DB": str(tmp_path / "ok.sqlite"), "ART_BRIDGE_PROVIDERS": '{"mock": {"enabled": true}}'})
    b = Bridge(cfg.load({"ART_BRIDGE_DB": str(tmp_path / "nueva.sqlite")}))
    assert oct(os.stat(b.config.db_path).st_mode & 0o777) == "0o600"


def test_migracion_desde_art_bridge_01(tmp_path):
    path = tmp_path / "v1.sqlite"
    db = sqlite3.connect(path)
    db.execute("CREATE TABLE jobs(id TEXT PRIMARY KEY, actor TEXT, provider TEXT, prompt TEXT, status TEXT, atlas BLOB, candidate BLOB)")
    db.execute("CREATE TABLE frames(job TEXT, pose TEXT, source TEXT, raw BLOB, sprite BLOB, PRIMARY KEY(job,pose))")
    db.execute("INSERT INTO jobs VALUES('j1','confinado_maestro','imagegen-manual','p','pending_review',x'00',NULL)")
    db.execute("INSERT INTO frames VALUES('j1','contacto','fuente',x'0102',x'0304')")
    db.commit()
    db.close()
    os.chmod(path, 0o600)
    b = Bridge(cfg.load({"ART_BRIDGE_DB": str(path)}))
    assert b.list_art_jobs()[0]["status"] == "legacy_pending_review"
    with b.store.connect() as c:
        row = c.execute("SELECT verdict FROM frame_revisions").fetchone()
    assert row[0] == "legacy_sin_validar"
