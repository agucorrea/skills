**Usá solo la información de esta guía, no busques imágenes en internet.**

# {{Marca}} — Guía de marca

> {{Qué es la marca, en una o dos oraciones}}. Esta es la guía institucional. Cada campaña tiene su propia guía, que hereda todo lo de esta y documenta solo lo que cambia.

- Versión web: {{https://sitio/marca/}}
- Este archivo: {{https://sitio/marca/marca.md}}
- Carpeta de logos: {{https://sitio/marca/logos/}}
- Sitio oficial: {{https://...}}

## Datos básicos

| Campo | Valor |
|---|---|
| Nombre | {{Nombre}} |
| Sigla | {{Sigla, si existe}} |
| Qué es | {{}} |
| Público | {{}} |
| Sitio | {{dominio}} |
| Contacto | {{}} |
| CTA principal | **{{texto exacto}}** → {{link}} |
| CTA secundario | **{{texto exacto}}** → {{link}} |
| Hashtags fijos | {{#uno #dos #tres, en este orden}} |

## Diferenciales

1. **{{Diferencial}}.** {{Detalle}}
2. {{…}}

{{Marcar lo que todavía no se comunica.}}

## Eje de contenido

**{{El problema o la idea a la que vuelve todo el contenido.}}**

## Nombre

- Se escribe **{{Nombre}}**, {{reglas de mayúsculas}}.
- Forma corta: **{{}}**. Usarla solo después de nombrar la marca completa.
- No usar: {{variantes prohibidas}}.

## Logo

{{Descripción breve del logo.}} Todos en SVG (preferido) y PNG transparente de 1000 px de ancho.

| Archivo | Disposición | Colores | Usar sobre |
|---|---|---|---|
| `logo-{{marca}}-horizontal` | {{}} | {{}} | {{}} |
| `logo-{{marca}}-vertical` | {{}} | {{}} | {{}} |
| `logo-{{marca}}-compacto` | {{}} | {{}} | {{}} |

### Cuándo usar cada versión
- **Horizontal:** {{}}
- **Vertical:** {{}}
- **Compacto:** {{}}

### Reglas de uso
- Usar los archivos tal cual. No redibujar, recolorear, deformar ni separar sus partes.
- Margen libre de al menos {{medida de referencia}}.
- {{Combinaciones prohibidas}}.
- {{Logos viejos que no se usan}}.

## Paleta

| Rol | HEX | Variable | Uso |
|---|---|---|---|
| {{Color de marca}} | `#{{}}` | `--{{}}` | {{}} |
| {{Acento}} | `#{{}}` | `--{{}}` | {{Solo para…}} |
| {{Fondo}} | `#{{}}` | `--{{}}` | {{}} |
| {{Texto}} | `#{{}}` | `--{{}}` | {{}} |

## Tipografías

| Rol | Fuente | Uso |
|---|---|---|
| Display | **{{Fuente}}** {{pesos}} | {{}} |
| Texto | **{{Fuente}}** {{pesos}} | {{}} |

Respaldo: `{{'Fuente', system-ui, sans-serif}}`. {{Radios, sombras, etiquetas.}}

## Estilo de imagen

- **Escenario:** {{}}
- **Personas:** {{}}
- **Luz y color:** {{}}
- **No usar:** bancos de imágenes genéricos, marcas de terceros, pantallas o carteles con texto inventado.

## Formatos de redes

| Formato | Tamaño | Logo | Zona segura |
|---|---|---|---|
| Post vertical | 1080 × 1350 | {{}} | 64 px a los costados |
| Historia | 1080 × 1920 | {{}} | Libres 250 px arriba y 340 px abajo |
| {{}} | {{}} | {{}} | {{}} |

Cada pieza lleva un solo CTA, y el link va en el texto del posteo o en la bio.

## Voz y tono

- {{Registro: por ejemplo, rioplatense con voseo}}
- {{Personalidad}}
- {{Palabras prohibidas}}
- {{Formato de fechas, números, emojis, cierre}}

Ejemplos:
- "{{}}"
- "{{}}"

## Reglas de contenido

1. {{Lo que nunca se muestra}}
2. {{}}

## Logos en imágenes generadas con IA

**Regla: la IA nunca dibuja logos ni textos.** Proceso:

1. Generar la escena con el prompt base, dejando libres {{zona del logo}} y {{zona del texto}}.
2. Superponer los logos reales de la carpeta oficial según el fondo.
3. Agregar los textos con las fuentes de marca.
4. {{Pantallas: en blanco y captura real superpuesta.}}

### Prompt base
```
{{prompt base en inglés con {formato} y {escena}}}
```

Prompt negativo:
```
text, letters, words, numbers, logo, brand, neon sign, signage, readable screen, watermark
```

## Plantillas de piezas

Están en `{{marca}}/plantillas/`. Cada `{{campo}}` se reemplaza escapado para HTML; el render recorta por `data-marco`.

Reglas comunes: todos los campos llegan; los opcionales como `""` se ocultan sin hueco; los títulos se achican solos; las plantillas con ajuste por JavaScript marcan `<html data-listo>`.

| Archivo | Tamaño | Datos (* opcional) | Uso |
|---|---|---|---|
| `{{}}.html` | {{}} | {{}} | {{}} |

Vistas previas: `{{https://sitio/marca/ejemplos/<plantilla>.png}}`

## Campañas activas

| Campaña | Concepto | Guía |
|---|---|---|
| {{}} | "{{}}" | {{link a campana.md}} |

## Para asistentes de IA

1. Usar el nombre, los CTA, los hashtags y los links tal como figuran arriba.
2. Escribir con la voz descrita, sin {{lo prohibido}}.
3. Volver siempre al eje: {{}}.
4. {{Qué no mostrar}}.
5. Elegir el logo según el formato y el fondo, y nunca generarlo con IA.
6. Si hay una campaña activa, leer también su guía; lo que diga reemplaza a esta solo en lo que cambia.
7. No inventar datos (horarios, precios, personas). Si falta algo, preguntar.
