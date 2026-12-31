# TreeFrogLNR 1.0 RC1 · SF3500

**Una descarga y una microSD nueva.** Cada ZIP CLEAN-Base incluye el sistema completo de su revisión, con el menú y los emuladores preparados. La 1.0 RC1 es una versión en pruebas. Guardad la tarjeta de serie y una copia de vuestras partidas.

[Identificar mi microSD](https://paper-dj.github.io/TreeFrogLNR/) · [Instalación paso a paso](https://github.com/PaPer-DJ/TreeFrogLNR/blob/lnr/docs/lnr/INSTALACION.md) · [Guía rápida en PDF](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr/docs/lnr/TreeFrogLNR-Inicio.pdf) · [Manual completo en PDF](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr/docs/lnr/TreeFrogLNR-Manual.pdf)

## Descargas

| Si el detector indica… | Descargad solo este ZIP |
|---|---|
| SF3500 v1.1 b | [**CLEAN-Base · Rev03**](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.1/TreeFrogLNR-CLEAN-Base-SF3500-Rev03-v1.0.0-rc.1.zip) |
| SF3500 v1.1 | [**CLEAN-Base · Rev02**](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.1/TreeFrogLNR-CLEAN-Base-SF3500-Rev02-v1.0.0-rc.1.zip) |
| SF3500 estándar | [**CLEAN-Base · Rev01**](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.1/TreeFrogLNR-CLEAN-Base-SF3500-Rev01-v1.0.0-rc.1.zip) |

[Huellas SHA-256 de los ZIP completos](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.1/CLEAN-Base-SHA256.txt) · [Comprobar el archivo descargado](https://paper-dj.github.io/TreeFrogLNR/#checksum)

Si Windows ofrece reparar o formatear la tarjeta original, cancelad. Probad otro lector o una copia guardada en el PC. Si no queda ninguna copia legible y tenéis una SF3500, [probad a mano](https://paper-dj.github.io/TreeFrogLNR/#instalacion) en este orden, **Rev03 → Rev02 → Rev01**. Pasad a la siguiente solo si la copia verificada no arranca. Apagad la consola y empezad con una tarjeta de pruebas vacía en cada intento. Nunca mezcléis dos bases.

**Si el detector indica SF3000 HD, parad.** Este modelo necesita otro perfil de arranque. El detector reconoce el software de la tarjeta y no puede confirmar la placa física.

## Instalar en una tarjeta nueva

1. Extraed el ZIP de vuestra revisión en el PC. Preparad una microSD nueva en MBR, FAT32 y clúster de 32 KB. Comprobad la unidad antes de formatear porque se borrará todo su contenido.
2. Copiad **todo lo que hay dentro de `01_MICROSD`** a la raíz, incluidos los archivos ocultos y las carpetas vacías. Dejad en el PC el verificador y las guías.
3. Expulsad y volved a conectar la tarjeta. Abrid `_02_VERIFICAR.html` en el PC y pulsad **Verificar la copia completa** sobre la tarjeta antes del primer arranque. Si hay diferencias, corregidlas antes de encender.
4. Cuando ponga **La copia coincide con CLEAN-Base**, expulsad la tarjeta y ponedla en la consola apagada. Comprobad la portada **1.0 RC1**, los botones, el sonido y un segundo arranque. Ya está instalada. No hace falta aplicar Update.

## Actualizar sin empezar de cero

Si ya arranca TreeFrogLNR o TreeFrogUI v2.0.0_g con el perfil SF3500, [descargad únicamente Update para las tres revisiones](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr/dist/TreeFrogLNR-Update-SF3500-v1.0.0-rc.1.zip). Guardad una copia de seguridad y probad en un duplicado. Sin formatear, combinad el contenido de `01_INSTALAR` con la raíz y aceptad los reemplazos. Evitad copiar CLEAN-Base encima de vuestra instalación porque lleva tarjetas virtuales de PS1 vacías. [Instrucciones de Update](https://github.com/PaPer-DJ/TreeFrogLNR/blob/lnr/docs/lnr/LEEME.txt) · [SHA-256 de Update](https://github.com/PaPer-DJ/TreeFrogLNR/blob/lnr/dist/SHA256SUMS.txt)

## Cambios desde v0.1.0-beta.5

- El detector identifica la base y permite elegir una revisión sin tarjeta. Cada ZIP completo incluye el verificador en la raíz y los dos PDF ilustrados en `02_INFO-TOOLS`. La guía de bolsillo sigue disponible en Apps.
- Tras añadir vuestros propios juegos, abrid [BIOS Manager](https://paper-dj.github.io/TreeFrogLNR/bios/) y pulsad **Elegir microSD**. El gestor ordena los pendientes por prioridad y muestra las rutas y las fichas de RetroBIOS. Con vuestros archivos podéis crear un ZIP o, si Chrome o Edge de escritorio lo permiten, confirmar la copia de archivos verificables a la microSD sin reemplazar los existentes.
- El menú, el arranque y las dos variantes de PicoArch se identifican como 1.0 RC1. Se conserva el comportamiento de juego de la beta.5, incluido el sondeo rápido y Turbo LNR.

Las pruebas de software en PC y MIPS emulado no sustituyen la comprobación en distintas consolas. [Qué probar y cómo informar](https://github.com/PaPer-DJ/TreeFrogLNR/blob/lnr/docs/lnr/PRUEBAS.md) · [Créditos](https://github.com/PaPer-DJ/TreeFrogLNR#de-dónde-viene-treefroglnr)
