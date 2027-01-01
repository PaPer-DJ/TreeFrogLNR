# TreeFrogLNR 1.0 RC4 · SF3500

Esta es una **versión candidata** para la SF3500 Rev01, Rev02 y Rev03. La SF3000 HD, aunque se venda como SF3500, utiliza otra base. Guarda la microSD de fábrica.

## Elige cómo instalar

- **Windows x64** · [Descarga TreeFrogLNR Installer 0.1.5](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.4/TreeFrogLNR-Installer-v0.1.5-Windows-x64.zip), extrae el ZIP en el PC y abre **TreeFrogLNR-Installer.exe**. El asistente identifica la revisión y descarga la base que corresponde. Si ya tienes el archivo .7z, déjalo junto al ejecutable. El ZIP de fuentes es para desarrollo.
- **Instalación manual en una tarjeta nueva** · Usa el [detector de microSD](https://paper-dj.github.io/TreeFrogLNR/). Descarga una única CLEAN-Base, [Rev03 · v1.1 b](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.4/TreeFrogLNR-CLEAN-Base-SF3500-Rev03-v1.0.0-rc.4.7z), [Rev02 · v1.1](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.4/TreeFrogLNR-CLEAN-Base-SF3500-Rev02-v1.0.0-rc.4.7z) o [Rev01 · estándar](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.4/TreeFrogLNR-CLEAN-Base-SF3500-Rev01-v1.0.0-rc.4.7z). Extrae con 7-Zip, copia el **contenido de 01_MICROSD** a la raíz de la tarjeta nueva en FAT32, MBR y clúster de 32 KB. Comprueba la copia con _02_VERIFICAR.html.
- **Ya tienes TreeFrogLNR** · Elige **Revisar, actualizar o reparar esta microSD**. Puedes ver los cambios antes de confirmar. La copia de seguridad en el PC viene marcada. Si prefieres actualizar a mano, guarda una copia completa y usa el [ZIP Update](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.4/TreeFrogLNR-Update-SF3500-v1.0.0-rc.4.zip). Copia el contenido de 01_INSTALAR a la raíz. Evita superponer una base completa sobre tus partidas de PS1.

**Al actualizar se restablece frogui/settings.txt.** El menú vuelve a español, Default (Cosy) y Favoritos primero. Guarda tus preferencias si quieres consultarlas después. Se conservan las ROM, carátulas, partidas, BIOS y la lista de favoritos. El formateo solo se ofrece para tarjetas nuevas, vacías y compatibles, mediante el diálogo de Windows. Si faltase FAT32, cancela y sigue la [guía de Rufus](https://github.com/PaPer-DJ/TreeFrogLNR/blob/lnr-v1.0.0-rc.4/docs/lnr/INSTALACION.md).

## Cambios desde v1.0.0-rc.3

- **Favoritos primero** viene activado. Pulsa Y y continúa desde el siguiente juego de la lista original. El favorito se coloca arriba sin arrastrarte al inicio. Puedes cambiarlo en START → Biblioteca.
- **Títulos de EmulationStation y Skraper**. Deja gamelist.xml junto a las ROM. El menú puede mostrar Three Wonders en lugar de 3wonders.zip. Busca por título o por archivo. El índice local evita releer el XML en cada desplazamiento. Si falta un título, se mantiene el nombre habitual. El juego y las imágenes conservan sus rutas.
- **Idioma**. La RC4 integra la corrección probada en la RC3 Prueba 2. Incluye la traducción española completa, la copia de respaldo, el menú y los dos ejecutables de PicoArch sincronizados. Se puede volver a español después de cambiar de idioma.
- **Instalador**. Diferencia la tarjeta de fábrica de una instalación LNR. Verifica los archivos del sistema, recupera los que faltan y permite actualizar sobre la misma tarjeta sin formatearla. Mantiene separadas la instalación nueva y la reparación.
- **Bases más ligeras**. Se deja fuera Rockbox, su lanzador y sus recursos. Una actualización respeta las instalaciones anteriores. Se conserva MuPDF, con una guía de bolsillo renovada.
- **Herramientas**. Detector de microSD con firmas RC4, [BIOS Manager](https://paper-dj.github.io/TreeFrogLNR/bios/) con vista sencilla y avanzada, verificador y manuales actualizados. Las bases incluyen los cuatro documentos y herramientas de 02_INFO-TOOLS. Usa únicamente archivos que tengas derecho a utilizar.

## Comprobaciones y límites

Se han comprobado las tres bases y las instalaciones en directorios de prueba, el cambio de idioma, la navegación, los títulos de un catálogo de 10.000 juegos y la conservación de archivos personales. Quedan por validar el formateo con lectores físicos y el arranque de esta RC4 en las tres revisiones. Si la pruebas, indica tu revisión y si vienes de otra versión o has preparado una tarjeta nueva.

[Guía de inicio](https://github.com/PaPer-DJ/TreeFrogLNR/blob/lnr-v1.0.0-rc.4/docs/lnr/TreeFrogLNR-Inicio.pdf) · [Manual](https://github.com/PaPer-DJ/TreeFrogLNR/blob/lnr-v1.0.0-rc.4/docs/lnr/TreeFrogLNR-Manual.pdf) · [Huellas SHA-256](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.4/SHA256SUMS.txt)
