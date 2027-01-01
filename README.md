![TreeFrogLNR, el menú de LaNaveRETRO para la SF3500](docs/lnr/img/TreeFrogLNR.webp)

<p align="center">
  <strong>LaNaveRETRO · SF3500</strong> &nbsp; · &nbsp; <a href="https://github.com/PaPer-DJ/TreeFrogLNR/releases/tag/lnr-v1.0.0">1.0.0 · Versión estable</a> &nbsp; · &nbsp; <a href="#por-qué-me-metí-en-este-fregado">Por qué hice este menú</a> &nbsp; · &nbsp; <a href="#un-paseo-por-la-consola">Manual ilustrado</a> &nbsp; · &nbsp; <a href="docs/lnr/TreeFrogLNR-Inicio.pdf">Guía rápida en PDF</a> &nbsp; · &nbsp; <a href="docs/lnr/TreeFrogLNR-Manual.pdf">Manual completo en PDF</a>
</p>

**¿Hasta dónde se puede exprimir una consola tan barata como la SF3500?** Para averiguarlo me puse a modificar [TreeFrogUI](https://github.com/tzubertowski/TreeFrogUI). El resultado es **TreeFrogLNR**, mi versión del menú y del sistema de juego para esta consola. Empecé intentando quitar los tirones de las recreativas y he acabado rehaciendo los menús de arriba abajo. Ahora, mientras buscas un juego, la consola ya está preparando las carátulas de los siguientes.

> [!IMPORTANT]
> **¿Acabas de sacar la consola de la caja?** [Descarga el instalador para Windows x64](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0/TreeFrogLNR-Installer-v0.1.6-Windows-x64.zip). Te dirá cuál de las tres bases necesita tu SF3500. Guarda la tarjeta original y prepara otra nueva. Si ya tienes TreeFrogLNR, el asistente también puede actualizarlo.
>
> **[Empieza aquí paso a paso](docs/lnr/INSTALACION.md)** · [El PC no reconoce mi tarjeta](#si-el-pc-no-reconoce-la-tarjeta) · [Ya tengo TreeFrogLNR](#actualizar-sin-empezar-de-cero)

**[Identificar mi microSD](https://paper-dj.github.io/TreeFrogLNR/)** · [Descargas](#descargas) · [Comprobar mis BIOS](https://paper-dj.github.io/TreeFrogLNR/bios/) · [Pruebas de rendimiento](docs/lnr/PRUEBAS.md#medir-un-tirón-en-arcade)

| El menú de LaNaveRETRO | Así se ve tu colección |
|:---:|:---:|
| [![Inicio Retrowave con Juegos, Favoritos, Recientes y Apps](docs/lnr/img/inicio.png)](docs/lnr/img/inicio.png) | [![Lista de juegos con la caja de Neon Rally a la derecha](docs/lnr/img/cajas.png)](docs/lnr/img/cajas.png) |

## Con el instalador de Windows x64

[Descarga TreeFrogLNR Installer 0.1.6](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0/TreeFrogLNR-Installer-v0.1.6-Windows-x64.zip). Extrae el ZIP en el PC y abre **TreeFrogLNR-Installer.exe**. El asistente identifica tu revisión y comprueba la base antes de copiar.

- **Tengo la tarjeta de fábrica.** Identifícala y guárdala. Conecta una microSD nueva, vacía, con una partición MBR. En el paso 3 puedes abrir el formateo de Windows si el lector es compatible. Elige **FAT32 y 32 KB**. Si falta FAT32, cancela y sigue la guía de Rufus. Comprueba la letra y la capacidad antes de confirmar.
- **Ya me arranca TreeFrogLNR.** Pulsa **Revisar, actualizar o reparar esta microSD**. Verás qué versión tienes y qué archivos cambiarán. La copia de seguridad en el PC viene marcada. Puedes desmarcarla bajo tu responsabilidad. La actualización restablece el menú en español, Default (Cosy) y Favoritos primero. Conserva tus juegos, BIOS, partidas y favoritos.
- **Ya tengo el archivo .7z.** Déjalo junto al ejecutable sin extraer. El instalador comprueba que sea la 1.0.0 de tu revisión y lo reutiliza.

Al terminar, expulsa la tarjeta y pruébala en la SF3500 apagada. Si prefieres hacerlo a mano, sigue la guía de abajo.

## Instalación

Puedes tener dos SF3500 idénticas por fuera, pasar la tarjeta de una a otra y que la segunda se quede con la pantalla negra. ¿El motivo? No todas arrancan con los mismos archivos. A ese conjunto de archivos lo llamamos **base**. Si la tuya arranca con la Rev01, quédate con ella. Cambiar a la Rev03 no te va a dar más velocidad.

> [!WARNING]
> **Guarda la microSD de serie.** En la comunidad de LaNaveRETRO hemos visto tarjetas que no han durado ni dos encendidos y otras que ya venían corruptas. Si Windows te pide formatear o reparar la original, **cancela**. Para jugar, usa una microSD nueva de marca reconocida.

<a id="1-averiguad-qué-sf3500-os-ha-tocado"></a>

### 1. Averigua qué SF3500 te ha tocado

Para ahorrarte tener que buscar archivos y comparar versiones a mano, he preparado el **[Detector de microSD de LaNaveRETRO](https://paper-dj.github.io/TreeFrogLNR/)**. Se abre en el navegador y analiza la tarjeta en tu PC.

1. Apaga la consola, saca la microSD que venía con ella y conéctala al ordenador con un lector de tarjetas.
2. Abre el detector en Chrome o Edge de escritorio. Pulsa **Seleccionar microSD** y abre la unidad. En cuanto veas `cubegm` y `rootfs` juntas, pulsa **Seleccionar carpeta** sin entrar en ninguna de las dos.
3. Si aparece **Coincidencia**, apunta la revisión. Si pone **SF3500 v1.1 b**, por ejemplo, te corresponde **Rev03**. Copia todo lo que puedas al PC, incluidas las partidas y las carpetas ocultas. Expulsa la tarjeta original y guárdala.

El detector reconoce el software de la tarjeta. Varias placas pueden usar la misma base, así que la pista más fiable es una tarjeta que ya te haya arrancado en esa consola. También puedes analizar una copia guardada en el ordenador.

> [!CAUTION]
> **Ojo con la SF3000 HD.** En la comunidad LNR han aparecido consolas vendidas como SF3500 que resultaron ser **SF3000 HD**. Si el detector indica SF3000 HD, **para aquí**. Necesita otro arranque. [Qué hacer si te sale SF3000 HD](docs/lnr/INSTALACION.md#1-averigua-qué-sf3500-te-ha-tocado).

### Si el PC no reconoce la tarjeta

Si Windows te pide formatear la original, **cancela**. Prueba otro lector o puerto USB. Si conservas una copia en el PC, arrastra la carpeta al detector. Si te has quedado sin copia o la consola venía sin tarjeta y has confirmado que es una SF3500, [elige la revisión a mano](https://paper-dj.github.io/TreeFrogLNR/#instalacion).

Empieza por **Rev03**, la que más nos encontramos en la comunidad. Haz los pasos 2 a 5 completos. Si has verificado la copia, has revisado el formato y sigue sin arrancar, prueba **Rev02** y, por último, **Rev01**. Apaga la consola y empieza con la tarjeta de pruebas vacía en cada intento. Nunca copies una base encima de otra. Si el resultado es dudoso o ninguna arranca, [revisa estos pasos antes de seguir](docs/lnr/INSTALACION.md#si-el-pc-no-reconoce-la-tarjeta).

## Descargas

**¿Vienes de la RC4?** Si ya te funciona todo, puedes seguir jugando. La 1.0.0 conserva los mismos emuladores, firmware y ajustes iniciales. Para ver la versión estable en el menú, usa el instalador 0.1.6. La actualización restablece los ajustes del menú. Mantén marcada la copia de seguridad si quieres guardar tus preferencias anteriores.

**[TreeFrogLNR 1.0.0 para SF3500](https://github.com/PaPer-DJ/TreeFrogLNR/releases/tag/lnr-v1.0.0)** · [Qué incluye la versión estable](release-notes.md)

- **Quiero empezar de cero.** Elige **CLEAN-Base** para una tarjeta nueva. Si tienes dudas, [identifica primero la revisión](#instalación).
- **Ya me funciona TreeFrogLNR o TreeFrogUI v2.0.0_g con el perfil SF3500.** [Ve a Update](#actualizar-sin-empezar-de-cero) para conservar tu instalación.

<a id="2-descargad-el-zip-de-vuestra-revisión"></a>

### 2. Descarga el archivo de tu revisión

**CLEAN-Base lleva el sistema completo.** Si ya pulsaste **Descargar CLEAN-Base** en el detector, pasa al paso 3. Con ese único `.7z` tienes todo lo necesario para arrancar la consola.

| Si el detector indica… | Descarga solo este archivo |
|---|---|
| SF3500 v1.1 b | [**CLEAN-Base · Rev03** · 7z](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0/TreeFrogLNR-CLEAN-Base-SF3500-Rev03-v1.0.0.7z) |
| SF3500 v1.1 | [**CLEAN-Base · Rev02** · 7z](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0/TreeFrogLNR-CLEAN-Base-SF3500-Rev02-v1.0.0.7z) |
| SF3500 estándar | [**CLEAN-Base · Rev01** · 7z](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0/TreeFrogLNR-CLEAN-Base-SF3500-Rev01-v1.0.0.7z) |

[Huellas SHA-256 de la 1.0.0](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0/SHA256SUMS.txt) · [Comprobar una descarga](https://paper-dj.github.io/TreeFrogLNR/#checksum)

<a id="3-preparad-la-instalación-en-el-pc"></a>

### 3. Extrae el archivo en el PC

Usa [7-Zip](https://www.7-zip.org/) para extraer **todo el archivo**. En Windows 11, haz clic derecho sobre el `.7z` y elige **Mostrar más opciones → 7-Zip → Extraer en…**. Abre la carpeta extraída. Al lado de `01_MICROSD` encontrarás `_02_VERIFICAR.html`. Deja esa ventana abierta, que enseguida vamos a necesitarla.

<a id="4-preparad-la-microsd-nueva"></a>

### 4. Prepara la microSD nueva

Con la original ya guardada, formatea **solo la nueva** en **FAT32**, con esquema **MBR** y clúster de **32 KB**. Comprueba antes la letra y la capacidad porque formatear borra toda la unidad. [Si Windows no te deja, te explico cómo hacerlo con Rufus](docs/lnr/INSTALACION.md#4-prepara-la-microsd-nueva).

<a id="5-copiad-verificad-y-encended-la-consola"></a>

### 5. Copia, verifica y enciende la consola

Abre `01_MICROSD` y copia **todo lo que hay dentro** a la raíz de la tarjeta, incluidos los archivos ocultos y las carpetas vacías. Deja en el PC las guías, el verificador y las herramientas. Si Windows le ha dado la letra `E:`, tienes que ver `E:\cubegm\` directamente al abrirla. Si ves `E:\01_MICROSD\cubegm\`, te sobra un nivel de carpetas.

<img src="docs/lnr/img/ranita-lnr.png" align="right" width="84" alt="La ranita de LaNaveRETRO que identifica la tarjeta en Windows">

1. Expulsa la nueva microSD y vuelve a conectarla al PC. Puede aparecer la ranita de LNR. Antes del primer arranque, abre **`_02_VERIFICAR.html`** desde la carpeta que extrajiste en el PC. Pulsa **Verificar la copia completa** y elige la unidad de la tarjeta nueva. Si hay diferencias, abre **Ver incidencias** y corrige la copia antes de encender.
2. Cuando ponga **La copia coincide con CLEAN-Base**, expúlsala e introdúcela en la consola apagada. Enciende y prueba pantalla, sonido, botones y un segundo arranque. Si ves **1.0.0**, ya tienes TreeFrogLNR. No hace falta aplicar Update.

<a id="6-probad-un-juego-antes-de-pasar-toda-la-colección"></a>

### 6. Prueba un juego antes de pasar toda la colección

**¿La lista de juegos está vacía? Es normal.** Apaga la consola, vuelve a conectar la tarjeta nueva al PC y añade un juego tuyo a su carpeta. Por ejemplo, Mega Drive va en `roms/sega`. Deja `MD` en la raíz tal cual, que se usa para arrancar. Prueba a guardar la partida, salir y volver a cargarla.

Para saber qué archivos de la consola original necesita cada emulador, abre **[BIOS Manager](https://paper-dj.github.io/TreeFrogLNR/bios/) → Elegir microSD** y elige la raíz de la tarjeta con tus juegos. Verás los archivos pendientes por orden de prioridad. Revisa el nombre, la ruta de destino y las fichas de RetroBIOS disponibles.

La [guía paso a paso](docs/lnr/INSTALACION.md) explica cómo preparar la tarjeta con Rufus, corregir una copia incompleta y añadir tus BIOS. En `02_INFO-TOOLS` encontrarás el detector, BIOS Manager y los PDF de [inicio](docs/lnr/TreeFrogLNR-Inicio.pdf) y [manual completo](docs/lnr/TreeFrogLNR-Manual.pdf). En `03_DOCS` tienes el historial de cambios y la documentación técnica.

## Actualizar sin empezar de cero

**Si usas TreeFrogLNR**, el [instalador de Windows](#con-el-instalador-de-windows-x64) revisa y repara tu tarjeta sin formatearla. Para actualizar a mano, sigue estos pasos. Guarda tu configuración si quieres consultarla más tarde. Update restablece los ajustes del menú.

Si ya te arranca TreeFrogLNR o TreeFrogUI v2.0.0_g con el perfil SF3500 y quieres pasar a la 1.0.0, [descarga únicamente Update para SF3500 · ZIP](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0/TreeFrogLNR-Update-SF3500-v1.0.0.zip). El mismo archivo sirve para las tres revisiones.

1. Apaga la consola y guarda una copia de la tarjeta, incluidas las partidas. **Aquí no se formatea.** Prueba sobre un duplicado. Evita copiar CLEAN-Base encima de tu instalación porque incluye tarjetas de memoria virtuales de PS1 vacías.
2. Extrae Update en el PC y copia **el contenido de `01_INSTALAR`** a la raíz de la tarjeta que vas a actualizar. Combina `cubegm`, `frogui` y `roms` y acepta los reemplazos.
3. Expulsa la tarjeta, colócala en la consola apagada y comprueba **START → Sistema → Versión del menú**. Debe poner `v1.0.0`.

[Si algo falla al actualizar](docs/lnr/LEEME.txt) · [SHA-256 de la 1.0.0](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0/SHA256SUMS.txt) · [Todas las versiones](https://github.com/PaPer-DJ/TreeFrogLNR/releases)

## ¿Por qué me metí en este fregado?

Mi idea al comprar la SF3500 era muy sencilla. Quería sacarle **hasta la última gota de rendimiento** a una consola que cuesta tan poco. El sistema que traía de fábrica se me quedó corto enseguida y, buscando cómo elegir el emulador para cada juego y organizar las colecciones a mi gusto, me topé con las primeras versiones de [TreeFrogUI](https://github.com/tzubertowski/TreeFrogUI).

Aquello me abrió un mundo. Podía elegir entre un montón de *cores* o núcleos, que son los motores que se encargan de emular cada sistema. Si un juego se resistía con uno, podía probar con otro.

Ahora bien, y que me perdonen los autores, **la primera vez que vi aquellos menús me pareció que había dado un paso atrás**. Me costaba horrores encontrar un ajuste. Instalaba un tema que quedaba de lujo en una pantalla y, en cuanto entraba en la siguiente, parecía otra consola.

Lo que terminó de picarme fue arrancar *Three Wonders*. Si dejaba la demo corriendo, tan contento. En cuanto me ponía a jugar y se llenaba la pantalla de enemigos, empezaban los tironcitos y se entrecortaba el sonido. Y yo recordaba haber jugado bastante bien con el sistema de fábrica. ¿Qué estaba pasando ahí?

Tenía una consola con muchas más posibilidades que cuando la saqué de la caja y, justo en lo que más me importaba, que era jugar, me iba peor. Ahí decidí meterle mano.

### Antes de tocar el menú ya me había liado con la Play

Buena parte de mi colección de PlayStation estaba en **CHD**, un formato muy habitual para guardar juegos de CD comprimidos. Para la SF3500 quería aprovechar el **PBP**, el formato que ya conocía de la PSP. En una máquina tan justita de procesador me interesaba tanto lo que ocupaba cada juego como el trabajo que le costaba a la consola descomprimirlo sobre la marcha.

No encontraba un programa con una interfaz cómoda para pasar directamente de CHD a PBP por lotes. Con un juego, vale. Ahora imagina hacerlo con trescientos.

De ahí salió **[PSXPackagerLNR](https://github.com/PaPer-DJ/PSXPackagerLNR)**. Partí del código de PSXPackager y acabé montando una aplicación para Windows en la que eliges una carpeta, organizas los juegos de varios discos y conviertes **toda la colección de CHD a PBP de una sola vez**.

Y ojo al dato. Con *Actua Soccer 3*, pasar de compresión **3** a **9** me ahorraba menos de **3 MB**. En las pruebas de carga con una PSP original, en algunos juegos esperé menos usando niveles bajos. Por eso dejé el **nivel 3** como punto de partida. [Aquí tienes los tamaños y las pruebas](https://github.com/PaPer-DJ/PSXPackagerLNR#por-qué-usamos-compresión-nivel-3). Si además de la SF3500 utilizas una PSP, PS Vita, PS3 u otra máquina modesta, prueba primero un PBP en tu emulador. La compatibilidad depende de cómo cargues los juegos en cada equipo.

### Y ahora sí, vamos a por la SF3500

Con la Play encaminada, volví a *Three Wonders* y a *Metal Slug 5*. Me lié la manta a la cabeza, hice mi propia versión de TreeFrogUI y empecé a probar cambios en el audio, las esperas entre fotogramas y la lectura de los botones. Acabé con dos microSD, una con TreeFrogUI y otra con mi versión, cambiándolas en la misma consola para comparar.

**En una de las pruebas pausé el juego y vi que marcaba unos 56 FPS. ¿Y sabes qué? Ni me había enterado. Ni un solo corte de audio en toda la partida.** Para mí, esa partida valió más que ver un 60 clavado en una esquina durante la demo.

Puedes activar y desactivar parte de esos cambios con **[Turbo LNR](#turbo-lnr)**. Para los disparos que se perdían por el camino tuve que ir un paso más allá y cambiar [cómo se leen los botones](#velocidad-de-sondeo).

Y ya que estaba metido en faena, rehíce la interfaz, las galerías y la forma de moverse por los menús. Quería que al marcar una opción pudieras entender qué hace sin tener que buscar un tutorial. Y ahí sí que se me fue la olla. Vamos a verlo con la consola delante.

— **PaPer DJ · LaNaveRETRO**

## Un paseo por la consola

Coge un juego que te sepas de memoria. Uno de esos en los que sabes perfectamente cuándo tiene que salir el disparo. Vamos a empezar por ahí. Puedes pulsar en las capturas para ampliarlas.

[Turbo LNR](#turbo-lnr) · [Botones](#velocidad-de-sondeo) · [Sonido y pantalla](#el-altavoz-los-auriculares-y-la-pantalla) · [Temas](#de-la-pantalla-de-arranque-al-menú) · [Carátulas](#aprovecha-tus-carátulas) · [Favoritos](#favoritos-primero) · [Orden de los sistemas](#ordenar-los-sistemas) · [Manuales](#manuales-y-música)

### Turbo LNR

En **START → Partidas** encontrarás **Turbo LNR** activado de serie. Si quieres saber lo que hace, desactívalo, juega medio minuto con la pantalla llena de enemigos, sal y repite el mismo tramo con él activado. **Simplemente vas a flipar con el cambio.**

Sí, así de injugable iba con TreeFrogUI de stock. Y con el Turbo LNR… Parece que vuela, ¿verdad?

**Ojo, si te quedas mirando la demo**, te puede pasar lo que me pasó a mí y pensar que va igual. Pero en cuanto empiezas a jugar con el Turbo LNR desactivado, verás mogollón de cortes de audio y parones. En cuanto lo vuelvas a activar, ¡ya no querrás desactivarlo!

| Turbo LNR en Partidas | Registro de rendimiento para hacer pruebas |
|:---:|:---:|
| [![Activar o desactivar Turbo LNR](docs/lnr/img/turbo.png)](docs/lnr/img/turbo.png) | [![Nivel de registro Rendimiento](docs/lnr/img/rendimiento.png)](docs/lnr/img/rendimiento.png) |

Parte del trabajo está en **PicoArch**, el programa que ejecuta muchos de los emuladores. He cambiado cómo espera entre fotogramas y cómo ajusta la reproducción del sonido cuando al emulador le cuesta seguir el ritmo. Eso es lo que puedes activar y desactivar con Turbo LNR. Todo esto se hace sin subir la frecuencia del procesador.

En recreativas como **CPS1, CPS2 y Neo Geo** merece la pena probarlo. Frente al TreeFrogUI que usé en la misma consola, donde más noté la mejora fue en *Three Wonders* y *Metal Slug 5*. Lo he dejado disponible para los demás núcleos compatibles de PicoArch. **CPS3** sigue yendo muy justo y en **32X** hay escenas de *Doom Resurrection* que se le atragantan.

**Quita el contador de FPS mientras juegas** si vas a comparar. En esta máquina, hasta dibujar el contador puede afectar a la partida. En los núcleos compatibles de CPS1 y Neo Geo, pulsa **SELECT + START** justo después de notar el tirón. En la pausa verás la media reciente y cuánto duró el ciclo más lento. [Cómo repetir las pruebas](docs/lnr/PRUEBAS.md#medir-un-tirón-en-arcade).

### Velocidad de sondeo

¿Te ha pasado eso de darle al botón de disparo y que el personaje se quede tan tranquilo? A mí me pasaba incluso cuando el juego ya iba fluido. Ahí tocaba mirar cada cuánto se estaba leyendo el mando.

| Rápida (LNR) · 4 ms | Clásica (Stock) · 8 ms |
|:---:|:---:|
| [![Rápida (LNR) · 4 ms](docs/lnr/img/sondeo.png)](docs/lnr/img/sondeo.png) | [![Clásica (Stock) · 8 ms](docs/lnr/img/sondeo-clasico.png)](docs/lnr/img/sondeo-clasico.png) |

En **START → Partidas → Velocidad Sondeo** tienes dos opciones independientes de Turbo LNR.

- **Rápida (LNR)** viene seleccionada. PicoArch consulta los botones y la cruceta cada **4 ms** y conserva los toques breves para que el emulador llegue a leerlos.
- **Clásica (Stock)** recupera los **8 ms** del PicoArch de TreeFrogUI. Las combinaciones de botones del sistema conservan su tratamiento clásico en ambos modos.

Con la lectura rápida dejé de notar que se me escapaban disparos y cambios de dirección. Los milisegundos indican cada cuánto se consulta el mando. El tiempo que tardas en ver la acción depende también del juego y de la pantalla.

<details>
<summary><strong>¿Qué diferencia vimos al medirlo?</strong></summary>

En una prueba simulamos ocho pulsaciones de 12 ms, cada una iniciada en un momento distinto entre dos lecturas del juego. El modo clásico recogió **0 de 8** y el rápido **8 de 8**. Con pulsaciones de 24 ms ambos recogieron las ocho. [Tabla completa, condiciones y límites del ensayo](docs/lnr/PRUEBAS.md#sondeo-de-botones).

</details>

### El altavoz, los auriculares y la pantalla

La SF3500 tiene **un solo altavoz**. En un juego con el sonido repartido entre izquierda y derecha puedes perderte un efecto entero si solo escuchas uno de los canales. Vamos, que puedes ver la explosión y apenas oírla.

| Audio del juego | Formato de pantalla |
|:---:|:---:|
| [![Audio del juego en estéreo](docs/lnr/img/audio.png)](docs/lnr/img/audio.png) | [![Formato definido por el núcleo](docs/lnr/img/pantalla.png)](docs/lnr/img/pantalla.png) |

- **START → Partidas → Audio del juego**. Con **Mono** se mezclan los dos canales. Cuando enchufes unos auriculares al conector de 3,5 mm, elige **Estéreo**. El cambio es manual.
- **START → Partidas → Formato de pantalla**. Deja **Núcleo** para usar la proporción que indica el emulador. Si prefieres una proporción fija, puedes forzar **4:3** o **[16:9](docs/lnr/img/formato.png)**. El propio juego puede incluir franjas negras.

Cierra y vuelve a abrir el juego después de cambiar estos ajustes. PicoArch los aplica al arrancar, incluso si habías guardado otra configuración para ese juego. Puedes conservar tus archivos de configuración. Los emuladores independientes, como PCSX4ALL, tienen sus propios ajustes.

### De la pantalla de arranque al menú

Aquí fue donde me vine arriba. Quería que el menú pareciese una continuación de la pantalla de arranque de LaNaveRETRO. De ahí salen el atardecer, la cuadrícula de neón y el tema **Retrowave-LNR**. Y para una pantallita así recuperé una de las cosas que más me habían gustado al trabajar en [N64ever-LNR](https://github.com/PaPer-DJ/N64FlashcartMenu-N64ever-LNR), la letra **Atkinson Hyperlegible**.

| Arranque de LaNaveRETRO | Retrowave y Atkinson Hyperlegible |
|:---:|:---:|
| [![Imagen de arranque SF3500 Retro Gaming en neón](docs/lnr/img/arranque.png)](docs/lnr/img/arranque.png) | [![Apariencia, tema Retrowave y tamaño de letra](docs/lnr/img/apariencia.png)](docs/lnr/img/apariencia.png) |

Pulsa **START**. A la izquierda tienes las secciones con sus iconos. A la derecha, los ajustes. Abajo verás una explicación de lo que hace la opción que tienes marcada. Entras con **A**, cambias el valor con la cruceta y vuelves con **B**.

Puedes probar los temas de TreeFrogUI desde **Apariencia → Tema**. Y cuando quieras volver, que yo creo que vas a tardar poquito, elige **Retrowave-LNR**.

<a id="aprovechad-vuestras-carátulas"></a>

### Aprovecha tus carátulas

Yo ya tenía las cajas, capturas y logotipos de mis juegos organizados para EmulationStation. ¿De verdad tenía que volver a preparar miles de imágenes para esta consola?

| Cajas | Capturas | Logos |
|:---:|:---:|:---:|
| [![Vista de caja de Neon Rally](docs/lnr/img/cajas.png)](docs/lnr/img/cajas.png) | [![Vista de captura con una carrera al atardecer](docs/lnr/img/capturas.png)](docs/lnr/img/capturas.png) | [![Logotipo transparente de Neon Rally](docs/lnr/img/logos.png)](docs/lnr/img/logos.png) |
| `media/boxes` | `media/images` | `media/wheels` |

Si ya has preparado una colección con [Skraper](https://www.skraper.net/) o la tienes en una distribución con EmulationStation, comprueba cómo se llaman las carpetas. Con esta estructura puedes copiar las imágenes tal cual y elegir **START → Biblioteca → Imágenes de juego → Cajas, Capturas o Logos**. Los *wheels* son esos logotipos recortados con el título del juego.

Fíjate en **BC Racers** para 32X. Mantén el nombre completo del juego, incluidos los espacios y la región. Al guardar la imagen, cambia `.zip` por `.png`.

| Contenido | Ruta en la microSD |
|---|---|
| Juego | `roms/32x/BC Racers (USA).zip` |
| Caja | `roms/32x/media/boxes/BC Racers (USA).png` |
| Captura | `roms/32x/media/images/BC Racers (USA).png` |
| Logo | `roms/32x/media/wheels/BC Racers (USA).png` |
| Manual | `roms/32x/media/manuals/BC Racers (USA).pdf` |

No hace falta tener las tres imágenes. Si falta la elegida, el menú busca también en `.res` y en las rutas clásicas. Puedes elegir **Clásico** o **Sin imagen**. La carátula aprovecha hasta 348 × 330 píxeles sin deformarse ni repetir el nombre debajo.

**Ahora mantén pulsada la cruceta, suéltala y vuelve hacia atrás.** Ahí se nota el trabajo que hay detrás de la galería. En la lista de juegos, la consola aprovecha las pausas para ir preparando hasta **10 imágenes hacia donde avanzas y 5 en sentido contrario**. Si cambias de dirección, cambia la prioridad.

La caché de la lista utiliza hasta **2 MiB de RAM** y se adapta si falta memoria. Lo que ya está preparado aparece al instante. Para lo que falta, he bajado la espera de **500 a 250 ms**. Así puedes pasar a toda pastilla por una lista larga sin tener que guardar una copia de cada carátula en la microSD.

### Títulos de EmulationStation y Skraper

Si en `roms/cps1/gamelist.xml` tienes una entrada con `<path>./3wonders.zip</path>` y `<name>Three Wonders</name>`, verás **Three Wonders**. Puedes buscar por título o por archivo. El juego, sus carátulas, el manual y las partidas siguen usando la ruta original. Si falta el XML o una entrada, puedes seguir navegando con el nombre habitual.

El menú crea un índice local en `frogui/.cache` al abrir la carpeta. Mientras te desplazas, consulta los nombres en memoria. Si tras cambiar el XML no ves los nuevos nombres, usa **START → Biblioteca → Avanzado → Reconstruir caché**. Las fichas con sinopsis quedan para más adelante.

### Favoritos primero

Cuando salgo de *Three Wonders*, lo normal es que me apetezca probar otro de CPS1. Tener que entrar de nuevo en Juegos, buscar el sistema y recorrer toda la lista otra vez me ponía de los nervios.

| Volver a la lista | Favoritos primero |
|:---:|:---:|
| [![Biblioteca, ajuste Volver a la lista activado](docs/lnr/img/regreso.png)](docs/lnr/img/regreso.png) | [![Biblioteca, ajuste Favoritos primero activado](docs/lnr/img/favoritos.png)](docs/lnr/img/favoritos.png) |

- **Volver a la lista** viene activado. Sal de la partida por el menú de pausa y volverás al mismo sistema, con el juego que acabas de cerrar seleccionado.
- **Favoritos primero** viene activado. Pulsa **Y** para marcar un juego. La estrella sube al principio y el cursor se queda en el siguiente juego de la lista original. Puedes seguir marcando sin volver a buscar tu posición. Para cambiar el orden, entra en **START → Biblioteca**.

### Ordenar los sistemas

Te he dejado los sistemas como a mí me gusta tenerlos. Primero las recreativas, después Atari, las portátiles y las de sobremesa agrupadas por marca. Sega con Sega, Nintendo con Nintendo, las Game Boy en su orden y, al final, PlayStation y PSP. Ahora bien, si tú quieres tener la Mega Drive la primera, faltaría más.

| Lista con vista previa | Cuadrícula de sistemas |
|:---:|:---:|
| [![Lista con el icono grande de la recreativa de CPS1](docs/lnr/img/sistemas-lista.png)](docs/lnr/img/sistemas-lista.png) | [![Los mismos sistemas en cuadrícula con CPS1 seleccionado](docs/lnr/img/sistemas-iconos.png)](docs/lnr/img/sistemas-iconos.png) |

En **Sistemas**, pulsa **Y** o **L2** para alternar entre la lista con el icono grande a la derecha y la cuadrícula. También puedes cambiarlo en **START → Biblioteca → Vista de sistemas**. Recuerda que dentro de una lista de juegos la **Y** marca favoritos.

| Mover un sistema con la cruceta | Alternativas para PlayStation |
|:---:|:---:|
| [![Mover un sistema con la cruceta](docs/lnr/img/ordenar.png)](docs/lnr/img/ordenar.png) | [![Alternativas para PlayStation](docs/lnr/img/nucleos.png)](docs/lnr/img/nucleos.png) |

1. Abre **START → Biblioteca → Ordenar sistemas**.
2. Pulsa **A** para coger un sistema, muévelo con la cruceta y pulsa **A** para soltarlo.
3. **START** guarda el orden, **B** cancela y **X** recupera el orden automático por familias.

También he reorganizado el selector de emuladores. Pulsa **SELECT** sobre un juego y verás primero los núcleos recomendados para ese sistema. En PlayStation, **Por defecto** abre PCSX4ALL. Para probar **PCSX ReARMed (Libretro)**, baja una posición si lo tienes instalado. Los juegos que prepares con [PSXPackagerLNR](https://github.com/PaPer-DJ/PSXPackagerLNR) puedes ponerlos en `roms/ps1`.

### Manuales y música

| Biblioteca | Opciones del juego |
|:---:|:---:|
| [![Selector del tipo de imagen y ayuda con la ruta de las cajas](docs/lnr/img/biblioteca.png)](docs/lnr/img/biblioteca.png) | [![Opción Consultar manual encima de la selección de núcleo](docs/lnr/img/manuales.png)](docs/lnr/img/manuales.png) |

Si tienes el manual del juego en PDF, guárdalo en `media/manuals` con el mismo nombre que el juego, como en el [ejemplo de BC Racers](#aprovecha-tus-carátulas). Selecciona el juego y pulsa **SELECT → Consultar manual → A**. La opción aparece cuando están disponibles el PDF y el lector MuPDF.

Desde **Apps** puedes abrir la [guía de bolsillo de TreeFrogLNR](assets/lnr/TreeFrogLNR-Guia.pdf). CLEAN-Base incluye el lector MuPDF. Para el PC tienes el [manual ilustrado completo](docs/lnr/TreeFrogLNR-Manual.pdf).

### Batería, reloj y partidas

| Porcentaje estimado de batería | Avance del reloj al reiniciar |
|:---:|:---:|
| [![Indicador LNR y color por nivel](docs/lnr/img/bateria.png)](docs/lnr/img/bateria.png) | [![Avance del reloj al reiniciar](docs/lnr/img/reloj.png)](docs/lnr/img/reloj.png) |

- **Pantalla y sonido → Indicador de batería**. Puedes conservar el icono original o elegir LNR. El porcentaje es una estimación y se actualiza como máximo una vez por minuto. Con **Color por nivel** se pone rojo al llegar al **38 %** mientras se descarga. Si lo ves en rojo, guarda la partida. Mi unidad llegó a apagarse cuando aún marcaba un 36 %.
- **Partidas → Reloj emulado → Avance al reiniciar**. La consola desconoce cuánto tiempo ha pasado apagada. Al arrancar suma **5 segundos** a la última hora guardada. La cruceta cambia el valor de 5 en 5 segundos. Mantén **X** para minutos o **Y** para horas. Con **0 s** se desactiva. Si actualizas desde una versión antigua, el ajuste inicial de 0 minutos pasa a 5 segundos. Los valores positivos se convierten a segundos.
- **Reanudación rápida, autoguardado y carga automática** vienen desactivados de serie. Al actualizar, el menú recupera sus ajustes iniciales. Si usabas alguna de estas opciones, vuelve a activarla en **START → Partidas**. Tus partidas guardadas se conservan.
- Los **[registros de diagnóstico](docs/lnr/img/registros.png)** vienen apagados. Si quieres investigar un tirón, te explico [qué registra cada nivel](docs/lnr/PRUEBAS.md#elegir-cuánto-registrar) y cómo reproducir la prueba.

<details>
<summary>De dónde salen las capturas y por qué algunas ponen BETA</summary>

Las capturas del menú se pueden ampliar. Se hicieron con el perfil SF3500 a 854 × 480 en QEMU. El arranque es la imagen incluida en la tarjeta. El inicio, los ajustes de Partidas, Registros, el reloj, Biblioteca y los selectores de orden y núcleos corresponden a la beta.5. Otras vistas de la colección se conservan de la beta.4. La portada actual indica **1.0.0**. La batería y la colección son datos de prueba. *Neon Rally* y sus tres ilustraciones son ejemplos ficticios.

</details>

[Volver a la instalación](#instalación) · [Abrir la guía de bolsillo](assets/lnr/TreeFrogLNR-Guia.pdf) · [Ir a las descargas](#descargas)

## Versiones y pruebas

**[TreeFrogLNR](https://github.com/PaPer-DJ/TreeFrogLNR)** es el sitio para instalar y actualizar la consola. Aquí reúno el menú, el lanzador, PicoArch y las herramientas del PC. En **[TreeFrogLNR-UI](https://github.com/PaPer-DJ/TreeFrogLNR-UI)** desarrollo la interfaz, las vistas, la biblioteca y los controles de los menús.

La **1.0.0** es la primera versión estable. Si encuentras algún problema, cuéntame qué base has elegido, qué juego y emulador has usado y en qué momento notas el problema.

[Pruebas, resultados y limitaciones](docs/lnr/PRUEBAS.md) · [Plantilla para compartir una prueba](docs/lnr/PRUEBAS.md#plantilla-para-compartir-resultados) · [Cómo compilar](docs/lnr/COMPILAR.md) · [Código de la distribución 1.0.0](https://github.com/PaPer-DJ/TreeFrogLNR/tree/lnr-v1.0.0) · [Código del menú 1.0.0](https://github.com/PaPer-DJ/TreeFrogLNR-UI/tree/aafcf182cf45470a853be9e645b7a4d9e3303e18)

<details>
<summary><strong>De la primera beta a la 1.0.0</strong></summary>

| Versión | Qué se incorporó |
|---|---|
| **[1.0.0 estable](release-notes.md)** | Versión validada en SF3500. Bases completas, Installer 0.1.6 y documentación para la versión final. |
| **[1.0 RC4](https://github.com/PaPer-DJ/TreeFrogLNR/releases/tag/lnr-v1.0.0-rc.4)** | Instalador para Windows, español completo, Favoritos primero e índice de títulos de gamelist.xml. |
| **[1.0 RC3](https://github.com/PaPer-DJ/TreeFrogLNR/releases/tag/lnr-v1.0.0-rc.3)** | Banco MIDI opcional, inicio limpio de VICE, recursos verificados y detección de la RC3. |
| **[1.0 RC2](https://github.com/PaPer-DJ/TreeFrogLNR/releases/tag/lnr-v1.0.0-rc.2)** | Una CLEAN-Base en 7z por revisión, carpetas de herramientas y documentación separadas, guías actualizadas y la identificación de RC2 en el menú. |
| **[1.0 RC1](https://github.com/PaPer-DJ/TreeFrogLNR/releases/tag/lnr-v1.0.0-rc.1)** | Un ZIP completo por revisión, Update para instalaciones compatibles, detector, BIOS Manager y verificación de la microSD. |
| **[v0.1.0-beta.5](https://github.com/PaPer-DJ/TreeFrogLNR/releases/tag/lnr-v0.1.0-beta.5)** | Sondeo rápido, Turbo LNR, precarga, orden de sistemas y núcleos, aviso al 38 %, formato de pantalla y reloj en segundos. |
| **[v0.1.0-beta.4](https://github.com/PaPer-DJ/TreeFrogLNR/releases/tag/lnr-v0.1.0-beta.4)** | Primera beta pública. Integra los ensayos hasta D7, vuelta a la lista, favoritos primero, batería, rendimiento y registros. |
| v0.1.0-beta.3 | Vistas de sistemas, manuales, carátulas más grandes, audio, formato y arranque LNR. |
| v0.1.0-beta.2 | Retrowave, Atkinson Hyperlegible y galerías por sistema. |
| v0.1.0-beta.1 | Primera compilación de LaNaveRETRO probada en una SF3500. |

La consola muestra **1.0.0**. La versión técnica es `v1.0.0`. Puedes consultar el [historial de cambios](CHANGELOG.md). Usaremos `v1.0.1` para correcciones y `v1.1.0` para nuevas funciones. Las etiquetas empiezan por `lnr-` para distinguirlas de las heredadas.

</details>

## De dónde viene TreeFrogLNR

Nada de esto habría sido posible sin el trabajo que hay detrás de TreeFrogUI. Gracias a **Tomasz Zubertowski, Desoxyn, Q_ta**, neonloop y a quienes mantienen [TreeFrogUI](https://github.com/tzubertowski/TreeFrogUI), [FrogUI](https://github.com/tzubertowski/FrogUI) y [PicoArch](https://github.com/tzubertowski/TreeFrogUI_picoarch). Esta adaptación de LaNaveRETRO cambia la interfaz, el lanzador y la integración de PicoArch. Los emuladores conservan la autoría de sus proyectos. Las capturas muestran iconos de **Pixel by Jeltron**.

[Repositorio del menú](https://github.com/PaPer-DJ/TreeFrogLNR-UI) · [Documentación original de TreeFrogUI](README-TreeFrogUI.md) · [Colaboradores y créditos originales](README-TreeFrogUI.md#contributors) · [Licencias](LICENSE.md) · [Atkinson Hyperlegible](sdcard/frogui/fonts/Atkinson-LICENSE.txt)

La interfaz mantiene la licencia [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es). Cada componente conserva su propia licencia.
