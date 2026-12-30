# Cómo probar TreeFrogLNR v0.1.0-beta.4

[Volver a la guía visual](../../README.md) · [Qué cambia en esta beta](../../release-notes.md)

## Antes de jugar

Usa una tarjeta de pruebas en una SF3500. Conserva tu tarjeta anterior. En Retrowave comprueba **BETA 4** y **START → Sistema → Versión del menú**. Anota el resultado del [detector](https://paper-dj.github.io/TreeFrogLNR/) y distingue la base de la microSD de la revisión física de la consola.

- Si aparece **REVISAR ARRANQUE**, comprueba el perfil y la copia de `cubegm/zhijack.sh`.
- Si aparece **REVISAR PICOARCH**, revisa `cubegm/picoarch` y `cubegm/picoarch_hi`. Los cuatro archivos de arranque y menú deben proceder del mismo ZIP.
- Si aparece **SIN REGISTRO**, comprueba el espacio libre, los permisos de escritura y si hay un diario anterior que debas archivar. No borres los registros antes de guardarlos en el PC.

## Una prueba corta del menú

1. Cambia de lista a iconos con **Y** y vuelve a pulsar **Y**. Debes regresar al mismo sistema. Prueba también **START → Biblioteca → Vista de sistemas**.
2. En un juego que tenga las tres imágenes, cambia entre Cajas, Capturas y Logos. Mantén la selección medio segundo. Prueba otro juego con solo `.res`.
3. Marca un título con **Y**. Activa **Favoritos primero** en Biblioteca. Revisa el orden y vuelve a desactivarlo.
4. Activa **Volver a la lista**. Abre un juego de la mitad del listado y sal con **SELECT + START → Salir** en PicoArch. Revisa el juego seleccionado y el desplazamiento del listado.
5. Con un PDF propio en `media/manuals`, pulsa **SELECT → Consultar manual → A**. Comprueba los controles al regresar.
6. Si usas auriculares, prueba los modos Mono y Estéreo. Cambia la proporción y vuelve a abrir el juego. Observa si reaparecen dos iconos de batería al salir.

## Medir un tirón en arcade

| Sistema | Juego | Núcleo de referencia |
|---|---|---|
| CPS1 | Three Wonders · `3wonders` | `fbalpha2012_cps1_libretro.so` |
| Neo Geo | Metal Slug 5 · `mslug5` | `fbalpha2012_neogeo_libretro.so` |

Empieza con **Prioridad arcade → Normal**, sin contador de FPS ni porcentaje de CPU en pantalla. Elige un tramo que puedas repetir, por ejemplo el mismo minuto de la demostración inicial. Conserva la misma ROM, núcleo, filtro, aspecto, sonido y salto de fotogramas.

1. Juega al menos un minuto con **Registros → Apagados**. Si notas un tirón, pulsa **SELECT + START** enseguida. Apunta la media de FPS y el valor **Pico** en milisegundos.
2. Repite con **Registros → Rendimiento** si quieres un informe. Cierra el juego desde el menú de pausa. Espera al regreso al listado antes de apagar.
3. Para medir el efecto del contador, repite el tramo cambiando solo el indicador de FPS de PicoArch. Para probar la prioridad, apaga de nuevo el indicador y compara **Normal** y **Alta**. Esta opción cambia la prioridad del proceso en los casos compatibles y mantiene la frecuencia de CPU bajo control del sistema.
4. Si comparas con TreeFrogUI, conserva los mismos ajustes y la versión exacta del núcleo. Anota cualquier diferencia. El firmware de fábrica puede usar otro emulador.

La ventana reciente cubre hasta cinco segundos activos desde el inicio o la última reanudación. Si pausas demasiado pronto puede que aún no haya datos. **FPS** mide ciclos de emulación y **Pico** recoge el ciclo más lento de la ventana. Una media buena puede ocultar un parón. Estos valores por sí solos no miden el refresco del panel ni identifican la causa de una ralentización.

## Elegir cuánto registrar

[![Sistema con el nivel Rendimiento seleccionado](img/rendimiento.png)](img/rendimiento.png)

En **START → Sistema → Registros**, cambia el nivel y sal de Ajustes con **B**. Se aplicará al siguiente juego. Si necesitas analizar también el arranque, reinicia la consola.

| Nivel | Qué guarda TreeFrogLNR |
|---|---|
| **Apagados** · inicial | Omite el diagnóstico detallado. La lectura en pausa sigue disponible. Conserva los informes previos. |
| **Solo errores** | `cubegm/logs/lnr7-error.txt` registra el último proceso que devolvió un error si el lanzador recuperó el control. Un bloqueo total puede dejarlo vacío. |
| **Rendimiento** | Acumula las métricas compatibles en RAM y añade la sesión a `cubegm/logs/LNR7.TXT` al salir. |
| **Completo** | Añade trazas de arranque, menú y procesos. Úsalo solo para reproducir un fallo concreto. Puede afectar a la prueba e incluir rutas o nombres personales. |

Si el diario ya ocupa 2 MiB al abrirlo o tiene otra cabecera, se conserva y se intenta escribir `lnr7-*.txt` en la misma carpeta. El nombre D7 identifica el formato heredado. Las sesiones de menos de 15 segundos quedan marcadas como cortas.

**Apagados** mantiene tus partidas, estados, tarjetas de memoria virtuales, configuraciones, capturas e historial. Los emuladores pueden seguir leyendo datos del juego y guardando partidas. Si compartes un registro, revisa los nombres de archivo y elimina datos privados. No adjuntes ROMs, BIOS ni la imagen de tu tarjeta.

## Plantilla para compartir resultados

Copia la tabla en tu informe y completa cada fila. Si un fallo se repite, explica el paso exacto que lo provoca.

| Dato | Tu prueba |
|---|---|
| Versión de TreeFrogLNR | v0.1.0-beta.4 |
| Consola, base y perfil | |
| Versión anterior y forma de actualización | |
| Juego, sistema y núcleo | |
| Escena y duración | |
| Prioridad, nivel de registro y contador visible | |
| Formato de pantalla, filtro y audio | |
| FPS recientes y Pico al pausar | |
| Tirones, sonido o controles | |
| Resultado al repetir cambiando una sola opción | |

## Qué sabemos al publicar

Las pruebas de software cubren imágenes, manuales, selección, lanzamiento, audio, proporciones, niveles de registro y composición del contador. QEMU permite comprobar estas rutas y capturar la interfaz. La velocidad de ejecución en el PC no estima la de la consola.

En pruebas anteriores con la SF3500 se observaron caídas de fluidez en escenas cargadas y diferencias al mostrar el contador. Queda por medir el resultado de esta beta en distintas unidades. La opción para desactivar la suspensión puede fallar en algunas instalaciones. Evita recuperar a la fuerza FBA Fast, FBA 3100 o Capcom de fábrica. En las pruebas hubo fallos de arranque y pérdida de controles.
