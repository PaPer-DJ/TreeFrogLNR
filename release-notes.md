# TreeFrogLNR 1.0 RC3 · SF3500

**Versión candidata en pruebas para la SF3500.** Si acabas de recibir la consola, empieza por el [detector de microSD](https://paper-dj.github.io/TreeFrogLNR/). Te indicará qué archivo necesitas. Si ya juegas con la RC2, actualizar es opcional.

[Guía paso a paso](https://github.com/PaPer-DJ/TreeFrogLNR/blob/lnr-v1.0.0-rc.3/docs/lnr/INSTALACION.md) · [BIOS Manager](https://paper-dj.github.io/TreeFrogLNR/bios/) · [Comprobar las descargas](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.3/SHA256SUMS.txt)

## Elige un solo archivo

| Si tu detector indica | Usa |
| --- | --- |
| SF3500 v1.1 b | [TreeFrogLNR-CLEAN-Base-SF3500-Rev03-v1.0.0-rc.3.7z](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.3/TreeFrogLNR-CLEAN-Base-SF3500-Rev03-v1.0.0-rc.3.7z) |
| SF3500 v1.1 | [TreeFrogLNR-CLEAN-Base-SF3500-Rev02-v1.0.0-rc.3.7z](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.3/TreeFrogLNR-CLEAN-Base-SF3500-Rev02-v1.0.0-rc.3.7z) |
| SF3500 estándar | [TreeFrogLNR-CLEAN-Base-SF3500-Rev01-v1.0.0-rc.3.7z](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.3/TreeFrogLNR-CLEAN-Base-SF3500-Rev01-v1.0.0-rc.3.7z) |
| Ya arranca TreeFrogLNR o TreeFrogUI v2.0.0_g con perfil SF3500 | [TreeFrogLNR-Update-SF3500-v1.0.0-rc.3.zip](https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0-rc.3/TreeFrogLNR-Update-SF3500-v1.0.0-rc.3.zip) |

1. Guarda la microSD de fábrica. Usa una **tarjeta nueva** de marca reconocida, con una partición FAT32, tabla MBR y clúster de 32 KB.
2. Extrae un solo .7z con [7-Zip](https://www.7-zip.org/). Copia el **contenido** de `01_MICROSD` a la raíz de la tarjeta. El sistema ya está completo.
3. En el PC, abre `_02_VERIFICAR.html` antes del primer encendido. Si todo coincide, expulsa la tarjeta y pruébala en la SF3500.
4. Si la tarjeta original es ilegible y sabes que tienes una SF3500, prueba en orden **Rev03 → Rev02 → Rev01** con una copia limpia cada vez. La SF3000 HD queda fuera.

**Si solo vas a actualizar**, trabaja sobre un duplicado de la tarjeta que ya funciona. Copia el contenido de `01_INSTALAR` a la raíz del duplicado. Si tu menú muestra 1.0 RC3 y la versión técnica `v1.0.0-rc.3`, ya está actualizado.

## Cambios desde v1.0.0-rc.2

- Java ME sigue reproduciendo MIDI con el sintetizador interno. Las tres CLEAN-Base dejan fuera el banco Roland_SC-55.sf2. Si prefieres el timbre anterior, BIOS Manager reconoce tu copia y te ayuda a colocarla en cubegm/bios/.
- La carpeta cubegm/bios/vice queda vacía. VICE genera su propio volcado al arrancar. La nota antigua sobre las ROM se conserva entre las referencias históricas de 04_LICENCIAS.
- Se mantienen los recursos de Java ME, ECWolf, FreeDOS y PPSSPP. Ya tienes preparada la carpeta roms/psp para tus juegos.
- El detector reconoce el menú y el perfil de la RC3. Se han actualizado las guías, el verificador, las huellas y el índice de núcleos. Cada base conserva su arranque y sus emuladores.
- Update identifica la nueva versión y conserva el contenido que tengas en la carpeta de BIOS. Si ya tienes la RC2, puedes seguir jugando sin actualizar.

## Alcance de las pruebas

La comprobación de MIDI mide la salida del núcleo de Java ME. La de VICE utiliza un programa sencillo para C64. Estas pruebas en MIPS emulado no garantizan la compatibilidad con todos los juegos y periféricos. Queda probar el arranque y el sonido en cada revisión física.
