#!/usr/bin/env bash
# Build the two frontend variants against a pinned checkout, without modifying it.
# SDK=/path/to/sdk tools/compilar_picoarch_lnr.sh OUT [PICOARCH_SOURCE [FROGUI_SOURCE]]
set -euo pipefail
tree=$(cd "$(dirname "$0")/.." && pwd)
pa=$(cd "${2:-$tree/../picoarch}" && pwd)
ui=$(cd "${3:-$tree/../FrogUI}" && pwd)
sdk=$(cd "${SDK:?Specify the Buildroot SDK root}" && pwd)
tc="$sdk/opt/ext-toolchain/bin/mips-mti-linux-gnu-"
sys="$sdk/mipsel-buildroot-linux-gnu/sysroot"
pin=ffacab91541ef78f7d3289af33c7c278f68c94b3
[[ $(git -C "$pa" rev-parse HEAD) == "$pin" ]] || { echo "Use TreeFrogUI_picoarch at $pin" >&2; exit 1; }
[[ $(git -C "$pa/libretro-common" rev-parse HEAD) == 88252880232fb8488296dc0cd4c57d6fb8159b3d ]]
[[ -f "$pa/libretro-common/include/libretro.h" && -f "$ui/common/i18n.c" ]]
mkdir -p "$1"
out=$(cd "$1" && pwd)
tmp=$(mktemp -d "$out/.picoarch-build.XXXXXXXX")
trap 'rm -rf -- "$tmp"' EXIT
cd "$pa"
files=(libpicofe/input libpicofe/in_sdl libpicofe/linux/in_evdev libpicofe/linux/plat libpicofe/fonts libpicofe/readpng libpicofe/config_file cheat config content core menu menu_font i18n main options overrides patch scale scaler_neon unzip util frogui_settings plat_sf3000 hwdisp game_display)
mkdir -p "$tmp/libpicofe/linux"
if [[ ${LNR_CONTROL:-0} != 1 ]]; then
 ln -s "$pa"/libpicofe/*.h "$tmp/libpicofe/"
 for f in main.c menu.c plat_sf3000.c plat_sdl.c hwdisp.c core.c frogui_settings.c frogui_settings.h libpicofe/menu.c libpicofe/in_sdl.c; do
    git show "$pin:$f" > "$tmp/$f"
 done
 patch -d "$tmp" --batch --fuzz=0 -p1 < "$tree/patches/picoarch-lnr.patch"
fi
for bin in picoarch picoarch_hi; do
  cpu=(-mtune=74kc -mdspr2); link=()
  if [[ $bin == picoarch_hi ]]; then cpu=(-mtune=24kc); link=(-Ofast -Wl,-Ttext-segment=0x20000000); fi
  flags=(-mips32r2 -march=mips32r2 "${cpu[@]}" -mfp32 -mhard-float -mlong-calls -EL "--sysroot=$sys")
  cc=("$tc"gcc "${flags[@]}" -Wall -fdata-sections -ffunction-sections "-I$tmp" -I./ "-I$ui/common" -I./libretro-common/include/ "-I$sys/usr/include" "-I$sys/usr/include/SDL" -D_GNU_SOURCE=1 -D_REENTRANT '-DPICO_HOME_DIR="/.picoarch/"' '-DCONTENT_DIR="/mnt/SDCARD/Roms"' -DUSE_C_SCALER -DPLATFORM_SF3000 -Ofast -DNDEBUG)
  # Identify the high-linked frontend separately in D7 reports.
  if [[ $bin == picoarch_hi ]]; then cc+=(-DLNR_HIGH_LINK=1); fi
  objs=()
  for f in "${files[@]}"; do
    src="$f.c"
    [[ $f == i18n ]] && src="$ui/common/i18n.c"
    [[ -e "$tmp/$f.c" ]] && src="$tmp/$f.c"
    "${cc[@]}" -c "$src" -o "$tmp/$f.o"
    objs+=("$tmp/$f.o")
  done
  "$tc"gcc "${objs[@]}" "${flags[@]}" "-L$sys/usr/lib" -lc -ldl -lgcc -lm -lSDL -lpng16 -lz -Wl,--gc-sections -lpthread -s "${link[@]}" -o "$tmp/$bin"
  if [[ $bin == picoarch ]]; then "$tc"strip "$tmp/$bin"; fi
  cp "$tmp/$bin" "$out/$bin"
  sha256sum "$out/$bin"
done
