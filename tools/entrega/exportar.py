"""Convierte los documentos de entrega a Word y PDF (requiere Windows con Word). Uso: python tools/entrega/exportar.py"""
import os
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

import mistune
from PIL import Image

ENTREGA = Path(__file__).resolve().parents[2] / "docs/entrega"
DESTINO = ENTREGA / "documentos"
DOCUMENTOS = {
    "01-informe": "MATNICHAN-informe",
    "02-gdd": "MATNICHAN-GDD",
    "05-manual": "MATNICHAN-manual",
    "08-exposicion": "MATNICHAN-guion-exposicion",
    "09-preguntas": "MATNICHAN-preguntas",
}
ESTILO = """body{font-family:Calibri;font-size:11pt} h1{font-size:20pt;color:#29362C} h2{font-size:14pt;color:#29362C}
h3{font-size:12pt;color:#526B42} table{border-collapse:collapse;width:100%} th{background:#E6E0CE}
th,td{border:1px solid #888;padding:3pt;vertical-align:top;font-size:10pt} code{font-family:Consolas;font-size:10pt}"""
WORD = r"""
$ErrorActionPreference = 'Stop'
$abierto = [bool](Get-Process WINWORD -ErrorAction SilentlyContinue)
$word = New-Object -ComObject Word.Application
foreach ($par in ($env:PARES -split ';')) {
  $html, $base = $par -split '\|'
  $doc = $word.Documents.Open($html, $false, $true)
  foreach ($img in @($doc.InlineShapes)) {
    if ($img.LinkFormat) { $img.LinkFormat.SavePictureWithDocument = $true; $img.LinkFormat.BreakLink() }
  }
  $doc.PageSetup.PageWidth = 612; $doc.PageSetup.PageHeight = 792
  foreach ($lado in 'TopMargin','BottomMargin','LeftMargin','RightMargin') { $doc.PageSetup.$lado = 64 }
  [void]$doc.Sections.Item(1).Footers.Item(1).PageNumbers.Add(1)
  foreach ($p in @($doc.Paragraphs)) { if ($p.OutlineLevel -lt 10) { $p.KeepWithNext = -1 } }
  $doc.ActiveWindow.View.Type = 3
  $doc.SaveAs2("$base.docx", 16)
  $doc.ExportAsFixedFormat("$base.pdf", 17, $false, 0, 0, 1, 1, 0, $false)  # el último: sin propiedades del documento
  $doc.Close($false)
}
if (-not $abierto) { $word.Quit() }
"""


def imagen(m):
    ruta = (ENTREGA / m.group(1)).resolve()
    ancho, alto = Image.open(ruta).size
    return f'<img src="{ruta.as_uri()}" width="560" height="{round(560 * alto / ancho)}" alt="{m.group(2)}">'


def firmar_como_equipo(ruta):
    """Word guarda el nombre de la cuenta que exporta; el repositorio es público."""
    with zipfile.ZipFile(ruta) as z:
        partes = [(i, z.read(i)) for i in z.infolist()]
    with zipfile.ZipFile(ruta, "w", zipfile.ZIP_DEFLATED) as z:
        for info, datos in partes:
            if info.filename == "docProps/core.xml":
                datos = re.sub(rb"<(dc:creator|cp:lastModifiedBy)>[^<]*<", rb"<\1>Equipo MATNICHAN<", datos)
            z.writestr(info, datos)


DESTINO.mkdir(exist_ok=True)
convertir = mistune.create_markdown(escape=False, plugins=["table"])
with tempfile.TemporaryDirectory() as temporal:
    pares = []
    for origen, nombre in DOCUMENTOS.items():
        cuerpo = convertir((ENTREGA / f"{origen}.md").read_text(encoding="utf-8"))
        cuerpo = re.sub(r'<img src="([^"]+)" alt="([^"]*)"\s*/?>', imagen, cuerpo)
        # Los enlaces entre archivos no funcionan dentro de un Word suelto: queda solo el texto.
        cuerpo = re.sub(r'<a href="(?!https?:)[^"]*">(.*?)</a>', r"\1", cuerpo, flags=re.S)
        cuerpo = re.sub(r"<thead>\s*<tr>\s*(?:<th></th>\s*)+</tr>\s*</thead>", "", cuerpo)
        html = Path(temporal) / f"{origen}.html"
        html.write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{ESTILO}</style></head>'
                        f"<body>{cuerpo}</body></html>", encoding="utf-8")
        pares.append(f"{html}|{DESTINO / nombre}")
    subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", WORD], check=True,
                   env={**os.environ, "PARES": ";".join(pares)})
for nombre in DOCUMENTOS.values():
    assert (DESTINO / f"{nombre}.docx").exists() and (DESTINO / f"{nombre}.pdf").exists(), nombre
    firmar_como_equipo(DESTINO / f"{nombre}.docx")
    print(nombre)
