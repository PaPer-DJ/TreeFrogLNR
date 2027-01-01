# Cómo instalar TreeFrogLNR en la SF3500

**LaNaveRETRO · 1.0 RC4 · Versión pública en pruebas** · [Volver a la portada](../../README.md) · [Detector de microSD](https://paper-dj.github.io/TreeFrogLNR/) · [BIOS Manager](https://paper-dj.github.io/TreeFrogLNR/bios/)

Si acabas de sacar la consola de la caja y te has encontrado con tres descargas que se llaman casi igual, vamos a averiguar cuál te sirve. **Solo tienes que descargar un archivo**. Te explico cómo preparar una tarjeta nueva y comprobar que la consola arranca antes de pasar tus juegos.

[Guía rápida en PDF](TreeFrogLNR-Inicio.pdf) · [Manual completo en PDF](TreeFrogLNR-Manual.pdf)

Ten a mano un PC con Windows y Chrome o Edge de escritorio, un lector de microSD, una tarjeta nueva de marca reconocida y [7-Zip](https://www.7-zip.org/), que es gratuito.

- **[Mi PC lee la tarjeta](#1-averigua-qué-sf3500-te-ha-tocado)**. Empieza por el detector.
- **[La original es ilegible o la consola venía sin tarjeta](#si-el-pc-no-reconoce-la-tarjeta)**. Te explico en qué orden probar las tres revisiones.
- **[Ya tengo TreeFrogLNR](#actualizar-sin-empezar-de-cero)**. Puedes actualizar sin formatear.

## Con el instalador de Windows x64

[Descarga TreeFrogLNR Installer 0.1.5](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.4/TreeFrogLNR-Installer-v0.1.5-Windows-x64.zip). Extrae el ZIP en el PC y abre **TreeFrogLNR-Installer.exe**. El asistente identifica tu revisión y comprueba la base antes de copiar.

- **Tengo la tarjeta de fábrica.** Identifícala y guárdala. Conecta una microSD nueva, vacía, con una partición MBR. En el paso 3 puedes abrir el formateo de Windows si el lector es compatible. Elige **FAT32 y 32 KB**. Si falta FAT32, cancela y sigue la guía de Rufus. Comprueba la letra y la capacidad antes de confirmar.
- **Ya me arranca TreeFrogLNR.** Pulsa **Revisar, actualizar o reparar esta microSD**. Verás qué versión tienes y qué archivos cambiarán. La copia de seguridad en el PC viene marcada. Puedes desmarcarla bajo tu responsabilidad. La actualización restablece el menú en español, Default (Cosy) y Favoritos primero. Conserva tus juegos, BIOS, partidas y favoritos.
- **Ya tengo el archivo .7z.** Déjalo junto al ejecutable sin extraer. El instalador comprueba que sea la RC4 de tu revisión y lo reutiliza.

Al terminar, expulsa la tarjeta y pruébala en la SF3500 apagada. Si prefieres hacerlo a mano, sigue la guía de abajo.

## Instalación

<a id="1-averiguad-qué-sf3500-os-ha-tocado"></a>

### 1. Averigua qué SF3500 te ha tocado

Puedes tener dos SF3500 idénticas por fuera, pasar la tarjeta de una a otra y que la segunda se quede con la pantalla negra. La **base** es el conjunto de archivos que necesita la consola para arrancar. Para la SF3500 tenemos tres, **Rev01, Rev02 y Rev03**. Si tu consola arranca con la Rev01, quédate con ella. Subir de número no mejora el rendimiento.

> [!WARNING]
> **Guarda la microSD de serie y prepara otra para jugar.** En la comunidad de LaNaveRETRO hemos visto tarjetas que no han durado ni dos encendidos y otras que ya venían corruptas. Si Windows te pide formatear o reparar la original, **cancela**. Si la puedes leer, aprovecha para hacer una copia.

Para ahorrarte tener que buscar archivos y comparar versiones a mano, he preparado el **[Detector de microSD de LaNaveRETRO](https://paper-dj.github.io/TreeFrogLNR/)**. Se abre en el navegador y analiza la tarjeta en tu PC.

[![Portada del detector de microSD de LaNaveRETRO](img/detector-inicio.png)](img/detector-inicio.png)

1. Apaga la consola, saca la microSD de serie y conéctala al ordenador con un lector de tarjetas.
2. Abre el [detector](https://paper-dj.github.io/TreeFrogLNR/) en Chrome o Edge y pulsa **Seleccionar microSD**.
3. En **Este equipo**, abre la unidad de la tarjeta y pulsa **Seleccionar carpeta** en cuanto veas `cubegm` y `rootfs` juntas. No entres en ninguna de las dos. A ese primer nivel lo llamamos **raíz**.
4. Si aparece **Coincidencia**, apunta el modelo y la revisión. Por ejemplo, si sale **SF3500 v1.1 b**, te corresponde **Descargar CLEAN-Base · Rev03**. Puedes descargar el archivo en ese mismo momento.
5. Copia todo lo que puedas al PC, incluidas las partidas y las carpetas ocultas. En Windows 11 se muestran desde **Ver → Mostrar → Elementos ocultos**. Expulsa la microSD original y guárdala.

El detector comprueba 11 rutas sin subir tus archivos a Internet. Identifica el software de la tarjeta. Como varias placas pueden compartirlo, lo mejor es analizar una tarjeta que ya te haya arrancado en esa consola o una copia de ella.

> [!CAUTION]
> **Ojo con la SF3000 HD.** En la comunidad de LaNaveRETRO hemos encontrado unidades vendidas como SF3500 que resultaron ser **SF3000 HD**. Si el detector indica SF3000 HD, **para aquí**. Necesita otro arranque y ninguno de los tres paquetes de esta página le sirve. La variante con HDMI [puede aparecer como SF3500 en el registro de arranque](../../install.md). Consulta las referencias de [SF3000 HD con HDMI](https://paper-dj.github.io/TreeFrogLNR/#instalacion-sf3000hd) y [sin HDMI](https://paper-dj.github.io/TreeFrogLNR/#instalacion-sf3000no).

**¿Ya sabes qué revisión te corresponde?** Ve al [paso 2, las descargas](#descargas). Si ya tienes el archivo, [salta al paso 3](#3-extrae-el-archivo-en-el-pc).

### Si el PC no reconoce la tarjeta

Si Windows te pide formatear la tarjeta de fábrica, **cancela**. Prueba otro lector o puerto USB. Si guardaste una copia en el PC, arrastra la carpeta al detector. Cuando la tarjeta viene dañada de fábrica, puede faltar precisamente el archivo que nos permitiría reconocerla.

<details>
<summary><strong>El PC sí lee la tarjeta, pero el detector no identifica la base con seguridad</strong></summary>

Si te sale **Coincidencia con aviso**, **Sin base**, **Parcial**, **Ambigua**, **Sin confirmar** o **Revisar**, abre **Ver informe** antes de descargar nada. Comprueba que has elegido la carpeta donde se ven `cubegm` y `rootfs` juntas. Si hace falta, vuelve a seleccionarla, concede acceso de lectura y pulsa **Volver a analizar**.

Si el informe señala archivos de distintas revisiones o un perfil de arranque incompatible, conserva la instalación que funciona. Antes de sustituir nada, puedes [compartir los datos de la prueba](PRUEBAS.md#plantilla-para-compartir-resultados) sin enviar juegos ni partidas.

</details>

Si has confirmado que es una SF3500 y no queda una copia utilizable, puedes probar las bases a mano en una **microSD nueva**. Abre el [detector sin tarjeta](https://paper-dj.github.io/TreeFrogLNR/#instalacion) y pulsa **Sin tarjeta o el PC no la reconoce**. En **Instrucciones de instalación → Consultar la guía sin microSD**, elige una revisión. Aparecerá el enlace a una sola descarga. La selección manual te enseña los pasos. Solo al probar el arranque sabrás si esa base te sirve.

[![Selector manual del detector con la Rev03 de la SF3500 v1.1 b](img/detector-clean-base-rc3.png)](img/detector-clean-base-rc3.png)

1. Empieza por **Rev03**, la que más nos encontramos en la comunidad. Completa los pasos 2 a 5. Si arranca y funcionan la pantalla, los botones y el sonido, **ya has terminado la prueba**. Apunta la revisión y guarda el archivo.
2. Si la copia está verificada y el formato es correcto pero la consola no arranca, apágala. Deja vacía la tarjeta de pruebas y repite los pasos 2 a 5 con **Rev02**.
3. Si tampoco funciona, repite la prueba con **Rev01**. Si fallan las tres, revisa el lector, el formato y la posibilidad de que sea una SF3000 HD antes de seguir.

**Nunca copies una base encima de otra.** También puedes descargar cada revisión directamente desde la tabla siguiente.

## Descargas

¿Ya te arranca TreeFrogLNR o TreeFrogUI v2.0.0_g con el perfil SF3500? Ve a [Actualizar sin empezar de cero](#actualizar-sin-empezar-de-cero). Si tienes el menú de fábrica o una tarjeta vacía, sigue aquí. [Vuelve al detector](#instalación) si aún no sabes qué revisión elegir.

<a id="2-descargad-solo-el-zip-de-vuestra-revisión"></a>

### 2. Descarga el archivo de tu revisión

**CLEAN-Base es el sistema completo, ya preparado para copiar.** Incluye el arranque, la interfaz de LaNaveRETRO, los emuladores y las herramientas. Si ya lo descargaste desde el detector, sigue con el paso 3.

| Si el detector indica… | Descarga solo este archivo |
|---|---|
| SF3500 v1.1 b | [**CLEAN-Base · Rev03** · 7z](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.4/TreeFrogLNR-CLEAN-Base-SF3500-Rev03-v1.0.0-rc.4.7z) |
| SF3500 v1.1 | [**CLEAN-Base · Rev02** · 7z](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.4/TreeFrogLNR-CLEAN-Base-SF3500-Rev02-v1.0.0-rc.4.7z) |
| SF3500 estándar | [**CLEAN-Base · Rev01** · 7z](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.4/TreeFrogLNR-CLEAN-Base-SF3500-Rev01-v1.0.0-rc.4.7z) |

Por ejemplo, para la **SF3500 v1.1 b** el archivo se llama `TreeFrogLNR-CLEAN-Base-SF3500-Rev03-v1.0.0-rc.4.7z`. En la [publicación de GitHub](https://github.com/PaPer-DJ/TreeFrogLNR/releases/tag/lnr-v1.0.0-rc.4), *Assets* es la lista de archivos. Los enlaces *Source code* son para descargar el código de desarrollo. Para la consola elige el `.7z` con **CLEAN-Base** y tu revisión.

<details>
<summary><strong>Cómo saber si el archivo se ha descargado bien</strong></summary>

En el [detector en línea](https://paper-dj.github.io/TreeFrogLNR/#checksum), abre **Comprobar una descarga .7z o .zip → Elegir archivo comprimido**. Selecciona tu archivo. El detector calcula su huella SHA-256 en el PC. Comprueba que coincide con la del mismo nombre en la [lista de huellas de la RC4](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.4/SHA256SUMS.txt). Si no coincide, repite la descarga antes de continuar.

</details>

<a id="3-extraed-el-zip-en-el-pc"></a>

### 3. Extrae el archivo en el PC

1. En Descargas, haz clic derecho sobre el `.7z` y elige **7-Zip → Extraer en…**. En Windows 11 puede que antes tengas que pulsar **Mostrar más opciones**.
2. Espera a que termine y abre la carpeta extraída. Si aparece otra carpeta con el nombre de la descarga, entra en ella hasta ver juntas `01_MICROSD` y `_02_VERIFICAR.html`. Si 7-Zip avisa de un error, comprueba la descarga antes de usarla.
3. Deja esa ventana abierta. En el paso 5 copiaremos solo el contenido de `01_MICROSD`. El resto se queda en el PC.

| En la carpeta extraída | Para qué sirve |
|---|---|
| `_01_LEEME-README.txt` | Primeros pasos de tu revisión. |
| `_02_VERIFICAR.html` | Comprueba la copia antes de encender la consola. |
| `01_MICROSD` | Contiene todo lo que tienes que copiar a la tarjeta nueva. |
| `02_INFO-TOOLS` | Detector de microSD, BIOS Manager y dos guías en PDF. |
| `03_DOCS` | Cambios, carpetas, núcleos omitidos, procedencia de los archivos y huellas de la microSD. |
| `04_LICENCIAS` | Créditos, licencias y referencias de los componentes. |

<a id="4-preparad-la-microsd-nueva"></a>

### 4. Prepara la microSD nueva

> [!WARNING]
> **Formatear borra todo lo que hay en la unidad elegida.** Retira la original y desconecta los demás discos USB para evitar confusiones. Pon una microSD nueva de marca reconocida y comprueba su letra y capacidad en **Este equipo**.

Usa el esquema **MBR** con una sola partición en **FAT32**. Si la tarjeta ya usa MBR, haz clic derecho sobre ella en el Explorador de Windows y elige **Formatear…**. Selecciona **FAT32** en «Sistema de archivos» y **32 KB (32.768 bytes)** en «Tamaño de unidad de asignación». Comprueba la unidad otra vez y pulsa **Iniciar**. Si te falta alguna opción o no sabes qué es MBR, despliega las instrucciones de Rufus.

<details>
<summary><strong>Windows solo me ofrece exFAT o NTFS, o no sé si la tarjeta usa MBR</strong></summary>

Cancela esa ventana y abre [Rufus para Windows](https://rufus.ie/es/). Lo vamos a utilizar únicamente para formatear. Deja el `.7z` en el PC.

| Campo de Rufus | Qué elegir |
|---|---|
| Dispositivo | Tu **microSD nueva**. Revisa la capacidad otra vez. |
| Elección de arranque | No auto-ejecutable (*Non bootable*) |
| Esquema de partición | MBR |
| Sistema de archivos | FAT32 o Large FAT32 |
| Tamaño del clúster | 32 kilobytes |

Pulsa **Empezar**, acepta el borrado de la tarjeta nueva y espera a que termine. Cierra Rufus.

</details>

<a id="5-copiad-verificad-y-encended-la-consola"></a>

### 5. Copia, verifica y enciende la consola

Abre `01_MICROSD` en el ordenador, selecciona **todo lo que hay dentro** y cópialo a la tarjeta, incluidas las carpetas vacías y los ficheros ocultos. En Windows 11 puedes activar **Ver → Mostrar → Elementos ocultos**.

Si Windows pide sustituir archivos, para. Comprueba que has abierto la unidad de la tarjeta nueva y vacía.

Si tu tarjeta es la unidad `E:\`, al abrirla debes ver `MD`, `cubegm`, `frogui`, `roms`, `rootfs`, `autorun.ico` y `autorun.inf`. Fíjate en la diferencia.

| Así queda bien | Así sobra una carpeta |
|---|---|
| `E:\cubegm\` | `E:\01_MICROSD\cubegm\` |

<img src="img/ranita-lnr.png" align="right" width="82" alt="Icono de la rana de LaNaveRETRO para la microSD">

Al volver a conectar la tarjeta, Windows puede enseñarte esta ranita y el nombre **TreeFrogLNR**. Si no aparece, no te preocupes. Lo que nos dice si se ha copiado todo bien es el verificador.

1. Expulsa la tarjeta de forma segura y vuelve a conectarla al PC. Junto a `01_MICROSD`, en la carpeta que extrajiste en el ordenador, abre **`_02_VERIFICAR.html`** con Chrome o Edge.
2. Pulsa **Verificar la copia completa** y elige la unidad de la tarjeta nueva. Hazlo **antes del primer arranque**, porque después la consola ya empieza a guardar ajustes. Espera a que aparezca **La copia coincide con CLEAN-Base**.
3. Si pone **Carpeta de origen verificada**, has elegido la carpeta del PC. Repite la comprobación seleccionando la tarjeta. Si faltan archivos o han cambiado, pulsa **Ver incidencias**, revisa la ruta, repite la copia y vuelve a verificarla antes de encender.

[![Comprobación de la copia en la microSD antes de encender la consola](img/verificar-copia.png)](img/verificar-copia.png)

Cuando la copia coincida, expulsa la tarjeta, métela en la consola apagada y enciéndela. Deberías ver el logo de LaNaveRETRO y el menú **1.0 RC4**. Prueba la cruceta, los botones, el volumen y un segundo encendido. Si todo va bien, **ya está instalada**. No hace falta aplicar Update.

Si la copia está verificada y la pantalla sigue negra, apaga la consola. Revisa el formato y el ejemplo de `E:\cubegm\`. Si estabas probando a mano, [pasa a la siguiente revisión](#si-el-pc-no-reconoce-la-tarjeta).

<a id="6-probad-un-juego-antes-de-pasar-toda-la-colección"></a>

### 6. Prueba un juego antes de pasar toda la colección

**¿La lista de juegos está vacía? Es normal.** Los paquetes públicos vienen sin colección de juegos ni paquete de BIOS. Apaga la consola, conecta la tarjeta al PC y pon un juego tuyo en la carpeta de su sistema. Por ejemplo, los de Mega Drive van en **`roms/sega`**. Deja la carpeta `MD` de la raíz como está, que interviene en el arranque.

En las bases nuevas de la RC4, el sintetizador interno reproduce el MIDI de los juegos Java. Si prefieres el timbre de la RC2, abre `02_INFO-TOOLS/TreeFrogLNR-BIOS-Manager.html` y selecciona tu copia de `Roland_SC-55.sf2`. Su ruta es `cubegm/bios/Roland_SC-55.sf2`. Si actualizas, el archivo que ya tengas se conserva. VICE puede crear `vicerc-dump-C64` al arrancar. Puedes dejarlo donde está.

Algunos emuladores necesitan una **BIOS**, un archivo del sistema original. Añade primero tus juegos para que el gestor pueda identificar qué sistemas usas.

1. Abre **[BIOS Manager](https://paper-dj.github.io/TreeFrogLNR/bios/)**, pulsa **Elegir microSD** y selecciona la raíz. Verás los archivos pendientes ordenados por prioridad. Fíjate en los que sean necesarios para tu núcleo, juego y región.
2. Consulta cada ficha para ver el nombre y la ruta de destino. Las fichas de **RetroBIOS**, cuando están disponibles, te ayudan a identificar el archivo. Usa solo BIOS que tengas derecho a utilizar. Por ejemplo, con FB Alpha 2012 Neo Geo, `neogeo.zip` va en `roms/neogeo/` junto a los juegos y se deja comprimido.
3. En **Añade tus BIOS**, pulsa **Elegir archivos** para seleccionar ficheros sueltos o **Elegir carpeta de BIOS** si los tienes juntos en el PC. Revisa los destinos, marca los archivos que quieres añadir y elige cómo pasarlos a la tarjeta.

| Opción | Qué hacer |
|---|---|
| **Crear ZIP** | Extrae el ZIP de tus BIOS en el PC y copia su contenido a la raíz de la tarjeta. Conserva los archivos existentes. |
| **Copiar a la microSD** | En Chrome o Edge de escritorio, si el navegador permite escribir en la tarjeta de TreeFrogLNR y los archivos se pueden verificar, revisa la unidad y las rutas. Pulsa **Confirmar copia** y espera al resultado antes de retirar la tarjeta. El gestor omite los archivos existentes. Si la opción no está disponible, usa **Crear ZIP**. |

Pulsa **Volver a analizar** para comprobar el resultado. Expulsa la tarjeta de forma segura, ponla en la consola apagada y prueba a guardar una partida, salir y volver a cargarla antes de copiar toda la colección.

En el PC puedes abrir los archivos `TreeFrogLNR-Detector-Web.html` y `TreeFrogLNR-BIOS-Manager.html` sin conexión. Los encontrarás en `02_INFO-TOOLS` junto a `TreeFrogLNR-Inicio.pdf` y `TreeFrogLNR-Manual.pdf`. Desde **Apps** en la consola puedes abrir la [guía de bolsillo](../../assets/lnr/TreeFrogLNR-Guia.pdf).

## Actualizar sin empezar de cero

El asistente y Update recuperan los ajustes iniciales del menú. Guarda una copia de `frogui/settings.txt` para consultar tus preferencias.

Si ya te arranca TreeFrogLNR o **TreeFrogUI v2.0.0_g con el perfil SF3500**, puedes usar el mismo **[ZIP Update para las tres revisiones](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.4/TreeFrogLNR-Update-SF3500-v1.0.0-rc.4.zip)**. Si tienes la RC2, actualizar es opcional. Update conserva los archivos de tu carpeta de BIOS y las partidas.

1. Apaga la consola y haz una copia completa de la microSD, incluidas las [partidas y tarjetas de memoria de PlayStation](../cores/save-files.md). **Aquí no se formatea.** Usa un duplicado para las pruebas. No copies CLEAN-Base encima de tu instalación porque incluye tarjetas virtuales de PS1 vacías y podrías sobrescribir las tuyas.
2. Extrae **Update** en el PC con 7-Zip. Lee `00_LEEME.txt`. Abre **`01_INSTALAR`** y copia juntas `cubegm`, `frogui` y `roms` a la raíz de la tarjeta que vas a actualizar. Esta vez sí, combina las carpetas y acepta los reemplazos.
3. Expulsa la tarjeta, colócala en la consola apagada y comprueba **START → Sistema → Versión del menú**. Debe indicar `v1.0.0-rc.4`. [Si algo falla, aquí tienes cómo recuperar tu instalación](LEEME.txt).

En el PC se quedan `02_INFO-TOOLS`, `03_DOCS` con el historial de cambios, `04_LICENCIAS` y el `SHA256SUMS.txt` del interior del ZIP. Para comprobar la descarga antes de extraerla, usa la [lista de huellas de la RC4](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.4/SHA256SUMS.txt).

[Volver al manual ilustrado del menú](../../README.md#un-paseo-por-la-consola) · [Guía rápida en PDF](TreeFrogLNR-Inicio.pdf) · [Manual completo en PDF](TreeFrogLNR-Manual.pdf) · [Ver todas las versiones](https://github.com/PaPer-DJ/TreeFrogLNR/releases)
