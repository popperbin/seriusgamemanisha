#!/usr/bin/env python3
"""Genera docs/nar-03/04-guion.md desde data/narrativa/capitulo2.json: python tools/guion_capitulo2.py"""
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def leer(nombre):
    return json.loads((RAIZ / "data/narrativa" / nombre).read_text(encoding="utf-8-sig"))


def main():
    capitulo, biblioteca = leer("capitulo2.json"), leer("mensajes.json")
    nombres = {i: e["nombre_visible"] for i, e in biblioteca["emisores"].items()} | capitulo["emisores"]
    mensajes = {m["id"]: m for m in biblioteca["mensajes"]}
    escenas = capitulo["escenas"]

    def condicion(regla):
        partes = [f"{k}≥{v}" for k, v in regla.get("si", {}).items()] + [f"sin {k}" for k in regla.get("sin", [])]
        return f" `si {', '.join(partes)}`" if partes else ""

    def linea(quien, texto, extra=""):
        return (f"**{nombres[quien]}:** {texto}" if quien else f"*{texto}*") + extra

    salida = [f"# Guion · {capitulo['capitulo']}", "",
              "Generado desde `data/narrativa/capitulo2.json`: **no editar aquí**. Todo es propuesta. "
              "Lo que aparece `así` es la condición o el efecto.", ""]
    for clave, escena in escenas.items():
        salida += [f"## {escena['titulo']} · {escena['lugar']} <a id=\"{clave}\"></a>", "", f"`{clave}`", ""]
        for l in escena["lineas"]:
            if l[0].startswith("@"):
                extra = condicion(l[1]) if len(l) > 1 else ""
                salida += [linea(m["quien"], m["texto"], f" `{l[0][1:]}`{extra}") + "\n" for m in mensajes[l[0][1:]]["lineas"]]
            else:
                salida.append(linea(l[0], l[1], condicion(l[2]) if len(l) > 2 else "") + "\n")
        for o in escena["opciones"]:
            efecto = ", ".join(f"{k} {v:+d}" for k, v in o.get("cambia", {}).items())
            tipo = f"[{o['tipo']}] " if "tipo" in o else ""
            salida.append(f"- {tipo}{o['texto']} → [{o['ir']}](#{o['ir']})" + condicion(o) + (f" `{efecto}`" if efecto else ""))
        salida.append("")
    (RAIZ / "docs/nar-03/04-guion.md").write_text("\n".join(salida), encoding="utf-8", newline="\n")
    print(f"{len(escenas)} escenas -> docs/nar-03/04-guion.md")


if __name__ == "__main__":
    main()
