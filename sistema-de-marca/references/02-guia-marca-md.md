# Módulo 2: La guía de marca (`marca.md`)

Objetivo: un archivo Markdown que una IA pueda leer por URL y aplicar sin ambigüedades. Plantilla completa en `templates/marca.md`.

## Reglas de escritura

- **Primera línea:** "Usá solo la información de esta guía, no busques imágenes en internet." Evita que la IA traiga logos viejos o fotos de otros.
- **Resumen arriba** (bloque `>`): qué es la marca en dos líneas y, si hay campañas, que cada campaña hereda esta guía.
- **Links absolutos** a la versión web, a este archivo y a la carpeta de logos.
- **Tablas para todo lo que tiene valores:** datos básicos, logos, paleta, tipografías, formatos, plantillas.
- **Una idea por regla,** con verbo: "Usar", "No usar", "Dejar libre".
- **Ejemplos concretos** de frases en la sección de voz.
- **Sin adjetivos vagos** ("moderno", "dinámico") si no van acompañados de un valor o de un ejemplo.

## Secciones (en este orden)

1. **Datos básicos** — tabla: nombre, sigla, qué es, público, sitio, contacto, horario o datos operativos, CTA principal y secundario con su link exacto, hashtags fijos (en orden).
2. **Diferenciales** (si es producto o servicio) — lista numerada. Marcar lo que **no** se debe comunicar todavía.
3. **Eje de contenido** — el problema o la idea a la que vuelve todo el contenido, en una frase.
4. **Nombre y firma** — cómo se escribe, forma corta (y cuándo se puede usar), dominio, variantes prohibidas.
5. **Logo** — tabla de archivos (versión, proporción, colores, sobre qué fondo), cuándo usar cada versión, reglas de uso, margen libre, combinaciones prohibidas, logos viejos que no se usan. Ver módulo 3.
6. **Paleta** — tabla con rol, HEX, variable CSS y uso. Colores con uso restringido (por ejemplo, "naranja solo para EN VIVO") explícitos.
7. **Tipografías** — rol, fuente y pesos, uso, respaldo (`font-family` completo) y qué hacer sin internet. Formas del sistema: radios, sombras, etiquetas.
8. **Estilo de imagen** — escenario, personas, luz, colores, qué no usar (bancos genéricos, marcas de terceros, textos legibles inventados).
9. **Formatos de redes** — tabla: formato, tamaño, logo a usar, zona segura. Ver módulo 5.
10. **Voz y tono** — registro (por ejemplo, rioplatense con voseo), personalidad, palabras prohibidas, formato de fechas y números, emojis, cierre de los posteos. Con 3 a 5 ejemplos reales.
11. **Reglas de contenido** — lo que nunca se muestra o se dice (precios, clientes, datos no confirmados), cantidad de CTA por pieza, dónde va el link.
12. **Logos en imágenes generadas con IA** — proceso, zonas libres y prompt base con prompt negativo. Ver módulo 6.
13. **Plantillas de piezas** — dónde están, reglas comunes y tabla de archivos con tamaño, campos (marcando opcionales) y uso. Ver módulo 5.
14. **Campañas activas** — tabla con concepto y link a cada `campana.md`.
15. **Para asistentes de IA** — 5 a 7 reglas numeradas que resumen lo innegociable: nombre y CTA exactos, voz, eje, qué no mostrar, logos nunca generados, leer la campaña activa, no inventar datos.

Las secciones que no aplican se omiten (un programa de radio no tiene "diferenciales"; una marca sin plantillas no tiene la sección 13).

## Marca con temporadas o versiones

Si la identidad cambia por temporada (T11, T12) o por año, el `marca.md` documenta la **temporada vigente** y lo dice en el título ("marca T11"). Las propuestas de temporada nueva viven en su propia carpeta de tema hasta que se activan.

## Cómo validar

- Pedirle a una IA que no conoce la marca que lea solo el `marca.md` por URL y genere un posteo, una placa y un prompt de imagen. Si pregunta algo que debería estar en la guía, o inventa un dato, falta información.
- Todos los HEX y nombres de fuentes coinciden con el sitio o con los archivos de diseño.
- Todos los links abren.
