# Módulo 5: Formatos, zonas seguras y plantillas HTML

Objetivo: piezas de tamaño fijo que se rellenan con datos y se convierten en imágenes de forma automática, siempre dentro de las zonas visibles de cada plataforma.

## Formatos y zonas seguras de referencia

Verificar periódicamente: las plataformas cambian sus interfaces.

| Formato | Tamaño | Zona segura | Por qué |
|---|---|---|---|
| Post vertical (feed Instagram / Facebook) | 1080 × 1350 | 64 px a los costados, 48 px arriba y abajo | La grilla del perfil muestra la portada recortada a 3:4 |
| Post cuadrado | 1080 × 1080 | 64 px | — |
| Historia | 1080 × 1920 | Libres 250 px arriba y 340 px abajo | Interfaz de la app (perfil, respuesta) |
| Portada de reel | 1080 × 1920 | Lo importante en la franja central de 1080 × 1440 (entre y=250 e y=1580 aprox.) | La grilla del perfil recorta la portada |
| Cierre de reel | 1080 × 1920 | Libres 250 px arriba y 420 px abajo | Botones y texto del reel |
| Portada de Facebook | 1640 × 624 | Lo importante en el área central de 1200 × 470; abajo a la izquierda solo foto | Recorte móvil y foto de perfil |
| Miniatura de YouTube | 1280 × 720 | Título para 5–6 palabras; abajo a la derecha libre | Duración / "EN VIVO" |
| Portada web / video 16:9 | 1920 × 1080 | 96 px a los costados, 54 px arriba y abajo | Zona segura de título 16:9 (5 %) |
| Imagen para link / nota | 1200 × 630 o 1200 × 675 | 56 px | Recortes de vistas previas |

Además: **un solo CTA por pieza**, y el link va en el texto del posteo o en la bio, no escrito en la imagen.

## Reglas de las plantillas

1. **Un archivo HTML por pieza,** de tamaño fijo, con el elemento raíz marcado `data-marco` (el render recorta por ahí).
2. **Campos con `{{campo}}`**, nombres en minúsculas y sin espacios: `{{titulo}}`, `{{texto}}`, `{{etiqueta}}`, `{{cta}}`, `{{imagen}}`, `{{imagen_pos}}`.
3. **Todos los campos tienen que llegar.** Los opcionales llegan como `""` y, si están vacíos, se ocultan sin dejar hueco:
   ```css
   [data-texto=""] { display: none; }
   ```
   (el campo se repite en un atributo `data-` para poder ocultarlo con CSS).
4. **Valores escapados para HTML** (`&`, `<`, `>`, `"`) antes de reemplazar. El render lo hace.
5. **Un campo puede aparecer varias veces** (texto visible, copia invisible para medir, atributo): hay que reemplazar todas las apariciones.
6. **Fotos:** `{{imagen}}` es URL o data URL; `{{imagen_pos}}` es el `object-position` de CSS (`center 30%`; el segundo valor sube o baja el encuadre). Siempre `object-fit: cover`.
7. **Textos largos:** el título se achica solo hasta un mínimo legible en celular; como último recurso corta con "…". Si el texto **no** se puede cortar (un remate, un cierre), se achica con JavaScript hasta que entra.
8. **Señal de listo:** si la plantilla ajusta con JavaScript, al terminar marca `<html data-listo>`. El render espera ese atributo antes de capturar.
9. **Sin datos prohibidos:** si la marca no muestra precios, la plantilla no tiene campo ni espacio para precios.
10. **Pie fijo:** logo de la carpeta oficial y dominio o firma, según la guía.

La plantilla `templates/pieza-base.html` implementa todas estas reglas.

## Achicar texto sin JavaScript (opcional, avanzado)

Una copia invisible del texto mide su largo y CSS calcula el tamaño más grande que entra en el ancho y las líneas disponibles (con `container-type: inline-size`, `@property` de longitud y `-webkit-line-clamp`). Requiere Chromium 120 o posterior. Es útil cuando el render no puede ejecutar scripts; si puede, el ajuste con JavaScript es más simple.

## Tabla de plantillas en la guía

Por cada plantilla, en `marca.md`:

| Archivo | Tamaño | Datos (* opcional) | Uso |
|---|---|---|---|
| `placa.html` | 1080 × 1350 | `titulo`, `texto`* (hasta 3 líneas), `etiqueta`*, `cta`*, `imagen`, `imagen_pos` | Publicación única |

Incluir límites de líneas, qué pasa si un opcional falta y el link a la vista previa PNG.

## Familias habituales

- **Placa** (publicación única) · **Carrusel** (portada con señal "Deslizá", láminas numeradas, cierre con CTA) · **Historia** · **Portada de reel** · **Cierre de reel** (color principal, logo, remate grande) · **Portada de Facebook** · **Miniatura de YouTube** · **Imagen para nota o link** · **Meme** (no institucional, con su propio estilo) · Variantes por cantidad de elementos (por ejemplo, portada con 1 a 4 notas: el render elige sola la variante).

## Render (HTML → PNG)

1. Leer la plantilla, reemplazar `{{campo}}` con valores escapados (error si falta un campo).
2. Abrir con Chromium (Playwright o Puppeteer) **desde la carpeta de la plantilla**, para que las rutas relativas al tema funcionen.
3. Esperar `document.fonts.ready` y, si existe, el atributo `data-listo`.
4. Capturar el elemento `[data-marco]` a tamaño real.

Script listo en `templates/render.js`. Los datos de entrada van en un JSON por pieza o por lote (por ejemplo, un programa con sus notas).

## Cómo validar

- Rellenar cada plantilla con: textos cortos, textos al límite, textos excesivos, opcionales vacíos y fotos de distinta proporción.
- Ningún texto se desborda ni queda debajo del logo; ningún elemento importante cae fuera de la zona segura.
- Guardar las vistas previas en `ejemplos/` y enlazarlas desde la guía.
