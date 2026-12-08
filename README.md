# mesondonacarmen-arch.github.io

Pagina web del Meson Dona Carmen (Olvega, Soria).

- `/` mini pagina: menu de hoy, como llegar, tarjeta Come come, llamar e Instagram
- `/menu/` menu del dia (imagen y PDF)
- `/sellos/` tarjeta de sellos Come come

## Actualizar el menu del dia

1. Sustituir `menu/menu-del-dia.jpg` y `menu/menu-del-dia.pdf` (el PDF es la misma imagen en una pagina de 768 x 1152 pt).
2. En `menu/index.html` cambiar la fecha que se ve arriba (`class="fecha"`) y el `?v=AAAAMMDD` de la imagen y del PDF.
3. En `index.html` cambiar `data-menu-date="AAAA-MM-DD"` por la fecha de hoy: ese dia el boton Menu de hoy muestra la etiqueta NUEVO.

Los codigos QR y los enlaces no cambian nunca.
