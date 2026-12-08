# Módulo 4: CRM, origen del lead y conversiones offline (Fase 3)

Objetivo: que cada contacto entre con su origen (marca, canal, campaña, producto), que su estado avance solo, y que las ventas vuelvan a las plataformas publicitarias para optimizar.

Los CRM usan nombres distintos (etiquetas, tags, propiedades, listas, segmentos, workflows, automatizaciones); los conceptos son los mismos. Preguntá qué CRM usa la empresa y traducí cada paso a su interfaz.

## Paso 1. Taxonomía de etiquetas (o propiedades)

Vocabulario cerrado, **minúsculas, sin tildes**, con prefijo. Muchos CRM convierten las etiquetas a minúsculas por su cuenta: definirlas así desde el inicio evita duplicados visuales.

### Jerarquía recomendada

| Nivel | Formato | Ejemplos | Para qué sirve |
|---|---|---|---|
| Estado (etiquetas "de mando") | `[prefijo] lead` / `[prefijo] cliente` | `[abc] lead`, `[abc] pasajero` | Conteos directos por marca en el BI y prioridad visible para el vendedor |
| Producto + año + estado | `[prefijo] producto año lead` / `... cliente` | `[abc] china 2026 lead`, `[abc] china 2026 pasajero` | Saber quién preguntó y quién compró cada producto, y la antigüedad del cliente |
| Canal de entrada | `[prefijo] canal` | `[abc] web`, `[abc] whatsapp`, `[abc] meta ads` | Atribución de origen |
| Genérico sin marca identificable | `canal` | `meta ads`, `whatsapp` | Cuando el origen no permite saber la marca |
| Segmentos operativos | según uso | `zona: ...`, `agente: ...`, `grupo`, `convenio` | Acciones segmentadas (mantenerlos si se usan) |

Criterios:
- Usar **"lead"** en lugar de "consulta": es más preciso.
- El **año** en las etiquetas de producto es obligatorio cuando el producto se repite (viajes, ediciones, temporadas).
- Las etiquetas genéricas de marca sin estado (`viajes tecnicos`) sobran si todas llevan prefijo.
- `[prefijo] lead` sirve como "bolsa de entrada" cuando el contacto todavía no eligió producto.
- Si el CRM tiene campos propios para origen (fuente, campaña, UTM), usarlos además de las etiquetas: los campos sirven para informes y las etiquetas, para segmentar y automatizar.

### Efecto espejo con las campañas
Nombrar cada campaña **exactamente igual** a la etiqueta que debe recibir el lead (`[abc] china 2026 lead`) y configurar la integración del CRM con Meta Lead Ads para **etiquetar por nombre de campaña** (no por ID de anuncio o conjunto). El lead entra con su etiqueta final, sin limpieza posterior.

## Paso 2. Limpieza de una base heredada

1. **Exportar todas las etiquetas** a una planilla.
2. **Mapear antes de ejecutar:** armar una hoja de ruta con estas columnas, para repartir el trabajo entre varias personas:

   | Etiqueta actual | Marca | Acción | Etiqueta destino | Método | Responsable | Hecho |
   |---|---|---|---|---|---|---|
   | `VT - Brasil 2026` | abc | Fusionar | `[abc] brasil 2026 lead` | Manual | | ☐ |
   | `ad_5259...` | abc | Fusionar | `[abc] meta ads` | Segmento + acción masiva | | ☐ |
   | `https://sitio/...` | — | Eliminar | — | Automatización | | ☐ |

   Y una segunda pestaña con las **etiquetas nuevas** (las que no existen todavía), con la regla que las asigna.
3. **Fusionar, no desasociar:** al quitar una etiqueta de los contactos, la etiqueta queda vacía en la base. Fusionar mueve los contactos a la maestra y elimina la vieja.
4. **Etiquetas ambiguas** (IDs de anuncio que pueden ser de cualquier marca): crear segmentos cruzados (`etiqueta contiene ad_` **y** `etiqueta contiene [abc]` u origen de la marca), aplicar la etiqueta correcta en forma masiva y después eliminar la ambigua. Si no hay forma de saber la marca, usar la etiqueta genérica.
5. **Cortar la fuente de basura:** desactivar el etiquetado por ID de anuncio o conjunto en la integración con Meta, y revisar las etiquetas automáticas por URL visitada (o por interés) que genera el CRM. Si no se pueden apagar, eliminarlas con un workflow o filtrarlas en los informes quedándose solo con las etiquetas con prefijo.
6. Orden de trabajo: **fusiones → formularios (etiquetas de entrada correctas) → automatizaciones**.

Limitación habitual: algunos CRM **no permiten disparadores con "contiene"** en las automatizaciones. En ese caso se necesita un disparador por etiqueta vieja, todos vinculados a la misma acción (agregar la nueva y quitar la vieja).

## Paso 3. Captura del origen

- **Formularios web:** cada formulario asigna una etiqueta de entrada (`[abc] web`) y el producto. Campos ocultos para `utm_source`, `utm_medium`, `utm_campaign`, `gclid`, `fbclid`. Acción posterior al envío: redirigir a la página de gracias (módulo 3).
- **Meta Lead Ads:** integración nativa, etiquetando por nombre de campaña.
- **WhatsApp / Instagram / Facebook:** integración por canal, que asigna la etiqueta de canal.
- **Página visitada:** si el CRM tiene script de seguimiento, reglas "visitó URL contiene `/producto/`" → etiqueta de interés.
- **Planillas o cargas externas:** siempre por automatización con normalización (módulo 7), nunca a mano.
- Verificar en la ficha de un contacto reciente que los campos de origen (fuente, medio, campaña) estén completos.

## Paso 4. Workflows de estado

| Disparador | Acción |
|---|---|
| Se agrega etiqueta de entrada (`[abc] web`, `[abc] whatsapp`) | Agregar `[abc] lead` |
| Etiqueta de campaña de una marca (`[abc] ... lead`) | Agregar `[abc] meta ads` y `[abc] lead` |
| Oportunidad pasa a "Ganada" | Agregar `[abc] cliente` (y `[abc] producto año cliente`); quitar `[abc] lead` |
| Se agrega etiqueta basura (URL, ID numérico) | Eliminarla |
| Lead sin actividad en N días | Etiqueta de reactivación o tarea al vendedor |

## Paso 5. Fechas: la "ley del eje temporal"

| Dato | Campo de fecha | Para medir |
|---|---|---|
| Consultas / demanda viva | Última interacción (último contacto) | Volumen operativo del período, **incluye clientes históricos que vuelven a consultar** |
| Contactos nuevos | Fecha de creación del contacto | Crecimiento neto de la base |
| Oportunidades | Fecha de creación de la oportunidad | Negocios abiertos en el período |
| Ventas | Fecha de cierre + estado "Ganada" | Ventas del período |

Medir consultas por fecha de creación esconde a los clientes que vuelven y genera una brecha entre lo que ve el equipo comercial y lo que ve la dirección.

Toda carga por API debe hacer **upsert por email** (crear o actualizar) para que el contacto existente refresque su última interacción en lugar de duplicarse.

## Paso 6. Carga por API (estructura típica)

```json
POST {{CRM_API}}/contacts
Authorization: {{según el CRM}}

{
  "first_name": "Ana",
  "last_name": "Pérez",
  "email": "ana@ejemplo.com",
  "phone": "5493410000000",
  "status": "customer",
  "tags": ["[abc] cliente", "[abc] brasil 2026 cliente"],
  "custom_fields": [
    {"field": "dni", "value": "..."},
    {"field": "pasaporte", "value": "..."}
  ]
}
```

- Los valores normativos van **en el idioma de la API** (por ejemplo `customer`, no `cliente`): si no se reconocen, el CRM asigna el estado por defecto (a menudo "lead frío").
- Campos personalizados según el formato de la API (a menudo un array `field` / `value`). Si un campo no se reconoce, probar con la clave técnica y con la etiqueta visible.
- Email con `trim().toLowerCase()`; teléfono solo dígitos con código de país.
- Revisar en la documentación del CRM el endpoint de upsert y el parámetro para filtrar por segmento.

## Paso 7. Conversiones offline (venta → plataformas)

Para que Google y Meta optimicen por ventas reales y no solo por leads:

**Google Ads**
- Importación de conversiones desde el CRM (conector nativo, si existe).
- Conversiones avanzadas para leads: el tag del formulario envía email/teléfono hasheado y luego se sube la venta con el mismo identificador.
- Subida por `gclid` guardado en el CRM (planilla programada o API).

**Meta**
- API de Conversiones con `action_source: "system_generated"` (o el que corresponda) y evento `Purchase` o personalizado (`QualifiedLead`), con email/teléfono hasheados y valor.
- O integración nativa CRM → Meta (embudo de leads de Meta), si el CRM la ofrece.

Enviar al menos dos etapas (lead calificado y venta) permite optimizar por calidad y no solo por volumen.

## Cómo validar

- Lead de prueba por cada canal → entra con etiquetas de estado, canal y producto correctas y con campos de origen completos.
- Volver a cargar el mismo email → no se duplica y se actualiza la última interacción.
- Marcar una oportunidad de prueba como ganada → el contacto pasa a cliente.
- Venta de prueba → aparece como conversión offline en Google Ads (24–72 h) y en Meta.
- La lista de etiquetas no crece con basura nueva en la semana siguiente.
