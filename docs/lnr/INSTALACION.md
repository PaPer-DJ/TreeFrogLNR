# Cómo instalar TreeFrogLNR en la SF3500

**LaNaveRETRO · 1.0 RC1 · Versión en pruebas** · [Volver a la portada](../../README.md) · [Detector de microSD](https://paper-dj.github.io/TreeFrogLNR/) · [BIOS Manager](https://paper-dj.github.io/TreeFrogLNR/bios/)

Si acabáis de comprar la consola y os habéis encontrado con tres descargas que se llaman casi igual, estáis en el sitio correcto. Vamos a averiguar cuál os sirve y a dejar una tarjeta nueva lista para jugar. **La original solo la vamos a leer.** Guardadla después como copia de seguridad.

[Guía rápida en PDF](TreeFrogLNR-Inicio.pdf) · [Manual completo en PDF](TreeFrogLNR-Manual.pdf)

**Tened a mano** un PC con Windows y Chrome o Edge, un lector de microSD, una tarjeta nueva de marca reconocida y [7-Zip](https://www.7-zip.org/) para extraer los archivos.

- **[Mi PC lee la tarjeta](#1-averiguad-qué-sf3500-os-ha-tocado)**. Empezad por el detector.
- **[No puedo leer la original o venía sin tarjeta](#si-el-pc-no-reconoce-la-tarjeta)**. Os explico en qué orden probar las tres revisiones.
- **[Ya tengo TreeFrogLNR](#actualizar-sin-empezar-de-cero)**. Podéis actualizar sin formatear.

## Instalación

### 1. Averiguad qué SF3500 os ha tocado

Podéis tener dos consolas aparentemente idénticas encima de la mesa, pasar la tarjeta de una a otra y que la segunda se quede con la pantalla negra. **La base** es el conjunto de archivos que necesita la consola para arrancar. Para la SF3500 tenemos tres, **Rev01, Rev02 y Rev03**. Si vuestra consola arranca con la Rev01, usad la Rev01. Subir de número aquí no mejora el rendimiento.

> [!WARNING]
> **La microSD que viene de serie es MUY mala.** En la comunidad de LaNaveRETRO hemos visto tarjetas que no han durado ni dos encendidos y otras que ya venían corruptas. Si la vuestra funciona, aprovechad para hacer una copia. Si Windows os pide formatearla o repararla, **cancelad**. Nunca hagáis estas pruebas sobre la original.

Para ahorraros tener que buscar archivos y comparar versiones a mano, he preparado el **[Detector de microSD de LaNaveRETRO](https://paper-dj.github.io/TreeFrogLNR/)**. No tenéis que instalar nada en el PC.

1. Apagad la consola, sacad la microSD que venía con ella y pinchadla en el ordenador con un lector de tarjetas.
2. Abrid el [detector](https://paper-dj.github.io/TreeFrogLNR/) en Chrome o Edge de escritorio y pulsad **Seleccionar microSD**.
3. En **Este equipo**, abrid la unidad de la tarjeta y pulsad **Seleccionar carpeta** en cuanto veáis `cubegm` y `rootfs`. No entréis en ninguna de las dos. A ese primer nivel lo llamamos **raíz**.
4. Si aparece **Coincidencia**, apuntad el modelo y la revisión. Por ejemplo, si sale **SF3500 v1.1 b**, os ofrecerá **Descargar CLEAN-Base · Rev03 (.zip)**. Pulsadlo para guardar el sistema completo en el PC. Si ya lo tenéis, id directamente al [paso 3](#3-extraed-el-zip-en-el-pc).
5. Antes de retirar la tarjeta, copiad todo lo que podáis al PC, incluidas las partidas y las carpetas ocultas. En Windows 11 se muestran desde **Ver → Mostrar → Elementos ocultos**. Expulsad la microSD original y guardadla.

El detector comprueba 11 rutas en el PC sin subir archivos a Internet. Identifica el software que lleva la tarjeta. Como varias placas pueden compartirlo, lo importante es analizar una tarjeta que ya os haya arrancado o una copia de ella.

> [!CAUTION]
> **Ojo con la SF3000 HD.** En la comunidad LNR hemos encontrado unidades vendidas como SF3500 que resultaron ser **SF3000 HD**. Son menos habituales y necesitan otro arranque. Si el detector indica SF3000 HD, **parad aquí**. De momento, ninguno de los tres paquetes de esta página cubre ese modelo. Si el vuestro tiene HDMI, [puede aparecer como SF3500 en el registro de arranque](../../install.md) porque ambas comparten pantalla y controlador. Podéis consultar las referencias de [SF3000 HD con HDMI](https://paper-dj.github.io/TreeFrogLNR/#instalacion-sf3000hd) y [sin HDMI](https://paper-dj.github.io/TreeFrogLNR/#instalacion-sf3000no).

**¿Os ha reconocido una de las tres SF3500?** [Id al paso 2, las descargas](#descargas). El apartado siguiente es para quienes se han quedado sin tarjeta.

### Si el PC no reconoce la tarjeta

Si Windows os pide formatear la tarjeta de fábrica, **cancelad**. Probad primero otro lector o puerto USB. Si habíais guardado una copia, arrastrad la carpeta al detector. Cuando la tarjeta viene dañada de fábrica, puede faltar precisamente el archivo que nos permitiría reconocerla.

**Si no queda una copia utilizable y todo apunta a que es una SF3500**, toca probar las bases a mano en una **microSD nueva**. Os recomiendo este orden.

1. **Rev03** es la más reciente de las tres y la que más nos estamos encontrando en la comunidad.
2. **Rev02** si la anterior no arranca después de haber verificado bien la copia.
3. **Rev01** si tampoco funciona la Rev02.

Descargad **una sola revisión** de la [tabla](#descargas) y haced los pasos 2 a 5 completos. No paséis a la siguiente si la primera funciona.

También podéis usar el [detector sin tarjeta](https://paper-dj.github.io/TreeFrogLNR/#instalacion). Pulsad **Sin tarjeta o el PC no la reconoce**. En **Instrucciones de instalación → Consultar la guía sin microSD**, elegid la revisión. Aparecerá el enlace a un solo ZIP. La selección manual os enseña los pasos, pero solo al probar el arranque sabréis si esa base os sirve.

[![Selector manual del detector. Rev03 seleccionada, con una sola descarga para la SF3500 v1.1 b](img/detector-clean-base-rc1.png)](img/detector-clean-base-rc1.png)

Para cambiar de revisión, apagad la consola, dejad vacía la tarjeta de pruebas y empezad de nuevo con la siguiente fila. **Nunca mezcléis archivos de dos revisiones.** Cuando funcione, apuntad la revisión y guardad el ZIP de esa revisión. Si fallan las tres, revisad el lector, el formato y la posibilidad de que sea una SF3000 HD antes de seguir.

<details>
<summary><strong>El PC sí lee la tarjeta, pero el detector no identifica la base con seguridad</strong></summary>

Si os sale **Coincidencia con aviso**, **Sin base**, **Parcial**, **Ambigua**, **Sin confirmar** o **Revisar**, abrid **Ver informe** antes de descargar nada. Si elegisteis la carpeta que contiene vuestra copia y dentro hay otra carpeta más, entrad un nivel hasta ver `cubegm` y `rootfs` juntas. Conceded acceso de lectura y pulsad **Volver a analizar**. Si el informe señala archivos de distintas revisiones o un perfil de arranque incompatible, conservad la instalación que funciona y consultadlo antes de sustituir nada. Podéis [compartir los datos de la prueba](PRUEBAS.md#plantilla-para-compartir-resultados) sin enviar juegos ni partidas.

</details>

## Descargas

**¿Ya usáis TreeFrogLNR o TreeFrogUI v2.0.0_g con el perfil SF3500?** Id directamente a [Actualizar sin empezar de cero](#actualizar-sin-empezar-de-cero). Si tenéis el menú de fábrica o una tarjeta vacía, seguid aquí. [Volved al detector](#instalación) si aún no sabéis qué revisión elegir.

### 2. Descargad solo el ZIP de vuestra revisión

**CLEAN-Base es el sistema completo, ya preparado para copiar.** Incluye el arranque, la interfaz de LaNaveRETRO, los emuladores y las herramientas. Si ya lo descargasteis desde el detector, seguid con el paso 3.

| Si el detector indica… | Descargad solo este ZIP |
|---|---|
| SF3500 v1.1 b | [**CLEAN-Base · Rev03**](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.1/TreeFrogLNR-CLEAN-Base-SF3500-Rev03-v1.0.0-rc.1.zip) |
| SF3500 v1.1 | [**CLEAN-Base · Rev02**](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.1/TreeFrogLNR-CLEAN-Base-SF3500-Rev02-v1.0.0-rc.1.zip) |
| SF3500 estándar | [**CLEAN-Base · Rev01**](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.1/TreeFrogLNR-CLEAN-Base-SF3500-Rev01-v1.0.0-rc.1.zip) |

Por ejemplo, para la **SF3500 v1.1 b** el archivo se llama `TreeFrogLNR-CLEAN-Base-SF3500-Rev03-v1.0.0-rc.1.zip`. En la [publicación de GitHub](https://github.com/PaPer-DJ/TreeFrogLNR/releases/tag/lnr-v1.0.0-rc.1), *Assets* es la lista de archivos. Los enlaces *Source code* son para descargar el código de desarrollo. Para la consola elegid el ZIP con **CLEAN-Base** y vuestra revisión.

<details>
<summary><strong>Cómo saber si el ZIP se ha descargado bien</strong></summary>

En el [detector en línea](https://paper-dj.github.io/TreeFrogLNR/#checksum), abrid **Comprobar una descarga .7z o .zip → Elegir archivo comprimido**. Seleccionad el ZIP de CLEAN-Base. El detector calcula su huella SHA-256 en vuestro PC. Comparad el resultado con el nombre y la revisión que habéis elegido. Si no coincide con la [lista de huellas de CLEAN-Base](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.1/CLEAN-Base-SHA256.txt), repetid la descarga antes de continuar.

</details>

### 3. Extraed el ZIP en el PC

1. En Descargas, haced clic derecho sobre el ZIP → **7-Zip → Extraer en…**. [7-Zip es gratuito](https://www.7-zip.org/). En Windows 11 puede que antes tengáis que pulsar **Mostrar más opciones**.
2. Esperad a que termine y abrid la carpeta extraída. Si aparece una carpeta con el nombre de la descarga, entrad en ella hasta ver juntas `01_MICROSD` y `_02_VERIFICAR.html`. Si 7-Zip avisa de un error, comprobad el ZIP antes de usarlo.
3. Dejad esa ventana abierta. En el paso 5 copiaremos solo el contenido de `01_MICROSD`. El resto se queda en el PC.

| En la carpeta extraída | Para qué sirve |
|---|---|
| `_01_LEEME-README.txt` | Primeros pasos de vuestra revisión. |
| `01_MICROSD` | Contiene todo lo que hay que copiar a la tarjeta nueva. |
| `_02_VERIFICAR.html` | Comprueba la copia antes de encender la consola. |
| `02_INFO-TOOLS` | Detector, BIOS Manager, guía rápida y manual completo en PDF. |
| `03_LICENCIAS` | Créditos, licencias y referencias de los componentes. |

### 4. Preparad la microSD nueva

> [!WARNING]
> **Formatear borra todo lo que hay en la unidad elegida.** Retirad la original y desconectad los demás discos USB para evitar confusiones. Poned una microSD nueva de marca reconocida y comprobad su letra y capacidad en **Este equipo**.

Usad el esquema **MBR** con una sola partición en **FAT32**. Si la tarjeta ya usa MBR, haced clic derecho sobre ella en Windows → **Formatear…**. Elegid **FAT32** en «Sistema de archivos» y **32 KB (32.768 bytes)** en «Tamaño de unidad de asignación». Si todo coincide, comprobad la unidad otra vez y pulsad **Iniciar**. Si os falta alguna opción o no sabéis qué es MBR, desplegad las instrucciones de Rufus.

<details>
<summary><strong>Windows solo me ofrece exFAT o NTFS, o no sé si la tarjeta usa MBR</strong></summary>

Cancelad esa ventana y abrid [Rufus para Windows](https://rufus.ie/es/). Lo vamos a utilizar únicamente para formatear. Dejad el ZIP en el PC.

| Campo de Rufus | Qué elegir |
|---|---|
| Dispositivo | Vuestra **microSD nueva**. Revisad la capacidad otra vez. |
| Elección de arranque | No auto-ejecutable (*Non bootable*) |
| Esquema de partición | MBR |
| Sistema de archivos | FAT32 o Large FAT32 |
| Tamaño del clúster | 32 kilobytes |

Pulsad **Empezar**, aceptad el borrado de la tarjeta nueva y esperad a que termine. Cerrad Rufus.

</details>

### 5. Copiad, verificad y encended la consola

Abrid `01_MICROSD` en el ordenador, seleccionad **todo lo que hay dentro** y copiadlo a la tarjeta, incluidas las carpetas vacías y los ficheros ocultos. En Windows 11 podéis activar **Ver → Mostrar → Elementos ocultos**.

Si Windows pide sustituir archivos, parad. Comprobad que habéis abierto la unidad de la tarjeta nueva y vacía.

Si vuestra tarjeta es la unidad `E:\`, al abrirla debéis ver `MD`, `cubegm`, `frogui`, `roms`, `rootfs`, `autorun.ico` y `autorun.inf`. Fijaos en la diferencia.

| Así queda bien | Así sobra una carpeta |
|---|---|
| `E:\cubegm\` | `E:\01_MICROSD\cubegm\` |

<img src="img/ranita-lnr.png" align="right" width="82" alt="Icono de la rana de LaNaveRETRO para la microSD">

Al volver a conectar la tarjeta, Windows puede enseñaros esta ranita y el nombre **TreeFrogLNR**. Si no aparece, tranquilos. Lo que nos dice si se ha copiado todo bien es el verificador.

1. Expulsad la tarjeta de forma segura y volved a conectarla al PC. En la carpeta que extrajisteis en el PC, junto a `01_MICROSD`, abrid **`_02_VERIFICAR.html`** con Chrome o Edge.
2. Pulsad **Verificar la copia completa** y elegid la unidad de la tarjeta nueva. Hacedlo **antes del primer arranque**, porque después la consola ya empieza a guardar ajustes. Buscad el mensaje **La copia coincide con CLEAN-Base**. Si avisa de archivos que faltan o han cambiado, pulsad **Ver incidencias**, revisad la ruta, repetid la copia y verificadla de nuevo antes de encender. Si pone «Carpeta de origen verificada», habéis elegido la carpeta del PC. Repetidlo seleccionando la tarjeta.
3. Expulsad la tarjeta, metedla en la consola apagada y encendedla. Deberíais ver el logo de LaNaveRETRO y el menú **1.0 RC1**. Probad la cruceta, los botones, el volumen y un segundo encendido. Si todo va bien, **ya está instalada**. No hace falta pasar Update.

Si la copia está verificada y la pantalla sigue negra, apagad la consola. Revisad el formato y el ejemplo de `E:\cubegm\`. Si estabais probando a mano, [pasad a la siguiente revisión](#si-el-pc-no-reconoce-la-tarjeta).

### 6. Probad un juego antes de pasar toda la colección

**¿El menú está vacío? Es normal.** Los paquetes públicos vienen sin colección de juegos ni pack de BIOS. Apagad la consola, conectad la tarjeta al PC y poned un juego vuestro en la carpeta de su sistema. Por ejemplo, los de Mega Drive van en **`roms/sega`**. Dejad la carpeta `MD` de la raíz como está, que interviene en el arranque.

Algunos emuladores necesitan una **BIOS**, un archivo del sistema original. Añadid primero vuestros juegos para que el gestor pueda identificar qué sistemas usáis.

1. Abrid **[BIOS Manager](https://paper-dj.github.io/TreeFrogLNR/bios/)**, pulsad **Elegir microSD** y seleccionad la raíz. Veréis automáticamente los archivos pendientes ordenados por prioridad. Fijaos en los que sean necesarios para vuestro núcleo, juego y región.
2. Consultad cada ficha para ver el nombre y la ruta de destino. Las fichas de **RetroBIOS**, cuando están disponibles, os ayudan a identificar el archivo. Usad solo BIOS que tengáis derecho a utilizar. Por ejemplo, con FB Alpha 2012 Neo Geo, `neogeo.zip` va en `roms/neogeo/` junto a los juegos y se deja comprimido.
3. En **Añade tus BIOS**, pulsad **Elegir archivos** para seleccionar ficheros sueltos o **Elegir carpeta de BIOS** si los tenéis juntos en el PC. Revisad los destinos, marcad los archivos que queréis añadir y elegid cómo pasarlos a la tarjeta.

| Opción | Qué hacer |
|---|---|
| **Crear ZIP** | Extraed el ZIP de vuestras BIOS en el PC y copiad su contenido a la raíz de la tarjeta. Conservad los archivos existentes. |
| **Copiar a la microSD** | En Chrome o Edge de escritorio, si el navegador permite escribir en la tarjeta de TreeFrogLNR y los archivos se pueden verificar, revisad la unidad y las rutas. Pulsad **Confirmar copia** y esperad al resultado antes de retirar la tarjeta. El gestor omite los archivos existentes. Si la opción no está disponible, usad **Crear ZIP**. |

Pulsad **Volver a analizar** para comprobar el resultado. Expulsadla de forma segura, ponedla en la consola apagada y probad a guardar una partida, salir y volver a cargarla antes de copiar toda la colección.

En el PC podéis abrir los archivos `02_INFO-TOOLS/# TreeFrogLNR-Detector-Web.html` y `02_INFO-TOOLS/TreeFrogLNR-BIOS-Manager.html` sin conexión. Allí también encontraréis `TreeFrogLNR-Inicio.pdf` y `TreeFrogLNR-Manual.pdf`. Desde **Apps** en la consola se abre la [guía de bolsillo](../../assets/lnr/TreeFrogLNR-Guia.pdf).

## Actualizar sin empezar de cero

Si ya os arranca TreeFrogLNR o **TreeFrogUI v2.0.0_g con el perfil SF3500**, os basta con **[descargar Update para las tres revisiones](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr/dist/TreeFrogLNR-Update-SF3500-v1.0.0-rc.1.zip)**. Si el detector ya os indica que tenéis el menú y el perfil 1.0 RC1, estáis al día para esta edición.

1. Apagad la consola y haced una copia completa de la microSD, incluidas las [partidas y tarjetas de memoria de PlayStation](../cores/save-files.md). **Aquí no se formatea.** Usad un duplicado para las pruebas. CLEAN-Base incluye tarjetas virtuales de PS1 vacías y podríais machacar las vuestras.
2. Extraed **Update** en el PC. Abrid **`01_INSTALAR`** y copiad juntas `cubegm`, `frogui` y `roms` a la raíz de la tarjeta que vais a actualizar. Esta vez sí, combinad las carpetas y aceptad los reemplazos.
3. Expulsad la tarjeta, colocadla en la consola apagada y comprobad **START → Sistema → Versión del menú**. Debe indicar `v1.0.0-rc.1`. [Si algo falla, aquí tenéis cómo recuperar la instalación](LEEME.txt).

[SHA-256 de Update](../../dist/SHA256SUMS.txt) · [SHA-256 de CLEAN-Base](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.1/CLEAN-Base-SHA256.txt) · [Ver todas las versiones](https://github.com/PaPer-DJ/TreeFrogLNR/releases)

[Volver al manual ilustrado del menú](../../README.md#un-paseo-por-la-consola) · [Guía rápida en PDF](TreeFrogLNR-Inicio.pdf) · [Manual completo en PDF](TreeFrogLNR-Manual.pdf)
