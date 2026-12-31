# Changelog

Permanent project history. Per-release announcements are kept separately in
[`release-notes.md`](release-notes.md).

## TreeFrogLNR v1.0.0-rc.1 · 31/12/2026 · SF3500

- Cada revisión cuenta con una CLEAN-Base completa en un único ZIP. Basta con extraer y copiar el contenido de `01_MICROSD`. El menú, los emuladores y el arranque conservan los mismos archivos de RC1.
- El detector da prioridad a las tres revisiones de SF3500. BIOS Manager propone los archivos según los juegos, permite preparar un ZIP y ofrece copia con confirmación en navegadores compatibles.
- Guía rápida y manual ilustrado en PDF dentro de `02_INFO-TOOLS`, también en Update. Se han revisado la instalación, la verificación y los enlaces de las herramientas.

### Preparación inicial del 30/12/2026

- Candidata 1.0 RC1 con el menú y PicoArch de la beta.5 recompilados con la nueva identificación.
- Los primeros paquetes System requerían archivos locales. Para una tarjeta nueva usad la CLEAN-Base de vuestra revisión.
- El detector recomienda la revisión y enlaza BIOS Manager. Ambas herramientas funcionan sin conexión en el PC.

## TreeFrogLNR v0.1.0-beta.5 · 30/12/2026 · SF3500

- Sondeo rápido de 4 ms en PicoArch y retención de pulsaciones breves. Continúa disponible la lectura clásica de 8 ms.
- Turbo LNR y sincronización adaptativa. Se preservan el formato y la mezcla de audio al cargar configuraciones de juego.
- Imágenes en 250 ms si faltan en memoria, hasta 2 MiB de caché en la lista, orden editable y alternativas de núcleo por sistema.
- Reloj en pasos de 5 s, aviso de batería al 38 %, lector de PDF con guía nueva y detector web v1.0.5.

## TreeFrogLNR v0.1.0-beta.4 · SF3500

Primera beta pública de LaNaveRETRO. Añadió retorno al juego seleccionado, favoritos primero, registros configurables y pruebas de rendimiento en CPS1 y Neo Geo.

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
