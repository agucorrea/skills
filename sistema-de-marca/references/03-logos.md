# Módulo 3: Logos

Objetivo: que cualquier persona o sistema elija la versión correcta del logo sin preguntar, y que nunca se redibuje.

## Versiones mínimas

| Versión | Proporción típica | Para qué |
|---|---|---|
| **Horizontal** | 3:1 a 4:1 | Piezas anchas: encabezados web, banners, portadas 16:9, firmas de mail, zócalos |
| **Vertical** | ~1:1 a 1.5:1 | Piezas cuadradas y verticales: posts 1:1 y 4:5, historias, reels, placas finales |
| **Compacta** (símbolo o sigla) | ~1:1 a 1.7:1 | Espacios chicos: avatares, favicons, marcas de agua, firmas dentro de otras piezas |

Regla de cambio: si la versión horizontal queda por debajo de ~300 px de ancho, usar la compacta.

## Variantes de color

| Variante | Sobre qué fondo |
|---|---|
| Color sobre claro | Blanco o fondos claros |
| Blanco con acento de color | Fondos oscuros |
| Blanco pleno (monocromo) | El color de marca, fotos y fondos con mucho detalle |
| Negro pleno (si hace falta) | Impresión a un color, fondos muy claros con poco contraste |

Documentar explícitamente las **combinaciones prohibidas** (por ejemplo, el símbolo verde sobre el fondo verde de marca).

## Archivos

- Nombre: `logo-<marca>-<version>[-<color>].svg` y `.png`.
- **SVG preferido**, con textos convertidos a trazos (para que no dependan de fuentes instaladas).
- **PNG transparente** de 1000 px de ancho como respaldo.
- Una carpeta `logos/` con **solo los vigentes**. Los históricos, si se conservan, van en otra carpeta y la guía dice que no se usan.
- URLs públicas estables, para que una IA o un servidor los pueda descargar.

## Reglas de uso (copiar a la guía)

- Usar los archivos tal cual: no redibujar, recolorear, deformar, rotar ni separar sus partes.
- Margen libre alrededor: al menos el alto de una letra de referencia del logo (documentar cuál).
- Posición habitual por formato (por ejemplo, "siempre arriba a la izquierda, apoyado en los márgenes seguros").
- Ningún texto ni foto debajo del logo.
- Si la marca convive con una marca madre, documentar cuál manda, tamaños relativos y posición de cada una.
- **Las herramientas de IA nunca generan el logo.** Se deja el espacio y se superpone el archivo real (módulo 6).

## Si el logo solo existe como imagen

1. Pedir el archivo original al diseñador o a la marca.
2. Si no existe, vectorizarlo a partir de la mejor imagen disponible **y hacerlo validar** por la persona responsable antes de declararlo oficial.
3. Nunca publicar como oficial un logo reconstruido sin validar.
