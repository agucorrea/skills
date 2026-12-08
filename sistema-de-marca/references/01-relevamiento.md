# Módulo 1: Relevamiento

Objetivo: reunir lo que la marca ya tiene y extraer valores exactos antes de escribir la guía.

## Paso 1. Fuentes a revisar

| Fuente | Qué extraer |
|---|---|
| Sitio web | Variables CSS (`--primary-color`, etc.), fuentes cargadas (Google Fonts u otras), radios, sombras, botones, `theme-color` |
| Archivos de logo | Todas las versiones existentes, formato (SVG, PNG, AI, PDF), proporciones, colores |
| Redes sociales | Formatos que se publican, estilo de fotos, tono de los textos, hashtags fijos, CTA habituales |
| Piezas anteriores | Qué se repite (elementos fijos), qué funcionó, qué se descartó |
| Manual existente (si hay) | Reglas vigentes vs. reglas que ya no se cumplen |
| Personas | Quién aprueba, qué no se debe decir o mostrar, datos sensibles (precios, clientes) |

## Paso 2. Extraer valores del sitio

En la consola del navegador del sitio:

```js
// Variables CSS definidas en :root
[...document.styleSheets].flatMap(s => { try { return [...s.cssRules]; } catch { return []; } })
  .filter(r => r.selectorText === ':root')
  .map(r => r.cssText).join('\n');

// Fuentes efectivamente cargadas
[...document.fonts].filter(f => f.status === 'loaded').map(f => `${f.family} ${f.weight}`);
```

Un agente de IA con acceso al navegador puede hacer este relevamiento completo y devolver una tabla de colores, fuentes, radios y componentes.

## Paso 3. Decidir qué es oficial

- Si hay logos viejos circulando en internet, **declarar explícitamente cuáles son los vigentes** y cuáles no se usan.
- Si el sitio y las redes usan colores distintos, decidir con la persona responsable cuál manda y documentarlo.
- Marcar lo que es nuevo y todavía no se comunica (funciones, productos) para que la IA no lo promocione antes de tiempo.

## Paso 4. Inventario

| Activo | Estado | Archivo / valor | Pendiente |
|---|---|---|---|
| Logo horizontal | Vigente / falta / viejo | | |
| Logo vertical | | | |
| Logo compacto | | | |
| Paleta | | | |
| Tipografías | | | |
| Fotos de referencia | | | |
| Plantillas | | | |

## Reglas

- **Nunca inventar un activo que falta.** Se deja el hueco marcado en el inventario.
- Si la marca depende de otra (un programa dentro de una radio, una submarca), relevar también la marca madre: suele haber reglas de convivencia (por ejemplo, "toda pieza lleva el logo compacto de la emisora, abajo y más chico").
