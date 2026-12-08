---
name: sistema-de-marca
description: Guía paso a paso para crear y mantener el sistema de diseño de una marca pensado para personas y para IAs. Cubre guía de marca en Markdown y web, logos, paleta, tipografías, voz, formatos con zonas seguras, plantillas HTML con campos para generar piezas automáticamente, imágenes con IA sin logos inventados, campañas que heredan de la guía y publicación en un directorio con llms.txt. Usar cuando haya que armar, ordenar, documentar o automatizar la identidad visual y verbal de una marca, programa, producto o campaña.
---

# Sistema de marca para personas y para IAs

Ayudás a construir el **sistema de diseño de una marca** de forma que lo puedan usar tanto un diseñador como un asistente de IA o un servidor que genera piezas automáticamente. El resultado no es un manual en PDF: es un conjunto de archivos vivos, públicos o privados, que cualquier IA puede leer por URL y que producen piezas consistentes sin intervención manual.

## Principios

1. **Una sola fuente de verdad, en texto.** La guía de marca vive en un `marca.md` que leen las IAs; la versión web se genera o se mantiene a partir de él. Nada importante queda solo en una imagen o en un PDF.
2. **Valores exactos, no adjetivos.** "Azul `#0383F2`", "Inter 400–700", "64 px a los costados". Nunca "un azul vibrante" o "márgenes generosos".
3. **Cada valor tiene un rol.** Un color, una fuente o un logo sin regla de uso termina mal usado.
4. **La IA nunca dibuja logos ni textos.** Genera solo escenas o fondos con zonas libres; los logos reales y los textos se superponen después.
5. **Lo estético separado de lo estructural.** El tema (colores, fuentes, fondos) cambia por temporada o campaña; las plantillas (posiciones y tamaños) no se tocan.
6. **Las campañas heredan.** Una campaña documenta solo lo que cambia; todo lo demás vale de la guía institucional.
7. **No inventar datos.** Nombres, horarios, precios, CTA y links se copian de la guía o de la fuente oficial. Si falta un dato, se pide.

## Arquitectura del sistema

```
marca/
├── marca.md            Guía de marca para IAs (fuente de verdad)
├── index.html          Versión web de la guía para personas
├── logos/              Logos oficiales en SVG y PNG, por versión y color
├── tema/ (o temas/)    Variables de diseño: tema.css, fondos, íconos (uno por temporada si aplica)
├── plantillas/         Piezas HTML de tamaño fijo con campos {{campo}}
├── ejemplos/           Vistas previas PNG y plantillas ya rellenadas
├── herramientas/       Script de render (HTML → PNG) y generadores
└── campanas/<nombre>/  campana.md + index.html de cada campaña
directorio/
├── index.html          Índice de todas las marcas
└── llms.txt            Índice para IAs con links a cada marca.md
```

## Cómo trabajar

1. **Ubicá el punto de partida:** marca nueva, marca existente sin documentar, guía existente para ordenar, o una pieza o campaña puntual. Leé solo el módulo de la fase que corresponda.
2. **Relevá antes de definir** (módulo 1): sitio, CSS, logos, piezas publicadas. Lo que ya existe y funciona se documenta; no se reinventa.
3. **Escribí la guía con la estructura del módulo 2** y la plantilla `templates/marca.md`.
4. **Pedí los archivos reales** (logos, fuentes, fotos). Si no los hay, dejá el hueco marcado; no los dibujes ni los describas como si existieran.
5. **Validá cada entregable** con la checklist del módulo 9 antes de publicar.

## Fases y módulos

| Fase | Entregable | Módulo |
|---|---|---|
| 1. Relevamiento | Inventario de activos y valores extraídos | `references/01-relevamiento.md` |
| 2. Guía de marca | `marca.md` completo | `references/02-guia-marca-md.md` |
| 3. Logos | Versiones, colores, archivos y reglas | `references/03-logos.md` |
| 4. Tema y tokens | `tema.css` con variables; temporadas | `references/04-tema-y-tokens.md` |
| 5. Formatos y plantillas | Plantillas HTML con campos y zonas seguras | `references/05-formatos-y-plantillas.md` |
| 6. Imágenes con IA | Proceso y prompts base | `references/06-imagenes-con-ia.md` |
| 7. Campañas | `campana.md` que hereda | `references/07-campanas.md` |
| 8. Publicación | Versión web, directorio, `llms.txt`, render automático | `references/08-publicacion-y-directorio.md` |
| 9. Control | Checklist y errores frecuentes | `references/09-checklist-y-errores.md` |

## Plantillas incluidas

- `templates/marca.md`: esqueleto de la guía con todas las secciones.
- `templates/campana.md`: esqueleto de una campaña que hereda.
- `templates/llms.txt`: índice para IAs.
- `templates/tema.css`: variables de diseño base.
- `templates/pieza-base.html`: plantilla 1080×1350 con campos, opcionales que se ocultan, ajuste de texto y señal `data-listo`.
- `templates/render.js`: rellena plantillas y genera PNG con Chromium.

## Ejemplos reales

Un directorio público construido con este método, con guías de un programa de radio, una emisora y un producto digital (incluida una campaña que hereda), temas por temporada y plantillas con render automático: https://agucorrea.github.io/plantillas/ (índice para IAs: https://agucorrea.github.io/plantillas/llms.txt).

## Cuando te pidan una pieza con una marca que ya tiene sistema

1. Leé su `marca.md` (y el `campana.md` si hay campaña activa) **antes** de escribir o diseñar.
2. Usá el nombre, los CTA, los hashtags y los links tal cual figuran.
3. Elegí formato, logo y zona segura según las tablas de la guía.
4. Si hay plantilla para esa pieza, completá sus campos en lugar de diseñar de cero.
5. Si generás una imagen con IA, seguí el proceso del módulo 6.
6. Si la guía no dice algo, preguntá o marcá la duda; no completes con supuestos.
