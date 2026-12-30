# Cómo instalar TreeFrogLNR en la SF3500

**LaNaveRETRO · 1.0 RC1 · Versión en pruebas** · [Volver a la portada](../../README.md) · [Detector de microSD](https://paper-dj.github.io/TreeFrogLNR/) · [BIOS Manager](https://paper-dj.github.io/TreeFrogLNR/bios/)

Si acabáis de comprar la consola y os habéis encontrado con tres descargas que se llaman casi igual, estáis en el sitio correcto. Vamos a averiguar cuál os sirve y a dejar una tarjeta nueva lista para jugar. **La original solo la vamos a leer.** Guardadla después como copia de seguridad.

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
4. Si aparece **Coincidencia**, apuntad el modelo y la revisión. Por ejemplo, si sale **SF3500 v1.1 b**, os ofrecerá **Descargar System · Rev03**. Ese es el asistente que os corresponde. Si ya lo habéis descargado, guardadlo en el PC para el paso 2.
5. Antes de retirar la tarjeta, copiad todo lo que podáis al PC, incluidas las partidas y las carpetas ocultas. En Windows 11 se muestran desde **Ver → Mostrar → Elementos ocultos**. Expulsad la microSD original y guardadla.

El detector comprueba 11 rutas en el PC sin subir archivos a Internet. Identifica el software que lleva la tarjeta. Como varias placas pueden compartirlo, lo importante es analizar una tarjeta que ya os haya arrancado o una copia de ella.

> [!CAUTION]
> **Hay una cuarta variante que nos ha dado algún quebradero de cabeza.** En la comunidad LNR hemos encontrado unidades vendidas como SF3500 que resultaron ser **SF3000 HD**. Son menos habituales y necesitan otro arranque. Si el detector indica SF3000 HD, **parad aquí**. De momento, ninguno de los tres paquetes de esta página cubre ese modelo. Si el vuestro tiene HDMI, [puede aparecer como SF3500 en el registro de arranque](../../install.md) porque ambas comparten pantalla y controlador. Podéis consultar las referencias de [SF3000 HD con HDMI](https://paper-dj.github.io/TreeFrogLNR/#instalacion-sf3000hd) y [sin HDMI](https://paper-dj.github.io/TreeFrogLNR/#instalacion-sf3000no).

**¿Os ha reconocido una de las tres SF3500?** [Id al paso 2, las descargas](#descargas). El apartado siguiente es para quienes se han quedado sin tarjeta.

### Si el PC no reconoce la tarjeta

Si Windows os pide formatear la tarjeta de fábrica, **cancelad**. Probad primero otro lector o puerto USB. Si habíais guardado una copia, arrastrad la carpeta al detector. Cuando la tarjeta viene dañada de fábrica, puede faltar precisamente el archivo que nos permitiría reconocerla.

**Si no queda una copia utilizable y todo apunta a que es una SF3500**, toca probar las bases a mano en una **microSD nueva**. Os recomiendo este orden.

1. **Rev03** es la más reciente de las tres y la que más nos estamos encontrando en la comunidad.
2. **Rev02** si la anterior no arranca después de haber verificado bien la copia.
3. **Rev01** si tampoco funciona la Rev02.

Empezad con **una sola fila** de la [tabla de descargas](#descargas) y haced los pasos 2 a 5 completos.

También podéis abrir el [detector sin tarjeta](https://paper-dj.github.io/TreeFrogLNR/#instalacion), desplegar **Instrucciones de instalación** y elegir la revisión en **Consultar la guía sin microSD**. Así veréis las instrucciones y las descargas de esa revisión. La prueba de arranque os dirá si habéis acertado.

Para cambiar de revisión, apagad la consola, dejad vacía la tarjeta de pruebas y empezad de nuevo con la siguiente fila. **Nunca mezcléis archivos de dos revisiones.** Cuando funcione, apuntad la revisión y guardad el ZIP que habéis generado. Si fallan las tres, revisad el lector, el formato y la posibilidad de que sea una SF3000 HD antes de seguir.

<details>
<summary><strong>El PC sí lee la tarjeta, pero el detector no identifica la base con seguridad</strong></summary>

Si os sale **Coincidencia con aviso**, **Sin base**, **Parcial**, **Ambigua**, **Sin confirmar** o **Revisar**, abrid **Ver informe** antes de descargar nada. Si elegisteis la carpeta que contiene vuestra copia y dentro hay otra carpeta más, entrad un nivel hasta ver `cubegm` y `rootfs` juntas. Conceded acceso de lectura y pulsad **Volver a analizar**. Si el informe señala archivos de distintas revisiones o un perfil de arranque incompatible, conservad la instalación que funciona y consultadlo antes de sustituir nada. Podéis [compartir los datos de la prueba](PRUEBAS.md#plantilla-para-compartir-resultados) sin enviar juegos ni partidas.

</details>

## Descargas

**¿Ya usáis TreeFrogLNR o TreeFrogUI v2.0.0_g con el perfil SF3500?** Id directamente a [Actualizar sin empezar de cero](#actualizar-sin-empezar-de-cero). Si tenéis el menú de fábrica o una tarjeta vacía, seguid aquí. [Volved al detector](#instalación) si aún no sabéis qué revisión elegir.

### 2. Descargad los tres archivos en el PC

**System** es el asistente que prepara vuestra instalación. Ocupa muy poco porque reúne en el ordenador los archivos de arranque de vuestra consola, los emuladores de TreeFrogUI y mis modificaciones. Elegid **los dos archivos de la misma fila**. Si ya habéis descargado System desde el detector, solo os faltan ② y ③.

| Si el detector dice… | ① Asistente de LaNaveRETRO | ② Base original de esa revisión |
|---|---|---|
| SF3500 v1.1 b | [**System Rev03** · ZIP](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr/dist/TreeFrogLNR-System-SF3500-Rev03-v1.0.0-rc.1.zip) | [SF3500_sdcard_v1.1_b.7z](https://github.com/Q-ta-s/q-ta-s.github.io/releases/download/sf3500_2/SF3500_sdcard_v1.1_b.7z) |
| SF3500 v1.1 | [**System Rev02** · ZIP](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr/dist/TreeFrogLNR-System-SF3500-Rev02-v1.0.0-rc.1.zip) | [SF3500_sdcard_v1.1.7z](https://github.com/Q-ta-s/q-ta-s.github.io/releases/download/sf3500_1/SF3500_sdcard_v1.1.7z) |
| SF3500 estándar | [**System Rev01** · ZIP](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr/dist/TreeFrogLNR-System-SF3500-Rev01-v1.0.0-rc.1.zip) | [SF3500_sdcard.7z](https://github.com/Q-ta-s/q-ta-s.github.io/releases/download/sf3500/SF3500_sdcard.7z) |

**③ [Descargad TreeFrogUI_v2.0.0_g.zip](https://github.com/tzubertowski/TreeFrogUI/releases/download/v2.0.0_g/TreeFrogUI_v2.0.0_g.zip)**. Este es común a las tres revisiones. Guardadlo **sin descomprimir**. Si probáis otra revisión, reutilizad este mismo archivo.

¿Ya tenéis una copia limpia de fábrica de vuestra revisión? Podéis usarla en lugar del archivo ②. Utilizad únicamente archivos que tengáis derecho a usar. Dejad al menos 2 GB libres en el PC además del espacio para las descargas y la base extraída.

### 3. Cread el ZIP para vuestra consola

1. Con [7-Zip, que es gratuito](https://www.7-zip.org/), extraed **① System** y **② la base de fábrica** en carpetas separadas del PC. Botón derecho sobre cada archivo → **7-Zip → Extraer en…**. En Windows 11 puede que antes tengáis que pulsar **Mostrar más opciones**.
2. Dentro de la carpeta de **System**, haced doble clic en **`01_PREPARAR.html`**. Se abrirá en el navegador. Si os pregunta con qué abrirlo, elegid Chrome o Edge.
3. Pulsad **Elegir carpeta extraída**. Aquí va la carpeta de fábrica del archivo ②. Entrad hasta ver `cubegm` y `rootfs` juntas y seleccionad esa carpeta.
4. Pulsad **Elegir ZIP completo**. Ahora sí, seleccionad **③ `TreeFrogUI_v2.0.0_g.zip`** tal cual lo habéis descargado.
5. Pulsad **Crear mi ZIP para la SF3500** y dejad la ventana abierta hasta que ponga **ZIP generado**. El asistente trabaja en vuestro PC. Todavía no ha escrito nada en la tarjeta.

<details>
<summary><strong>Ver una captura del asistente con las dos selecciones correctas</strong></summary>

Este ejemplo corresponde a la Rev01. En la vuestra veréis la revisión que hayáis descargado. Fijaos en los dos avisos de color turquesa y en el botón del paso 3.

[![Asistente System con la carpeta de fábrica reconocida y el ZIP de TreeFrogUI verificado](img/asistente-system-rc1.png)](img/asistente-system-rc1.png)

Si os avisa de que la revisión no coincide, volved a la tabla y comprobad que ① y ② son de la misma fila. Si rechaza el ZIP de TreeFrogUI, comprobad que bajasteis la [versión completa v2.0.0_g](https://github.com/tzubertowski/TreeFrogUI/releases/tag/v2.0.0_g). Los enlaces *Source code* de GitHub son para quienes quieran programar. El fichero `update.zip` tampoco sirve para este paso.

</details>

En **Descargas** tendréis ahora un archivo con un nombre parecido a `TreeFrogLNR-Mi-SF3500-Rev03-1.0-RC1.zip`. **Este es el ZIP que acabáis de crear para vuestra consola.** Extraedlo en el PC. Dentro encontraréis la carpeta `01_MICROSD`. Ya lleva TreeFrogLNR instalado.

### 4. Preparad la microSD nueva

> [!WARNING]
> **Formatear borra todo lo que hay en la unidad elegida.** Retirad la original y desconectad los demás discos USB para evitar confusiones. Poned una microSD nueva de marca reconocida y comprobad su letra y capacidad en **Este equipo**.

Usad el esquema **MBR** con una sola partición en **FAT32**. Si la tarjeta ya usa MBR, haced clic derecho sobre ella en Windows → **Formatear…**. Elegid **FAT32** en «Sistema de archivos» y **32 KB (32.768 bytes)** en «Tamaño de unidad de asignación». Si todo coincide, comprobad la unidad otra vez y pulsad **Iniciar**. Si os falta alguna opción o no sabéis qué es MBR, desplegad las instrucciones de Rufus.

<details>
<summary><strong>Windows solo me ofrece exFAT o NTFS, o no sé si la tarjeta usa MBR</strong></summary>

Cancelad esa ventana y abrid [Rufus para Windows](https://rufus.ie/es/). Lo vamos a utilizar únicamente para formatear. Dejad los ZIP en el PC.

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

Si vuestra tarjeta es la unidad `E:\`, al abrirla debéis ver `MD`, `cubegm`, `frogui`, `roms`, `rootfs`, `autorun.ico` y `autorun.inf`. Fijaos en la diferencia.

| Así queda bien | Así sobra una carpeta |
|---|---|
| `E:\cubegm\` | `E:\01_MICROSD\cubegm\` |

<img src="img/ranita-lnr.png" align="right" width="82" alt="Icono de la rana de LaNaveRETRO para la microSD">

Al volver a conectar la tarjeta, Windows puede enseñaros esta ranita y el nombre **TreeFrogLNR**. Si no aparece, tranquilos. Lo que nos dice si se ha copiado todo bien es el verificador.

1. Expulsad la tarjeta de forma segura y volved a conectarla al PC. En la carpeta del **primer ZIP, System**, abrid **`_02_VERIFICAR.html`**.
2. Pulsad **Verificar la copia completa** y elegid la unidad de la tarjeta nueva. Hacedlo **antes del primer arranque**, porque después la consola ya empieza a guardar ajustes. Buscad el mensaje **La copia coincide con CLEAN-Base**. Si avisa de archivos que faltan o han cambiado, revisad la ruta, repetid la copia y verificadla de nuevo antes de encender. Si pone «Carpeta de origen verificada», habéis elegido la carpeta del PC. Repetidlo seleccionando la tarjeta.
3. Expulsad la tarjeta, metedla en la consola apagada y encendedla. Deberíais ver el logo de LaNaveRETRO y el menú **1.0 RC1**. Probad la cruceta, los botones, el volumen y un segundo encendido. Si todo va bien, **ya está instalada**. No hace falta pasar Update.

Si la copia está verificada y la pantalla sigue negra, apagad la consola. Revisad el formato y el ejemplo de `E:\cubegm\`. Si estabais probando a mano, [pasad a la siguiente revisión](#si-el-pc-no-reconoce-la-tarjeta).

### 6. Probad un juego antes de pasar toda la colección

**¿El menú está vacío? Es normal.** Los paquetes públicos vienen sin colección de juegos ni pack de BIOS. Apagad la consola, conectad la tarjeta al PC y poned un juego vuestro en la carpeta de su sistema. Por ejemplo, los de Mega Drive van en **`roms/sega`**. Dejad la carpeta `MD` de la raíz como está, que interviene en el arranque.

Algunos emuladores necesitan una **BIOS**, un archivo del sistema original. Para saber cuál os falta, abrid **[BIOS Manager](https://paper-dj.github.io/TreeFrogLNR/bios/)**, pulsad **Elegir microSD**, seleccionad la raíz y entrad en **Ver lo que falta**. Cada ficha indica el nombre del archivo y dónde copiarlo. En **Dónde buscar tus BIOS** tenéis las referencias. Por ejemplo, con FB Alpha 2012 Neo Geo, el archivo `neogeo.zip` va en `roms/neogeo/` junto a los juegos y se deja comprimido.

Si tenéis las BIOS en el PC, utilizad **Añade tus BIOS → Crear ZIP**. Extraed ese ZIP en el PC, copiad su contenido a la raíz de la tarjeta y volved a analizarla. Conservad una copia de los archivos que ya teníais. **Guardar pendientes CSV** os permite llevaros la lista de lo que falta.

En la carpeta de System encontraréis también el detector y BIOS Manager en `02_INFO-TOOLS` para utilizarlos sin conexión desde el PC. Antes de copiar el resto de vuestra colección, probad a guardar una partida, salir y volver a cargarla.

## Actualizar sin empezar de cero

Si ya os arranca TreeFrogLNR o **TreeFrogUI v2.0.0_g con el perfil SF3500**, os basta con **[descargar Update para las tres revisiones](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr/dist/TreeFrogLNR-Update-SF3500-v1.0.0-rc.1.zip)**. Si el detector ya os indica que tenéis el menú y el perfil 1.0 RC1, estáis al día para esta edición.

1. Apagad la consola y haced una copia completa de la microSD, incluidas las [partidas y tarjetas de memoria de PlayStation](../cores/save-files.md). **Aquí no se formatea.** Usad un duplicado para las pruebas. System incluye tarjetas virtuales de PS1 vacías y podríais machacar las vuestras.
2. Extraed **Update** en el PC. Abrid **`01_INSTALAR`** y copiad juntas `cubegm`, `frogui` y `roms` a la raíz de la tarjeta que vais a actualizar. Esta vez sí, combinad las carpetas y aceptad los reemplazos.
3. Expulsad la tarjeta, colocadla en la consola apagada y comprobad **START → Sistema → Versión del menú**. Debe indicar `v1.0.0-rc.1`. [Si algo falla, aquí tenéis cómo recuperar la instalación](LEEME.txt).

[Comprobar las descargas con SHA-256](../../dist/SHA256SUMS.txt) · [Ver todas las versiones](https://github.com/PaPer-DJ/TreeFrogLNR/releases)

[Volver al manual ilustrado del menú](../../README.md#un-paseo-por-la-consola) · [Abrir la guía en PDF](../../assets/lnr/TreeFrogLNR-Guia.pdf)
