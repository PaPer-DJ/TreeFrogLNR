# TreeFrogLNR v0.1.0-beta.4 · SF3500

**30 de diciembre de 2026 · Primera beta pública de LaNaveRETRO.** Esta actualización parte de TreeFrogUI v2.0.0_g y reúne las pruebas de las tres betas anteriores hasta D7. Queda pendiente comprobar el resultado en más consolas y revisiones.

**[Descargar TreeFrogLNR-v0.1.0-beta.4-SF3500.zip](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr-v0.1.0-beta.4/dist/TreeFrogLNR-v0.1.0-beta.4-SF3500.zip)** · [Identificar la microSD](https://paper-dj.github.io/TreeFrogLNR/) · [Guía visual](https://github.com/PaPer-DJ/TreeFrogLNR/tree/lnr-v0.1.0-beta.4#readme)

SHA-256 del ZIP · `3b8d827391e91a5d2fdef4c6fc6d8f3ba7ebef6dff9da213450320c09853f4b1`

## Antes de instalar

- Usa una SF3500 que ya arranque con TreeFrogUI v2.0.0_g y el perfil SF3500 o con TreeFrogLNR basado en esa versión. La SF3000 HD y los demás perfiles requieren su propio lanzador.
- Si partes de la tarjeta de fábrica, guárdala y [prepara una tarjeta nueva](https://paper-dj.github.io/TreeFrogLNR/#instalacion). Comprueba el arranque de TreeFrogUI antes de continuar.
- Haz una copia completa. Extrae el ZIP en el PC y combina **el contenido de `01_INSTALAR`** con la raíz de la tarjeta de pruebas. Sustituye solo los archivos coincidentes. El paquete conserva los ajustes existentes y no incluye firmware de fábrica, juegos ni BIOS.
- Comprueba **BETA 4** en Retrowave y **START → Sistema → Versión del menú**. Los archivos automáticos *Source code* de GitHub son para desarrollo. Para volver atrás, apaga la consola y recupera la tarjeta anterior o tu respaldo tras apartar las partidas nuevas.

## Cambios desde v0.1.0-beta.3

- **Navegación.** Al salir del juego se recuperan la lista y la selección. Puedes desactivarlo en Biblioteca. La opción Favoritos primero permite fijar al principio los títulos que marques con Y.
- **Batería.** El indicador LNR comparte la lectura entre aperturas del menú durante un minuto en SF3500. Se ha revisado la transición de vuelta desde una partida para evitar que se superpongan las dos interfaces.
- **Arcade.** El lanzador espera a que termine el proceso del juego. Prioridad arcade permite comparar Normal y Alta en CPS1 y Neo Geo. Se filtran FBA Fast, FBA 3100 y Capcom de fábrica por problemas de arranque o controles. Los binarios de fábrica son opcionales y se mantienen fuera del ZIP.
- **PicoArch.** El contador reutiliza el texto cuando no cambia. En los núcleos compatibles de CPS1 y Neo Geo, SELECT + START muestra el promedio reciente y el ciclo más largo de hasta cinco segundos sin tener que dejar los FPS en pantalla.
- **Registros.** Apagados por defecto, Solo errores, Rendimiento o Completo. Rendimiento toma medidas en memoria y añade un informe al salir en `cubegm/logs/LNR7.TXT`. El nivel no desactiva el guardado de partidas.
- **Instalación.** Incluimos los recursos del menú, el arranque LNR, los dos ejecutables de PicoArch, el lanzador SF3500, la guía de bolsillo y el detector web 1.0.4 para el PC. La referencia D7 se mantiene en el protocolo de diagnóstico.

## Lo que incorpora desde TreeFrogUI v2.0.0_g

- Portada Retrowave, tipografía Atkinson Hyperlegible, español, iconos, ayuda por ajuste y seis grupos de opciones. Vista de sistemas en lista con ilustración o en cuadrícula, intercambiables con Y o L2.
- Carátulas más grandes. Cajas, capturas y logos en `media/boxes`, `media/images` y `media/wheels`, con soporte para `.res`. Espera de 500 ms para imágenes nuevas y caché de miniaturas en memoria.
- Manual en PDF con el nombre de la ROM dentro de `media/manuals`. Pulsa SELECT sobre el juego para consultarlo si tienes el lector. Guía de bolsillo en `roms/Ebook` y acceso a Rockbox para bases que lo incluyan.
- Indicador de batería original o LNR, color según nivel, mezcla mono o estéreo y formato Núcleo, 4:3 o 16:9 en PicoArch. Reanudación rápida y autoguardado con carga automática apagados al crear una configuración nueva.

## Qué queda por probar

Buscamos comparaciones en **Three Wonders** y **Metal Slug 5**, sobre todo con muchos personajes en pantalla. El contador visible aún puede influir. La opción de desactivar la suspensión puede fallar en algunas instalaciones. Repetid la misma escena con un solo cambio cada vez y anotad versión, base, núcleo, duración y audio. [Cómo repetir una prueba y compartir resultados](https://github.com/PaPer-DJ/TreeFrogLNR/blob/lnr-v0.1.0-beta.4/docs/lnr/PRUEBAS.md).

Gracias a [TreeFrogUI](https://github.com/tzubertowski/TreeFrogUI), FrogUI, PicoArch y sus colaboradores. [Código y licencias](https://github.com/PaPer-DJ/TreeFrogLNR/blob/lnr-v0.1.0-beta.4/LICENSE.md).
