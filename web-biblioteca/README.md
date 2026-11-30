# Web Bibliotecas UAI — prototipo

Rediseño de la página de inicio de [bibliotecas.uai.cl](https://bibliotecas.uai.cl/) que **mantiene su contenido e identidad**
y adopta el **formato visual de [uai.cl](https://www.uai.cl/)**.

Abrir `index.html` en el navegador. Es un solo archivo (HTML + CSS + JS), sin dependencias.
Las imágenes se cargan directamente desde bibliotecas.uai.cl.

## Qué se tomó de cada sitio

| De uai.cl (formato) | De bibliotecas.uai.cl (contenido e identidad) |
|---|---|
| Barra superior negra con «Busca aquí» y «Menú» | Nombre «Bibliotecas», amarillo de la Biblioteca (#FFB606) |
| Menú a pantalla completa con fondo gris degradado | Menú: Inicio, Servicios, Recursos, Investigación… |
| Títulos «**Negrita** regular» con línea celeste | Buscador del catálogo Primo (mismos parámetros) |
| Botones celestes «SABER +» (#009FE3 / #007FB5) | A un click: Alumnos, Profesores, Investigadores |
| Tarjetas con borde fino y carruseles con flechas | #InvestigaciónUAI, Libros nuevos (colores por área) |
| Banda negra con tarjetas de imagen («Facultades») | Recomendados, Libros por temática, Biblioteca invita |
| Pie oscuro con sedes en columnas | Direcciones y teléfonos de las 3 bibliotecas, redes |

## Notas

- Tipografías: se usan Montserrat y Roboto (Google Fonts) como sustitutas. Las fuentes corporativas
  de uai.cl son archivos con licencia; si el área de Comunicaciones las facilita, se cambian en `--font` y `--font-display`.
- Los logotipos están como texto. Se reemplazan por los archivos oficiales al llevarlo al sitio.
- El sitio actual es WordPress (tema `biblioteca`): este HTML sirve como maqueta para adaptar ese tema.
- Hallazgo en el sitio actual: la portada incluye, dentro de un bloque comentado («RSS UAI»), unas
  200 referencias a noticias de **noticias.unab.cl** (otra universidad). No se ve en pantalla, pero suma
  peso a la página y conviene revisar qué fuente RSS está configurada.
