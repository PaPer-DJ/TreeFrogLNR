# TreeFrogLNR v0.1.0-beta.3 · Prueba privada

## Changes since the v0.1.0-beta.2

- Retrowave aprovecha el recuadro derecho para la carátula completa, sin repetir el título ni el tipo de imagen. El área útil en una SF3500 es de 348 × 330 píxeles. La espera sigue en 500 ms para imágenes nuevas.
- El listado muestra a la derecha el icono del sistema. Pulsa **Y** o **L2** para alternar lista e iconos. También puedes hacerlo en **START → Biblioteca → Vista de sistemas**. La selección se mantiene al cambiar de vista.
- Guarda el manual en `roms/32x/media/manuals/BC Racers (USA).pdf` para el juego `roms/32x/BC Racers (USA).zip`. En la lista de juegos, pulsa **SELECT → Consultar manual → A**. Solo se busca el PDF al abrir las opciones. MuPDF y Rockbox vienen integrados en las cuatro CLEAN-Base.
- **Pantalla y sonido** permite usar el indicador original del sistema o el de LNR con porcentaje estimado. Color por nivel solo se aplica al de LNR. El nivel se revisa cada dos segundos. Si el sensor falla, el menú deja de ocultar el indicador original.
- En **Partidas**, elige **Estéreo** para auriculares o **Mono** para mezclar ambos canales. Selecciona **Núcleo** para conservar la proporción que indica el emulador o fuerza **4:3** o **16:9**. El nuevo PicoArch lee estos valores al iniciar el juego. La conexión del jack no cambia el ajuste. Los reproductores y emuladores externos mantienen sus propios controles. GB350 conserva los ajustes de vídeo en el menú de pausa.
- En una instalación nueva, la reanudación rápida y el autoguardado con carga automática vienen apagados. Se conservan las preferencias del usuario al actualizar. Las ayudas diferencian los botones mediante paréntesis.

- El detector web del paquete identifica el nuevo menú. Las cuatro instalaciones CLEAN-Base y el parche llevan la pantalla de arranque LNR en `cubegm/xgame-logo.bmp`. La guía de bolsillo incluye manuales por juego, sistemas, audio, vídeo y batería.
- Se mantienen los perfiles de SF3500 estándar, SF3500 v1.1, SF3500 v1.1b y SF3000 HD v1.1 HDMI. Cada archivo completo incluye una comprobación local de la copia en FAT32. La primera prueba física de la beta.3 está pendiente.

El parche actualizado requiere los dos ejecutables de PicoArch que se incluyen en el paquete. Conserva la tarjeta original y una copia de la versión anterior.
