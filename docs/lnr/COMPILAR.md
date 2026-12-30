# Compilar TreeFrogLNR v1.0.0-rc.1

Update es una actualización del perfil **SF3500** sobre TreeFrogUI v2.0.0_g. En esta versión la etiqueta es `lnr-v1.0.0-rc.1`. La revisión de la interfaz queda fijada por el submódulo [TreeFrogLNR-UI](https://github.com/PaPer-DJ/TreeFrogLNR-UI/tree/0254b3865ce4d65bcaf429eb57fc33d362dd2bb2). Sigue la [guía de instalación](LEEME.txt) si lo que buscas es usar la descarga ya compilada.

## Preparar el código

Trabaja en Linux x86-64 con Git, Bash, un compilador C nativo, patch, Python 3, QEMU de usuario para MIPS little-endian y el [SDK Buildroot de la SF3000](https://github.com/game-de-it/sf3000/releases/tag/sf3000_toolchain_v0.1). Ajusta la primera ruta al SDK ya extraído.

```bash
export SDK="$HOME/sf3000toolchain/mipsel-buildroot-linux-gnu_sdk-buildroot"
export MIPS="$SDK/opt/ext-toolchain/bin/mips-mti-linux-gnu-"
export SYSROOT="$SDK/mipsel-buildroot-linux-gnu/sysroot"
export SOURCE_DATE_EPOCH=1798588800
git clone --branch lnr-v1.0.0-rc.1 --recursive https://github.com/PaPer-DJ/TreeFrogLNR.git
git clone https://github.com/tzubertowski/TreeFrogUI_picoarch.git picoarch
git -C picoarch checkout ffacab91541ef78f7d3289af33c7c278f68c94b3
git -C picoarch submodule update --init libretro-common
cd TreeFrogLNR
git submodule status --recursive
```

El lanzador SF3500 está en [assets/lnr/zhijack-sf3500.sh](../../assets/lnr/zhijack-sf3500.sh). El parche [picoarch-lnr.patch](../../patches/picoarch-lnr.patch) se aplica durante la compilación en un directorio temporal. Usa una copia limpia de PicoArch con `libretro-common` en `88252880232fb8488296dc0cd4c57d6fb8159b3d`.

## Construir y comprobar

```bash
set -eu
mkdir -p out/ui out/pa
OUTDIR="$PWD/out/ui" sh frogui/build_libretro.sh
tools/compilar_picoarch_lnr.sh out/pa ../picoarch frogui
sh frogui/tests/lnr_art.sh
sh frogui/tests/lnr_manual.sh
sh frogui/tests/lnr_d10.sh
(cd frogui && python3 tests/test_translations.py)
python3 tests/lnr_output.py ../picoarch
python3 tests/lnr_logs.py
python3 tests/lnr_clock.py
sh -n assets/lnr/zhijack-sf3500.sh
sh tools/preparar_beta_lnr.sh out/01_INSTALAR frogui out/ui/frogui_libretro.so out/pa assets/lnr/xgame-logo.bmp assets/lnr
```

El destino `out/01_INSTALAR` debe estar libre. La herramienta crea la estructura de la tarjeta y comprueba la imagen de arranque. El árbol de instalación contiene doce archivos. Los binarios de esta actualización están en `cubegm/picoarch`, `cubegm/picoarch_hi` y `cubegm/cores/frogui_libretro.so`. Mantén esos tres ficheros y el lanzador juntos.

### Pruebas opcionales de audio, mando y pausa

Con las bibliotecas de ejecución de una copia local de la SF3500, indica en `LIBS` las rutas absolutas a `cubegm/lib` y `cubegm/usr/lib`, separadas por dos puntos. Ejecuta `bash tools/pruebas_mips_d10.sh frogui ../picoarch`. El script prueba el mezclador en el equipo anfitrión y los controles e indicador de pausa en MIPS con QEMU. D10 identifica la serie de pruebas del sondeo rápido.

## Verificar la distribución

```bash
(cd dist && sha256sum -c SHA256SUMS.txt)
unzip -t dist/TreeFrogLNR-Update-SF3500-v1.0.0-rc.1.zip
unzip -q dist/TreeFrogLNR-Update-SF3500-v1.0.0-rc.1.zip -d out/publicada
(cd out/publicada && sha256sum -c SHA256SUMS.txt)
diff -qr out/01_INSTALAR out/publicada/01_INSTALAR
```

Los archivos de comprobación están pensados para la misma cadena de compilación. Otra versión del SDK puede cambiar los binarios y sus firmas en el detector. Para una versión posterior, actualiza la identificación del menú y del lanzador, recompila, repite las pruebas y verifica que el detector reconoce los archivos finales.

## Generar los instaladores System

Cada ZIP de System incluye en `02_INFO-TOOLS/manifest.json` las carpetas y los archivos verificados para esa revisión. La fila de cada archivo contiene ruta, origen, tamaño y SHA-256. El origen `S` corresponde a la copia de fábrica, `T` al ZIP completo de TreeFrogUI, `P` a su perfil SF3500 y `L` a los doce archivos de Update y al icono y la etiqueta de Windows. El generador permite incrustar exclusivamente esos catorce archivos LNR.

```bash
unzip -q dist/TreeFrogLNR-System-SF3500-Rev01-v1.0.0-rc.1.zip -d out/system
cp -R out/01_INSTALAR out/payload
cp out/system/02_INFO-TOOLS/autorun.{ico,inf} out/payload/
python3 tools/lnr-system/generar.py 01 out/system/02_INFO-TOOLS/manifest.json out/payload out/01_PREPARAR.html
cmp out/01_PREPARAR.html out/system/01_PREPARAR.html
```

Usa el manifiesto y el número de la misma revisión. El navegador comprueba el SHA-256 de los archivos de origen y genera el ZIP de destino en memoria. Para probar BIOS Manager con datos simulados, usa Python con Playwright y `CHROME_BIN=/ruta/a/chromium python3 tests/lnr_bios_manager.py`.

## Referencias

- [Compilación y pruebas de la interfaz](https://github.com/PaPer-DJ/TreeFrogLNR-UI/blob/0254b3865ce4d65bcaf429eb57fc33d362dd2bb2/README.md)
- [Código base de PicoArch](https://github.com/tzubertowski/TreeFrogUI_picoarch/tree/ffacab91541ef78f7d3289af33c7c278f68c94b3)
- [Plan de pruebas en la consola](PRUEBAS.md) · [Licencias y créditos](../../LICENSE.md)
