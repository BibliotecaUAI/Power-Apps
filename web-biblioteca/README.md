# Web Bibliotecas UAI — prototipo v3

Rediseño de la página de inicio de [bibliotecas.uai.cl](https://bibliotecas.uai.cl/) que **mantiene su contenido**
y adopta la **línea visual de la UAI**: fondo blanco como base, plateado, gris y negro de apoyo, con el celeste como único acento.
Incluye **modo oscuro opcional** (botón sol/luna); por defecto la página siempre abre en claro.

Abrir `index.html` en el navegador. Es un solo archivo (HTML + CSS + JS), sin librerías externas.
Las imágenes se cargan directamente desde bibliotecas.uai.cl.

## Paleta

| Uso | Claro (por defecto) | Oscuro (opcional) |
|---|---|---|
| Fondo | Blanco `#FFFFFF`, gris suave `#F4F5F7` | `#0E0F11`, `#15171A` |
| Sección plateada | `#F8F9FA` → `#E1E4E8` | `#1B1D21` → `#16181B` |
| Títulos y texto | Negro `#111316`, gris `#3D4249` / `#6B7078` | `#F2F3F5`, `#C4C8CE` / `#8E939A` |
| Acento UAI | Celeste `#009FE3` (texto `#0072A8`) | Celeste `#009FE3` (texto `#5CC8F5`) |
| Áreas (Libros nuevos) | Se mantienen los colores de cada área | Igual |

- La vitrina y el pie de página son las únicas bandas siempre oscuras, para dar contraste sin que todo sea negro.
- El nombre «Bibliotecas UAI» nunca va en celeste. Los títulos y la marca van en color sólido, sin degradados metálicos.

## Tipografía

- **Segoe UI** en toda la página (en Windows). En Mac/iPhone se usa la fuente del sistema, de diseño muy similar.
- Todos los títulos en **negrita**. El contraste dentro de un título se hace con color (negro + gris), no con grosor.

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

- Los logotipos están como texto. Se reemplazan por los archivos oficiales al llevarlo al sitio.
- El sitio actual es WordPress (tema `biblioteca`): este HTML sirve como maqueta para adaptar ese tema.
- Hallazgos en el sitio actual:
  - Su certificado de seguridad se entrega incompleto (falta el intermedio «GoGetSSL RSA DV SSL CA 2»).
  - La portada incluye, en un bloque comentado («RSS UAI»), unas 200 referencias a noticias.unab.cl.
