# Continuar el proyecto Web Bibliotecas UAI en mi computador

## 1. Descargar
- Descarga el archivo **web-biblioteca.zip** que te envió Claude, o la carpeta `web-biblioteca/` desde GitHub:
  repositorio `bibliotecauai/power-apps`, rama `psm/practical-cerf-hp49rc`.
- Descomprímelo en una carpeta fácil de encontrar, por ejemplo `Documentos\Web BUAI`.
  No la pongas dentro de una carpeta oculta.

## 2. Abrir los bocetos en Edge
- Clic derecho en **boceto-portada.html** → *Abrir con* → **Microsoft Edge**. Es el boceto más reciente de la portada.
- Clic derecho en **index.html** → *Abrir con* → **Microsoft Edge**. Es el prototipo navegable con las 79 páginas.
- Deja los dos archivos en la misma carpeta, para que los botones del boceto lleven a las páginas del prototipo.

## 3. Abrir la conversación nueva en tu computador
1. Abre la **app de escritorio de Claude** (actualízala si te lo pide).
2. Entra a **Claude Code** y elige la carpeta `Documentos\Web BUAI`.
3. Pega este mensaje:

```
Hola. En esta carpeta está el prototipo del nuevo sitio de Bibliotecas UAI.
Lee primero CONTINUAR-EN-MI-COMPUTADOR.md y README.md para entender el proyecto.
Luego aplica los cambios pendientes de la sección 5 a boceto-portada.html,
y ábrelo en Microsoft Edge para que yo lo vea.
Respóndeme siempre en español, con cariño y respeto.
```

## 4. Qué hay en la carpeta
| Archivo | Qué es |
|---|---|
| `boceto-portada.html` | Boceto de la primera parte de la portada: pasillo de estanterías animado, fondo perlado, búsqueda única, «¿Qué quieres hacer hoy?», vitrina que avanza sola y menú flotante inferior. |
| `index.html` | Prototipo v5 navegable: portada completa y las 79 páginas del sitio actual con el diseño nuevo, búsqueda en todo el sitio, directorio de bases de datos con filtro A–Z, modo oscuro. |
| `README.md` | Decisiones de diseño, paleta, tipografía y efectos. |
| `herramientas/` | Scripts para actualizar el contenido desde bibliotecas.uai.cl (`construir_datos.py` e `insertar_datos.py`). |
| `datos/datos.json` | El contenido de las 79 páginas ya procesado. |
| `capturas/` | Imágenes de referencia de cada versión. |

## 5. Cambios pendientes, pedidos por Pablo (aplicar a `boceto-portada.html`)
1. **Libros del pasillo animado**: usar solo colores de la marca (blanco, plateados, grises, grafito y negro; el celeste muy escaso o nada). Quitar los colores de facultad del pasillo.
2. **Agregar más secciones** a la misma página, debajo de la vitrina:
   - A un click por perfil (Alumnos / Profesores / Investigadores).
   - Servicios, con tarjetas e imágenes.
   - Recursos, con Bases de datos destacada.
   - Investigación: Web of Science Research Intelligence, 5.056 artículos indexados y servicios de investigación.
   - Biblioteca invita.
3. **Horarios solo al final**: quitar el aviso «Biblioteca abierta/cerrada» de arriba y dejar una sección «Visítanos» al final, con las 4 bibliotecas, su estado en vivo, dirección, teléfono y horario.
4. **Menú inferior**: al pasar el mouse, el ícono y el texto deben quedar **en blanco** (hoy quedan negros sobre el fondo negro). Inicio, Servicios, Recursos e Investigación deben estar siempre en el menú. Horarios sale del menú.
5. **Menú que cambia según la sección**: al entrar o bajar a Inicio, Servicios, Recursos o Investigación, aparece sobre el menú una fila con las opciones de esa sección. Por ejemplo:
   - Servicios → Préstamos, Salas de estudio, Pregúntale a un bibliotecólogo, Talleres, Casos Harvard, Ludoteca.
   - Recursos → Bases de datos, Ebooks, Biblioteca Digital, Revistas, Repositorio, Libros por temática.
   - Investigación → ADI, Zotero y cómo citar, RapidILL, Información para tesistas, SciVal, WoS Research Intelligence.
   - Inicio → Vitrina, A un click, Biblioteca invita, Horarios.
6. **Vitrina con navegación por colecciones**: pestañas Libros nuevos / Por temática / Recomendados / Colecciones, con filtros debajo:
   - Libros nuevos por área.
   - Las 16 temáticas, cada una con sus libros.
   - Recomendados por persona.
   - Colecciones especiales: Fondo Jorge Edwards, Fondo Pedro Ibáñez Ojeda, Colección histórica, Revistas UAI, Entre idiomas, Ebooks y otras.
   - La vitrina sigue avanzando sola por defecto.
7. **Textura de fondo con más vida**: hoy se ve plana. Hacer una textura con relieve, como pintura o yeso a mano, en plateados, grises y grafito de la marca, sin celeste y sin que sea llamativa. Se tomó como referencia a Rosa Markmann, pero no se encontraron imágenes de su obra en internet. Si Pablo comparte una imagen, usarla solo como inspiración.

## 6. Reglas del proyecto (siempre)
- Fondo blanco o perlado como base. No llenar de negro. El celeste solo como acento.
- Nunca escribir «Bibliotecas UAI» en celeste.
- Letra Segoe UI. Títulos en negrita. Sin textos plateados con relieve (efecto «WordArt»).
- No inventar contenido: usar solo textos y datos del sitio actual (`datos/datos.json`).
- Diseño de nivel profesional y senior: sin elementos decorativos sin función, buena centralización, tamaños de letra contenidos.
- Respetar «reducir movimiento» y dar botón de pausa a las animaciones.
