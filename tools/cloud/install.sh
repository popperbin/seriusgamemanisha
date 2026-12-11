#!/usr/bin/env bash
# Descargas y huellas de tools/web/build.sh del PR #18.
set -euo pipefail
: "${GODOT_CI_BIN:?Directorio de instalación del motor}"
version=4.7.2
base=https://github.com/godotengine/godot/releases/download/$version-stable
bin=Godot_v$version-stable_linux.x86_64
templates=Godot_v$version-stable_export_templates.tpz
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
download() {
  curl --fail --location --retry 3 "$base/$1" -o "$tmp/$1"
  echo "$2  $tmp/$1" | sha256sum --check
}
download "$bin.zip" cadd3204e728a35d3f13adb7fd0d7902636b79f6b95c40c265eb73b6c35329e4
download "$templates" f298490b8d44d934be425a5a65a51bf15f422428b229a06a6e11d9ffea248011
mkdir -p "$GODOT_CI_BIN"
unzip -q "$tmp/$bin.zip" -d "$tmp"
install -m755 "$tmp/$bin" "$GODOT_CI_BIN/godot"
dest="${XDG_DATA_HOME:-$HOME/.local/share}/godot/export_templates/$version.stable"
mkdir -p "$dest"
unzip -joq "$tmp/$templates" templates/version.txt templates/web_nothreads_release.zip templates/web_nothreads_debug.zip 'templates/windows_release_x86_64*.exe' -d "$dest"
