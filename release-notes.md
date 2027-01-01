# TreeFrogLNR 1.0.0 estable · SF3500

Después de probar la RC4 en la SF3500, ya tienes aquí la primera versión estable de TreeFrogLNR. Quería sacarle todo el partido a esta pequeña consola, desde cómo encuentras un juego hasta cómo responde cuando se llena la pantalla de enemigos.

**Si vienes de la RC4 y todo te funciona, puedes seguir jugando.** La 1.0.0 conserva los mismos emuladores, firmware, traducciones y ajustes de partida. Cambian los identificadores del menú y del lanzador, la guía de bolsillo y los recursos de instalación para que todo apunte a esta versión.

## ¿Qué descargo?

- **Windows x64** · [Descarga el instalador 0.1.6](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0/TreeFrogLNR-Installer-v0.1.6-Windows-x64.zip), extrae el ZIP en el PC y abre `TreeFrogLNR-Installer.exe`. Conecta tu microSD para identificar la revisión. El asistente descarga la base adecuada. Si ya la tienes, deja el archivo .7z junto al ejecutable. El ZIP de fuentes es para desarrollo.
- **Ya tienes TreeFrogLNR** · Elige **Revisar, actualizar o reparar esta microSD**. Revisa los cambios y deja marcada la copia de seguridad. Si prefieres actualizar a mano, guarda una copia completa y usa [Update para las tres revisiones](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0/TreeFrogLNR-Update-SF3500-v1.0.0.zip). Copia el contenido de `01_INSTALAR` en la raíz.
- **Instalación manual en una tarjeta nueva** · Usa el [detector de microSD](https://paper-dj.github.io/TreeFrogLNR/) y descarga únicamente la CLEAN-Base de tu revisión. La SF3000 HD, aunque se venda como SF3500, necesita otro sistema.

| Resultado del detector | Descarga completa |
|---|---|
| SF3500 v1.1 b | [Rev03 · 7z](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0/TreeFrogLNR-CLEAN-Base-SF3500-Rev03-v1.0.0.7z) |
| SF3500 v1.1 | [Rev02 · 7z](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0/TreeFrogLNR-CLEAN-Base-SF3500-Rev02-v1.0.0.7z) |
| SF3500 estándar | [Rev01 · 7z](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0/TreeFrogLNR-CLEAN-Base-SF3500-Rev01-v1.0.0.7z) |

Guarda la microSD de fábrica. Prepara una tarjeta nueva de marca en FAT32, MBR y clúster de 32 KB. Extrae la base con 7-Zip y copia **el contenido de `01_MICROSD`** en la raíz. Abre `_02_VERIFICAR.html` en el PC y comprueba la copia. Si el lector no reconoce la tarjeta original, prueba las revisiones en orden Rev03, Rev02 y Rev01, siempre con la tarjeta de pruebas vacía. [Guía paso a paso](https://github.com/PaPer-DJ/TreeFrogLNR/blob/lnr-v1.0.0/docs/lnr/INSTALACION.md)

**Al actualizar, el menú vuelve a español, Default (Cosy) y Favoritos primero.** Se restablece `frogui/settings.txt`. Se conservan tus juegos, carátulas, partidas, BIOS y favoritos. Evita copiar la base completa sobre una tarjeta con datos, especialmente si guardas partidas de PS1.

## Qué encontrarás en la 1.0

- **Turbo LNR y sondeo rápido**. Prueba un tramo de Three Wonders o Metal Slug 5 con muchos enemigos para apreciar la diferencia. Puedes cambiar el formato de pantalla y elegir mono para el altavoz o estéreo para los auriculares.
- **Biblioteca**. Marca un favorito con Y y continúa desde el siguiente juego de la lista. Puedes ordenar los sistemas a tu gusto y volver al juego seleccionado al terminar la partida.
- **Carátulas y títulos**. Elige cajas, capturas o logos de `media/boxes`, `media/images` o `media/wheels`. Se mantiene la compatibilidad con `.res`. Si tienes `gamelist.xml`, verás títulos como Three Wonders sin renombrar `3wonders.zip`.
- **Herramientas**. Tienes dos manuales ilustrados, el [BIOS Manager](https://paper-dj.github.io/TreeFrogLNR/bios/) y el detector en `02_INFO-TOOLS`. Los juegos y las BIOS que necesites para tu colección se añaden aparte. Se conserva MuPDF y el reproductor básico de música. Las bases prescinden de Rockbox.

Comprueba **START → Sistema → Versión del menú**. Debe poner `v1.0.0`. Si algo falla, indica tu revisión, el juego, el núcleo y cómo reproducir el problema.

[Guía rápida](https://github.com/PaPer-DJ/TreeFrogLNR/blob/lnr-v1.0.0/docs/lnr/TreeFrogLNR-Inicio.pdf) · [Manual completo](https://github.com/PaPer-DJ/TreeFrogLNR/blob/lnr-v1.0.0/docs/lnr/TreeFrogLNR-Manual.pdf) · [Historial](https://github.com/PaPer-DJ/TreeFrogLNR/blob/lnr-v1.0.0/CHANGELOG.md) · [SHA-256](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0/SHA256SUMS.txt)
