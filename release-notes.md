# TreeFrogLNR 1.0 RC2 · SF3500

**Una descarga para tu revisión y una microSD nueva.** Cada CLEAN-Base lleva el sistema completo, con el arranque, el menú y los emuladores preparados. La 1.0 RC2 es la segunda candidata a la versión estable. Si ya juegas con la RC1, puedes seguir con ella. Los cambios de esta entrega se centran en los paquetes y en las instrucciones de instalación.

[Identificar mi microSD](https://paper-dj.github.io/TreeFrogLNR/) · [Instalación paso a paso](https://github.com/PaPer-DJ/TreeFrogLNR/blob/lnr-v1.0.0-rc.2/docs/lnr/INSTALACION.md) · [Guía rápida en PDF](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr/docs/lnr/TreeFrogLNR-Inicio.pdf) · [Manual completo en PDF](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr/docs/lnr/TreeFrogLNR-Manual.pdf)

## Descargas

El [detector de microSD](https://paper-dj.github.io/TreeFrogLNR/) reconoce el software de tu tarjeta. Varias placas pueden usar la misma base, así que conviene analizar una tarjeta que ya te haya arrancado en esa consola. **Si el detector indica SF3000 HD, para aquí.** Ese modelo necesita otro arranque.

| Si el detector indica… | Descarga solo este archivo |
|---|---|
| SF3500 v1.1 b | [**CLEAN-Base · Rev03** · 7z](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.2/TreeFrogLNR-CLEAN-Base-SF3500-Rev03-v1.0.0-rc.2.7z) |
| SF3500 v1.1 | [**CLEAN-Base · Rev02** · 7z](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.2/TreeFrogLNR-CLEAN-Base-SF3500-Rev02-v1.0.0-rc.2.7z) |
| SF3500 estándar | [**CLEAN-Base · Rev01** · 7z](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.2/TreeFrogLNR-CLEAN-Base-SF3500-Rev01-v1.0.0-rc.2.7z) |

[Huellas SHA-256 de la RC2](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.2/SHA256SUMS.txt) · [Comprobar el archivo descargado](https://paper-dj.github.io/TreeFrogLNR/#checksum)

Si Windows ofrece reparar o formatear la tarjeta original, cancela. Prueba otro lector o una copia guardada en el PC. Si tienes una SF3500 y no queda ninguna copia legible, [prueba las bases a mano](https://github.com/PaPer-DJ/TreeFrogLNR/blob/lnr-v1.0.0-rc.2/docs/lnr/INSTALACION.md#si-el-pc-no-reconoce-la-tarjeta) en este orden, **Rev03 → Rev02 → Rev01**. Pasa a la siguiente solo si la copia verificada y con el formato correcto no arranca. Apaga la consola y empieza con la tarjeta de pruebas vacía en cada intento. Nunca mezcles dos bases.

## Instalar en una tarjeta nueva

1. Extrae el `.7z` de tu revisión en el PC con [7-Zip](https://www.7-zip.org/). Guarda la tarjeta original y prepara una microSD nueva con esquema MBR, FAT32 y clúster de 32 KB. Antes de formatear, comprueba la letra y la capacidad de la unidad porque se borrará todo su contenido.
2. Copia **todo lo que hay dentro de `01_MICROSD`** a la raíz de la tarjeta, incluidos los archivos ocultos y las carpetas vacías. Deja en el PC el verificador y las guías.
3. Expulsa y vuelve a conectar la tarjeta. Abre `_02_VERIFICAR.html` en el PC, pulsa **Verificar la copia completa** y elige la unidad de la tarjeta. Hazlo antes del primer arranque. Si hay diferencias, abre **Ver incidencias** y corrige la copia antes de encender.
4. Cuando ponga **La copia coincide con CLEAN-Base**, expulsa la tarjeta y ponla en la consola apagada. Comprueba la portada **1.0 RC2**, los botones, el sonido y un segundo arranque. Ya está instalada. No hace falta aplicar Update.

Añade tus juegos y abre [BIOS Manager](https://paper-dj.github.io/TreeFrogLNR/bios/). Pulsa **Elegir microSD** para ver las BIOS pendientes, su prioridad y la carpeta de destino. Puedes preparar un ZIP con tus archivos o confirmar la copia de las BIOS verificables a la tarjeta si Chrome o Edge de escritorio te lo permiten.

## Actualizar sin empezar de cero

Si ya te arranca TreeFrogLNR o TreeFrogUI v2.0.0_g con el perfil SF3500, [descarga únicamente Update · ZIP](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.2/TreeFrogLNR-Update-SF3500-v1.0.0-rc.2.zip). El mismo archivo sirve para las tres revisiones. Guarda una copia de seguridad y prueba en un duplicado. Extrae el ZIP en el PC. Sin formatear, combina el contenido de `01_INSTALAR` con la raíz y acepta los reemplazos. Evita copiar CLEAN-Base encima de tu instalación porque lleva tarjetas virtuales de PS1 vacías. [Instrucciones de Update](https://github.com/PaPer-DJ/TreeFrogLNR/blob/lnr-v1.0.0-rc.2/docs/lnr/LEEME.txt)

## Cambios desde v1.0.0-rc.1

- Las tres CLEAN-Base se distribuyen en `.7z`. Update sigue en ZIP. Las cuatro descargas comparten la lista de huellas `SHA256SUMS.txt` de esta publicación.
- En `02_INFO-TOOLS` tienes el detector de microSD, BIOS Manager y las dos guías en PDF. En `03_DOCS` puedes consultar el historial de cambios. Las bases incluyen además la lista de carpetas, los núcleos omitidos, la procedencia de los archivos y las huellas de la microSD. Las licencias pasan a `04_LICENCIAS`.
- Las guías y el detector explican cómo elegir una única descarga, qué hacer si la tarjeta es ilegible y cómo comprobar la instalación.
- El menú indica **1.0 RC2** y **START → Sistema → Versión del menú** muestra `v1.0.0-rc.2`. Se mantienen los ajustes y el comportamiento de juego de la RC1.

[Qué probar y cómo informar](https://github.com/PaPer-DJ/TreeFrogLNR/blob/lnr-v1.0.0-rc.2/docs/lnr/PRUEBAS.md) · [Código de la distribución](https://github.com/PaPer-DJ/TreeFrogLNR/tree/lnr-v1.0.0-rc.2) · [Código del menú](https://github.com/PaPer-DJ/TreeFrogLNR-UI/tree/14886751046479fdadedc315c7207afeb95c7f6f) · [Créditos](https://github.com/PaPer-DJ/TreeFrogLNR/blob/lnr-v1.0.0-rc.2/README.md#de-dónde-viene-treefroglnr)
