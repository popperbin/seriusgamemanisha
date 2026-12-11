#!/usr/bin/env bash
# El paquete de diagnóstico incluye las pruebas y conserva las aserciones GDScript.
set -euo pipefail
cd "$(dirname "$0")/../.."
root=$PWD
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
git ls-files -z | tar --null -T - -cf - | tar -x -C "$stage"
# INT-04: reutilizar la importación que build.sh ya verificó. Una reimportación completa
# desde cero aborta de forma intermitente en Godot 4.7.2 (malloc: corrupted top size,
# código 134) al procesar una fuente TTF; era el fallo atribuido a Chromium en CI.
test -d .godot/imported && cp -a .godot "$stage/"
sed -i 's@^run/main_scene=.*@run/main_scene="res://tests/int04_recorrido.tscn"@' "$stage/project.godot"
sed -i 's/docs\/\*,tests\/\*,tools\/\*/docs\/\*,tools\/\*/g' "$stage/export_presets.cfg"
mkdir -p build/web-test
godot --path "$stage" --headless --import
godot --path "$stage" --headless --export-debug Web "$root/build/web-test/index.html"
