# Web Bibliotecas UAI — prototipo v2

Rediseño de la página de inicio de [bibliotecas.uai.cl](https://bibliotecas.uai.cl/) que **mantiene su contenido**
y adopta la **línea visual de la UAI**: negro dominante, plateado y gris, con el celeste como único acento.

Abrir `index.html` en el navegador. Es un solo archivo (HTML + CSS + JS), sin librerías externas.
Las imágenes se cargan directamente desde bibliotecas.uai.cl.

## Paleta

| Uso | Color |
|---|---|
| Fondo dominante | Negro `#0A0B0D`, grafito `#15171A` |
| Plateado (títulos metálicos, sección clara) | `#EEF0F2` → `#C9CCD1` → `#9EA3AA` |
| Gris (textos secundarios) | `#8E939A` |
| Acento UAI (botones, indicadores) | Celeste `#009FE3` (`#5CC8F5` sobre negro, `#006F9F` sobre plateado) |
| Áreas (Libros nuevos) | Se mantienen los colores de cada área |

El amarillo anterior se reemplazó por el celeste.

## Efectos

- **Vidrio líquido**: barra de navegación, buscador, tarjetas y botones con desenfoque, borde de luz y un brillo que sigue al puntero.
- **Lupa**: en la portada, un lente de vidrio recorre una textura de palabras de la Biblioteca (Catálogo, Bases de datos, Poesía…) y las amplía nítidas. En computador sigue al mouse. En celular flota suavemente.
- **Tipografía en movimiento**: el título de la portada entra palabra por palabra y la textura de fondo se desliza lentamente.
- **A un click en bento**: pestañas con indicador deslizante y transición rápida entre perfiles (View Transitions).
- **Vitrina 3D**: las 16 temáticas en un carrusel con perspectiva y un fondo que toma el color de la portada activa.
- **Modo vitrina**: avance automático de las temáticas, pensado también para pantallas en la biblioteca.
- **Aparición al hacer scroll**, contadores animados y botones con destello.
- Se respeta la preferencia «reducir movimiento» del sistema: las animaciones se desactivan.

## Navegación rápida

- Barra flotante con acceso directo a cada sección y resaltado de la sección activa.
- Búsqueda en todo momento: botón «Buscar» o **Ctrl/⌘ + K** (catálogo o sitio).
- En celular, **dock inferior** con Catálogo, A un click, Vitrina y Menú.
- Portada con los 4 accesos más usados (sala de estudio, bibliotecólogo, bases de datos, libros nuevos).

## Notas

- Tipografías: Montserrat y Roboto (Google Fonts) como sustitutas de las fuentes corporativas con licencia.
- Los logotipos están como texto. Se reemplazan por los archivos oficiales al llevarlo al sitio.
- El sitio actual es WordPress (tema `biblioteca`): este HTML sirve como maqueta para adaptar ese tema.
- Hallazgos en el sitio actual:
  - Su certificado de seguridad se entrega incompleto (falta el intermedio «GoGetSSL RSA DV SSL CA 2»).
  - La portada incluye, en un bloque comentado («RSS UAI»), unas 200 referencias a noticias.unab.cl.
