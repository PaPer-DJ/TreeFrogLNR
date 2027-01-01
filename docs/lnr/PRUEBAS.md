# Cómo probar TreeFrogLNR v1.0.0-rc.4

[Volver a la guía visual](../../README.md) · [Qué cambia en esta candidata](../../release-notes.md)

## Qué comprobar en la RC4

- Si tienes una tarjeta de fábrica, comprueba que el asistente solo proponga otra tarjeta para instalar. Verifica la revisión y que el paso de formateo nunca esté disponible en una actualización.
- Prueba la actualización en un duplicado. Revisa los cambios antes de confirmar. Comprueba los favoritos, las partidas y las BIOS. Los ajustes del menú se restablecen. Comprueba español, inglés y vuelta a español después de reiniciar, los iconos Default (Cosy) y Favoritos primero.
- Marca varios juegos consecutivos con Y. Al añadir una estrella, el siguiente juego de la lista original debe quedar seleccionado. Prueba también el último y desactiva la ordenación para comparar.
- Incluye un gamelist.xml en un sistema con títulos de arcade. Comprueba nombre, búsqueda, favoritos, carátula y arranque. Cambia un título y vuelve a entrar en la carpeta. Si el catálogo conserva la fecha y el tamaño y ves el nombre antiguo, reconstruye la caché en Biblioteca → Avanzado.
- Comprueba que una instalación limpia permite abrir la guía de bolsillo y los manuales con MuPDF.

## Antes de jugar

Como prueba de regresión revisa el sonido de Java ME y el primer arranque de Commodore 64. La actualización conserva tus archivos, así que para probar el arranque limpio usa una tarjeta nueva con la CLEAN-Base de tu revisión.

1. Abre el BIOS Manager de `02_INFO-TOOLS` en la tarjeta recién preparada. Debes ver 25 recursos reconocidos. La ausencia de `Roland_SC-55.sf2` es normal.
2. Prueba un juego Java con MIDI. Si quieres comparar los timbres, añade tu copia del banco de la RC2 desde el gestor y vuelve a iniciar el juego.
3. Prueba un programa de C64 en `roms/c64`. VICE puede volver a escribir `cubegm/bios/vice/vicerc-dump-C64`. Prueba también una segunda vez.
4. Si utilizas PSP, ECWolf o pico286, comprueba los textos, el inicio de una partida y una imagen de DOS que necesite el disco de FreeDOS.

Usa una tarjeta de pruebas en una SF3500. Conserva la original y guarda una copia de partidas, estados y ajustes. Anota el resultado del [detector](https://paper-dj.github.io/TreeFrogLNR/) y distingue la base de la microSD de la revisión física de la consola. Si indica SF3000 HD, detente. Estas descargas son para la SF3500.

- **CLEAN-Base para una tarjeta nueva**. Extrae el `.7z` de tu revisión en el PC con 7-Zip y copia el contenido de `01_MICROSD` a la raíz. Expulsa y vuelve a conectar la tarjeta. Abre `_02_VERIFICAR.html` en el PC y pulsa **Verificar la copia completa** sobre la unidad nueva antes de encender. Anota si aparece **La copia coincide con CLEAN-Base**. Corrige cualquier diferencia antes de probar el arranque.
- **Prueba manual sin original legible**. Si has confirmado que es una SF3500 y no queda copia utilizable, sigue el [orden Rev03 → Rev02 → Rev01](INSTALACION.md#si-el-pc-no-reconoce-la-tarjeta). Cambia solo si has comprobado la copia y el formato y la consola no arranca. Apágala y vuelve a empezar con la tarjeta de pruebas vacía. Anota en qué revisión funcionan la pantalla, los botones y el sonido.
- **Update para una instalación compatible**. [Extrae el ZIP de Update](INSTALACION.md#actualizar-sin-empezar-de-cero) en el PC. Comprueba los favoritos y una partida antes y después de combinar el contenido de `01_INSTALAR` con la raíz de un duplicado. No formatees. Si acabas de instalar CLEAN-Base de la RC4, omite este paso.
- **Herramientas**. Abre los dos PDF y los dos archivos HTML de `02_INFO-TOOLS` sin conexión. Comprueba que el detector lee la revisión esperada. Con un juego propio en la tarjeta, abre BIOS Manager, pulsa **Elegir microSD** y anota si la BIOS pendiente aparece con la prioridad y la ruta correctas. Repite el análisis tras añadir el archivo. Si pruebas la copia directa en Chrome o Edge de escritorio, comprueba que pide confirmación y respeta los destinos existentes. Indica el núcleo y la región.

Comprueba el logo de LNR, la portada Retrowave, **START → Sistema → Versión del menú** y un segundo arranque. La portada de Retrowave debe indicar **1.0 RC4** y la versión técnica debe ser `v1.0.0-rc.4`.

- Si aparece **REVISAR ARRANQUE**, comprueba el perfil y la copia de `cubegm/zhijack.sh`.
- Si aparece **REVISAR PICOARCH**, revisa `cubegm/picoarch` y `cubegm/picoarch_hi`. Los cuatro archivos de arranque y menú deben proceder del mismo paquete.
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

El ensayo de [test_pad10.c](../../tests/test_pad10.c) alimenta el filtro con ocho desfases de inicio y simula una lectura del juego cada 17 ms. Las cifras indican cuántas de esas ocho pulsaciones detectó cada modo. La opción Rápida consulta los botones con más frecuencia y conserva toques breves hasta que el núcleo los lee.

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

Si el diario ya ocupa 2 MiB al abrirlo o tiene otra cabecera, se conserva y se intenta escribir `lnr10-*.txt` en la misma carpeta. El nombre `LNR10.TXT` se conserva desde las pruebas D10. Las sesiones de menos de 15 segundos quedan marcadas como cortas.

**Apagados** mantiene tus partidas, estados, tarjetas de memoria virtuales, configuraciones, capturas e historial. Los emuladores pueden seguir leyendo datos del juego y guardando partidas. Si compartes un registro, revisa los nombres de archivo y elimina datos privados. No adjuntes ROMs, BIOS ni la imagen de tu tarjeta.

## Plantilla para compartir resultados

Copia la tabla en tu informe y completa cada fila. Si un fallo se repite, explica el paso exacto que lo provoca.

| Dato | Tu prueba |
|---|---|
| Versión de TreeFrogLNR | v1.0.0-rc.4 |
| Consola, base y perfil | |
| Vía de instalación y versión anterior | CLEAN-Base o Update |
| Detección o prueba manual y resultado de la verificación | |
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
