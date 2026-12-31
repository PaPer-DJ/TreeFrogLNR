# Compilar TreeFrogLNR v1.0.0-rc.1

Para usar la consola basta con [instalar el ZIP CLEAN-Base de tu revisión o actualizar con Update](INSTALACION.md). Esta página es para quienes desarrollan o mantienen el proyecto.

Hay dos tareas independientes. La etiqueta `lnr-v1.0.0-rc.1` fija el código de la RC1 y la revisión de [TreeFrogLNR-UI](https://github.com/PaPer-DJ/TreeFrogLNR-UI/tree/0254b3865ce4d65bcaf429eb57fc33d362dd2bb2). Los comandos de los apartados siguientes reproducen los componentes de **Update**. Para [empaquetar los ZIP completos](#generar-clean-base-para-distribución) se usa el generador de la rama `lnr`, incorporado después de la etiqueta.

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

## Generar CLEAN-Base para distribución

**Solo para mantenedores.** Ejecuta estos comandos desde la raíz de la rama `lnr` del repositorio de distribución, donde están [build.py](../../tools/clean-base/build.py), el detector, BIOS Manager y los dos PDF. La etiqueta original de RC1 no incluye este generador. No hacen falta ni el SDK ni una compilación nueva para empaquetar los binarios ya fijados.

Se necesita Python 3.9 o posterior, `curl` para obtener los archivos y uno de los ejecutables `7zz`, `7z` o `7za`. La primera ejecución descarga automáticamente las fuentes que falten en la caché, comprueba sus SHA-256 y genera las tres revisiones.

```bash
python3 tools/clean-base/build.py --cache out/cache --out out/clean-base
(cd out/clean-base && sha256sum -c CLEAN-Base-SHA256.txt)
```

El generador utiliza los manifiestos fijados en `dist/` como entradas internas de la RC1. Comprueba el tamaño y SHA-256 de cada archivo de la tarjeta. Después valida el ZIP, las rutas y las herramientas antes de reemplazar el archivo de salida. Los binarios proceden de esos componentes fijados. El script no incorpora automáticamente cambios de una compilación local.

Para repetir la operación sin conexión con la caché completa, añade `--offline`. Para generar solo la Rev03, por ejemplo, usa una carpeta de salida separada. El archivo de huellas solo enumera las revisiones solicitadas en esa ejecución.

```bash
python3 tools/clean-base/build.py --cache out/cache --out out/rev03 --offline --revision 03
(cd out/rev03 && sha256sum -c CLEAN-Base-SHA256.txt)
```

Los archivos de distribución son `TreeFrogLNR-CLEAN-Base-SF3500-Rev01-v1.0.0-rc.1.zip`, sus equivalentes Rev02 y Rev03 y `CLEAN-Base-SHA256.txt`. Se adjuntan a la [publicación RC1](https://github.com/PaPer-DJ/TreeFrogLNR/releases/tag/lnr-v1.0.0-rc.1). El [ZIP de Update](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr/dist/TreeFrogLNR-Update-SF3500-v1.0.0-rc.1.zip) permanece en `dist/`.

### Probar las herramientas del PC

Desde la rama `lnr`, con Python, Playwright y Chromium instalados, ejecuta las pruebas con datos de ejemplo. Si Playwright proporciona el navegador, omite `CHROME_BIN`.

```bash
CHROME_BIN=/ruta/a/chromium python3 tests/lnr_detector_web.py
CHROME_BIN=/ruta/a/chromium python3 tests/lnr_bios_manager.py
```

## Referencias

- [Compilación y pruebas de la interfaz](https://github.com/PaPer-DJ/TreeFrogLNR-UI/blob/0254b3865ce4d65bcaf429eb57fc33d362dd2bb2/README.md)
- [Código base de PicoArch](https://github.com/tzubertowski/TreeFrogUI_picoarch/tree/ffacab91541ef78f7d3289af33c7c278f68c94b3)
- [Plan de pruebas en la consola](PRUEBAS.md) · [Licencias y créditos](../../LICENSE.md)
