"""Replay the pilot through the HTTP client against a running bridge."""
import asyncio
import base64
import hashlib
import io
import json
import zipfile
from pathlib import Path

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parents[2] / "docs/art-bridge-01/piloto"
POSES = ("reposo", "preparacion", "contacto")
PROMPT = "Production pose sheet of exact supplied pixel sprite, preserve its identity, orientation facing left, proportions, gear, inclined pressure gauge and palette. Three equally spaced cells in a single horizontal row, wide aspect, identical scale and feet baseline. Left idle matching reference; middle wind-up crouching and coiling arm; right contact leaning forward extending arm to left. Empty pure magenta #FF00FF background, no shadows or text, complete separated silhouettes with margin. Crisp pixel art."


async def main():
    raw = (OUT/"original.png").read_bytes()
    source = Image.open(io.BytesIO(raw)).convert("RGBA")
    # Crops measured on this specific sheet. One scale preserves relative size.
    boxes = [(120,137,555,585),(840,162,1280,585),(1452,152,2063,585)]
    async with streamable_http_client("http://127.0.0.1:8765/mcp") as (read,write,_):
        async with ClientSession(read,write) as session:
            await session.initialize()
            async def call(name, **args):
                result = await session.call_tool(name,args)
                if result.isError:
                    raise RuntimeError(result.content)
                return json.loads(result.content[0].text) if result.structuredContent is None else result.structuredContent.get("result",result.structuredContent)
            master = await call("get_character_master",actor="confinado_maestro")
            job = await call("prepare_generation",actor="confinado_maestro",provider="imagegen-manual",prompt=PROMPT)
            await call("submit_generation",job_id=job)
            for pose,box in zip(POSES,boxes):
                crop = source.crop(box)
                thumb = crop.resize((round(crop.width/11),round(crop.height/11)),Image.Resampling.NEAREST)
                frame = Image.new("RGBA",(56,66),"magenta")
                frame.paste(thumb,((56-thumb.width)//2,66-thumb.height))
                buf = io.BytesIO()
                frame.save(buf,format="PNG")
                await call("import_generated_image",job_id=job,pose=pose,png_base64=base64.b64encode(buf.getvalue()).decode(),source=f"ImageGen original.png sha256:{hashlib.sha256(raw).hexdigest()} crop:{box} scale:1/11")
                assert (await call("validate_sprite",job_id=job,pose=pose))["valid"]
            await call("build_sprite_atlas",job_id=job)
            candidate = await call("publish_art_candidate",job_id=job)
            assert (await call("get_generation_status",job_id=job))["status"]=="pending_review"
            assert any(r["id"]==job for r in (await session.call_tool("list_art_jobs",{})).structuredContent["result"])
            with zipfile.ZipFile(io.BytesIO(base64.b64decode(candidate["zip_base64"]))) as z:
                for name in ["manifest.json","poses.tres","atlas.png",*(p+".png" for p in POSES)]:
                    (OUT/name).write_bytes(z.read(name))
            sheet = Image.new("RGB",(896,292),"#28302e")
            draw = ImageDraw.Draw(sheet)
            for i,(label,im) in enumerate([("Maestro aprobado",Image.open(io.BytesIO(base64.b64decode(master["png"])))),*((p,Image.open(OUT/(p+".png"))) for p in POSES)]):
                im = im.convert("RGBA").resize((224,264),Image.Resampling.NEAREST)
                sheet.paste(im,(224*i,0),im)
                draw.text((224*i+6,268),label,fill="white")
            sheet.save(OUT/"revision.png")


if __name__=="__main__":
    asyncio.run(main())
