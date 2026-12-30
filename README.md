# TreeFrogLNR · LaNaveRETRO para SF3500

**1.0 RC1 · Versión candidata en pruebas** · [Descargas](#descargas) · [Instalación](#instalación) · [Novedades](release-notes.md) · [Plan de pruebas](docs/lnr/PRUEBAS.md)

**[Identificar mi microSD](https://paper-dj.github.io/TreeFrogLNR/)** · **[Comprobar mis BIOS](https://paper-dj.github.io/TreeFrogLNR/bios/)**

| Al encender la SF3500 | Al elegir un juego |
|:---:|:---:|
| [![Inicio Retrowave con Juegos, Favoritos, Recientes y Apps](docs/lnr/img/inicio.png)](docs/lnr/img/inicio.png) | [![Lista de juegos con carátula de Neon Rally a la derecha](docs/lnr/img/cajas.png)](docs/lnr/img/cajas.png) |

## Descargas

**Empieza por el [detector de microSD](https://paper-dj.github.io/TreeFrogLNR/) si no sabes qué versión tienes.** Selecciona la tarjeta que ya arranca en tu consola. Rev01, Rev02 y Rev03 identifican el software de partida. Varias placas pueden usar la misma base. La SF3000 HD queda fuera de esta edición.

| Si tienes… | Descarga para la SF3500 |
|---|---|
| Tarjeta nueva y base estándar | [System · Rev01 · ZIP](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr/dist/TreeFrogLNR-System-SF3500-Rev01-v1.0.0-rc.1.zip) |
| Tarjeta nueva y base v1.1 | [System · Rev02 · ZIP](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr/dist/TreeFrogLNR-System-SF3500-Rev02-v1.0.0-rc.1.zip) |
| Tarjeta nueva y base v1.1 b | [System · Rev03 · ZIP](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr/dist/TreeFrogLNR-System-SF3500-Rev03-v1.0.0-rc.1.zip) |
| TreeFrogLNR o TreeFrogUI v2.0.0_g funcionando con perfil SF3500 sobre esa base | [Update · Las tres revisiones · ZIP](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr/dist/TreeFrogLNR-Update-SF3500-v1.0.0-rc.1.zip) |

**Elige un único ZIP.** System prepara una tarjeta nueva en el ordenador a partir de tus archivos de fábrica y de TreeFrogUI. Update conserva la instalación compatible que ya tienes. Ambos llevan el mismo menú, el lanzador y PicoArch. [Comprobar SHA-256](dist/SHA256SUMS.txt) · [Todas las versiones](https://github.com/PaPer-DJ/TreeFrogLNR/releases)

> [!WARNING]
> Guarda tu tarjeta original y una copia de partidas, estados y ajustes. System incluye tarjetas de memoria virtuales de PS1 vacías. Usa una microSD nueva para evitar sobrescribir las tuyas. Si el detector indica una mezcla de revisiones, detente y revisa el informe.

## ¿Por qué me metí en este fregado?

Cuando termino una partida de *Three Wonders*, lo más normal es que quiera probar otro juego de CPS1. Y ahí estaba yo, volviendo a entrar en Juegos, buscando el sistema otra vez y recorriendo la lista hasta llegar al punto en el que acababa de estar.

Esa fue una de las cosas que quise cambiar. Otra era abrir una colección que ya tenía preparada para EmulationStation y poder aprovechar sus carátulas, capturas y logos tal y como los tenía ordenados en la microSD.

[TreeFrogUI](https://github.com/tzubertowski/TreeFrogUI) ya hacía posible muchísimo en una consola tan barata. Lo que a mí me costaba era encontrar los ajustes y saber qué cambiaba cada uno. Como en [N64ever-LNR](https://github.com/PaPer-DJ/N64FlashcartMenu-N64ever-LNR), he querido cuidar hasta el tamaño de las letras y las pistas que aparecen junto a los botones. Si al encenderla sabéis dónde ir sin leeros una guía, vamos por buen camino.

Y hay un límite claro. **Si un menú más bonito hace que un juego vaya peor, toca volver al código.** Por eso hemos dedicado buena parte del desarrollo a mirar qué ocurre mientras jugamos y a poder medir los tirones sin llevar un contador encima de la partida.

— **PaPer DJ · LaNaveRETRO**

## Una pulsación breve puede caer entre dos lecturas

| Rápida (LNR) · 4 ms | Clásica (Stock) · 8 ms |
|:---:|:---:|
| [![Rápida (LNR) · 4 ms](docs/lnr/img/sondeo.png)](docs/lnr/img/sondeo.png) | [![Clásica (Stock) · 8 ms](docs/lnr/img/sondeo-clasico.png)](docs/lnr/img/sondeo-clasico.png) |

Al jugar a *Three Wonders* y *Metal Slug 5* notábamos que algún disparo o cambio de dirección se perdía. En la prueba D10 en una SF3500 dejamos de percibir ese problema. **START → Partidas → Velocidad Sondeo** permite comparar ambos modos.

- **Rápida (LNR)** es la opción inicial. PicoArch consulta la cruceta y los botones de juego cada 4 ms y conserva pulsaciones breves hasta que las lea el núcleo. Las combinaciones de sistema mantienen su tratamiento clásico.
- **Clásica (Stock)** usa el intervalo de 8 ms de TreeFrogUI. «Stock» se refiere aquí a la lectura anterior de PicoArch.

Estos intervalos indican cada cuánto consulta el programa los controles. La respuesta final depende también del hardware, del juego y de cuándo dibuja el siguiente fotograma. [Resultados de los ensayos de pulsaciones](docs/lnr/PRUEBAS.md#sondeo-de-botones).

## Un paseo por la consola

Las capturas se pueden ampliar. Proceden del menú ejecutado en QEMU con el perfil SF3500 a **854 × 480**. La imagen de arranque es la que se copia a la tarjeta. *Neon Rally* y sus tres ilustraciones son ejemplos ficticios para enseñar la galería. El inicio, Partidas, Registros, el reloj, Biblioteca y los selectores de orden y núcleos se han capturado en la beta.5. Las vistas de la colección y el resto de ejemplos se conservan de la beta.4. La batería y la colección son datos de prueba.

### De la pantalla de arranque al menú

| Arranque de LaNaveRETRO | Retrowave y Atkinson Hyperlegible |
|:---:|:---:|
| [![Imagen de arranque SF3500 Retro Gaming en neón](docs/lnr/img/arranque.png)](docs/lnr/img/arranque.png) | [![Apariencia, tema Retrowave y tamaño de letra](docs/lnr/img/apariencia.png)](docs/lnr/img/apariencia.png) |

Pulsa **START** en la portada. A la izquierda tienes **Biblioteca, Apariencia, Pantalla y sonido, Partidas, Controles y Sistema**. A la derecha ves las opciones y, debajo, una pista sobre la que tienes seleccionada. Entra con **A**, cambia valores con la cruceta y vuelve con **B**. Para recuperar este aspecto en una instalación personalizada, elige **Apariencia → Tema → Retrowave-LNR**.

### ¿Lista o iconos?

| Lista con vista previa | Cuadrícula de sistemas |
|:---:|:---:|
| [![Lista con el icono grande de la recreativa de CPS1](docs/lnr/img/sistemas-lista.png)](docs/lnr/img/sistemas-lista.png) | [![Los mismos sistemas en cuadrícula con CPS1 seleccionado](docs/lnr/img/sistemas-iconos.png)](docs/lnr/img/sistemas-iconos.png) |

Pulsa **Y** o **L2** en Sistemas para pasar de una vista a otra. El sistema seleccionado se mantiene. También puedes hacerlo desde **START → Biblioteca → Vista de sistemas**. Dentro de la lista de juegos, **Y** sirve para marcar o quitar favoritos.

### Pon tus sistemas en orden

| Mover un sistema con la cruceta | Alternativas para PlayStation |
|:---:|:---:|
| [![Mover un sistema con la cruceta](docs/lnr/img/ordenar.png)](docs/lnr/img/ordenar.png) | [![Alternativas para PlayStation](docs/lnr/img/nucleos.png)](docs/lnr/img/nucleos.png) |

En **START → Biblioteca → Ordenar sistemas**, pulsa **A** para coger un sistema, muévelo con la cruceta y vuelve a pulsar **A** para soltarlo. **START** guarda, **B** cancela y **X** recupera el orden automático por familias. En ese orden, los arcade aparecen primero y PlayStation y PSP quedan al final.

Con **SELECT** sobre un juego aparecen primero los núcleos sugeridos para ese sistema. Los demás siguen disponibles al final de la lista. En PlayStation, **Por defecto** abre PCSX4ALL. Para comparar, baja una posición hasta **PCSX ReARMed (Libretro)** si está instalado. Se han retirado del selector las alternativas FBA de fábrica que probamos sin ventaja.

### Aprovecha tus carátulas de EmulationStation

| Cajas | Capturas | Logos |
|:---:|:---:|:---:|
| [![Vista de caja de Neon Rally](docs/lnr/img/cajas.png)](docs/lnr/img/cajas.png) | [![Vista de captura con una carrera al atardecer](docs/lnr/img/capturas.png)](docs/lnr/img/capturas.png) | [![Logotipo transparente de Neon Rally](docs/lnr/img/logos.png)](docs/lnr/img/logos.png) |
| `media/boxes` | `media/images` | `media/wheels` |

En **START → Biblioteca → Imágenes de juego** elige la vista que prefieras. Si ya tienes una colección con esta estructura, puedes reutilizar las imágenes directamente. Se busca por carpeta y nombre de archivo. El menú no necesita leer `gamelist.xml` ni conectarse a Internet.

Por ejemplo, para **BC Racers (USA)** conserva los espacios y la región. Cambia la extensión del archivo al guardar cada imagen o manual.

| Contenido | Ruta en la microSD |
|---|---|
| Juego | `roms/32x/BC Racers (USA).zip` |
| Caja | `roms/32x/media/boxes/BC Racers (USA).png` |
| Captura | `roms/32x/media/images/BC Racers (USA).png` |
| Logo | `roms/32x/media/wheels/BC Racers (USA).png` |
| Manual | `roms/32x/media/manuals/BC Racers (USA).pdf` |

Si falta la imagen elegida, se consultan `.res` y las rutas clásicas. También puedes elegir **Clásico** o **Sin imagen**. Al desplazarte, la selección responde al momento. Si la imagen aún no está en memoria, la espera baja de **500 a 250 ms**. En la lista de la SF3500, el menú aprovecha las pausas para preparar hasta **10 imágenes hacia donde avanzas y 5 en sentido contrario**. Muestra inmediatamente las que ya tiene, con un límite de **2 MiB** y una opción interna de menor tamaño si falta memoria. Al invertir la marcha, cambia el orden de precarga. La carátula aprovecha hasta 348 × 330 píxeles sin deformarse ni repetir el nombre del juego.

### El juego que quieres, donde lo dejaste

| Volver a la lista | Favoritos primero |
|:---:|:---:|
| [![Biblioteca, ajuste Volver a la lista activado](docs/lnr/img/regreso.png)](docs/lnr/img/regreso.png) | [![Biblioteca, ajuste Favoritos primero activado](docs/lnr/img/favoritos.png)](docs/lnr/img/favoritos.png) |

**Volver a la lista** viene activado. Sal de la partida desde el menú de pausa y volverás a tener seleccionado el juego que acabas de cerrar. **Favoritos primero** es opcional. Actívalo en Biblioteca y los títulos con estrella subirán al principio de cada lista. Puedes seguir usando la sección Favoritos de la portada.

### Un manual a un botón de distancia

| Biblioteca | Opciones del juego |
|:---:|:---:|
| [![Selector del tipo de imagen y ayuda con la ruta de las cajas](docs/lnr/img/biblioteca.png)](docs/lnr/img/biblioteca.png) | [![Opción Consultar manual encima de la selección de núcleo](docs/lnr/img/manuales.png)](docs/lnr/img/manuales.png) |

Selecciona el juego y pulsa **SELECT → Consultar manual → A**. La opción aparece si el menú encuentra el PDF y el lector MuPDF. La búsqueda se hace al abrir las opciones. Desde **Apps** también puedes abrir la [guía de bolsillo incluida](assets/lnr/TreeFrogLNR-Guia.pdf) o escuchar música con Rockbox si tu instalación tiene el reproductor.

### El altavoz, los auriculares y la pantalla

| Audio del juego | Formato de pantalla |
|:---:|:---:|
| [![Audio del juego en estéreo](docs/lnr/img/audio.png)](docs/lnr/img/audio.png) | [![Formato definido por el núcleo](docs/lnr/img/pantalla.png)](docs/lnr/img/pantalla.png) |

En **Partidas → Audio del juego** elige **Mono** para mezclar los dos canales en el altavoz o **Estéreo** para auriculares. El cambio es manual. En **Formato de pantalla**, **Núcleo** respeta la proporción indicada por el emulador. **4:3** y **[16:9](docs/lnr/img/formato.png)** la fuerzan. **Núcleo es el valor inicial**. En versiones anteriores una configuración del juego o del núcleo podía imponerse al arrancar. Desde la beta.5, el lanzador vuelve a aplicar el formato y el audio de LNR tras cargar esas configuraciones en PicoArch. Cierra y abre el juego para probarlo. Conserva tus archivos `.cfg`. Los márgenes que dibuja el propio juego pueden seguir visibles. Los emuladores independientes como PCSX4ALL usan sus propios ajustes.

La reanudación rápida y el autoguardado con carga automática vienen apagados en una configuración nueva. Si actualizas, se respetan tus preferencias.

### Turbo LNR y reloj

| Sincronización adaptativa | Avance al reiniciar |
|:---:|:---:|
| [![Sincronización adaptativa](docs/lnr/img/turbo.png)](docs/lnr/img/turbo.png) | [![Avance al reiniciar](docs/lnr/img/reloj.png)](docs/lnr/img/reloj.png) |

**Turbo LNR** está activado de inicio en los juegos compatibles de PicoArch. Adapta la espera y la sincronización del audio. La SF3500 puede sonar más fluida aunque el contador baje de 60 FPS. El ajuste es independiente de Velocidad Sondeo. Para comparar, elige el mismo tramo con enemigos, desactiva el contador y cambia una sola opción cada vez. CPS3 y escenas complejas de 32X siguen siendo exigentes.

En **START → Partidas**, baja una fila más después de Velocidad Sondeo para abrir **Reloj emulado → Avance al reiniciar**. Cada pulsación de la cruceta cambia **5 segundos**. Mantén **X** para minutos o **Y** para horas. Al arrancar, se suma el valor a la última hora guardada. El ajuste inicial es **5 s** y **0 s** lo desactiva. Si tenías el antiguo valor predeterminado de 0 minutos, verás 5 s tras actualizar. Los valores antiguos positivos en minutos se convierten a segundos. La consola desconoce cuánto tiempo estuvo apagada.

### Batería y rendimiento

| Indicador LNR | Registros al jugar |
|:---:|:---:|
| [![Batería LNR, lectura cada minuto](docs/lnr/img/bateria.png)](docs/lnr/img/bateria.png) | [![Sistema con registros apagados y versión beta.5](docs/lnr/img/registros.png)](docs/lnr/img/registros.png) |

En **Pantalla y sonido** puedes conservar el icono original o elegir LNR con porcentaje estimado y color opcional. La lectura del indicador LNR se actualiza como máximo una vez por minuto en la SF3500. Con **Color por nivel**, pasa a rojo al llegar al **38 %** mientras se descarga. Si se enciende el aviso, guarda la partida y carga la consola. La autonomía restante depende de la batería y del juego.

**Los registros de LNR están apagados por defecto.** Si notas un tirón en CPS1 o Neo Geo con los núcleos compatibles, pulsa **SELECT + START**. El menú de pausa muestra la media de FPS emulados y el tiempo del ciclo más lento de los últimos segundos. El contador visible todavía puede influir. [Cómo comparar dos partidas sin perder los guardados](docs/lnr/PRUEBAS.md).

## Instalación

### System · Empezar desde cero

1. Abre el [detector](https://paper-dj.github.io/TreeFrogLNR/) en Chrome o Edge de escritorio. Selecciona la raíz de tu microSD y descarga la revisión que te indica. Conserva la original y guarda tus partidas en el PC.
2. Extrae el ZIP de **System** en el ordenador y abre **`01_PREPARAR.html`**. El asistente necesita una copia de fábrica limpia de tu revisión **extraída en una carpeta** y el [ZIP completo de TreeFrogUI v2.0.0_g](https://github.com/tzubertowski/TreeFrogUI/releases/tag/v2.0.0_g) **sin extraer**. El detector conserva los enlaces de referencia en *Opcional*. Utiliza únicamente archivos que tengas derecho a usar.
3. Pulsa **Crear mi ZIP para la SF3500**. El navegador comprueba las fuentes y crea el ZIP en tu PC, sin subir tus archivos. Guarda espacio para el ZIP generado y su extracción. La instalación resultante ya incluye el perfil de arranque, el menú LNR, Rockbox, MuPDF y la guía de bolsillo.
4. Retira la tarjeta original. Prepara una microSD nueva de marca reconocida en **FAT32 con clústeres de 32 KiB**. Comprueba la unidad antes de formatear porque se borrará todo su contenido. Extrae el ZIP generado y copia **el contenido de `01_MICROSD`** a la raíz, incluidas las carpetas vacías y los ficheros ocultos. Debes ver `MD`, `cubegm`, `frogui`, `roms`, `rootfs`, `autorun.ico` y `autorun.inf`.
5. Antes del primer arranque, abre **`_02_VERIFICAR.html`** desde el ordenador y comprueba la copia. Expulsa la tarjeta con seguridad e introdúcela en la consola apagada. Comprueba **1.0 RC1**, los botones y el sonido. System ya incorpora la actualización.

### Update · Actualizar una tarjeta compatible

1. Apaga la consola y guarda una copia completa de la microSD en el PC. Usa una copia de prueba si puedes.
2. Extrae el ZIP de **Update**. Combina **solo el contenido de `01_INSTALAR`** con la raíz de la tarjeta y acepta los reemplazos de `cubegm`, `frogui` y `roms`. Mantén las demás carpetas y tus partidas. No renombres el archivo a `update.zip`.
3. Expulsa la tarjeta y comprueba **START → Sistema → Versión del menú**. Si algo falla, conserva las partidas nuevas y restaura la copia completa. [Instrucciones de actualización](docs/lnr/LEEME.txt).

### BIOS y juegos

Cuando la consola arranque, añade tus propios juegos en `roms/<sistema>`. Abre [BIOS Manager](https://paper-dj.github.io/TreeFrogLNR/bios/) y elige la raíz de la tarjeta. Verás qué necesita cada sistema detectado, las alternativas y las rutas de destino. Puedes exportar una lista de pendientes o preparar un ZIP con tus propios archivos. El resultado depende del núcleo, el juego y la región. El gestor ofrece referencias de documentación y proveedores, sin descargar firmware.

El detector y BIOS Manager funcionan también desde **`02_INFO-TOOLS`** en el PC. Los ZIP públicos se distribuyen sin el firmware de fábrica, colecciones de juegos ni packs de BIOS.

### Dónde se desarrolla cada parte

[TreeFrogLNR-UI](https://github.com/PaPer-DJ/TreeFrogLNR-UI) contiene el código del menú, las vistas, la biblioteca y los controles de la interfaz. Aquí integramos ese menú con PicoArch y el lanzador, mantenemos las herramientas y publicamos **System y Update**. Para instalar o actualizar basta con esta página. Los archivos *Source code* de GitHub son para desarrollo.

## Versiones y pruebas

| Versión | Qué se incorporó |
|---|---|
| **[1.0 RC1](release-notes.md)** | Tres instaladores System, Update, detector por revisión, BIOS Manager y verificación de la copia en el PC. |
| **[v0.1.0-beta.5](https://github.com/PaPer-DJ/TreeFrogLNR/releases/tag/lnr-v0.1.0-beta.5)** | Sondeo rápido, Turbo LNR, precarga, orden de sistemas y núcleos, aviso al 38 %, formato de pantalla y reloj en segundos. |
| **[v0.1.0-beta.4](https://github.com/PaPer-DJ/TreeFrogLNR/releases/tag/lnr-v0.1.0-beta.4)** | Primera beta pública. Integra los ensayos hasta D7, vuelta a la lista, favoritos primero, batería, rendimiento y registros. |
| v0.1.0-beta.3 | Vistas de sistemas, manuales, carátulas más grandes, audio, formato y arranque LNR. |
| v0.1.0-beta.2 | Retrowave, Atkinson Hyperlegible y galerías por sistema. |
| v0.1.0-beta.1 | Primera compilación de LaNaveRETRO probada en una SF3500. |

La consola muestra **1.0 RC1**. La versión técnica es `v1.0.0-rc.1`. Si hace falta otra candidata, será `v1.0.0-rc.2`. Reservamos `v1.0.0` para la estable tras probarla en consola. Después usaremos `v1.0.1` para correcciones y `v1.1.0` para nuevas funciones. Las etiquetas empiezan por `lnr-` para distinguirlas de las heredadas. Si compartís una prueba, indicad la versión completa, la base, el juego y el núcleo. [Plantilla de prueba y limitaciones conocidas](docs/lnr/PRUEBAS.md) · [Compilar desde el código fuente](docs/lnr/COMPILAR.md).

## De dónde viene TreeFrogLNR

Gracias a **Tomasz Zubertowski, Desoxyn, Q_ta**, neonloop y a quienes mantienen [TreeFrogUI](https://github.com/tzubertowski/TreeFrogUI), [FrogUI](https://github.com/tzubertowski/FrogUI) y [PicoArch](https://github.com/tzubertowski/TreeFrogUI_picoarch). Esta adaptación de LaNaveRETRO cambia la interfaz, el lanzador y la integración de PicoArch. Los emuladores conservan la autoría de sus proyectos. Las capturas muestran iconos de **Pixel by Jeltron**.

[Repositorio del menú](https://github.com/PaPer-DJ/TreeFrogLNR-UI) · [Documentación original de TreeFrogUI](README-TreeFrogUI.md) · [Colaboradores y créditos originales](README-TreeFrogUI.md#contributors) · [Licencias](LICENSE.md) · [Atkinson Hyperlegible](sdcard/frogui/fonts/Atkinson-LICENSE.txt)

La interfaz mantiene la licencia [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es). Cada componente conserva su propia licencia.
