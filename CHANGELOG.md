# Historial de cambios

[Notas de la 1.0.0 estable](release-notes.md) · [Descargas para la SF3500](README.md#descargas) · [Instalación](docs/lnr/INSTALACION.md)

## TreeFrogLNR v1.0.0 · SF3500 · 1 de enero de 2027

- Primera versión estable de TreeFrogLNR para Rev01, Rev02 y Rev03. La RC4 se ha probado en una SF3500. Se conservan su firmware, emuladores, perfiles, traducciones y comportamiento en juego.
- La portada muestra 1.0.0 y el menú de sistema indica v1.0.0. Se ha retirado el identificador de una beta antigua del selector de núcleos.
- Installer 0.1.6 y el detector reconocen la RC4 y la versión estable. Puedes actualizar sin formatear tu tarjeta LNR. El instalador conserva tus juegos, partidas, BIOS y favoritos, y restablece los ajustes del menú. La copia de seguridad viene marcada.
- Se actualizan las tres CLEAN-Base, el ZIP Update, la guía de bolsillo, los dos PDF del PC, los verificadores de tarjeta, el detector y BIOS Manager. Si ya juegas con la RC4, el cambio de versión es opcional.

## TreeFrogLNR v1.0.0-rc.4 · SF3500

- Installer 0.1.5 para Windows x64 identifica la revisión, diferencia la tarjeta de fábrica de una instalación LNR y permite usar una nueva o revisar y actualizar la existente. Antes de instalar puedes abrir el formateo de Windows para una tarjeta nueva compatible. Al actualizar puedes dejar marcada la copia en el PC.
- El perfil inicial recupera el español completo, usa los iconos Default (Cosy) y activa Favoritos primero. Se incluye la corrección del idioma del menú y de la pausa de PicoArch probada en la SF3500 con la RC3 de pruebas.
- Al marcar un favorito con Y, sigues en el siguiente juego de la lista. El menú puede mostrar y buscar los títulos de gamelist.xml con un índice local.
- Las tres CLEAN-Base y Update prescinden del reproductor de música anterior. Se conserva el lector MuPDF. Una actualización respeta los archivos personales y las instalaciones anteriores del reproductor.
- Se actualizan el detector, BIOS Manager, el verificador de cada revisión, la guía rápida, el manual y la guía de bolsillo.

## TreeFrogLNR v1.0.0-rc.3 · SF3500

[Descargas y huellas SHA-256 de la RC3](https://github.com/PaPer-DJ/TreeFrogLNR/releases/tag/lnr-v1.0.0-rc.3)

- Java ME sigue reproduciendo MIDI con el sintetizador interno. Las tres CLEAN-Base dejan fuera el banco Roland_SC-55.sf2. Si prefieres el timbre anterior, BIOS Manager reconoce tu copia y te ayuda a colocarla en cubegm/bios/.
- La carpeta cubegm/bios/vice queda vacía. VICE genera su propio volcado al arrancar. La nota antigua sobre las ROM se conserva entre las referencias históricas de 04_LICENCIAS.
- Se mantienen los recursos de Java ME, ECWolf, FreeDOS y PPSSPP. Ya tienes preparada la carpeta roms/psp para tus juegos.
- El detector reconoce el menú y el perfil de la RC3. Se han actualizado las guías, el verificador, las huellas y el índice de núcleos. Cada base conserva su arranque y sus emuladores.
- Update identifica la nueva versión y conserva el contenido que tengas en la carpeta de BIOS. Si ya tienes la RC2, puedes seguir jugando sin actualizar.

## TreeFrogLNR v1.0.0-rc.2 · SF3500

- Cada revisión de la SF3500 tiene una CLEAN-Base en formato `.7z`. El ZIP de Update sigue siendo común a las tres revisiones. Los cuatro archivos y sus huellas SHA-256 se reúnen en la [publicación de la RC2](https://github.com/PaPer-DJ/TreeFrogLNR/releases/tag/lnr-v1.0.0-rc.2).
- La carpeta `02_INFO-TOOLS` reúne los dos PDF y las dos herramientas para el PC. El detector se llama `TreeFrogLNR-Detector-Web.html`. El historial de versiones pasa a `03_DOCS` y las licencias a `04_LICENCIAS`.
- Las instrucciones distinguen la instalación en una microSD nueva de la actualización de una tarjeta que ya funciona. Explican cómo probar las bases si el PC no lee la original y cómo comprobar la copia antes del primer arranque.
- El menú muestra **1.0 RC2**. Se mantiene el comportamiento de juego de la RC1.

## TreeFrogLNR v1.0.0-rc.1 · 31/12/2026 · SF3500

- Cada revisión pasó a tener una CLEAN-Base completa en un único ZIP. Incluía el menú, los emuladores y el arranque de la primera candidata.
- El detector dio prioridad a las tres revisiones de SF3500. BIOS Manager empezó a proponer los archivos según los juegos, preparar un ZIP y ofrecer copia con confirmación en navegadores compatibles.
- Los paquetes incorporaron la guía rápida y el manual ilustrado en PDF dentro de `02_INFO-TOOLS`, también en Update. Se revisaron las instrucciones de instalación, la verificación y los enlaces de las herramientas.

### Preparación inicial del 30/12/2026

- El menú y PicoArch de la beta.5 se recompilaron con la identificación 1.0 RC1.
- Los primeros paquetes System requerían archivos locales. Las descargas completas CLEAN-Base sustituyeron ese proceso.
- El detector empezó a recomendar la revisión y a enlazar BIOS Manager. Ambas herramientas funcionaban sin conexión en el PC.

## TreeFrogLNR v0.1.0-beta.5 · 30/12/2026 · SF3500

- Sondeo rápido de 4 ms en PicoArch y retención de pulsaciones breves. Se conservó la lectura clásica de 8 ms.
- Turbo LNR y sincronización adaptativa. Se corrigió la pérdida del formato de pantalla y la mezcla de audio al cargar configuraciones de juego.
- Imágenes en 250 ms si faltan en memoria, hasta 2 MiB de caché en la lista, orden editable y alternativas de núcleo por sistema.
- Reloj en pasos de 5 s, aviso de batería al 38 %, lector de PDF con guía nueva y detector web v1.0.5.

## TreeFrogLNR v0.1.0-beta.4 · SF3500

Primera beta pública de LaNaveRETRO. Incorporó los ensayos hasta D7, la vuelta al juego seleccionado, la opción de mostrar primero los favoritos, registros configurables y pruebas de rendimiento en CPS1 y Neo Geo.

## TreeFrogLNR v0.1.0-beta.3 · SF3500

La vista de sistemas incorporó iconos junto a la lista. Las carátulas ganaron espacio, se añadió la consulta de manuales por juego y llegaron las opciones de audio y formato de pantalla. Se incorporó el arranque de LaNaveRETRO.

## TreeFrogLNR v0.1.0-beta.2 · SF3500

Primer diseño Retrowave con Atkinson Hyperlegible. La galería permitió elegir cajas, capturas y logotipos en las carpetas `media` de cada sistema y conservó la lectura de `.res`.

## TreeFrogLNR v0.1.0-beta.1 · SF3500

Primera compilación del menú de LaNaveRETRO probada en una SF3500.

# Historial original de TreeFrogUI

A partir de aquí se conserva el historial del proyecto original en inglés.

## 2026-11-23

- **v2.0.0_b prerelease:** Added a MuOS-compatible FrogUI renderer and on-device `.muxthm` installer, plus a TreeFrogUI theme packaged for MuOS. Added opaque display-sized backgrounds for 640×480 and 854×480 panels, the original CC0 PrettyTreeFrog background and System View icon packs, corrected MuOS home-screen navigation and Apps exit behavior, and removed the abandoned Switch style profile from release builds.
- Updated the renderer and archive build, documented installing themes on both MuOS and FrogUI, and retained QuickNES as the default NES core and the muOS scraper root-extraction fix.

## 2026-11-13

- **v2.0.0_a prerelease preparation:** Documented the experimental MuOS-inspired theme renderer, Explore Content layout hotkey, and theme ports. Marked community theme assets as demo-only pending license or permission confirmation for any stable release.
- Set QuickNES as the default NES core and corrected the muOS scraper instructions to extract at the SD-card root.

## 2026-11-11

- **v1.9.0_e prerelease:** Added optional per-style JSON profiles for FrogUI,
  saved user overrides across style switches, the `ignoreOverrides` profile
  option, and ProMinimal's compact settings and Apps-in-Settings layout. Added
  per-style controls for settings layout, pills, fonts, quick resume,
  auto-save/load, backgrounds, recents, battery indicators, and Apps placement.
- **v1.9.0_f prerelease:** Set ProMinimal to start in Recents, restored the
  previous Alium Nunito size 23 default for the other styles, and migrated
  existing Start in Recents opt-ins into the user override settings.

## 2026-10-27

- **v1.8.0_t prerelease:** Added ScummVM based on [Synaps33's FroggyScummvm](https://github.com/Synaps33/FroggyScummvm); restored missing system artwork and translations; and reduced PicoArch audio popping under heavy load.
- **Ports Collection:** Ports are released separately from TreeFrogUI. Get the
  latest archive from the [Ports Collection releases](https://github.com/tzubertowski/TreeFrogUI_PortsCollection/releases/latest)
  or install them through the TreeFrogUI Installer's **Install ports** option.
  See the [Ports installation guide](docs/cores/ports.md).

## 2026-10-28

- **v1.8.0_u prerelease:** Keep system navigation responsive during background-image loading, sort systems by their displayed friendly names when enabled, and keep the pill highlight in step with rapid scrolling.

## 2026-10-29

- **v1.8.0 stable:** Promoted the tested v1.8.0_u build with its accumulated core, ports, FrogUI, audio, artwork, translation, and device-support updates.
- **v1.9.0_a prerelease:** Added the simulated clock settings, manual USB time sync, configurable per-boot time bump, and date/time documentation.

## 2026-10-30

- **v1.9.0_b prerelease:** Added Synaps33 (Sajnaps)'s EPUB-only FroggyReader Libretro core to Apps, with a 640×480 renderer and bundled sample library.
- Added PDF zoom and pan controls to the standalone Ebook reader.
