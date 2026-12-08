# Módulo 6: Imágenes generadas con IA

Objetivo: usar generadores de imágenes sin que aparezcan logos deformados, textos inventados o marcas ajenas.

## Regla

**La IA genera solo la escena o el fondo.** Nunca logos, textos, carteles, neones con nombres, pantallas con texto legible, menús legibles ni marcas de agua. Todo eso se superpone después con los archivos y las fuentes reales.

## Proceso en cuatro pasos

1. **Generar la escena** con el prompt base de la marca, dejando vacías las zonas donde van el logo y los textos (definidas por formato; por ejemplo, "arriba a la izquierda, un tercio del ancho y el 16 % del alto" para el logo y "una franja del 15 % del alto abajo" para el CTA).
2. **Superponer el logo real** de la carpeta oficial, eligiendo la variante según el fondo.
3. **Agregar los textos** con las fuentes de la marca (idealmente, usando la plantilla HTML con la imagen como campo `imagen`).
4. **Si aparece un celular o una pantalla,** generarla en blanco o fuera de foco y superponer después una captura real.

## Prompt base (estructura)

Escribirlo en inglés (los generadores responden mejor) y con marcadores para lo que cambia:

```
Photorealistic image for a social media post, {formato} format. {escena}.
Setting: {escenario de la marca: lugar, materiales, colores con HEX, luz}.
Real colors, no heavy filters.

Composition, mandatory: leave the {zona del logo} clean and uncluttered,
and a calm area across the {zona del texto}. {regla de pantallas si aplica}.

Do not include any text, letters, numbers, words, logos, signs, neon signs,
readable screens, watermarks or brand names anywhere in the image.
```

Prompt negativo (si el generador lo admite):

```
text, letters, words, numbers, logo, brand, neon sign, signage, readable screen,
readable menu, watermark, {lo que la marca no muestra: prices, etc.}
```

Para fondos abstractos o de estudio (por ejemplo, una estética de neón nocturno), el prompt describe la atmósfera, los colores con HEX y los elementos decorativos, con las mismas prohibiciones.

## Documentar en la guía

- Zonas libres por formato (una tabla).
- Prompt base y negativo completos, con los marcadores explicados.
- Ejemplos de `{escena}` que funcionaron.
- Qué hacer si el generador igual dibuja texto: regenerar, o cubrir la zona con un elemento de la plantilla; nunca publicar texto ilegible o inventado.

## Personas reales

No generar personas reales identificables ni imitar a personas conocidas. Para testimonios o casos, usar fotos reales con autorización.
