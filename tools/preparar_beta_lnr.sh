#!/bin/sh
# Stage the six update files in a new directory on the development machine.
# Usage: tools/preparar_beta_lnr.sh OUTPUT [UI_SOURCE [COMPILED_CORE]]
set -eu
if [ "$#" -lt 1 ] || [ "$#" -gt 3 ]; then
    echo "Uso: $0 DESTINO [FUENTES_UI [CORE_COMPILADO]]" >&2
    exit 2
fi
root=$(CDPATH= cd -- "$(dirname "$0")/.." && pwd)
out=$1
ui=${2:-"$root/frogui"}
core=${3:-"$ui/out/frogui_libretro.so"}
assets=$root/sdcard/frogui
if [ ! -s "$core" ] || [ ! -s "$ui/lang/builtin/es_ES.json" ]; then
    echo "Faltan el menú compilado o la traducción de TreeFrogLNR-UI" >&2
    exit 1
fi
mkdir -- "$out"
mkdir -p "$out/cubegm/cores" "$out/frogui/lang/lnr"
cp "$core" "$out/cubegm/cores/frogui_libretro.so"
cp "$ui/lang/builtin/es_ES.json" "$out/frogui/lang/lnr/es_ES.json"
for item in fonts/AtkinsonHyperlegible-Bold.ttf fonts/Atkinson-LICENSE.txt \
            schemes/Retrowave-LNR.ini style-profiles/Retrowave-LNR.json; do
    mkdir -p "$out/frogui/${item%/*}"
    cp "$assets/$item" "$out/frogui/$item"
done
