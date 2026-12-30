# TreeFrogLNR 1.0 RC1 · SF3500

Primera candidata a la versión 1.0. Conserva la tarjeta original y utiliza una tarjeta de pruebas. Falta validar en consola el arranque de las tres revisiones.

**[Identificar mi microSD](https://paper-dj.github.io/TreeFrogLNR/)** · **[Comprobar mis BIOS](https://paper-dj.github.io/TreeFrogLNR/bios/)** · [Guía de instalación](https://github.com/PaPer-DJ/TreeFrogLNR#instalación)

| Si tienes… | Descarga para la SF3500 |
|---|---|
| Tarjeta nueva y base estándar | [System · Rev01 · ZIP](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr/dist/TreeFrogLNR-System-SF3500-Rev01-v1.0.0-rc.1.zip) |
| Tarjeta nueva y base v1.1 | [System · Rev02 · ZIP](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr/dist/TreeFrogLNR-System-SF3500-Rev02-v1.0.0-rc.1.zip) |
| Tarjeta nueva y base v1.1 b | [System · Rev03 · ZIP](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr/dist/TreeFrogLNR-System-SF3500-Rev03-v1.0.0-rc.1.zip) |
| TreeFrogLNR o TreeFrogUI v2.0.0_g funcionando con perfil SF3500 sobre esa base | [Update · Las tres revisiones · ZIP](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr/dist/TreeFrogLNR-Update-SF3500-v1.0.0-rc.1.zip) |

**System** crea la instalación en tu PC. Extrae el ZIP, abre `01_PREPARAR.html` y selecciona la carpeta de fábrica de tu revisión y el ZIP completo de TreeFrogUI v2.0.0_g. Copia el contenido de `01_MICROSD` del ZIP generado a una microSD nueva FAT32. Verifica la copia antes de encender. Las tarjetas virtuales de PS1 se crean vacías.

**Update** se aplica sobre una instalación compatible. Haz una copia de seguridad y combina el contenido de `01_INSTALAR` con la raíz de la tarjeta. Elige solo una de las dos vías. La SF3000 HD utiliza otro perfil.

## Cambios desde v0.1.0-beta.5

- El detector reconoce la RC1, recomienda System por revisión y conserva los enlaces originales como opción. Los instaladores verifican las fuentes, crean la estructura CLEAN-Base localmente, incorporan el icono de unidad LNR y permiten comprobar la tarjeta completa.
- BIOS Manager muestra necesidades, alternativas y rutas según los juegos detectados. Exporta pendientes a CSV y permite organizar archivos aportados por el usuario. Las dos herramientas están en la web y en `02_INFO-TOOLS`.
- El menú, el arranque, las dos variantes de PicoArch y la guía se identifican como 1.0 RC1. Se conserva el comportamiento de juego de la beta.5, incluido el sondeo rápido y Turbo LNR.

Comprobamos la creación de las tres tarjetas, el rechazo de revisiones cruzadas y las pruebas de software en PC y MIPS emulado. [Qué probar y cómo informar](https://github.com/PaPer-DJ/TreeFrogLNR/blob/lnr/docs/lnr/PRUEBAS.md) · [SHA-256](https://github.com/PaPer-DJ/TreeFrogLNR/blob/lnr/dist/SHA256SUMS.txt) · [Créditos](https://github.com/PaPer-DJ/TreeFrogLNR#de-dónde-viene-treefroglnr)
