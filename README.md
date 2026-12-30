# TreeFrogLNR · LaNaveRETRO para SF3500

**[⬇ Descargar v0.1.0-beta.4 para SF3500](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr-v0.1.0-beta.4/dist/TreeFrogLNR-v0.1.0-beta.4-SF3500.zip)** · [Identificar mi microSD](https://paper-dj.github.io/TreeFrogLNR/) · [Instalación](#instalación) · [Novedades](release-notes.md) · [Pruebas](docs/lnr/PRUEBAS.md)

| Al encender la SF3500 | Al elegir un juego |
|:---:|:---:|
| [![Inicio Retrowave con Juegos, Favoritos, Recientes y Apps](docs/lnr/img/inicio.png)](docs/lnr/img/inicio.png) | [![Lista de juegos con carátula de Neon Rally a la derecha](docs/lnr/img/cajas.png)](docs/lnr/img/cajas.png) |

> [!IMPORTANT]
> **Primera beta pública.** Es una actualización para la SF3500 con **TreeFrogUI v2.0.0_g** y su perfil SF3500 funcionando, o con una beta LNR sobre la misma base. Si tienes la tarjeta de fábrica, [empieza por el detector](https://paper-dj.github.io/TreeFrogLNR/#instalacion). La SF3000 HD utiliza otro lanzador.

## ¿Por qué me metí en este fregado?

Cuando termino una partida de *Three Wonders*, lo más normal es que quiera probar otro juego de CPS1. Y ahí estaba yo, volviendo a entrar en Juegos, buscando el sistema otra vez y recorriendo la lista hasta llegar al punto en el que acababa de estar.

Esa fue una de las cosas que quise cambiar. Otra era abrir una colección que ya tenía preparada para EmulationStation y poder aprovechar sus carátulas, capturas y logos tal y como los tenía ordenados en la microSD.

[TreeFrogUI](https://github.com/tzubertowski/TreeFrogUI) ya hacía posible muchísimo en una consola tan barata. Lo que a mí me costaba era encontrar los ajustes y saber qué cambiaba cada uno. Como en [N64ever-LNR](https://github.com/PaPer-DJ/N64FlashcartMenu-N64ever-LNR), he querido cuidar hasta el tamaño de las letras y las pistas que aparecen junto a los botones. Si al encenderla sabéis dónde ir sin leeros una guía, vamos por buen camino.

Y hay un límite claro. **Si un menú más bonito hace que un juego vaya peor, toca volver al código.** Por eso hemos dedicado buena parte de esta beta a mirar qué ocurre mientras jugamos y a poder medir los tirones sin llevar un contador encima de la partida.

— **PaPer DJ · LaNaveRETRO**

## Un paseo por la consola

Las capturas se pueden ampliar. Proceden del menú de esta beta ejecutado en QEMU con el perfil SF3500 a **854 × 480**. La imagen de arranque es la que se copia a la tarjeta. *Neon Rally* y sus tres ilustraciones son ejemplos ficticios para enseñar la galería. La batería y la colección son datos de prueba.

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

Si falta la imagen elegida, se consultan `.res` y las rutas clásicas. También puedes elegir **Clásico** o **Sin imagen**. Al desplazarte, la selección responde al momento. Cuando te quedas en un juego **500 ms**, se carga su imagen si todavía hace falta. Las imágenes en caché aparecen sin esperar. La carátula aprovecha hasta 348 × 330 píxeles sin deformarse ni repetir el nombre del juego.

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

En **Partidas → Audio del juego** elige **Mono** para mezclar los dos canales en el altavoz o **Estéreo** para auriculares. El cambio es manual. En **Formato de pantalla**, **Núcleo** respeta la proporción indicada por el emulador. **4:3** y **16:9** la fuerzan. Estos ajustes se aplican al iniciar un juego con PicoArch. Las aplicaciones externas usan sus propios controles.

La reanudación rápida y el autoguardado con carga automática vienen apagados en una configuración nueva. Si actualizas, se respetan tus preferencias.

### Batería y rendimiento

| Indicador LNR | Registros al jugar |
|:---:|:---:|
| [![Batería LNR, lectura cada minuto](docs/lnr/img/bateria.png)](docs/lnr/img/bateria.png) | [![Sistema con registros apagados y versión beta.4](docs/lnr/img/registros.png)](docs/lnr/img/registros.png) |

En **Pantalla y sonido** puedes conservar el icono original o elegir LNR con porcentaje estimado y color opcional. La lectura del indicador LNR se actualiza como máximo una vez por minuto en la SF3500.

**Los registros de LNR están apagados por defecto.** Si notas un tirón en CPS1 o Neo Geo con los núcleos compatibles, pulsa **SELECT + START**. El menú de pausa muestra la media de FPS emulados y el tiempo del ciclo más lento de los últimos segundos. El contador visible todavía puede influir. [Cómo comparar dos partidas sin perder los guardados](docs/lnr/PRUEBAS.md).

## Instalación

1. **Guarda la microSD original.** Usa una tarjeta de pruebas y haz una copia completa de la instalación que te funciona, incluidos los ajustes y las partidas.
2. **Comprueba la base.** Si empiezas desde cero, abre el [detector de microSD](https://paper-dj.github.io/TreeFrogLNR/) en Chrome o Edge de escritorio. Selecciona la raíz de la tarjeta y sigue **Instrucciones de instalación**. Prepara la tarjeta nueva y prueba primero [TreeFrogUI v2.0.0_g](https://github.com/tzubertowski/TreeFrogUI/releases/tag/v2.0.0_g) con el perfil **SF3500**. El detector identifica el software y varias placas pueden compartirlo.
3. **Descarga [TreeFrogLNR-v0.1.0-beta.4-SF3500.zip](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr-v0.1.0-beta.4/dist/TreeFrogLNR-v0.1.0-beta.4-SF3500.zip)** y extráelo en el ordenador. Para verificarlo tienes el [SHA-256](dist/SHA256SUMS.txt). Los enlaces *Source code* de GitHub son para quienes quieran compilar.
4. **Copia solo lo que hay dentro de `01_INSTALAR`** a la raíz de la tarjeta con la consola apagada. Combina `cubegm`, `frogui` y `roms`. Acepta los reemplazos y conserva el resto. Deja `tools` y `licencias` en el PC. No renombres este paquete a `update.zip`.
5. **Expulsa la microSD de forma segura** y arranca la consola. Comprueba **BETA 4** en la portada o **START → Sistema → Versión del menú**. Si algo falla, apaga la consola y vuelve a tu tarjeta de respaldo. Antes de restaurar una copia, guarda aparte cualquier partida nueva.

[Instrucciones en texto y solución de problemas](docs/lnr/LEEME.txt) · [Detector web para uso local](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr/tools/TreeFrogLNR-Detector-Web.html)

## Versiones y pruebas

| Versión | Qué se incorporó |
|---|---|
| **[v0.1.0-beta.4](https://github.com/PaPer-DJ/TreeFrogLNR/releases/tag/lnr-v0.1.0-beta.4)** | Primera beta pública. Integra los ensayos hasta D7, vuelta a la lista, favoritos primero, batería, rendimiento y registros. |
| v0.1.0-beta.3 | Vistas de sistemas, manuales, carátulas más grandes, audio, formato y arranque LNR. |
| v0.1.0-beta.2 | Retrowave, Atkinson Hyperlegible y galerías por sistema. |
| v0.1.0-beta.1 | Primera compilación de LaNaveRETRO probada en una SF3500. |

El número después de `beta.` identifica cada compilación pública de la serie. Las etiquetas empiezan por `lnr-` para distinguirlas de las heredadas. Si compartís una prueba, indicad la versión completa, la base, el juego y el núcleo. [Plantilla de prueba y limitaciones conocidas](docs/lnr/PRUEBAS.md) · [Compilar desde el código fuente](docs/lnr/COMPILAR.md).

## De dónde viene TreeFrogLNR

Gracias a **Tomasz Zubertowski, Desoxyn, Q_ta**, neonloop y a quienes mantienen [TreeFrogUI](https://github.com/tzubertowski/TreeFrogUI), [FrogUI](https://github.com/tzubertowski/FrogUI) y [PicoArch](https://github.com/tzubertowski/TreeFrogUI_picoarch). Esta adaptación de LaNaveRETRO cambia la interfaz, el lanzador y la integración de PicoArch. Los emuladores conservan la autoría de sus proyectos. Las capturas muestran iconos de **Pixel by Jeltron**.

[Repositorio del menú](https://github.com/PaPer-DJ/TreeFrogLNR-UI) · [Documentación original de TreeFrogUI](README-TreeFrogUI.md) · [Colaboradores y créditos originales](README-TreeFrogUI.md#contributors) · [Licencias](LICENSE.md) · [Atkinson Hyperlegible](sdcard/frogui/fonts/Atkinson-LICENSE.txt)

La interfaz mantiene la licencia [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es). Cada componente conserva su propia licencia.
