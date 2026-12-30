#!/usr/bin/env bash
# Optional extra tests. SDK, LIBS and qemu-mipsel are needed.
set -euo pipefail
export LC_ALL=C SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy
: "${SDK:?Specify Buildroot SDK}" "${LIBS:?Set LIBS to the absolute path(s) containing the MIPS runtime libraries}"
[[ $# = 2 ]] || { echo "bash tools/pruebas_mips_d10.sh UI PA" >&2; exit 2; }
src=$(cd "$(dirname "$0")/.." && pwd)
ui=$(cd "$1" && pwd)
pa=$(cd "$2" && pwd)
sdk=$(cd "$SDK" && pwd)
sys="$sdk/mipsel-buildroot-linux-gnu/sysroot"
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
[[ $(git --no-optional-locks -C "$pa" rev-parse HEAD) = ffacab91541ef78f7d3289af33c7c278f68c94b3 ]]
mkdir -p "$tmp/pa"
git --no-optional-locks -C "$pa" archive HEAD | tar -xf - -C "$tmp/pa"
patch -d "$tmp/pa" --batch --fuzz=0 -p1 < "$src/patches/picoarch-lnr.patch"
cd "$tmp"
cc -std=gnu99 -I"$tmp/pa" -O2 "$src/tests/test_d8.c" -lm -o "$tmp/audio"
"$tmp/audio"
for t in test_pad10 test_events10 test_igr10; do
  "$sdk/opt/ext-toolchain/bin/mips-mti-linux-gnu-gcc" --sysroot="$sys" -O2 -EL -mips32r2 -mfp32 -mhard-float \
    -I"$tmp/pa" -I"$tmp/pa/libpicofe" -I"$ui/common" -I"$pa/libretro-common/include" \
    -I"$sys/usr/include" -I"$sys/usr/include/SDL" -ffunction-sections -fdata-sections \
    -Wl,--gc-sections "$src/tests/$t.c" -L"$sys/usr/lib" -lSDL -o "$tmp/$t"
done
test_mips() { qemu-mipsel -cpu 74Kf -L "$sys" -E LD_LIBRARY_PATH="$LIBS" "$@"; }
test_mips "$tmp/test_pad10"
test_mips "$tmp/test_events10"
for l in 0 1; do for c in 0 1; do for p in 0 36 38 39 100; do for charge in 0 1; do
    test_mips "$tmp/test_igr10" "$l" "$c" "$p" "$charge" >/dev/null
done; done; done; done
echo "PASS IGR modes, 5 battery values, AC/DC, colors, widths 320/640/854"
