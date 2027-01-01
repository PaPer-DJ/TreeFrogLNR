# Compilar TreeFrogLNR v1.0.0

Para usar la consola basta con [instalar el archivo 7z CLEAN-Base de tu revisión o actualizar con Update](INSTALACION.md). Esta página es para quienes desarrollan o mantienen el proyecto.

Hay dos tareas independientes. La etiqueta `lnr-v1.0.0` fija el código de la 1.0.0 y la revisión de [TreeFrogLNR-UI](https://github.com/PaPer-DJ/TreeFrogLNR-UI/tree/aafcf182cf45470a853be9e645b7a4d9e3303e18). Los comandos de los apartados siguientes reproducen los componentes de **Update**. Para [empaquetar las tres bases completas](#generar-clean-base-para-distribución) usa la misma etiqueta.

## Preparar el código

Trabaja en Linux x86-64 con Git, Bash, un compilador C nativo, patch, Python 3, QEMU de usuario para MIPS little-endian y el [SDK Buildroot de la SF3000](https://github.com/game-de-it/sf3000/releases/tag/sf3000_toolchain_v0.1). Ajusta la primera ruta al SDK ya extraído.

```bash
export SDK="$HOME/sf3000toolchain/mipsel-buildroot-linux-gnu_sdk-buildroot"
export MIPS="$SDK/opt/ext-toolchain/bin/mips-mti-linux-gnu-"
export SYSROOT="$SDK/mipsel-buildroot-linux-gnu/sysroot"
export SOURCE_DATE_EPOCH=1798588800
git clone --branch lnr-v1.0.0 --recursive https://github.com/PaPer-DJ/TreeFrogLNR.git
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
sh frogui/tests/lnr_language.sh
python3 tests/lnr_install_profile.py frogui
(cd frogui && python3 tests/test_translations.py)
python3 tests/lnr_output.py ../picoarch
python3 tests/lnr_logs.py
python3 tests/lnr_clock.py
sh -n assets/lnr/zhijack-sf3500.sh
sh tools/preparar_beta_lnr.sh out/01_INSTALAR frogui out/ui/frogui_libretro.so out/pa assets/lnr/xgame-logo.bmp assets/lnr
```

El destino `out/01_INSTALAR` debe estar libre. La herramienta crea la estructura de la tarjeta y comprueba la imagen de arranque. El árbol de instalación contiene 24 archivos. Los binarios de esta actualización están en `cubegm/picoarch`, `cubegm/picoarch_hi` y `cubegm/cores/frogui_libretro.so`. Mantén esos tres ficheros y el lanzador juntos.

### Pruebas opcionales de audio, mando y pausa

Con las bibliotecas de ejecución de una copia local de la SF3500, indica en `LIBS` las rutas absolutas a `cubegm/lib` y `cubegm/usr/lib`, separadas por dos puntos. Ejecuta `bash tools/pruebas_mips_d10.sh frogui ../picoarch`. El script prueba el mezclador en el equipo anfitrión y los controles e indicador de pausa en MIPS con QEMU. D10 identifica la serie de pruebas del sondeo rápido.

## Verificar la distribución

```bash
(cd dist && sha256sum -c SHA256SUMS.txt)
unzip -t dist/TreeFrogLNR-Update-SF3500-v1.0.0.zip
unzip -q dist/TreeFrogLNR-Update-SF3500-v1.0.0.zip -d out/publicada
(cd out/publicada && sha256sum -c SHA256SUMS.txt)
diff -qr out/01_INSTALAR out/publicada/01_INSTALAR
```

Los archivos de comprobación están pensados para la misma cadena de compilación. Otra versión del SDK puede cambiar los binarios y sus firmas en el detector. Para una versión posterior, actualiza la identificación del menú y del lanzador, recompila, repite las pruebas y verifica que el detector reconoce los archivos finales.

## Generar CLEAN-Base para distribución

**Solo para mantenedores.** La 1.0.0 se prepara a partir de las tres CLEAN-Base oficiales de la RC4. Descarga los tres archivos .7z de la [RC4](https://github.com/PaPer-DJ/TreeFrogLNR/releases/tag/lnr-v1.0.0-rc.4) en una carpeta llamada `out/origen`. Instala Python 3.12 y usa la versión de 7za indicada en [el flujo de publicación](../../.github/workflows/cleanbase-stable.yml). Los directorios de trabajo y destino deben estar vacíos.

```bash
python3 tools/clean-base/stable.py --cache out/origen --work out/build --out out/packs
cp dist/TreeFrogLNR-Installer-v0.1.6-*.zip tools/TreeFrogLNR-*.html out/packs/
(cd out/packs && sha256sum -c ../../tools/clean-base/stable.sha256)
```

El empaquetador verifica las entradas, conserva los idiomas y el perfil inicial, comprueba los núcleos y vuelve a extraer cada archivo para compararlo con la carpeta de preparación. El ZIP de fuentes del instalador en `dist` contiene el código Go, las huellas de ambas pruebas de RC3, las firmas de la RC4, el inventario de la 1.0.0, los recursos y las instrucciones de compilación. Para preparar una versión diferente, regenera los inventarios del instalador y las firmas del detector. Una nueva compilación de la interfaz puede tener un hash diferente.

### Probar las herramientas del PC

Desde la rama `lnr`, con Python, Playwright y Chromium instalados, ejecuta las pruebas con datos de ejemplo. Si Playwright proporciona el navegador, omite `CHROME_BIN`.

```bash
CHROME_BIN=/ruta/a/chromium python3 tests/lnr_detector_web.py
CHROME_BIN=/ruta/a/chromium python3 tests/lnr_bios_manager.py
```

## Referencias

- [Compilación y pruebas de la interfaz](https://github.com/PaPer-DJ/TreeFrogLNR-UI/blob/aafcf182cf45470a853be9e645b7a4d9e3303e18/README.md)
- [Código base de PicoArch](https://github.com/tzubertowski/TreeFrogUI_picoarch/tree/ffacab91541ef78f7d3289af33c7c278f68c94b3)
- [Plan de pruebas en la consola](PRUEBAS.md) · [Licencias y créditos](../../LICENSE.md)
