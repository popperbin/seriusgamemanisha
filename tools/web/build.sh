#!/usr/bin/env bash
# Exporta MATNICHAN para Web en build/web/ con identificador de versión visible.
# Lo usan CLOUD-01 (tools/cloud/build.sh, ya con Godot y pruebas) y Vercel, que ejecuta
# este script tal cual (ajuste del proyecto: "bash tools/web/build.sh", salida build/web).
# En Vercel no hay Godot: se instala con huellas SHA-256 verificadas y se corren las
# pruebas antes de exportar. Si algo falla, Vercel conserva la publicación anterior.
set -euo pipefail
cd "$(dirname "$0")/../.."
sha=${VERCEL_GIT_COMMIT_SHA:-$(git rev-parse HEAD)}
dir=build/web
mkdir -p build/logs
touch build/.gdignore

if ! command -v godot >/dev/null; then
  command -v unzip >/dev/null || dnf install -y unzip
  export GODOT_CI_BIN=${GODOT_CI_BIN:-$PWD/build/godot-bin}
  export XDG_DATA_HOME=${XDG_DATA_HOME:-$PWD/build/datos}
  bash tools/cloud/install.sh
  export PATH="$GODOT_CI_BIN:$PATH"
fi

if [[ -z "${MATNICHAN_PROBADO:-}" ]]; then
  prueba() { # marcador comando...
    local marcador=$1 log=build/logs/vercel-$RANDOM.log
    shift
    timeout 360 "$@" 2>&1 | tee "$log"
    if grep -Ei 'SCRIPT ERROR:|Parse Error:|Compile Error:|Assertion failed' "$log"; then return 1; fi
    [[ -z "$marcador" ]] || grep -q "^$marcador" "$log"
  }
  prueba '' godot --headless --import
  prueba 'SCRIPTS OK' godot --headless --script tools/ci/validar_scripts.gd
  prueba 'COLISIONES OK' godot --headless --script tests/colisiones_exterior.gd
  prueba 'P0 OK' godot --headless --fixed-fps 60 res://tests/p0_integracion.tscn
  prueba 'INT-04 OK' godot --headless --fixed-fps 60 res://tests/int04_recorrido.tscn
fi

rm -rf "$dir"
mkdir -p "$dir"
godot --headless --export-release Web "$dir/index.html"
for suffix in html wasm js pck; do test -s "$dir/index.$suffix"; done
python3 - "$dir/index.html" "$sha" <<'PY'
import sys
from pathlib import Path
page = Path(sys.argv[1])
html = page.read_text()
assert "</body>" in html
badge = f'<small style="position:fixed;bottom:0;right:0;background:#182322;color:white;padding:2px 6px;pointer-events:none;z-index:10">MATNICHAN · {sys.argv[2][:12]}</small>'
page.write_text(html.replace("</body>", badge + "</body>"))
PY
printf '%s\n' "$sha" > "$dir/commit.txt"
echo "== Listo: $dir, versión ${sha:0:12}"
