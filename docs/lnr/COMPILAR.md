# Compilar TreeFrogLNR v1.0.0-rc.3

Para usar la consola basta con [instalar el archivo 7z CLEAN-Base de tu revisión o actualizar con Update](INSTALACION.md). Esta página es para quienes desarrollan o mantienen el proyecto.

Hay dos tareas independientes. La etiqueta `lnr-v1.0.0-rc.3` fija el código de la RC3 y la revisión de [TreeFrogLNR-UI](https://github.com/PaPer-DJ/TreeFrogLNR-UI/tree/ad7959b38ac6d53fda8e620773c5874a7b5a6213). Los comandos de los apartados siguientes reproducen los componentes de **Update**. Para [empaquetar las tres bases completas](#generar-clean-base-para-distribución) usa la misma etiqueta.

## Preparar el código

Trabaja en Linux x86-64 con Git, Bash, un compilador C nativo, patch, Python 3, QEMU de usuario para MIPS little-endian y el [SDK Buildroot de la SF3000](https://github.com/game-de-it/sf3000/releases/tag/sf3000_toolchain_v0.1). Ajusta la primera ruta al SDK ya extraído.

```bash
export SDK="$HOME/sf3000toolchain/mipsel-buildroot-linux-gnu_sdk-buildroot"
export MIPS="$SDK/opt/ext-toolchain/bin/mips-mti-linux-gnu-"
export SYSROOT="$SDK/mipsel-buildroot-linux-gnu/sysroot"
export SOURCE_DATE_EPOCH=1798588800
git clone --branch lnr-v1.0.0-rc.3 --recursive https://github.com/PaPer-DJ/TreeFrogLNR.git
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
unzip -t dist/TreeFrogLNR-Update-SF3500-v1.0.0-rc.3.zip
unzip -q dist/TreeFrogLNR-Update-SF3500-v1.0.0-rc.3.zip -d out/publicada
(cd out/publicada && sha256sum -c SHA256SUMS.txt)
diff -qr out/01_INSTALAR out/publicada/01_INSTALAR
```

Los archivos de comprobación están pensados para la misma cadena de compilación. Otra versión del SDK puede cambiar los binarios y sus firmas en el detector. Para una versión posterior, actualiza la identificación del menú y del lanzador, recompila, repite las pruebas y verifica que el detector reconoce los archivos finales.

## Generar CLEAN-Base para distribución

**Solo para mantenedores.** El empaquetador de la RC3 utiliza como punto de partida los tres archivos .7z y el ZIP Update de la [RC2](https://github.com/PaPer-DJ/TreeFrogLNR/releases/tag/lnr-v1.0.0-rc.2). Los contrasta con cuatro SHA-256 fijos. Para instalar en la consola basta con descargar un único paquete de la RC3.

Usa Python 3.10 o posterior, 7-Zip, curl y una carpeta de salida vacía. Desde la raíz del proyecto, ejecuta estos comandos tras preparar `out/01_INSTALAR`.

```bash
mkdir -p out/rc2
base=https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.2
for f in TreeFrogLNR-CLEAN-Base-SF3500-Rev0{1,2,3}-v1.0.0-rc.2.7z TreeFrogLNR-Update-SF3500-v1.0.0-rc.2.zip
do
  curl -fL --retry 3 "$base/$f" -o "out/rc2/$f"
done
python3 tools/clean-base/rc3.py --cache out/rc2 --overlay out/01_INSTALAR --out out/clean-base
(cd out/clean-base && sha256sum -c SHA256SUMS.txt)
```

[El empaquetador](../../tools/clean-base/rc3.py) comprueba las exclusiones por nombre y huella, conserva el firmware de cada revisión, revisa los 86 módulos y los 272 textos de referencia y vuelve a extraer cada .7z. Con `--workers 3` puedes procesar las tres tarjetas a la vez. Si quieres utilizar el Update que ya se ha comprobado en el repositorio, usa `--update dist/TreeFrogLNR-Update-SF3500-v1.0.0-rc.3.zip` en lugar de `--overlay out/01_INSTALAR`. Es el modo empleado en [GitHub Actions](../../.github/workflows/cleanbase-rc3.yml). La lista de descargas de la publicación recoge las huellas de las copias finales.

### Probar las herramientas del PC

Desde la rama `lnr`, con Python, Playwright y Chromium instalados, ejecuta las pruebas con datos de ejemplo. Si Playwright proporciona el navegador, omite `CHROME_BIN`.

```bash
CHROME_BIN=/ruta/a/chromium python3 tests/lnr_detector_web.py
CHROME_BIN=/ruta/a/chromium python3 tests/lnr_bios_manager.py
```

## Referencias

- [Compilación y pruebas de la interfaz](https://github.com/PaPer-DJ/TreeFrogLNR-UI/blob/ad7959b38ac6d53fda8e620773c5874a7b5a6213/README.md)
- [Código base de PicoArch](https://github.com/tzubertowski/TreeFrogUI_picoarch/tree/ffacab91541ef78f7d3289af33c7c278f68c94b3)
- [Plan de pruebas en la consola](PRUEBAS.md) · [Licencias y créditos](../../LICENSE.md)
