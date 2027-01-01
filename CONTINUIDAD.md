# TreeFrogLNR · Cómo continuar el desarrollo

**SF3500 · Último hito documentado, 1.0.0 estable · 1 de enero de 2027**

El objetivo es que una SF3500 económica resulte fácil de preparar, cómoda de manejar y fluida durante las partidas. Los cambios de presentación se evalúan también por la memoria, las lecturas de tarjeta y el tiempo que le quitan al juego. Para instalar el producto, usa el [manual de instalación](docs/lnr/INSTALACION.md). Este documento explica las decisiones que conviene conocer antes de cambiar el código.

## Si acabas de llegar

1. Comprueba en qué rama estás y si hay cambios locales. La integración de los dos forks de PaPer-DJ se hace en `lnr`. Hay instrucciones históricas de los proyectos originales que mencionan otras ramas y equipos. Conserva los cambios locales y comprueba los remotos antes de escribir.
2. Contrasta el último hito de esta página con el [historial](CHANGELOG.md), las [publicaciones](https://github.com/PaPer-DJ/TreeFrogLNR/releases) y el valor real del submódulo `frogui`. Un cambio en la rama del menú puede estar pendiente de integrar. La versión que ejecuta una tarjeta se determina por sus archivos.
3. Identifica la revisión de la base, la versión concreta del menú, el lanzador y el emulador usado. Asegúrate de reproducir el problema con una copia de la tarjeta y conserva el original. Si la prueba viene de una versión de desarrollo, registra ese dato antes de comparar con la estable.

```sh
git status --short --branch
git log -1 --oneline
git ls-tree HEAD frogui
git ls-tree lnr-v1.0.0 frogui
git submodule status --recursive
```

## Qué se publicó y con qué código

| Componente | Referencia reproducible de la 1.0.0 |
| --- | --- |
| Distribución | [Etiqueta lnr-v1.0.0](https://github.com/PaPer-DJ/TreeFrogLNR/tree/lnr-v1.0.0) · [10bdea27](https://github.com/PaPer-DJ/TreeFrogLNR/commit/10bdea277934def10b1e157fbe2846394daed177) |
| Menú | [TreeFrogLNR-UI en aafcf182](https://github.com/PaPer-DJ/TreeFrogLNR-UI/tree/aafcf182cf45470a853be9e645b7a4d9e3303e18) · Lo fija el submódulo `frogui`. |
| Juego con PicoArch | [Código de partida ffacab91](https://github.com/tzubertowski/TreeFrogUI_picoarch/tree/ffacab91541ef78f7d3289af33c7c278f68c94b3), `libretro-common` en `88252880232fb8488296dc0cd4c57d6fb8159b3d` y [parche LNR](patches/picoarch-lnr.patch). |
| Asistente para Windows x64 | [Fuentes de Installer 0.1.6](dist/TreeFrogLNR-Installer-v0.1.6-Fuentes.zip) con los inventarios y los pasos de compilación. |
| Distribución al público | [Nueve adjuntos](https://github.com/PaPer-DJ/TreeFrogLNR/releases/tag/lnr-v1.0.0) entre las tres CLEAN-Base, Update, Installer y sus fuentes, las dos herramientas web y las huellas SHA-256. |

La RC4 se probó en una SF3500. Las tres bases de la 1.0.0 se comprobaron por software. En el contenido de la tarjeta, respecto a RC4 cambiaron el menú, el lanzador y la guía de bolsillo. Se mantuvieron los emuladores y el firmware. Quien ya juega con RC4 puede actualizar de forma opcional. Aún merece la pena repetir una instalación física por revisión. Una prueba de copia o una sesión con QEMU solo cubre parte del recorrido.

## Dónde investigar cada síntoma

| Síntoma | Empieza por aquí | Comprobación que evita un diagnóstico equivocado |
| --- | --- | --- |
| La máquina no arranca o el detector duda | [Detector](tools/TreeFrogLNR-Detector-Web.html), [instalación](docs/lnr/INSTALACION.md) y [prueba del detector](tests/lnr_detector_web.py) | Rev01, Rev02 y Rev03 identifican bases compatibles. Verifica los datos de la tarjeta antes de inferir la placa. SF3000 HD queda fuera de las tres. |
| Un ajuste aparece bien en el menú, pero el juego lo ignora | [Lanzador](assets/lnr/zhijack-sf3500.sh), [compilación de ambos PicoArch](tools/compilar_picoarch_lnr.sh) y [pruebas de salida](tests/lnr_output.py) | Comprueba el emulador elegido y que menú, lanzador, `picoarch` y `picoarch_hi` correspondan a la misma entrega. Un emulador independiente puede gestionar sus opciones. |
| Falla el idioma, el tema o un valor inicial | [Perfil](sdcard/frogui/settings.txt), [preparación de Update](tools/preparar_beta_lnr.sh), [control de idioma](tools/clean-base/idioma.py) y [prueba de instalación](tests/lnr_install_profile.py) | Haz una instalación limpia y otra sobre ajustes anteriores. El menú y la pausa de PicoArch tienen traducciones independientes. |
| Fallan títulos, carátulas, favoritos o lectura de PDF | [Código de la interfaz](https://github.com/PaPer-DJ/TreeFrogLNR-UI/tree/lnr) | Distingue la ruta del archivo del texto visible. Compara el resultado con y sin catálogo, imagen e índice anterior. |
| Faltan recursos para un juego | [BIOS Manager](tools/TreeFrogLNR-BIOS-Manager.html) y [pruebas web](tests/lnr_bios_manager.py) | Distingue un recurso del emulador de una BIOS aportada por quien juega. Una referencia de catálogo no garantiza que exista una descarga actual. |
| No aparece un informe de rendimiento | [Pruebas de registros](tests/lnr_logs.py) y [procedimiento](docs/lnr/PRUEBAS.md) | La opción inicial es Apagados. Con Rendimiento se acumulan datos en RAM y se escribe `cubegm/logs/LNR10.TXT` al salir del juego compatible. |

## Decisiones que explican el estado actual

### Qué se instala y qué se conserva

- La primera RC1 llegó a usar una preparación local con varias descargas. Se sustituyó por una **base autónoma por revisión**. Desde RC2 se distribuye en 7z. El usuario elige un único archivo y copia el contenido de `01_MICROSD`. No necesita combinar distribuciones. Las dependencias de compilación son trabajo de mantenimiento.
- Rev01 corresponde a la base estándar, Rev02 a v1.1 y Rev03 a v1.1 b. Si la tarjeta original no se puede leer y se ha identificado una SF3500 compatible, el orden de prueba manual es Rev03, Rev02 y Rev01. Cada intento usa una tarjeta de pruebas limpia, MBR, FAT32 y clústeres de 32 KB. Conserva la carpeta `MD` de arranque.
- Para actualizar se usa Installer o el Update común. Copiar una base completa encima de una colección puede sustituir tarjetas de memoria virtuales de PS1 por otras vacías. La actualización conserva juegos, partidas, BIOS y favoritos, y restablece los ajustes del menú. El asistente ofrece una copia en el PC marcada de inicio. El formateo se reserva para una tarjeta nueva identificada por el usuario.
- La RC3 retiró el banco Roland y las copias precargadas de VICE. Se mantienen los recursos necesarios de Java ME, ECWolf, FreeDOS y PPSSPP. Desde RC4 las bases prescinden de Rockbox y conservan MuPDF y la reproducción básica. Actualizar no debe borrar aplicaciones que ya tenía el usuario.

### Por qué se revisaron el sonido y los botones

Las pruebas de CPS1 y Neo Geo revelaron cortes de audio y parones durante escenas con enemigos. Mirar la demostración podía ocultar el problema. El contador visible también alteró algunas partidas. Los cambios de núcleo de fábrica no resolvieron el síntoma de forma consistente. Algunos no arrancaron y FBA 3100 llegó a dejar la máquina sin controles. Evita recuperarlos como solución automática.

| Serie | Qué se aprendió | Qué conservar al repetir la prueba |
| --- | --- | --- |
| D7 y D8 | Se compararon los ejecutables de PicoArch y después se ajustaron la sincronización de audio y las esperas. En las muestras de Three Wonders los FPS medios cambiaron poco y desaparecieron los vaciados de audio observados en la comparación. | Jugar el mismo tramo, anotar duración, ejecutable, núcleo y configuración. Las escenas anteriores no fueron idénticas. |
| D9 | Turbo LNR pasó a estar activo por defecto en el recorrido compatible de PicoArch. | Cambiar únicamente Turbo en cada pareja de partidas. No atribuirle el rendimiento de emuladores independientes ni confundirlo con overclock. |
| D10 y beta.5 | Se redujo el intervalo de sondeo de 8 a 4 ms y se retuvieron pulsaciones breves. Se corrigieron opciones de proporción y mezcla de audio que podían perderse al cargar ajustes. | Probar el mando aparte de Turbo. Cubrir ambos ejecutables, archivos anteriores, Mono y Estéreo, Núcleo, 4:3 y 16:9. |

Para repetir la prueba usa **Three Wonders** y **Metal Slug 5**. Juega unos 30 segundos en la misma zona con enemigos y repite varias veces con una sola variable distinta. Mide sin contador y haz después un control con él visible. Registra por separado fluidez percibida, cortes, intervalos entre imágenes y entradas perdidas. El [plan de pruebas](docs/lnr/PRUEBAS.md) explica qué datos recoger. El límite de 4 ms es el intervalo de sondeo solicitado. La latencia final también depende del núcleo y de la pantalla.

### Qué queda abierto

- **32X y CPS3.** Reproducir la caída de Doom Resurrection con enemigos y medir escenas concretas de CPS3. Distinguir tiempo de emulación y presentación antes de proponer otro ajuste.
- **PlayStation.** Mantener PCSX4ALL de serie y PCSX ReARMed como primera alternativa compatible. Comparar resolución, sonido y velocidad con el mismo juego y la misma escena.
- **Hardware.** Comprobar el aviso de batería y la suspensión en más unidades. No deducir las frecuencias reales ni el número de núcleos utilizables de una ficha comercial. No hay un cambio de frecuencia aprobado como parte de esta referencia.

## Reproducir y preparar un cambio

1. Para reproducir la versión estable sigue la [guía de compilación](docs/lnr/COMPILAR.md) con su SDK, las referencias fijadas y las comprobaciones del contenido. Para desarrollar usa una rama de trabajo del fork correspondiente. Edita el menú en su repositorio y registra la revisión probada al integrarla en la distribución.
2. Prueba los componentes que intercambian ajustes. Incluye una copia de tarjeta antigua, una nueva y los modos de fallo. Una recompilación puede cambiar las huellas de identificación aunque la versión visible coincida. Revisa las firmas del detector y el inventario del instalador.
3. El [empaquetador de la estable](tools/clean-base/stable.py) usa las tres RC4 como entradas de mantenimiento. Valida sus huellas y compara las salidas extraídas. El árbol de instalación de Update de la 1.0.0 contiene 24 archivos. Las cantidades son referencias de esa versión y se revisan si se cambia el contenido.
4. Mantén las notas de desarrollo en la raíz del código. Selecciona de forma explícita los recursos de la tarjeta, las herramientas, la documentación para el usuario y las licencias. Revisa la lista final de cada 7z, ZIP de instalación y actualización y el destino del asistente. Excluye `AGENTS.md`, `CONTINUIDAD.md`, informes internos y archivos de trabajo.
5. Con el siguiente cambio documenta versión y ruta, decisión y motivo, alternativas descartadas, pruebas realizadas, límites y primer paso pendiente. Enlaza el commit o el informe público. Distingue siempre una propuesta de una entrega publicada. Conserva las etiquetas históricas y los repositorios originales.

**Próxima comprobación útil si se retoma la instalación.** Identificar revisión y huellas de una tarjeta de prueba. Verificar que se puede arrancar, pasar de español a inglés y volver, lanzar un juego, guardar, actualizar sobre una copia y recuperar partida y favoritos. Anotar por separado los resultados de cada revisión.
