# Compilar TreeFrogLNR v1.0.0-rc.2

Para usar la consola basta con [instalar el archivo 7z CLEAN-Base de tu revisión o actualizar con Update](INSTALACION.md). Esta página es para quienes desarrollan o mantienen el proyecto.

Hay dos tareas independientes. La etiqueta `lnr-v1.0.0-rc.2` fija el código de la RC2 y la revisión de [TreeFrogLNR-UI](https://github.com/PaPer-DJ/TreeFrogLNR-UI/tree/14886751046479fdadedc315c7207afeb95c7f6f). Los comandos de los apartados siguientes reproducen los componentes de **Update**. Para [empaquetar las tres bases completas](#generar-clean-base-para-distribución) usa la misma etiqueta.

## Preparar el código

Trabaja en Linux x86-64 con Git, Bash, un compilador C nativo, patch, Python 3, QEMU de usuario para MIPS little-endian y el [SDK Buildroot de la SF3000](https://github.com/game-de-it/sf3000/releases/tag/sf3000_toolchain_v0.1). Ajusta la primera ruta al SDK ya extraído.

```bash
export SDK="$HOME/sf3000toolchain/mipsel-buildroot-linux-gnu_sdk-buildroot"
export MIPS="$SDK/opt/ext-toolchain/bin/mips-mti-linux-gnu-"
export SYSROOT="$SDK/mipsel-buildroot-linux-gnu/sysroot"
export SOURCE_DATE_EPOCH=1798588800
git clone --branch lnr-v1.0.0-rc.2 --recursive https://github.com/PaPer-DJ/TreeFrogLNR.git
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
unzip -t dist/TreeFrogLNR-Update-SF3500-v1.0.0-rc.2.zip
unzip -q dist/TreeFrogLNR-Update-SF3500-v1.0.0-rc.2.zip -d out/publicada
(cd out/publicada && sha256sum -c SHA256SUMS.txt)
diff -qr out/01_INSTALAR out/publicada/01_INSTALAR
```

Los archivos de comprobación están pensados para la misma cadena de compilación. Otra versión del SDK puede cambiar los binarios y sus firmas en el detector. Para una versión posterior, actualiza la identificación del menú y del lanzador, recompila, repite las pruebas y verifica que el detector reconoce los archivos finales.

## Generar CLEAN-Base para distribución

**Solo para mantenedores.** Desde la raíz de la etiqueta `lnr-v1.0.0-rc.2`, utiliza Python 3.9 o posterior, `curl` y 7-Zip para Linux (`7zz`, `7za` o `7z`). Si quieres preparar la consola, ve directamente a la [instalación](INSTALACION.md).

```bash
python3 tools/clean-base/rc2.py --cache out/cache --out out/clean-base --update dist/TreeFrogLNR-Update-SF3500-v1.0.0-rc.2.zip
(cd out/clean-base && sha256sum -c SHA256SUMS.txt)
```

[El empaquetador de RC2](../../tools/clean-base/rc2.py) usa las tres CLEAN-Base completas publicadas en la RC1 como entradas de referencia y valida sus SHA-256. En cada revisión coteja la lista de carpetas, cada archivo y los cinco cambios previstos para la tarjeta. Regenera el manifiesto y el verificador. Después comprime la tarjeta y la documentación por separado, comprueba los datos, extrae el resultado y coteja de nuevo los archivos. Con la caché completa puedes añadir `--offline`.

Para generar también el ZIP de Update desde tu compilación, añade `--overlay out/01_INSTALAR` y cambia el argumento de `--update` por una ruta libre que termine en `TreeFrogLNR-Update-SF3500-v1.0.0-rc.2.zip`. La compilación local debe usar la misma revisión. El generador comprueba qué componentes han cambiado. Una versión diferente de 7-Zip puede producir otra huella del archivo comprimido aunque la tarjeta extraída coincida.

La [publicación de RC2](https://github.com/PaPer-DJ/TreeFrogLNR/releases/tag/lnr-v1.0.0-rc.2) contiene tres archivos 7z, un ZIP de Update común y el archivo de huellas SHA256SUMS.txt.

### Probar las herramientas del PC

Desde la rama `lnr`, con Python, Playwright y Chromium instalados, ejecuta las pruebas con datos de ejemplo. Si Playwright proporciona el navegador, omite `CHROME_BIN`.

```bash
CHROME_BIN=/ruta/a/chromium python3 tests/lnr_detector_web.py
CHROME_BIN=/ruta/a/chromium python3 tests/lnr_bios_manager.py
```

## Referencias

- [Compilación y pruebas de la interfaz](https://github.com/PaPer-DJ/TreeFrogLNR-UI/blob/14886751046479fdadedc315c7207afeb95c7f6f/README.md)
- [Código base de PicoArch](https://github.com/tzubertowski/TreeFrogUI_picoarch/tree/ffacab91541ef78f7d3289af33c7c278f68c94b3)
- [Plan de pruebas en la consola](PRUEBAS.md) · [Licencias y créditos](../../LICENSE.md)
