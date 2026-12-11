#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
mkdir -p build/{logs,packages,windows}
touch build/.gdignore
sha=$(git rev-parse HEAD)
printf '%s\n' "$sha" > build/logs/commit.txt
run() {
  local name=$1 marker=$2
  shift 2
  local log="build/logs/$name.log"
  timeout 360 "$@" 2>&1 | tee "$log"
  # Godot puede devolver cero tras un error de parseo o una aserción.
  if grep -Ei 'SCRIPT ERROR:|Parse Error:|Compile Error:|Compilation failed|Assertion failed|^ERROR:' "$log" | grep -vE '^ERROR: [0-9]+ resources still in use at exit' ; then return 1; fi
  if [[ -n "$marker" ]]; then grep -q "^$marker" "$log"; fi
  printf 'PASS %s\n' "$name" >> build/logs/results.txt
}
: > build/logs/results.txt
godot --version | tee build/logs/version.txt
grep -q '^4\.7\.2\.stable' build/logs/version.txt
run import '' godot --headless --import
check_scripts() {
  while IFS= read -r -d '' script; do
    printf '%s\n' "$script"
    godot --headless --check-only --script "$script" || return 1
  done < <(git ls-files -z '*.gd')
}
export -f check_scripts
run compile '' bash -c check_scripts
run p0 'P0 OK' godot --headless --fixed-fps 60 tests/p0_integracion.tscn
run ui 'ART-UI-01 OK' godot --headless --script tests/art_ui_revision.gd
run combate 'ART-ENM-02 OK' godot --headless --script tests/arte_confinado.gd
run recorrido 'INT-02 OK' godot --headless --fixed-fps 60 --script tests/int02_recorrido.gd
run web '' bash tools/web/build.sh
run windows '' godot --headless --export-release Windows build/windows/MATNICHAN.exe
test -s build/windows/MATNICHAN.exe
cp build/logs/commit.txt build/windows/commit.txt
for target in web windows; do
  package="MATNICHAN-$target-$sha.zip"
  (cd "build/$target" && zip -q -r -FS "../packages/$package" .)
  unzip -tq "build/packages/$package"
done
(cd build/packages && sha256sum "MATNICHAN-web-$sha.zip" "MATNICHAN-windows-$sha.zip" > SHA256SUMS && sha256sum -c SHA256SUMS)
