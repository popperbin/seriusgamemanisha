#!/usr/bin/env python3
"""Revisa data/narrativa/ después de editarla: python tools/validar_narrativa.py"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TIPOS = {"conversacion", "automatico", "desconocida", "archivo", "superviviente", "documento", "cartel", "recuerdo"}
ESTADOS = {"aprobado", "concepto", "propuesto", "pendiente"}
PRIORIDADES = {"P0", "P1", "P2"}
CAMPOS_RECURSO = {"id", "categoria", "nombre", "descripcion", "proposito", "referencias",
                  "requisitos", "prioridad", "depende_de", "estado"}
CAMPOS_MENSAJE = {"id", "tipo", "titulo", "evento", "condicion", "mvp", "nivel", "estado", "lineas"}


def leer(ruta):
    return (RAIZ / ruta).read_text(encoding="utf-8")


def repetidos(ids):
    return sorted({i for i in ids if ids.count(i) > 1})


def main():
    datos = json.loads(leer("data/narrativa/mensajes.json"))
    recursos = json.loads(leer("data/narrativa/catalogo.json"))["recursos"]
    eventos = set(re.findall(r"^\| (EV-\d+) \|", leer("docs/nar-01/02-ruta.md"), re.M))
    decisiones = set(re.findall(r"^\| (DEC-\d+) \|", leer("docs/nar-01/09-decisiones.md"), re.M))
    errores = []

    mensajes = datos["mensajes"]
    for i in repetidos([m.get("id") for m in mensajes]):
        errores.append(f"mensaje repetido: {i}")
    for m in mensajes:
        i = m.get("id", "?")
        if faltan := CAMPOS_MENSAJE - m.keys():
            errores.append(f"{i}: faltan campos {sorted(faltan)}")
            continue
        if m["tipo"] not in TIPOS:
            errores.append(f"{i}: tipo desconocido '{m['tipo']}'")
        if m["estado"] not in ESTADOS:
            errores.append(f"{i}: estado desconocido '{m['estado']}'")
        if m["evento"] not in eventos:
            errores.append(f"{i}: el evento {m['evento']} no está en 02-ruta.md")
        # El nivel 4 es la verdad de autor: nunca llega al jugador.
        if m["nivel"] not in range(4):
            errores.append(f"{i}: nivel {m['nivel']} no permitido (0 a 3)")
        if not m["lineas"]:
            errores.append(f"{i}: sin texto")
        for linea in m["lineas"]:
            if linea.get("quien") not in datos["emisores"]:
                errores.append(f"{i}: emisor desconocido '{linea.get('quien')}'")
            if not linea.get("texto", "").strip():
                errores.append(f"{i}: línea vacía")

    ids = [r.get("id") for r in recursos]
    for i in repetidos(ids):
        errores.append(f"recurso repetido: {i}")
    for r in recursos:
        i = r.get("id", "?")
        if faltan := CAMPOS_RECURSO - r.keys():
            errores.append(f"{i}: faltan campos {sorted(faltan)}")
            continue
        if r["prioridad"] not in PRIORIDADES:
            errores.append(f"{i}: prioridad desconocida '{r['prioridad']}'")
        if r["estado"] not in ESTADOS:
            errores.append(f"{i}: estado desconocido '{r['estado']}'")
        for d in r["depende_de"]:
            if d not in ids and d not in decisiones:
                errores.append(f"{i}: dependencia inexistente '{d}'")

    for e in errores:
        print("ERROR", e)
    print(f"{len(mensajes)} mensajes, {len(recursos)} recursos, {len(errores)} errores")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
