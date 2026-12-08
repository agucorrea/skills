# Módulo 8: Publicación, directorio y automatización

Objetivo: que la guía sea accesible por URL para personas e IAs, en un solo lugar, y que las piezas se puedan generar desde un servidor.

## Dónde publicar

Un repositorio Git con un sitio estático. Opciones habituales: GitHub Pages, GitLab Pages, Netlify, Cloudflare Pages.

- Público si la marca lo permite (lo más simple para que cualquier IA lo lea). Privado si hay información confidencial; en ese caso, las IAs reciben los archivos por otra vía.
- En GitHub Pages, agregar un archivo vacío `.nojekyll` para que los `.md` se sirvan tal cual.
- Nunca publicar tokens, contraseñas, precios internos ni datos de clientes.

## Estructura del sitio

```
/
├── index.html          Directorio de marcas
├── llms.txt            Índice para IAs
├── .nojekyll
├── <marca>/
│   ├── index.html      Guía web
│   ├── marca.md        Guía para IAs
│   ├── logos/ plantillas/ ejemplos/ tema/ herramientas/
│   └── campanas/<nombre>/ (campana.md + index.html)
```

## La guía web (`index.html` de cada marca)

Misma información que `marca.md`, pensada para personas: muestras de color clicables (copiar HEX), logos con botón de descarga, tipografías de ejemplo, vistas previas de plantillas, y un link visible al `marca.md` "para asistentes de IA". Puede generarse desde el `.md` o mantenerse a mano; si se mantiene a mano, **el `.md` manda** y se actualizan los dos juntos.

## El directorio (`index.html` raíz)

Una tarjeta por marca con: nombre, una línea de descripción y links a la guía web, al `marca.md` y a las campañas activas. Al pie: "Para IA: llms.txt".

## `llms.txt`

Formato del estándar llms.txt: título, resumen en bloque `>`, y secciones con listas de links con descripción.

```markdown
# <Nombre del directorio>

> Guías de marca en Markdown para asistentes de IA. Cada marca tiene su marca.md con nombre, logo, colores, tipografía y voz.

## Marcas

- [<Marca>](https://<sitio>/<marca>/marca.md): <qué es, en una línea>
- [<Marca> · Campaña <nombre>](https://<sitio>/<marca>/campanas/<nombre>/campana.md): "<concepto>". Hereda la guía institucional y documenta solo lo que cambia.

## Plantillas

- [<Marca> · <Plantilla>](https://<sitio>/<marca>/plantillas/<archivo>.html): <tamaño>. Datos: `campo`, `campo`*. Vista previa: <url png>.
```

Plantilla en `templates/llms.txt`.

## Cómo se le pasa la marca a una IA

- **Con acceso web:** "Leé https://<sitio>/<marca>/marca.md y hacé <pieza>". O el `llms.txt` para que elija la marca.
- **Sin acceso web:** adjuntar el `marca.md` (y el `campana.md` si corresponde) y los logos.
- **Asistentes con instrucciones fijas** (proyectos, Gems, GPTs): pegar el `marca.md` en las instrucciones o subirlo como archivo de conocimiento.

## Generación automática de piezas

1. Un servidor con Node y Chromium (`npm i playwright && npx playwright install chromium`).
2. Un JSON con los datos de la pieza o del lote.
3. `node herramientas/render.js datos.json salida/` (ver `templates/render.js`).
4. Opcional: un flujo programado (cron, plataforma de automatización) que arme el JSON desde una planilla o un formulario y publique o envíe los PNG.

## Versionado

- Cada cambio de guía o plantilla, un commit con mensaje claro.
- Las temporadas o versiones nuevas se proponen en su carpeta y se activan cambiando una línea (módulo 4).
- Regenerar las vistas previas de `ejemplos/` cuando cambia una plantilla.
