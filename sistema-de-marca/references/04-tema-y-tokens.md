# Módulo 4: Tema y tokens de diseño

Objetivo: concentrar todo lo estético en variables, para cambiar la identidad de una temporada o campaña sin tocar las plantillas.

## Dos capas

1. **Tema** (`tema/tema.css` o `temas/<temporada>/tema.css`): colores, fuentes, pesos, fondos, brillos, botones, radios, sombras, logos e íconos. Es lo único que cambia entre temporadas.
2. **Plantillas** (`plantillas/*.html`): tamaño fijo, posiciones y tamaños. Solo usan variables del tema; no tienen colores ni fuentes escritos a mano.

Plantilla de tema en `templates/tema.css`.

## Nombres de variables

Usar roles, no colores: `--color-marca`, `--color-acento`, `--fondo-0`, `--texto`, `--texto-suave`, `--fuente-titulo`, `--fuente-texto`, `--radio`, `--sombra`. Así el mismo nombre sirve cuando el color cambia.

Si la marca tiene sitio web, reutilizar los nombres de sus variables CSS y anotarlos en la tabla de paleta de la guía.

## Imágenes del tema

Las rutas `url()` se resuelven relativas al archivo donde se **declara la regla**. Si se guarda `url("logo.svg")` en una variable y se usa desde la plantilla, el navegador puede buscarlo en la carpeta de la plantilla y no encontrarlo. Para evitarlo, declarar las imágenes en **reglas del propio `tema.css`** y que las plantillas solo usen la clase:

```css
/* tema.css */
.tema-logo { background: url("logo-blanco.svg") left top / contain no-repeat; }
```

```html
<!-- plantilla -->
<div class="logo tema-logo"></div>
```

Alternativa: registrar las variables de imagen con `@property --logo { syntax: '<url>'; … }` al principio del tema. Funciona en algunas versiones del motor de render y no en otras: si se usa, verificar en el render real que las imágenes carguen.

## Temporadas o versiones

```
temas/
  activo.css      una línea: @import url("t11/tema.css");
  t11/            tema vigente
  t12/            propuesta (misma estructura)
```

Para cambiar de temporada:
1. Copiar la carpeta del tema vigente.
2. Cambiar valores en `tema.css` (y regenerar fondos si son generados).
3. Cambiar la línea de `activo.css`. Las plantillas no se tocan.
4. Actualizar la guía (`marca.md`) con la temporada nueva.

## Fuentes

- Cargarlas desde el tema (`@import` de Google Fonts u otro servicio) con `display=block`, para que el render no capture la fuente de respaldo.
- Si el servidor que genera las piezas no tiene internet, instalar las fuentes en el sistema y quitar el `@import`.
- Documentar siempre la pila de respaldo completa.

## Fondos generados

Si el fondo es un patrón generado (íconos, partículas, texturas), guardar la **configuración** (por ejemplo `deco.json` con paleta, íconos, densidad y brillo) y un script que lo regenere. Así una temporada nueva cambia el fondo editando datos, no a mano.
