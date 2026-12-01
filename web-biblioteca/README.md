# Web Bibliotecas UAI — prototipo v5 (navegable)

Rediseño del sitio [bibliotecas.uai.cl](https://bibliotecas.uai.cl/) que **mantiene su contenido real**
y adopta la **línea visual de la UAI**: fondo blanco como base, plateado, gris y negro de apoyo, con el celeste como único acento.
Incluye **modo oscuro opcional** (botón sol/luna); por defecto la página siempre abre en claro.

Abrir `index.html` en el navegador. Es un solo archivo: diseño, código y el contenido de las páginas van dentro.
Las imágenes se cargan directamente desde bibliotecas.uai.cl.

## Portada v5: decisiones de diseño

| Problema detectado | Decisión |
|---|---|
| Buscador repetido | **Una sola búsqueda** central con selector Catálogo / Sitio. La lupa de la barra solo aparece cuando la búsqueda de la portada ya no está a la vista. |
| Demasiado espacio, letras excesivas | Retícula de 1200 px, escala de espaciado de 4/8 px y escala tipográfica contenida (título 30–48 px, secciones 24–32 px). Portada de altura natural, no de pantalla completa. |
| Elementos sin función | Se quitó el «ratón» de scroll, los mosaicos decorativos y las bandas negras. |
| Vitrina fija | **Estantes arrastrables** (mouse con inercia, dedo en celular, flechas y teclado): libros nuevos, publicaciones, vitrina por temática y recomendados. |
| Primera estampa | Justo después de la búsqueda, **Libros nuevos** con filtro por área (colores de cada facultad). |
| Paleta poco rigurosa | Claro: blanco y plateado, negro solo en el texto. Oscuro: capas de grafito (fondo, superficie y tarjeta con tonos distintos). Celeste solo como acento. |

Orden de la portada (cada bloque con una función):
1. **Buscar**: búsqueda única, accesos más usados y estado de las bibliotecas en vivo («Abierta · hasta 19:30», según hora de Chile y el horario publicado).
2. **Descubrir**: libros nuevos por área.
3. **Resolver**: A un click por perfil, con íconos y descripción breve.
4. **Explorar**: portadas de Servicios, Recursos e Investigación con sus principales páginas.
5. **Investigación**: Web of Science Research Intelligence, 5.056 artículos indexados y publicaciones recientes.
6. **Leer por gusto**: vitrina 3D por temática y modo vitrina.
7. **Recomendados** del equipo, con reseña.
8. **Visítanos**: las cuatro bibliotecas con estado, dirección, teléfono y horario.

**Bases de datos** tiene una página modelo: directorio de 39 bases con buscador, filtro A–Z y botón Acceder.

## Navegación completa

El prototipo es **totalmente navegable**: las **79 páginas** del sitio actual se abren dentro del prototipo con el diseño nuevo.

| Tipo de página | Ejemplos | Cómo se ve |
|---|---|---|
| Índices | Servicios, Recursos, Investigación | Tarjetas con imagen y descripción |
| Páginas con secciones | Préstamos, ADI, Ebooks, Normativas | Pestañas laterales (en celular, deslizables) y botones anterior/siguiente |
| Listas de libros | 16 temáticas, Libros nuevos por área | Portadas con filtro por título o autor; cada libro abre el catálogo |
| Staff y horarios | Staff, horario y bibliotecas | Tabla de horarios, bibliotecas y tarjetas del equipo con correo y teléfono |
| Recomendados | Libros recomendados | Portadas; al tocar, se abre la reseña |
| Texto | Bibliotecas, eventos, repositorio | Artículo con tipografía cuidada |

- **Migas de pan** («Inicio / Servicios / …») y botón **Volver** en cada página.
- **Sigue explorando**: al final de cada página, accesos a las páginas hermanas y a las secciones principales.
- **Búsqueda en todo el sitio** (botón Buscar o Ctrl/⌘ + K → «Sitio de la Biblioteca»): busca en títulos y textos de todas las páginas y muestra resultados al instante.
- **Formularios de prueba** (Solicitar artículos, ADI, póster, etc.): se pueden llenar; al enviar, un aviso indica que en el sitio real se envían a la Biblioteca.
- Los servicios externos (catálogo, reserva de salas, Web of Science, bases de datos) se abren en una pestaña nueva, para no salir del prototipo.

## Paleta

| Uso | Claro (por defecto) | Oscuro (opcional) |
|---|---|---|
| Fondo | Blanco `#FFFFFF`, gris suave `#F4F5F7` | `#0E0F11`, `#15171A` |
| Sección plateada | `#F8F9FA` → `#E1E4E8` | `#1B1D21` → `#16181B` |
| Títulos y texto | Negro `#111316`, gris `#3D4249` / `#6B7078` | `#F2F3F5`, `#C4C8CE` / `#8E939A` |
| Acento UAI | Celeste `#009FE3` (texto `#0072A8`) | Celeste `#009FE3` (texto `#5CC8F5`) |
| Áreas (Libros nuevos) | Se mantienen los colores de cada área | Igual |

- La vitrina y el pie de página son las únicas bandas siempre oscuras.
- El nombre «Bibliotecas UAI» nunca va en celeste. Títulos y marca en color sólido, sin degradados metálicos.

## Tipografía

- **Segoe UI** en toda la página (en Windows). En Mac/iPhone se usa la fuente del sistema, de diseño muy similar.
- Todos los títulos en **negrita**. El contraste dentro de un título se hace con color (negro + gris).

## Efectos

- **Vidrio líquido** en barra, buscador, tarjetas y botones, con brillo que sigue al puntero.
- **Lupa** en la portada sobre una textura de palabras de la Biblioteca.
- **Tipografía en movimiento**, **A un click en bento**, **vitrina 3D** y **modo vitrina**.
- **Transiciones entre páginas** rápidas (View Transitions) y aparición suave al hacer scroll.
- Se respeta «reducir movimiento» del sistema.

## Actualizar el contenido

El contenido se toma del sitio actual con dos herramientas en `herramientas/`:

1. Descargar las páginas de bibliotecas.uai.cl como archivos `.html` en una carpeta.
2. `python3 herramientas/construir_datos.py CARPETA datos.json` — limpia y organiza el contenido (no inventa nada).
3. `python3 herramientas/insertar_datos.py datos.json index.html` — lo inserta en el prototipo.

## Notas

- Los logotipos están como texto. Se reemplazan por los archivos oficiales al llevarlo al sitio.
- El sitio actual es WordPress (tema `biblioteca`): este prototipo sirve como maqueta para adaptar ese tema.
- Hallazgos en el sitio actual:
  - Su certificado de seguridad se entrega incompleto (falta el intermedio «GoGetSSL RSA DV SSL CA 2»).
  - La portada incluye, en un bloque comentado («RSS UAI»), unas 200 referencias a noticias.unab.cl.
  - La página «¿Cuánto sabes?» (trivia) no tiene contenido visible en el sitio actual.
