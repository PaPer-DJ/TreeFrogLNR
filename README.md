![TreeFrogLNR, el menú de LaNaveRETRO para la SF3500](docs/lnr/img/TreeFrogLNR.webp)

<p align="center">
  <strong>LaNaveRETRO · SF3500</strong> &nbsp; · &nbsp; <a href="https://github.com/PaPer-DJ/TreeFrogLNR/releases/tag/lnr-v1.0.0-rc.1">1.0 RC1 · Versión en pruebas</a> &nbsp; · &nbsp; <a href="#por-qué-me-metí-en-este-fregado">Por qué hice este menú</a> &nbsp; · &nbsp; <a href="#un-paseo-por-la-consola">Manual ilustrado</a> &nbsp; · &nbsp; <a href="docs/lnr/TreeFrogLNR-Inicio.pdf">Guía rápida en PDF</a> &nbsp; · &nbsp; <a href="docs/lnr/TreeFrogLNR-Manual.pdf">Manual completo en PDF</a>
</p>

**¿Hasta dónde se puede exprimir una consola tan barata como la SF3500?** Para averiguarlo me puse a modificar [TreeFrogUI](https://github.com/tzubertowski/TreeFrogUI). El resultado es **TreeFrogLNR**, mi versión del menú y del sistema de juego para esta consola. Empecé intentando quitar los tirones de las recreativas y he acabado rehaciendo los menús de arriba abajo. Ahora, mientras buscáis un juego, la consola ya está preparando las carátulas de los siguientes.

> [!IMPORTANT]
> **¿Acabáis de sacar la consola de la caja?** Hay **tres bases de arranque para la SF3500** y basta con descargar **un solo ZIP**. Si conserváis la tarjeta de serie, el detector os dirá cuál os corresponde. Si está estropeada, también podéis hacer la prueba a mano. Usad siempre **una microSD nueva**.
>
> **[Empezad aquí paso a paso](docs/lnr/INSTALACION.md)** · [El PC no reconoce mi tarjeta](#si-el-pc-no-reconoce-la-tarjeta) · [Ya tengo TreeFrogLNR y quiero actualizar](#actualizar-sin-empezar-de-cero)

**[Identificar mi microSD](https://paper-dj.github.io/TreeFrogLNR/)** · [Descargas](#descargas) · [Comprobar mis BIOS](https://paper-dj.github.io/TreeFrogLNR/bios/) · [Pruebas de rendimiento](docs/lnr/PRUEBAS.md#medir-un-tirón-en-arcade)

| El menú de LaNaveRETRO | Así se ve vuestra colección |
|:---:|:---:|
| [![Inicio Retrowave con Juegos, Favoritos, Recientes y Apps](docs/lnr/img/inicio.png)](docs/lnr/img/inicio.png) | [![Lista de juegos con la caja de Neon Rally a la derecha](docs/lnr/img/cajas.png)](docs/lnr/img/cajas.png) |

## Instalación

Podéis tener dos SF3500 idénticas por fuera, pasar la tarjeta de una a otra y que la segunda se quede con la pantalla negra. ¿El motivo? No todas arrancan con los mismos archivos. A ese conjunto de archivos lo llamamos **base**. Si la vuestra arranca con la Rev01, quedaos con la Rev01. Cambiar a la Rev03 no os va a dar más velocidad.

> [!WARNING]
> **La microSD que viene de serie es MUY mala.** En la comunidad de LaNaveRETRO hemos visto tarjetas que no han durado ni dos encendidos y otras que ya venían corruptas. Si Windows os pide formatear o reparar la original, **cancelad**. Guardadla como respaldo. Haced toda la instalación en **una microSD nueva de marca reconocida**.

### 1. Averiguad qué SF3500 os ha tocado

Para que no tengáis que buscar archivos ni comparar versiones a mano, he preparado el **[Detector de microSD de LaNaveRETRO](https://paper-dj.github.io/TreeFrogLNR/)**. Se abre en el navegador y analiza la tarjeta en vuestro PC.

1. Apagad la consola, sacad la microSD que venía con ella y pinchadla en el ordenador con un lector de tarjetas.
2. Abrid el detector en Chrome o Edge, pulsad **Seleccionar microSD** y elegid la unidad. En cuanto veáis `cubegm` y `rootfs`, pulsad **Seleccionar carpeta** sin entrar en ninguna de las dos.
3. Si aparece **Coincidencia**, apuntad la revisión que os recomienda. Si pone **SF3500 v1.1 b**, por ejemplo, os corresponde **Rev03**. Copiad todo lo que podáis al PC, incluidas las partidas y las carpetas ocultas. Expulsad la original y guardadla.

El detector reconoce el software de la tarjeta. La pista más fiable es una tarjeta que ya os haya arrancado en esa consola. También podéis analizar una copia guardada en el ordenador.

> [!CAUTION]
> **Ojo, que hemos encontrado una cuarta variante.** En la comunidad LNR han aparecido algunas unidades vendidas como SF3500 que en realidad son **SF3000 HD**. Si el detector indica SF3000 HD, **parad aquí**. Necesita otro arranque y de momento queda fuera de las tres bases. [Qué hacer si os sale SF3000 HD](docs/lnr/INSTALACION.md#1-averiguad-qué-sf3500-os-ha-tocado).

### Si el PC no reconoce la tarjeta

Si Windows os pide formatear la tarjeta original, **cancelad**. Probad otro lector o puerto USB. Si conserváis una copia en el PC, arrastrad la carpeta al detector. Si no queda una copia utilizable o la consola venía sin tarjeta, podéis [elegir la revisión a mano](https://paper-dj.github.io/TreeFrogLNR/#instalacion) y probar en la **microSD nueva**. Empezad por **Rev03**, la más reciente y la que más nos encontramos en la comunidad. Si la copia está bien hecha y no arranca, probad **Rev02** y, por último, **Rev01**.

Seguid los pasos 2 a 5 con **una sola revisión cada vez**. Para pasar a la siguiente, apagad la consola y volved a empezar con la tarjeta de pruebas vacía. Nunca copiéis una encima de otra. Si el detector indica **SF3000 HD**, estas tres bases no os sirven. Si el resultado es dudoso o ninguna arranca, [revisad estos pasos antes de seguir](docs/lnr/INSTALACION.md#si-el-pc-no-reconoce-la-tarjeta).

## Descargas

- **Acabo de comprarla o quiero empezar de cero.** Elegid el ZIP **CLEAN-Base** de vuestra revisión. Si tenéis dudas, [identificadla primero](#instalación).
- **Ya me funciona TreeFrogLNR o TreeFrogUI v2.0.0_g con el perfil SF3500.** [Id a Update](#actualizar-sin-empezar-de-cero) para conservar vuestra instalación.

### 2. Descargad el ZIP de vuestra revisión

**CLEAN-Base lleva el sistema completo.** Si ya habéis pulsado **Descargar CLEAN-Base** en el detector, pasad al paso 3. No necesitáis descargar ni instalar nada más para arrancar la consola.

| Si el detector indica… | Descargad solo este ZIP |
|---|---|
| SF3500 v1.1 b | [**CLEAN-Base · Rev03**](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.1/TreeFrogLNR-CLEAN-Base-SF3500-Rev03-v1.0.0-rc.1.zip) |
| SF3500 v1.1 | [**CLEAN-Base · Rev02**](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.1/TreeFrogLNR-CLEAN-Base-SF3500-Rev02-v1.0.0-rc.1.zip) |
| SF3500 estándar | [**CLEAN-Base · Rev01**](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.1/TreeFrogLNR-CLEAN-Base-SF3500-Rev01-v1.0.0-rc.1.zip) |

[Huellas SHA-256 de los ZIP completos](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.1/CLEAN-Base-SHA256.txt) · [Comprobar una descarga](https://paper-dj.github.io/TreeFrogLNR/#checksum)

### 3. Preparad la instalación en el PC

Extraed **todo el ZIP** en el ordenador con [7-Zip](https://www.7-zip.org/). En Windows 11, botón derecho → **Mostrar más opciones → 7-Zip → Extraer en…**. Abrid la carpeta extraída. Al lado de `01_MICROSD` encontraréis `_02_VERIFICAR.html`. Guardad ambos en el PC, que enseguida vamos a necesitarlos.

### 4. Preparad la microSD nueva

Con la original ya guardada, formatead **solo la nueva** en **FAT32**, con esquema **MBR** y clúster de **32 KB**. Comprobad antes la letra y la capacidad porque formatear borra toda la unidad. [Si Windows no os deja, os explico cómo hacerlo con Rufus](docs/lnr/INSTALACION.md#4-preparad-la-microsd-nueva).

### 5. Copiad, verificad y encended la consola

Abrid `01_MICROSD` y copiad **todo lo que hay dentro** a la tarjeta, incluidos los archivos ocultos y las carpetas vacías. Dejad en el PC las guías, el verificador y las herramientas. Si Windows le ha dado la letra `E:`, tenéis que ver `E:\cubegm\` directamente al abrirla. Si veis `E:\01_MICROSD\cubegm\`, os sobra un nivel de carpetas.

<img src="docs/lnr/img/ranita-lnr.png" align="right" width="84" alt="La ranita de LaNaveRETRO que identifica la tarjeta en Windows">

1. Expulsad la nueva microSD y volved a conectarla al PC. Puede aparecer la ranita de LNR. Antes del primer arranque, abrid **`_02_VERIFICAR.html`** desde la carpeta que extrajisteis en el PC. Pulsad **Verificar la copia completa** y elegid la unidad de la tarjeta nueva. Si hay diferencias, abrid **Ver incidencias** y corregid la copia antes de encender.
2. Cuando ponga **La copia coincide con CLEAN-Base**, expulsadla e introducidla en la consola apagada. Encended y probad pantalla, sonido, botones y un segundo arranque. Si veis **1.0 RC1**, ya lleváis TreeFrogLNR. No hace falta aplicar Update.

### 6. Probad un juego antes de pasar toda la colección

**¿La lista de juegos está vacía? Es normal.** Apagad la consola, volved a conectar la tarjeta nueva al PC y añadid un juego vuestro a su carpeta. Por ejemplo, Mega Drive va en `roms/sega`. Dejad `MD` en la raíz tal cual, que se usa para arrancar. Probad a guardar la partida, salir y volver a cargarla.

Para saber qué archivos de la consola original necesita cada emulador, abrid **[BIOS Manager](https://paper-dj.github.io/TreeFrogLNR/bios/) → Elegir microSD** y elegid la raíz de la tarjeta con vuestros juegos. La lista de pendientes se ordena automáticamente por prioridad. Revisad el nombre, la ruta de destino y las fichas de RetroBIOS disponibles.

La [guía paso a paso](docs/lnr/INSTALACION.md) explica cómo preparar la tarjeta con Rufus, corregir una copia incompleta y añadir vuestras BIOS. En la carpeta `02_INFO-TOOLS` de CLEAN-Base encontraréis las dos herramientas y los PDF de [inicio](docs/lnr/TreeFrogLNR-Inicio.pdf) y [manual completo](docs/lnr/TreeFrogLNR-Manual.pdf).

## Actualizar sin empezar de cero

Si ya os arranca TreeFrogLNR o TreeFrogUI v2.0.0_g con el perfil SF3500, [descargad únicamente Update para SF3500](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr/dist/TreeFrogLNR-Update-SF3500-v1.0.0-rc.1.zip). Si el detector ya os indica 1.0 RC1 tanto en el menú como en el perfil, podéis saltaros este paso.

1. Apagad la consola y guardad una copia de la tarjeta, incluidas las partidas. **Aquí no se formatea.** Probad sobre un duplicado y evitad copiar CLEAN-Base encima de vuestra instalación. Incluye tarjetas de memoria virtuales de PS1 vacías.
2. Extraed Update en el PC y copiad **el contenido de `01_INSTALAR`** a la raíz de la tarjeta que vais a actualizar. Combinad `cubegm`, `frogui` y `roms` y aceptad los reemplazos.
3. Expulsad la tarjeta, colocadla en la consola apagada y comprobad **START → Sistema → Versión del menú**. Debe poner `v1.0.0-rc.1`.

[Si algo falla al actualizar](docs/lnr/LEEME.txt) · [SHA-256 de Update](dist/SHA256SUMS.txt) · [Todas las versiones](https://github.com/PaPer-DJ/TreeFrogLNR/releases)

## ¿Por qué me metí en este fregado?

Mi idea al comprar la SF3500 era muy sencilla. Quería sacarle **hasta la última gota de rendimiento** a una consola que cuesta tan poco. El sistema que traía de fábrica se me quedó corto enseguida y, buscando cómo elegir el emulador para cada juego y organizar las colecciones a mi gusto, me topé con las primeras versiones de [TreeFrogUI](https://github.com/tzubertowski/TreeFrogUI).

Aquello me abrió un mundo. Podía elegir entre un montón de *cores* o núcleos, que son los motores que se encargan de emular cada sistema. Si un juego se resistía con uno, podía probar con otro.

Ahora bien, y que me perdonen los autores, **la primera vez que vi aquellos menús me pareció que había dado un paso atrás**. Me costaba horrores encontrar un ajuste. Instalaba un tema que quedaba de lujo en una pantalla y, en cuanto entraba en la siguiente, parecía otra consola.

Lo que terminó de picarme fue arrancar *Three Wonders*. Si dejaba la demo corriendo, tan contento. En cuanto me ponía a jugar y se llenaba la pantalla de enemigos, empezaban los tironcitos y se entrecortaba el sonido. Y yo recordaba haber jugado bastante bien con el sistema de fábrica. ¿Qué estaba pasando ahí?

Tenía una consola con muchas más posibilidades que cuando la saqué de la caja y, justo en lo que más me importaba, que era jugar, me iba peor. Ahí decidí meterle mano.

### Antes de tocar el menú ya me había liado con la Play

Buena parte de mi colección de PlayStation estaba en **CHD**, un formato muy habitual para guardar juegos de CD comprimidos. Para la SF3500 quería aprovechar el **PBP**, el formato que ya conocía de la PSP. En una máquina tan justita de procesador me interesaba tanto lo que ocupaba cada juego como el trabajo que le costaba a la consola descomprimirlo sobre la marcha.

No encontraba un programa con una interfaz cómoda para pasar directamente de CHD a PBP por lotes. Con un juego, vale. Ahora imaginad hacerlo con trescientos.

De ahí salió **[PSXPackagerLNR](https://github.com/PaPer-DJ/PSXPackagerLNR)**. Partí del código de PSXPackager y acabé montando una aplicación para Windows en la que elegís una carpeta, organizáis los juegos de varios discos y convertís **toda la colección de CHD a PBP de una sola vez**.

Y ojo al dato. Con *Actua Soccer 3*, pasar de compresión **3** a **9** me ahorraba menos de **3 MB**. En las pruebas de carga con una PSP original, en algunos juegos esperé menos usando niveles bajos. Por eso dejé el **nivel 3** como punto de partida. [Aquí tenéis los tamaños y las pruebas](https://github.com/PaPer-DJ/PSXPackagerLNR#por-qué-usamos-compresión-nivel-3). Si además de la SF3500 utilizáis una PSP, PS Vita, PS3 u otra máquina modesta, probad primero un PBP en vuestro emulador. La compatibilidad depende de cómo carguéis los juegos en cada equipo.

### Y ahora sí, vamos a por la SF3500

Con la Play encaminada, volví a *Three Wonders* y a *Metal Slug 5*. Me lié la manta a la cabeza, hice mi propia versión de TreeFrogUI y empecé a probar cambios en el audio, las esperas entre fotogramas y la lectura de los botones. Acabé con dos microSD, una con TreeFrogUI y otra con mi versión, cambiándolas en la misma consola para comparar.

**En una de las pruebas pausé el juego y vi que marcaba unos 56 FPS. ¿Y sabéis qué? Ni me había enterado. Ni un solo corte de audio en toda la partida.** Para mí, esa partida valió más que ver un 60 clavado en una esquina durante la demo.

Podéis activar y desactivar parte de esos cambios con **[Turbo LNR](#turbo-lnr)**. Para los disparos que se perdían por el camino tuve que ir un paso más allá y cambiar [cómo se leen los botones](#velocidad-de-sondeo).

Y ya que estaba metido en faena, rehíce la interfaz, las galerías y la forma de moverse por los menús. Quería que al marcar una opción pudierais entender qué hace sin tener que buscar un tutorial. Y ahí sí que se me fue la olla. Vamos a verlo con la consola delante.

— **PaPer DJ · LaNaveRETRO**

## Un paseo por la consola

Coged un juego que conozcáis de memoria. Uno de esos en los que sabéis perfectamente cuándo tiene que salir el disparo. Vamos a empezar por ahí. Podéis pulsar en las capturas para ampliarlas.

[Turbo LNR](#turbo-lnr) · [Botones](#velocidad-de-sondeo) · [Sonido y pantalla](#el-altavoz-los-auriculares-y-la-pantalla) · [Temas](#de-la-pantalla-de-arranque-al-menú) · [Carátulas](#aprovechad-vuestras-carátulas) · [Favoritos](#favoritos-primero) · [Orden de los sistemas](#ordenar-los-sistemas) · [Manuales](#manuales-y-música)

### Turbo LNR

En **START → Partidas** encontraréis **Turbo LNR** activado de serie. Si queréis saber lo que hace, desactivadlo, jugad medio minuto con la pantalla llena de enemigos, salid y repetid el mismo tramo con él activado. Si os quedáis mirando la demo, os puede pasar lo que me pasó a mí y pensar que va igual.

| Turbo LNR en Partidas | Registro de rendimiento para hacer pruebas |
|:---:|:---:|
| [![Activar o desactivar Turbo LNR](docs/lnr/img/turbo.png)](docs/lnr/img/turbo.png) | [![Nivel de registro Rendimiento](docs/lnr/img/rendimiento.png)](docs/lnr/img/rendimiento.png) |

Parte del trabajo está en **PicoArch**, el programa que ejecuta muchos de los emuladores. He cambiado cómo espera entre fotogramas y cómo ajusta la reproducción del sonido cuando al emulador le cuesta seguir el ritmo. Eso es lo que podéis conectar y desconectar con Turbo LNR. Todo esto se hace sin subir la frecuencia del procesador.

En recreativas como **CPS1, CPS2 y Neo Geo** merece la pena probarlo. Frente al TreeFrogUI que usé en la misma consola, donde más noté la mejora fue en *Three Wonders* y *Metal Slug 5*. Lo he dejado disponible para los demás núcleos compatibles de PicoArch. **CPS3** sigue yendo muy justo y en **32X** hay escenas de *Doom Resurrection* que se le atragantan.

**Quitad el contador de FPS mientras jugáis** si vais a comparar. En esta máquina, hasta dibujar el contador puede afectar a la partida. En los núcleos compatibles de CPS1 y Neo Geo, pulsad **SELECT + START** justo después de notar el tirón. En la pausa veréis la media reciente y cuánto duró el ciclo más lento. [Cómo repetir las pruebas](docs/lnr/PRUEBAS.md#medir-un-tirón-en-arcade).

### Velocidad de sondeo

¿Os ha pasado eso de darle al botón de disparo y que el personaje se quede tan tranquilo? A mí me pasaba incluso cuando el juego ya iba fluido. Ahí tocaba mirar cada cuánto se estaba leyendo el mando.

| Rápida (LNR) · 4 ms | Clásica (Stock) · 8 ms |
|:---:|:---:|
| [![Rápida (LNR) · 4 ms](docs/lnr/img/sondeo.png)](docs/lnr/img/sondeo.png) | [![Clásica (Stock) · 8 ms](docs/lnr/img/sondeo-clasico.png)](docs/lnr/img/sondeo-clasico.png) |

En **START → Partidas → Velocidad Sondeo** tenéis dos opciones independientes de Turbo LNR.

- **Rápida (LNR)** viene seleccionada. PicoArch consulta los botones y la cruceta cada **4 ms** y conserva los toques breves para que el emulador llegue a leerlos.
- **Clásica (Stock)** recupera los **8 ms** del PicoArch de TreeFrogUI. Las combinaciones de botones del sistema conservan su tratamiento clásico en ambos modos.

Con la lectura rápida dejé de notar que se me escapaban disparos y cambios de dirección. Los milisegundos indican cada cuánto se consulta el mando. El tiempo que tardáis en ver la acción depende también del juego y de la pantalla.

<details>
<summary><strong>¿Qué diferencia vimos al medirlo?</strong></summary>

En una prueba simulamos ocho pulsaciones de 12 ms, cada una iniciada en un momento distinto entre dos lecturas del juego. El modo clásico recogió **0 de 8** y el rápido **8 de 8**. Con pulsaciones de 24 ms ambos recogieron las ocho. [Tabla completa, condiciones y límites del ensayo](docs/lnr/PRUEBAS.md#sondeo-de-botones).

</details>

### El altavoz, los auriculares y la pantalla

La SF3500 tiene **un solo altavoz**. En un juego con el sonido repartido entre izquierda y derecha podéis perderos un efecto entero si solo escucháis uno de los canales. Vamos, que podéis ver la explosión y apenas oírla.

| Audio del juego | Formato de pantalla |
|:---:|:---:|
| [![Audio del juego en estéreo](docs/lnr/img/audio.png)](docs/lnr/img/audio.png) | [![Formato definido por el núcleo](docs/lnr/img/pantalla.png)](docs/lnr/img/pantalla.png) |

- **START → Partidas → Audio del juego**. Con **Mono** se mezclan los dos canales. Cuando enchuféis unos auriculares al jack de 3,5 mm, elegid **Estéreo**. El cambio es manual.
- **START → Partidas → Formato de pantalla**. Dejad **Núcleo** para usar la proporción que indica el emulador. Si preferís una proporción fija, podéis forzar **4:3** o **[16:9](docs/lnr/img/formato.png)**. El propio juego puede incluir franjas negras.

Cerrad y volved a abrir el juego después de cambiar estos ajustes. PicoArch los aplica al arrancar, incluso si habíais guardado otra configuración para ese juego. Podéis conservar vuestros archivos de configuración. Los emuladores independientes, como PCSX4ALL, tienen sus propios ajustes.

### De la pantalla de arranque al menú

Aquí fue donde me vine arriba. Quería que el menú pareciese una continuación de la pantalla de arranque de LaNaveRETRO. De ahí salen el atardecer, la cuadrícula de neón y el tema **Retrowave-LNR**. Y para una pantallita así recuperé una de las cosas que más me habían gustado al trabajar en [N64ever-LNR](https://github.com/PaPer-DJ/N64FlashcartMenu-N64ever-LNR), la letra **Atkinson Hyperlegible**.

| Arranque de LaNaveRETRO | Retrowave y Atkinson Hyperlegible |
|:---:|:---:|
| [![Imagen de arranque SF3500 Retro Gaming en neón](docs/lnr/img/arranque.png)](docs/lnr/img/arranque.png) | [![Apariencia, tema Retrowave y tamaño de letra](docs/lnr/img/apariencia.png)](docs/lnr/img/apariencia.png) |

Pulsad **START**. A la izquierda tenéis las secciones con sus iconos. A la derecha, los ajustes. Abajo veréis una explicación de lo que hace la opción que tenéis marcada. Entráis con **A**, cambiáis el valor con la cruceta y volvéis con **B**.

Podéis probar los temas de TreeFrogUI desde **Apariencia → Tema**. Y cuando queráis volver, que yo creo que vais a tardar poquito, elegid **Retrowave-LNR**.

### Aprovechad vuestras carátulas

Yo ya tenía las cajas, capturas y logotipos de mis juegos organizados para EmulationStation. ¿De verdad tenía que volver a preparar miles de imágenes para esta consola?

| Cajas | Capturas | Logos |
|:---:|:---:|:---:|
| [![Vista de caja de Neon Rally](docs/lnr/img/cajas.png)](docs/lnr/img/cajas.png) | [![Vista de captura con una carrera al atardecer](docs/lnr/img/capturas.png)](docs/lnr/img/capturas.png) | [![Logotipo transparente de Neon Rally](docs/lnr/img/logos.png)](docs/lnr/img/logos.png) |
| `media/boxes` | `media/images` | `media/wheels` |

Si ya habéis preparado una colección con [Skraper](https://www.skraper.net/) o la tenéis en una distribución con EmulationStation, comprobad cómo se llaman las carpetas. Con esta estructura podéis copiar las imágenes tal cual y elegir **START → Biblioteca → Imágenes de juego → Cajas, Capturas o Logos**. Los *wheels* son esos logotipos recortados con el título del juego.

Fijaos en **BC Racers** para 32X. Mantened el nombre completo del juego, incluidos los espacios y la región. Al guardar la imagen, cambiad `.zip` por `.png`.

| Contenido | Ruta en la microSD |
|---|---|
| Juego | `roms/32x/BC Racers (USA).zip` |
| Caja | `roms/32x/media/boxes/BC Racers (USA).png` |
| Captura | `roms/32x/media/images/BC Racers (USA).png` |
| Logo | `roms/32x/media/wheels/BC Racers (USA).png` |
| Manual | `roms/32x/media/manuals/BC Racers (USA).pdf` |

No hace falta tener las tres imágenes. Si falta la elegida, el menú busca también en `.res` y en las rutas clásicas. Podéis elegir **Clásico** o **Sin imagen**. La carátula aprovecha hasta 348 × 330 píxeles sin deformarse ni repetir el nombre debajo.

**Ahora mantened pulsada la cruceta, soltadla y volved hacia atrás.** Ahí se nota el trabajo que hay detrás de la galería. En la lista de juegos, la consola aprovecha las pausas para ir preparando hasta **10 imágenes hacia donde avanzáis y 5 en sentido contrario**. Si cambiáis de dirección, cambia la prioridad.

La caché de la lista utiliza hasta **2 MiB de RAM** y se adapta si falta memoria. Lo que ya está preparado aparece al instante. Para lo que falta, he bajado la espera de **500 a 250 ms**. Así podéis pasar a toda pastilla por una lista larga sin tener que guardar una copia de cada carátula en la microSD.

De momento se buscan las imágenes por carpeta y nombre. Leer las fichas y sinopsis de `gamelist.xml` es una de las cosas con las que quizá me líe más adelante.

### Favoritos primero

Cuando salgo de *Three Wonders*, lo normal es que me apetezca probar otro de CPS1. Tener que entrar de nuevo en Juegos, buscar el sistema y recorrer toda la lista otra vez me ponía de los nervios.

| Volver a la lista | Favoritos primero |
|:---:|:---:|
| [![Biblioteca, ajuste Volver a la lista activado](docs/lnr/img/regreso.png)](docs/lnr/img/regreso.png) | [![Biblioteca, ajuste Favoritos primero activado](docs/lnr/img/favoritos.png)](docs/lnr/img/favoritos.png) |

- **Volver a la lista** viene activado. Salid de la partida por el menú de pausa y volveréis al mismo sistema, con el juego que acabáis de cerrar seleccionado.
- En la lista de juegos, pulsad **Y** para poner o quitar una estrella. Activad **START → Biblioteca → Favoritos primero** y vuestros favoritos de cada sistema subirán al principio de **su propia lista**. En la portada seguís teniendo todos juntos en **Favoritos**.

### Ordenar los sistemas

Os he dejado los sistemas como a mí me gusta tenerlos. Primero las recreativas, después Atari, las portátiles y las de sobremesa agrupadas por marca. Sega con Sega, Nintendo con Nintendo, las Game Boy en su orden y, al final, PlayStation y PSP. Ahora bien, si vosotros queréis tener la Mega Drive la primera, faltaría más.

| Lista con vista previa | Cuadrícula de sistemas |
|:---:|:---:|
| [![Lista con el icono grande de la recreativa de CPS1](docs/lnr/img/sistemas-lista.png)](docs/lnr/img/sistemas-lista.png) | [![Los mismos sistemas en cuadrícula con CPS1 seleccionado](docs/lnr/img/sistemas-iconos.png)](docs/lnr/img/sistemas-iconos.png) |

En **Sistemas**, pulsad **Y** o **L2** para alternar entre la lista con el icono grande a la derecha y la cuadrícula. También podéis cambiarlo en **START → Biblioteca → Vista de sistemas**. Recordad que dentro de una lista de juegos la **Y** marca favoritos.

| Mover un sistema con la cruceta | Alternativas para PlayStation |
|:---:|:---:|
| [![Mover un sistema con la cruceta](docs/lnr/img/ordenar.png)](docs/lnr/img/ordenar.png) | [![Alternativas para PlayStation](docs/lnr/img/nucleos.png)](docs/lnr/img/nucleos.png) |

1. Abrid **START → Biblioteca → Ordenar sistemas**.
2. Pulsad **A** para coger un sistema, movedlo con la cruceta y pulsad **A** para soltarlo.
3. **START** guarda el orden, **B** cancela y **X** recupera el orden automático por familias.

También he reorganizado el selector de emuladores. Pulsad **SELECT** sobre un juego y veréis primero los núcleos recomendados para ese sistema. En PlayStation, **Por defecto** abre PCSX4ALL. Para probar **PCSX ReARMed (Libretro)**, bajad una posición si lo tenéis instalado. Los juegos que preparéis con [PSXPackagerLNR](https://github.com/PaPer-DJ/PSXPackagerLNR) podéis ponerlos en `roms/ps1`.

### Manuales y música

| Biblioteca | Opciones del juego |
|:---:|:---:|
| [![Selector del tipo de imagen y ayuda con la ruta de las cajas](docs/lnr/img/biblioteca.png)](docs/lnr/img/biblioteca.png) | [![Opción Consultar manual encima de la selección de núcleo](docs/lnr/img/manuales.png)](docs/lnr/img/manuales.png) |

Si tenéis el manual del juego en PDF, guardadlo en `media/manuals` con el mismo nombre que el juego, como en el [ejemplo de BC Racers](#aprovechad-vuestras-carátulas). Seleccionad el juego y pulsad **SELECT → Consultar manual → A**. La opción aparece cuando están disponibles el PDF y el lector MuPDF.

Desde **Apps** podéis abrir la [guía de bolsillo de TreeFrogLNR](assets/lnr/TreeFrogLNR-Guia.pdf) o escuchar música con **Rockbox**. CLEAN-Base incluye Rockbox y el lector MuPDF. La guía de bolsillo de Apps es la versión para leer en la consola. Para el PC tenéis el [manual ilustrado completo](docs/lnr/TreeFrogLNR-Manual.pdf).

### Batería, reloj y partidas

| Porcentaje estimado de batería | Avance del reloj al reiniciar |
|:---:|:---:|
| [![Indicador LNR y color por nivel](docs/lnr/img/bateria.png)](docs/lnr/img/bateria.png) | [![Avance del reloj al reiniciar](docs/lnr/img/reloj.png)](docs/lnr/img/reloj.png) |

- **Pantalla y sonido → Indicador de batería**. Podéis conservar el icono original o elegir LNR. El porcentaje es una estimación y se actualiza como máximo una vez por minuto. Con **Color por nivel** se pone rojo al llegar al **38 %** mientras se descarga. Si lo veis en rojo, guardad la partida. Mi unidad llegó a apagarse cuando aún marcaba un 36 %.
- **Partidas → Reloj emulado → Avance al reiniciar**. La consola desconoce cuánto tiempo ha pasado apagada. Al arrancar suma **5 segundos** a la última hora guardada. La cruceta cambia el valor de 5 en 5 segundos. Mantened **X** para minutos o **Y** para horas. Con **0 s** se desactiva. Si actualizáis desde una versión antigua, el ajuste inicial de 0 minutos pasa a 5 segundos. Los valores positivos se convierten a segundos.
- **Reanudación rápida, autoguardado y carga automática** vienen desactivados en una instalación nueva. Al actualizar se respetan vuestras preferencias.
- Los **[registros de diagnóstico](docs/lnr/img/registros.png)** vienen apagados. Si queréis investigar un tirón, os explico [qué registra cada nivel](docs/lnr/PRUEBAS.md#elegir-cuánto-registrar) y cómo reproducir la prueba.

<details>
<summary>De dónde salen las capturas y por qué algunas ponen BETA</summary>

Las capturas del menú se pueden ampliar. Se hicieron con el perfil SF3500 a 854 × 480 en QEMU. El arranque es la imagen incluida en la tarjeta. El inicio, los ajustes de Partidas, Registros, el reloj, Biblioteca y los selectores de orden y núcleos corresponden a la beta.5. Otras vistas de la colección se conservan de la beta.4. La portada actual indica **1.0 RC1**. La batería y la colección son datos de prueba. *Neon Rally* y sus tres ilustraciones son ejemplos ficticios.

</details>

[Volver a la instalación](#instalación) · [Abrir la guía de bolsillo](assets/lnr/TreeFrogLNR-Guia.pdf) · [Ir a las descargas](#descargas)

## Versiones y pruebas

**[TreeFrogLNR](https://github.com/PaPer-DJ/TreeFrogLNR)** es el sitio para instalar y actualizar la consola. Aquí reúno el menú, el lanzador, PicoArch y las herramientas del PC. En **[TreeFrogLNR-UI](https://github.com/PaPer-DJ/TreeFrogLNR-UI)** desarrollo la interfaz, las vistas, la biblioteca y los controles de los menús.

La **1.0 RC1** es la primera candidata a la versión estable. Hemos verificado la preparación de las tres bases en el PC. Queda probar a fondo el arranque en las distintas consolas. Si os animáis, contadme qué revisión tenéis, con qué juego y emulador lo habéis probado y en qué momento notáis el problema.

[Pruebas, resultados y limitaciones](docs/lnr/PRUEBAS.md) · [Plantilla para compartir una prueba](docs/lnr/PRUEBAS.md#plantilla-para-compartir-resultados) · [Cómo compilar](docs/lnr/COMPILAR.md)

<details>
<summary><strong>De la primera beta a la 1.0 RC1</strong></summary>

| Versión | Qué se incorporó |
|---|---|
| **[1.0 RC1](release-notes.md)** | Un ZIP completo por revisión, Update para instalaciones compatibles, detector, BIOS Manager y verificación de la microSD. |
| **[v0.1.0-beta.5](https://github.com/PaPer-DJ/TreeFrogLNR/releases/tag/lnr-v0.1.0-beta.5)** | Sondeo rápido, Turbo LNR, precarga, orden de sistemas y núcleos, aviso al 38 %, formato de pantalla y reloj en segundos. |
| **[v0.1.0-beta.4](https://github.com/PaPer-DJ/TreeFrogLNR/releases/tag/lnr-v0.1.0-beta.4)** | Primera beta pública. Integra los ensayos hasta D7, vuelta a la lista, favoritos primero, batería, rendimiento y registros. |
| v0.1.0-beta.3 | Vistas de sistemas, manuales, carátulas más grandes, audio, formato y arranque LNR. |
| v0.1.0-beta.2 | Retrowave, Atkinson Hyperlegible y galerías por sistema. |
| v0.1.0-beta.1 | Primera compilación de LaNaveRETRO probada en una SF3500. |

La consola muestra **1.0 RC1**. La versión técnica es `v1.0.0-rc.1`. Si hace falta otra candidata, será `v1.0.0-rc.2`. Reservamos `v1.0.0` para la estable tras probarla en consola. Después usaremos `v1.0.1` para correcciones y `v1.1.0` para nuevas funciones. Las etiquetas empiezan por `lnr-` para distinguirlas de las heredadas.

</details>

## De dónde viene TreeFrogLNR

Nada de esto habría sido posible sin el trabajo que hay detrás de TreeFrogUI. Gracias a **Tomasz Zubertowski, Desoxyn, Q_ta**, neonloop y a quienes mantienen [TreeFrogUI](https://github.com/tzubertowski/TreeFrogUI), [FrogUI](https://github.com/tzubertowski/FrogUI) y [PicoArch](https://github.com/tzubertowski/TreeFrogUI_picoarch). Esta adaptación de LaNaveRETRO cambia la interfaz, el lanzador y la integración de PicoArch. Los emuladores conservan la autoría de sus proyectos. Las capturas muestran iconos de **Pixel by Jeltron**.

[Repositorio del menú](https://github.com/PaPer-DJ/TreeFrogLNR-UI) · [Documentación original de TreeFrogUI](README-TreeFrogUI.md) · [Colaboradores y créditos originales](README-TreeFrogUI.md#contributors) · [Licencias](LICENSE.md) · [Atkinson Hyperlegible](sdcard/frogui/fonts/Atkinson-LICENSE.txt)

La interfaz mantiene la licencia [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es). Cada componente conserva su propia licencia.
