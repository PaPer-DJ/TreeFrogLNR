# Cómo probar TreeFrogLNR v1.0.0-rc.1

[Volver a la guía visual](../../README.md) · [Qué cambia en esta candidata](../../release-notes.md)

## Antes de jugar

Antes de probar el menú, indica la vía elegida y el resultado del detector. Conserva una copia de tus partidas.

- **System**. Prueba la revisión adecuada en una tarjeta nueva. Verifica el resultado con `_02_VERIFICAR.html` antes de arrancar. Comprueba que aparecen el logo de LNR y la versión 1.0 RC1, apaga y arranca de nuevo. Anota cualquier aviso de pantalla o botones.
- **Update**. Comprueba una instalación compatible, sus favoritos y una partida de prueba antes y después de copiar el contenido de `01_INSTALAR`.
- **Herramientas**. Comprueba que el detector indica la misma revisión tras la instalación y que BIOS Manager muestra la ruta correcta para un juego de prueba. Repite la comprobación con el archivo propio ya colocado y anota el núcleo y la región.

Usa una tarjeta de pruebas en una SF3500. Conserva tu tarjeta anterior. En Retrowave comprueba **1.0 RC1** y **START → Sistema → Versión del menú**. Anota el resultado del [detector](https://paper-dj.github.io/TreeFrogLNR/) y distingue la base de la microSD de la revisión física de la consola.

- Si aparece **REVISAR ARRANQUE**, comprueba el perfil y la copia de `cubegm/zhijack.sh`.
- Si aparece **REVISAR PICOARCH**, revisa `cubegm/picoarch` y `cubegm/picoarch_hi`. Los cuatro archivos de arranque y menú deben proceder del mismo ZIP.
- Si aparece **SIN REGISTRO**, comprueba el espacio libre, los permisos de escritura y si hay un diario anterior que debas archivar. No borres los registros antes de guardarlos en el PC.

## Una prueba corta del menú

1. Cambia de lista a iconos con **Y** y vuelve a pulsar **Y**. Debes regresar al mismo sistema. Prueba también **START → Biblioteca → Vista de sistemas**.
2. En un juego que tenga las tres imágenes, cambia entre Cajas, Capturas y Logos. Comprueba la espera de 250 ms con una imagen nueva y vuelve a las anteriores sin detenerte. Prueba otro juego con solo `.res`.
3. Marca un título con **Y**. Activa **Favoritos primero** en Biblioteca. Revisa el orden y vuelve a desactivarlo.
4. Activa **Volver a la lista**. Abre un juego de la mitad del listado y sal con **SELECT + START → Salir** en PicoArch. Revisa el juego seleccionado y el desplazamiento del listado.
5. Con un PDF propio en `media/manuals`, pulsa **SELECT → Consultar manual → A**. Comprueba los controles al regresar.
6. Si usas auriculares, prueba los modos Mono y Estéreo. Cambia la proporción y vuelve a abrir el juego. Observa si reaparecen dos iconos de batería al salir.
7. En **Biblioteca → Ordenar sistemas**, mueve una entrada con (A) y la cruceta, suéltala y pulsa START. Reinicia y comprueba su posición. Prueba también (B) para cancelar y (X) para recuperar el orden automático.
8. En **Partidas → Reloj emulado**, prueba 5 s, 10 s y 0 s, guarda y reinicia. Comprueba también un valor antiguo de varios minutos. El avance se añade a la última hora guardada una vez por arranque.
9. Prueba un título de PicoArch con un formato guardado en un `.cfg`. Elige 16:9 en Partidas, cierra y vuelve a abrir el título. Repite con 4:3 y Núcleo. En PS1 selecciona explícitamente PCSX ReARMed para esta prueba.

## Sondeo de botones

El ensayo de [test_pad10.c](../../tests/test_pad10.c) alimenta el filtro con ocho desfases de inicio y simula una lectura del juego cada 17 ms. Las cifras indican cuántas de esas ocho pulsaciones detectó cada modo. El cambio combina una consulta más frecuente y la conservación de toques breves para el núcleo.

| Duración simulada | Clásica (Stock) | Rápida (LNR) |
|---|---:|---:|
| 4 u 8 ms | 0/8 | 0/8 |
| 12 o 16 ms | 0/8 | 8/8 |
| 20 ms | 4/8 | 8/8 |
| 24, 28 o 32 ms | 8/8 | 8/8 |

En una SF3500, al jugar con la D10 se dejaron de percibir pérdidas de pulsaciones. Es una observación durante el juego. La tabla describe una simulación y el intervalo de sondeo por software. El filtrado todavía rechaza pulsos muy cortos. Para comparar en tu unidad, deja Turbo LNR igual, alterna **Velocidad Sondeo** y repite disparos, diagonales, cambios rápidos de dirección y pausas.

## Medir un tirón en arcade

| Sistema | Juego | Núcleo de referencia |
|---|---|---|
| CPS1 | Three Wonders · `3wonders` | `fbalpha2012_cps1_libretro.so` |
| Neo Geo | Metal Slug 5 · `mslug5` | `fbalpha2012_neogeo_libretro.so` |

Empieza con **Turbo LNR activado** y **Rápida (LNR)**, sin contador de FPS ni porcentaje de CPU en pantalla. Elige un tramo jugable con varios enemigos en pantalla. Conserva la misma ROM, núcleo, filtro, aspecto, sonido y salto de fotogramas.

1. Juega de 30 a 60 segundos con **Registros → Apagados**. Si notas un tirón, pulsa **SELECT + START** enseguida. Apunta la media de FPS y el valor **Pico** en milisegundos.
2. Repite con **Registros → Rendimiento** si quieres un informe. Cierra el juego desde el menú de pausa. Espera al regreso al listado antes de apagar.
3. Para medir el efecto del contador, repite el tramo cambiando solo el indicador de FPS de PicoArch. Después, apágalo y compara Turbo LNR activado y desactivado sin cambiar el sondeo. Repite cada tramo varias veces.
4. Si comparas con TreeFrogUI, conserva los mismos ajustes y la versión exacta del núcleo. Anota cualquier diferencia. El firmware de fábrica puede usar otro emulador.

La ventana reciente cubre hasta cinco segundos activos desde el inicio o la última reanudación. Si pausas demasiado pronto puede que aún no haya datos. **FPS** mide ciclos de emulación y **Pico** recoge el ciclo más lento de la ventana. Una media buena puede ocultar un parón. Estos valores por sí solos no miden el refresco del panel ni identifican la causa de una ralentización.

## Elegir cuánto registrar

[![Sistema con el nivel Rendimiento seleccionado](img/rendimiento.png)](img/rendimiento.png)

En **START → Sistema → Registros**, cambia el nivel y sal de Ajustes con **B**. Se aplicará al siguiente juego. Si necesitas analizar también el arranque, reinicia la consola.

| Nivel | Qué guarda TreeFrogLNR |
|---|---|
| **Apagados** · inicial | Omite el diagnóstico detallado. La lectura en pausa sigue disponible. Conserva los informes previos. |
| **Solo errores** | `cubegm/logs/lnr10-error.txt` registra el último proceso que devolvió un error si el lanzador recuperó el control. Un bloqueo total puede dejarlo vacío. |
| **Rendimiento** | Acumula las métricas compatibles en RAM y añade la sesión a `cubegm/logs/LNR10.TXT` al salir. |
| **Completo** | Añade trazas de arranque, menú y procesos. Úsalo solo para reproducir un fallo concreto. Puede afectar a la prueba e incluir rutas o nombres personales. |

Si el diario ya ocupa 2 MiB al abrirlo o tiene otra cabecera, se conserva y se intenta escribir `lnr10-*.txt` en la misma carpeta. D10 identifica el formato de los registros de esta candidata. Las sesiones de menos de 15 segundos quedan marcadas como cortas.

**Apagados** mantiene tus partidas, estados, tarjetas de memoria virtuales, configuraciones, capturas e historial. Los emuladores pueden seguir leyendo datos del juego y guardando partidas. Si compartes un registro, revisa los nombres de archivo y elimina datos privados. No adjuntes ROMs, BIOS ni la imagen de tu tarjeta.

## Plantilla para compartir resultados

Copia la tabla en tu informe y completa cada fila. Si un fallo se repite, explica el paso exacto que lo provoca.

| Dato | Tu prueba |
|---|---|
| Versión de TreeFrogLNR | v1.0.0-rc.1 |
| Consola, base y perfil | |
| Versión anterior y forma de actualización | |
| Juego, sistema y núcleo | |
| Escena y duración | |
| Turbo LNR, sondeo, nivel de registro y contador visible | |
| Formato de pantalla, filtro y audio | |
| FPS recientes y Pico al pausar | |
| Tirones, sonido o controles | |
| Resultado al repetir cambiando una sola opción | |

## Qué sabemos al publicar

Las pruebas de software cubren imágenes, manuales, selección, lanzamiento, audio, proporciones, niveles de registro y composición del contador. QEMU permite comprobar estas rutas y capturar la interfaz. La velocidad de ejecución en el PC no estima la de la consola.

En la SF3500, las pruebas D8 a D10 apuntan a una mejor continuidad del sonido en CPS1 y Neo Geo. El contador visible puede afectar al resultado. Quedan ralentizaciones en juegos exigentes de 32X y problemas de velocidad en CPS3. PCSX4ALL y PCSX ReARMed pueden diferir en resolución y sonido.

Una prueba con configuraciones simuladas reprodujo en D10 el cambio involuntario de 16:9 a Núcleo y la pérdida de Mono. La beta.5 pasó las 12 combinaciones de tres formas de registro de opciones de Libretro y cuatro casos de configuración. Se probaron ambos ejecutables de PicoArch. Estas comprobaciones no miden el refresco real de la pantalla.

Queda por medir el resultado de esta candidata en distintas unidades. La opción para desactivar la suspensión puede fallar en algunas instalaciones. Evita recuperar a la fuerza FBA Fast, FBA 3100 o Capcom de fábrica. En las pruebas hubo fallos de arranque y pérdida de controles.
