#!/usr/bin/env bash
# Adaptación del PR #18. La instalación verificada se comparte con Windows y CI.
set -euo pipefail
cd "$(dirname "$0")/../.."
sha=$(git rev-parse HEAD)
dir=build/web
mkdir -p "$dir"
touch build/.gdignore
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
