"""Manual provider handoff with an immutable, transactional candidate lifecycle."""
import base64
import hashlib
import io
import json
import os
import sqlite3
import uuid
import zipfile
from contextlib import contextmanager
from pathlib import Path
from typing import Literal

from mcp.server.fastmcp import FastMCP
from PIL import Image, ImageColor

ROOT = Path(__file__).resolve().parents[2]
METRICS = json.loads((ROOT / "docs/art-rev-02/sprint1/metricas_sprint1.json").read_text())
Actor = Literal["confinado_maestro", "cartografo_sur", "cartografo_este", "cartografo_norte"]
Pose = Literal["reposo", "preparacion", "contacto"]
POSES = ("reposo", "preparacion", "contacto")
mcp = FastMCP("MATNICHAN Art Bridge", host="127.0.0.1", port=8765, stateless_http=True, json_response=True)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def png(image):
    buf = io.BytesIO()
    image.save(buf, format="PNG")
    return buf.getvalue()


def encoded(data):
    return base64.b64encode(data).decode("ascii")


@contextmanager
def database():
    path = Path(os.environ["ART_BRIDGE_DB"])
    conn = sqlite3.connect(path, timeout=30)
    conn.row_factory = sqlite3.Row
    try:
        with conn:
            conn.execute("CREATE TABLE IF NOT EXISTS jobs(id TEXT PRIMARY KEY, actor TEXT, provider TEXT, prompt TEXT, status TEXT, atlas BLOB, candidate BLOB)")
            conn.execute("CREATE TABLE IF NOT EXISTS frames(job TEXT, pose TEXT, source TEXT, raw BLOB, sprite BLOB, PRIMARY KEY(job,pose))")
            conn.execute("BEGIN IMMEDIATE")
            yield conn
    finally:
        conn.close()


def job(db, ident):
    row = db.execute("SELECT * FROM jobs WHERE id=?", (ident,)).fetchone()
    if row is None:
        raise ValueError("Trabajo desconocido")
    return row


@mcp.tool()
def list_art_jobs() -> list[dict]:
    with database() as db:
        return [dict(r) for r in db.execute("SELECT id,actor,provider,status FROM jobs ORDER BY rowid DESC")]


@mcp.tool()
def get_character_master(actor: Actor) -> dict:
    meta = METRICS[actor]
    raw = (ROOT / meta["ruta"]).read_bytes()
    if sha(raw) != meta["sha256"]:
        raise ValueError("El maestro difiere del registrado")
    image = Image.open(io.BytesIO(raw))
    return {**meta, "png": encoded(raw), "nearest_4x": encoded(png(image.resize((image.width*4, image.height*4), Image.Resampling.NEAREST)))}


@mcp.tool()
def prepare_generation(actor: Actor, provider: Literal["flow-manual","imagegen-manual","gemini-manual"], prompt: str) -> str:
    if not prompt.strip() or len(prompt) > 8000:
        raise ValueError("Prompt requerido, máximo 8000 caracteres")
    ident = uuid.uuid4().hex
    with database() as db:
        db.execute("INSERT INTO jobs(id,actor,provider,prompt,status) VALUES(?,?,?,?,?)", (ident,actor,provider,prompt,"prepared"))
    return ident


@mcp.tool()
def submit_generation(job_id: str) -> dict:
    with database() as db:
        row = job(db, job_id)
        if row["status"] == "prepared":
            db.execute("UPDATE jobs SET status='awaiting_upload' WHERE id=?", (job_id,))
        return {"provider":row["provider"], "prompt":row["prompt"], "master":row["actor"], "instruction":"Entregar prompt y maestro al proveedor autorizado; importar cada PNG alineado en su celda."}


@mcp.tool()
def get_generation_status(job_id: str) -> dict:
    with database() as db:
        row = job(db, job_id)
        return {"status":row["status"], "poses":[r[0] for r in db.execute("SELECT pose FROM frames WHERE job=?", (job_id,))]}


def normalize(raw, actor):
    meta = METRICS[actor]
    w,h = map(int, meta["dimensiones"].split("x"))
    with Image.open(io.BytesIO(raw), formats=["PNG"]) as im:
        if im.width*h != im.height*w or im.width < w or im.width > w*32 or im.width % w:
            raise ValueError("Entregar celda nativa o múltiplo entero hasta 32x, pies en pivote inferior")
        frame = im.convert("RGBA").resize((w,h), Image.Resampling.NEAREST)
    palette = [ImageColor.getrgb(c) for c in meta["paleta_hex"]]
    pixels = []
    for r,g,b,a in frame.getdata():
        if a < 128 or (r>145 and b>145 and g<0.55*min(r,b)):
            pixels.append((0,0,0,0))
        else:
            nearest = min(palette,key=lambda c:(r-c[0])**2+(g-c[1])**2+(b-c[2])**2)
            pixels.append((*nearest,255))
    frame.putdata(pixels)
    bbox = frame.getbbox()
    if not bbox or bbox[3] != h or frame.getchannel("A").getextrema() != (0,255):
        raise ValueError("Silueta vacía, sin transparencia o sin apoyo en la base de la celda")
    return png(frame)


@mcp.tool()
def import_generated_image(job_id: str, pose: Pose, png_base64: str, source: str) -> dict:
    if len(png_base64)>4_000_000 or not 0<len(source.strip())<=1024:
        raise ValueError("Imagen o procedencia fuera de límites")
    raw = base64.b64decode(png_base64,validate=True)
    with database() as db:
        row = job(db, job_id)
        if row["status"] != "awaiting_upload":
            raise ValueError("Trabajo cerrado o pendiente de entrega")
        sprite = normalize(raw,row["actor"])
        db.execute("INSERT OR REPLACE INTO frames VALUES(?,?,?,?,?)",(job_id,pose,source,raw,sprite))
    return {"source_sha256":sha(raw),"sprite_sha256":sha(sprite)}


@mcp.tool()
def validate_sprite(job_id: str, pose: Pose) -> dict:
    with database() as db:
        actor = job(db,job_id)["actor"]
        row = db.execute("SELECT * FROM frames WHERE job=? AND pose=?", (job_id,pose)).fetchone()
        if row is None:
            raise ValueError("Falta la pose")
        return {"valid":normalize(row["raw"],actor)==row["sprite"],"pivot":METRICS[actor]["pivote"],"bbox":Image.open(io.BytesIO(row["sprite"])).getbbox(),"sha256":sha(row["sprite"]),"identity":"revision_visual_pendiente"}


@mcp.tool()
def build_sprite_atlas(job_id: str) -> dict:
    with database() as db:
        row = job(db,job_id)
        frames = {r["pose"]:r["sprite"] for r in db.execute("SELECT pose,sprite FROM frames WHERE job=?", (job_id,))}
        if set(frames)!=set(POSES):
            raise ValueError("Se requieren reposo, preparación y contacto")
        w,h = map(int,METRICS[row["actor"]]["dimensiones"].split("x"))
        image = Image.new("RGBA",(w*3,h))
        for i,pose in enumerate(POSES):
            image.paste(Image.open(io.BytesIO(frames[pose])),(w*i,0))
        atlas = png(image)
        if row["status"]=="awaiting_upload":
            db.execute("UPDATE jobs SET status='assembled',atlas=? WHERE id=?", (atlas,job_id))
        return {"png":encoded(atlas),"sha256":sha(atlas)}


@mcp.tool()
def publish_art_candidate(job_id: str) -> dict:
    """Download a review bundle; approval remains with Mateo."""
    with database() as db:
        row = job(db,job_id)
        data = row["candidate"]
        if not data:
            if row["status"]!="assembled":
                raise ValueError("Construir primero el atlas")
            w,h = map(int,METRICS[row["actor"]]["dimensiones"].split("x"))
            tres = '[gd_resource type="SpriteFrames" format=3]\n[ext_resource type="Texture2D" path="atlas.png" id="atlas"]\n'
            animations = []
            for i,pose in enumerate(POSES):
                tres += f'[sub_resource type="AtlasTexture" id="{pose}"]\natlas = ExtResource("atlas")\nregion = Rect2({i*w},0,{w},{h})\n'
                animations.append('{"name": &"%s", "loop": false, "speed": 1.0, "frames": [{"duration":1.0,"texture":SubResource("%s")}]}'%(pose,pose))
            tres += "[resource]\nanimations = ["+",".join(animations)+"]\n"
            manifest = {k:row[k] for k in ("id","actor","provider","prompt")}
            manifest.update(master_sha256=METRICS[row["actor"]]["sha256"],pivot=METRICS[row["actor"]]["pivote"],atlas_sha256=sha(row["atlas"]),approval="pending_mateo",frames=[])
            buf = io.BytesIO()
            with zipfile.ZipFile(buf,"w",zipfile.ZIP_DEFLATED) as z:
                z.writestr("atlas.png",row["atlas"])
                z.writestr("poses.tres",tres)
                for frame in db.execute("SELECT * FROM frames WHERE job=? ORDER BY pose",(job_id,)):
                    manifest["frames"].append({"pose":frame["pose"],"source":frame["source"],"source_sha256":sha(frame["raw"]),"sprite_sha256":sha(frame["sprite"])})
                    z.writestr(frame["pose"]+".png",frame["sprite"])
                z.writestr("manifest.json",json.dumps(manifest,indent=2))
            data = buf.getvalue()
            db.execute("UPDATE jobs SET status='pending_review',candidate=? WHERE id=?",(data,job_id))
        return {"filename":job_id+".zip","sha256":sha(data),"zip_base64":encoded(data)}


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
