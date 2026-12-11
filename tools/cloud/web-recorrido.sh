#!/usr/bin/env bash
# El paquete de diagnóstico incluye las pruebas y conserva las aserciones GDScript.
set -euo pipefail
cd "$(dirname "$0")/../.."
root=$PWD
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
git ls-files -z | tar --null -T - -cf - | tar -x -C "$stage"
sed -i 's@^run/main_scene=.*@run/main_scene="res://tests/int02_recorrido.tscn"@' "$stage/project.godot"
sed -i 's/docs\/\*,tests\/\*,tools\/\*/docs\/\*,tools\/\*/g' "$stage/export_presets.cfg"
mkdir -p build/web-test
godot --path "$stage" --headless --import
godot --path "$stage" --headless --export-debug Web "$root/build/web-test/index.html"
