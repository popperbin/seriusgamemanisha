#!/usr/bin/env bash
# Prueba y exporta MATNICHAN para Web en build/web/. Lo ejecuta Vercel; sirve en cualquier Linux x86_64.
# Si cualquier paso falla, el script sale con error y Vercel conserva la publicación anterior.
set -euo pipefail
cd "$(dirname "$0")/../.."

# Al cambiar de versión de Godot, actualizar también las dos huellas (página del release en GitHub).
GODOT_VERSION=4.7.2
GODOT_SHA256=cadd3204e728a35d3f13adb7fd0d7902636b79f6b95c40c265eb73b6c35329e4
PLANTILLAS_SHA256=f298490b8d44d934be425a5a65a51bf15f422428b229a06a6e11d9ffea248011
URL=https://github.com/godotengine/godot/releases/download/$GODOT_VERSION-stable
BIN=Godot_v$GODOT_VERSION-stable_linux.x86_64
TPZ=Godot_v$GODOT_VERSION-stable_export_templates.tpz

command -v unzip >/dev/null || dnf install -y unzip

TMP=$(mktemp -d)
cp project.godot "$TMP/project.godot.orig"
trap 'cp "$TMP/project.godot.orig" project.godot; rm -rf "$TMP"' EXIT

descargar() { # archivo huella
	curl -fsSL --retry 3 -o "$TMP/$1" "$URL/$1"
	echo "$2  $TMP/$1" | sha256sum -c -
}
descargar "$BIN.zip" "$GODOT_SHA256"
descargar "$TPZ" "$PLANTILLAS_SHA256"
unzip -q "$TMP/$BIN.zip" -d "$TMP"
export XDG_DATA_HOME="$TMP/datos"
PLANTILLAS="$XDG_DATA_HOME/godot/export_templates/$GODOT_VERSION.stable"
mkdir -p "$PLANTILLAS"
unzip -q -j "$TMP/$TPZ" templates/web_nothreads_release.zip -d "$PLANTILLAS"
rm "$TMP/$TPZ"
godot() { "$TMP/$BIN" --headless --path . "$@"; }

COMMIT=${VERCEL_GIT_COMMIT_SHA:-$(git rev-parse HEAD 2>/dev/null || echo local)}
sed -i "s|^config/version=.*|config/version=\"${COMMIT:0:7}\"|" project.godot
grep -q "^config/version=\"${COMMIT:0:7}\"" project.godot

rm -rf build/web
mkdir -p build/web
touch build/.gdignore

echo "== Importando"
godot --import

echo "== Pruebas"
# Se exige la línea final: un script que no compila podría salir sin probar nada.
timeout 180 "$TMP/$BIN" --headless --path . res://tests/p0_integracion.tscn 2>&1 | tee "$TMP/pruebas.log"
grep -q "^P0 OK" "$TMP/pruebas.log"

echo "== Exportando"
godot --export-release Web build/web/index.html
for f in index.html index.js index.wasm index.pck; do
	test -s "build/web/$f" || { echo "Falta build/web/$f"; exit 1; }
done
echo "== Listo: build/web, versión ${COMMIT:0:7}"
