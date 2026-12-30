**[Descargar TreeFrogLNR-v0.1.0-beta.5-SF3500.zip](https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr-v0.1.0-beta.5/dist/TreeFrogLNR-v0.1.0-beta.5-SF3500.zip)** · [Detector de microSD](https://paper-dj.github.io/TreeFrogLNR/) · [Guía con capturas](https://github.com/PaPer-DJ/TreeFrogLNR/tree/lnr-v0.1.0-beta.5#readme)

**Beta pública para SF3500**. Este ZIP actualiza una instalación funcional de TreeFrogUI v2.0.0_g con el perfil SF3500 o una beta LNR sobre esa base. Para una tarjeta de fábrica, consulta primero las [instrucciones de instalación](https://paper-dj.github.io/TreeFrogLNR/#instalacion). La SF3000 HD utiliza otro lanzador.

## Qué cambia desde la beta.4

- **Velocidad Sondeo**. En START → Partidas, Rápida (LNR) consulta los botones de juego y la cruceta cada 4 ms y conserva pulsaciones breves. Clásica (Stock) recupera los 8 ms de TreeFrogUI. En la SF3500 de prueba, con la D10 dejamos de notar disparos perdidos.
- **Turbo LNR**. Activado de inicio para juegos compatibles de PicoArch. Ajusta la sincronización del audio y las esperas. Mejora la continuidad del sonido en las pruebas de CPS1 y Neo Geo. El rendimiento varía según el juego y el núcleo.
- **Galería**. Las imágenes ya preparadas aparecen al instante. La espera en frío baja a 250 ms y la lista dispone de hasta 2 MiB para preparar hasta diez imágenes en la dirección de avance y cinco hacia atrás.
- **Ordenar sistemas** en Biblioteca. Pulsa A para coger y soltar, mueve con la cruceta y guarda con START. SELECT sobre un juego prioriza alternativas del sistema. En PS1 se mantiene PCSX4ALL por defecto, seguido de PCSX ReARMed si está instalado.
- **Formato y sonido**. Núcleo es el formato inicial. Al abrir un juego en PicoArch se respetan el formato y la mezcla elegidos en Partidas aunque haya configuraciones anteriores. Conserva tus archivos de configuración. PCSX4ALL usa sus propios ajustes.
- **Reloj y batería**. Avance al reiniciar empieza en 5 s y cambia de 5 en 5. Con 0 s queda desactivado. Los valores antiguos positivos en minutos se conservan. El indicador LNR con color por nivel avisa en rojo al 38 % durante la descarga.

## Cómo actualizar

1. Apaga la consola y guarda una copia completa de tu tarjeta, incluidas partidas y configuraciones.
2. Descarga el **ZIP del primer enlace** y extráelo en el ordenador. Los archivos automáticos *Source code* contienen las fuentes.
3. Copia juntas las carpetas `cubegm`, `frogui` y `roms` de `01_INSTALAR` a la raíz de la tarjeta de prueba. Combina las carpetas y sustituye los archivos coincidentes. Conserva todo lo demás.
4. Expulsa la tarjeta de forma segura, arranca y comprueba **BETA 5** o **START → Sistema → Versión del menú**.

El paquete incluye la guía PDF de bolsillo y el detector web v1.0.5 para PC. Necesitas tu base, tus juegos y las BIOS que correspondan.

## Qué falta por comprobar

CPS3 y algunos juegos exigentes de 32X todavía pueden ir lentos. En PlayStation compara los dos emuladores si notas diferencias de imagen o sonido. Esta compilación final queda pendiente de prueba física en cada variante. Para medir sin el contador visible, activa **Sistema → Registros → Rendimiento** y sal del juego desde la pausa. El diario compatible se guarda en `cubegm/logs/LNR10.TXT`. Los registros empiezan apagados.

[Pruebas y limitaciones](https://github.com/PaPer-DJ/TreeFrogLNR/blob/lnr-v0.1.0-beta.5/docs/lnr/PRUEBAS.md) · [Código del menú](https://github.com/PaPer-DJ/TreeFrogLNR-UI/tree/67e51ecbebd5e4368a8da31f1d73d07c012c6da6) · [Licencias y créditos](https://github.com/PaPer-DJ/TreeFrogLNR/blob/lnr-v0.1.0-beta.5/LICENSE.md)

SHA-256 del ZIP · `5b08b0462acbf63d368f4bbf3ec453cff0138520814eec4cd8066b212e276b3f`
