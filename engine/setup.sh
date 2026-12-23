#!/bin/sh
# Installs everything the pipeline uses. Safe to run again. Versions are pinned: raise a pin only after a test render.
set -e
E="$(cd "$(dirname "$0")" && pwd)"; K="${WS_KIT:-$HOME/.warstory}"; mkdir -p "$K"
python3 -c "import manimpango" 2>/dev/null || { apt-get install -y -q libpango1.0-dev libcairo2-dev pkg-config >/dev/null 2>&1 || { apt-get update -q >/dev/null 2>&1; apt-get install -y -q libpango1.0-dev libcairo2-dev pkg-config >/dev/null; }; }
pip install --break-system-packages -q -r "$E/../requirements.txt"
get(){ # name url commit
  [ "$(git -C "$K/$1" rev-parse HEAD 2>/dev/null)" = "$3" ] && return 0
  rm -rf "$K/$1"; git init -q "$K/$1"; git -C "$K/$1" fetch -q --depth 1 "$2" "$3"; git -C "$K/$1" checkout -q FETCH_HEAD; }
get pixelfx https://github.com/patch-gg/pixelfx 5294518ce7c72e48b6100a744596e0acf57f2826
get lemo-opuscar https://github.com/lemomo-ai/lemo-opuscar 439b98af08b04400f8fd8a8dd19cd773c0c96532
get video-shotcraft https://github.com/Vincentwei1021/video-shotcraft 91678a4e27c034be1143b043f92bb5b7b56951ed
[ -d "$K/node/node_modules/@dimforge/rapier3d-compat" ] || { mkdir -p "$K/node"; cd "$K/node"; npm init -y >/dev/null; npm i --ignore-scripts --silent @dimforge/rapier3d-compat@0.21.0; }
echo "kit ready in $K"
