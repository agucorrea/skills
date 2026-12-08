# Módulo 7: Campañas

Objetivo: que cada campaña tenga su identidad propia sin duplicar ni contradecir la guía institucional.

## Principio de herencia

La campaña **hereda todo** de la guía de marca (logos, paleta, tipografías, voz, CTA, reglas de contenido, proceso de imágenes con IA). Su `campana.md` documenta **solo lo que cambia o se suma**. Si algo no figura en la campaña, vale la institucional.

Plantilla en `templates/campana.md`.

## Contenido de `campana.md`

1. Primera línea: "Usá solo la información de esta guía, no busques imágenes en internet."
2. Título: `<Marca> — Campaña <nombre>: "<concepto>"`.
3. Bloque de herencia con links a la guía institucional, a la versión web de la campaña y a este archivo.
4. **Concepto:** la idea en una frase y de dónde sale el humor o la emoción.
5. **Plan:** tabla de piezas en orden, con su objetivo. Indicar qué piezas usan la estética institucional y cuáles la de campaña.
6. **CTA de la campaña** (y en qué piezas se suma el secundario).
7. **Qué cambia:** paleta de campaña (con roles y "solo para…"), tipografía o tratamiento especial, estilo de imagen, eslogan fijo.
8. **Plantillas propias** de la campaña (tabla igual a la de la guía).
9. **Prompt base de campaña** si las imágenes cambian.
10. **Fechas** de vigencia, si las hay.

## Ubicación

```
marca/campanas/<nombre>/
  campana.md
  index.html
  referencias/     material de referencia (fotogramas, bocetos)
```

Agregar la campaña a la tabla "Campañas activas" de `marca.md`, al directorio (`index.html`) y al `llms.txt`.

## Al terminar la campaña

Moverla a "Campañas anteriores" en la guía (o quitarla del índice) para que las IAs no la sigan aplicando.
