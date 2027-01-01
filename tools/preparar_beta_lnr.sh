#!/bin/sh
# Stage an overlay only for TreeFrogUI v2.0.0_g with the SF3500 profile.
# The launcher, both frontends and the SF3500 menu must be updated together.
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
language_check=$root/tools/clean-base/idioma.py
for source in "$core" "$ui/lang/builtin/en_US.json" "$ui/lang/builtin/es_ES.json" "$pa/picoarch" "$pa/picoarch_hi" "$boot" \
              "$guide/TreeFrogLNR-Guia.pdf"; do
    test -s "$source" || { echo "Falta $source" >&2; exit 1; }
done
python3 "$language_check" --ui "$ui"
test "$(sha256sum < "$boot" | cut -d' ' -f1)" = b6f137d8520bf8438513b3d3ed318217eb81bf7ace7069b494cd0d5f76a0e329 \
    || { echo 'Se requiere el BMP LNR de 480 × -854 de la SF3500, sin convertir.' >&2; exit 1; }
mkdir -- "$out"
mkdir -p "$out/cubegm/cores" "$out/frogui/lang/lnr" "$out/roms/Ebook" "$out/frogui/lang/builtin"
cp "$core" "$out/cubegm/cores/frogui_libretro.so"
cp "$pa/picoarch" "$pa/picoarch_hi" "$out/cubegm/"
cp "$root/assets/lnr/zhijack-sf3500.sh" "$out/cubegm/zhijack.sh"
cp "$boot" "$out/cubegm/xgame-logo.bmp"
cp "$ui/lang/builtin/es_ES.json" "$out/frogui/lang/lnr/es_ES.json"
cp "$ui"/lang/builtin/*.json "$out/frogui/lang/builtin/"
cp "$assets/settings.txt" "$out/frogui/"
python3 "$language_check" --ui "$ui" --copia "$out/frogui/lang/lnr/es_ES.json"
cp "$guide/TreeFrogLNR-Guia.pdf" "$out/roms/Ebook/"
for item in fonts/AtkinsonHyperlegible-Bold.ttf fonts/Atkinson-LICENSE.txt \
            schemes/Retrowave-LNR.ini style-profiles/Retrowave-LNR.json; do
    mkdir -p "$out/frogui/${item%/*}"
    cp "$assets/$item" "$out/frogui/$item"
done
