#!/bin/sh
# Stage a non-destructive overlay for the 854 x 480 SF3500 family.
# Keep the supplied splash separate from the generic upstream boot image.
set -eu
if [ "$#" -ne 6 ]; then
    echo "Uso: $0 DESTINO FUENTES_UI CORE_COMPILADO DIR_PICOARCH LOGO_BMP DIR_GUIA" >&2
    exit 2
fi
root=$(CDPATH= cd -- "$(dirname "$0")/.." && pwd)
out=$1
ui=$2
core=$3
pa=$4
boot=$5
guide=$6
assets=$root/sdcard/frogui
for source in "$core" "$ui/lang/builtin/es_ES.json" "$pa/picoarch" "$pa/picoarch_hi" "$boot" \
              "$guide/TreeFrogLNR-Guia.pdf" "$guide/Abrir Rockbox"; do
    test -s "$source" || { echo "Falta $source" >&2; exit 1; }
done
test "$(sha256sum < "$boot" | cut -d' ' -f1)" = b6f137d8520bf8438513b3d3ed318217eb81bf7ace7069b494cd0d5f76a0e329 \
    || { echo 'Se requiere el BMP LNR de 480 × -854 de la beta.3, sin convertir.' >&2; exit 1; }
mkdir -- "$out"
mkdir -p "$out/cubegm/cores" "$out/frogui/lang/lnr" "$out/roms/Ebook" "$out/roms/rockbox"
cp "$core" "$out/cubegm/cores/frogui_libretro.so"
cp "$pa/picoarch" "$pa/picoarch_hi" "$out/cubegm/"
cp "$boot" "$out/cubegm/xgame-logo.bmp"
cp "$ui/lang/builtin/es_ES.json" "$out/frogui/lang/lnr/es_ES.json"
cp "$guide/TreeFrogLNR-Guia.pdf" "$out/roms/Ebook/"
cp "$guide/Abrir Rockbox" "$out/roms/rockbox/"
for item in fonts/AtkinsonHyperlegible-Bold.ttf fonts/Atkinson-LICENSE.txt \
            schemes/Retrowave-LNR.ini style-profiles/Retrowave-LNR.json; do
    mkdir -p "$out/frogui/${item%/*}"
    cp "$assets/$item" "$out/frogui/$item"
done
