# Convención de nombres

Regla general: **minúsculas, sin tildes, sin espacios dobles, con prefijo de unidad entre corchetes.** Se filtra siempre con "contiene".

## Prefijos

| Unidad | Prefijo |
|---|---|
| {{Marca A}} | `[aaa]` |
| {{Marca B}} | `[bbb]` |
| Compartido / grupo | `[grupo]` |

## Campañas (Google Ads y Meta)

`[prefijo] producto año segmento objetivo`

- `[aaa] crucero 2027 caribe lead`
- `[bbb] escapada invierno remarketing ventas`
- Conjuntos / grupos de anuncios: `[prefijo] público ubicación` → `[aaa] similares clientes 1% feed`
- Anuncios: `formato tema versión` → `reel testimonio v2`

## UTMs

| Parámetro | Valores permitidos |
|---|---|
| `utm_source` | `google`, `facebook`, `instagram`, `email`, `whatsapp`, `{{otro}}` |
| `utm_medium` | `cpc`, `paid_social`, `email`, `social`, `referral` |
| `utm_campaign` | nombre de la campaña en minúsculas |
| `utm_content` | nombre del anuncio o pieza |

## Google Tag Manager

| Elemento | Formato | Ejemplo |
|---|---|---|
| Etiqueta | `Plataforma - Tipo - Detalle` | `GA4 - Evento - Lead Cruceros`, `Meta - Contact - WhatsApp` |
| Activador | `Tipo - Detalle` | `Vista página - Gracias Cruceros`, `Clic - WhatsApp` |
| Variable | `TIPO - Nombre` | `CONST - GA4 ID`, `DLV - transaction_id`, `JS - Event ID` |
| Versión publicada | `AAAA-MM-DD qué cambió` | `2026-12-01 lead cruceros + consent v2` |

## Eventos y conversiones

- GA4: eventos recomendados en inglés (`generate_lead`, `purchase`); personalizados en `snake_case` (`click_whatsapp`).
- Parámetros comunes: `marca`, `producto`, `ubicacion` / `landing`.
- Conversiones Google Ads: `[prefijo] tipo producto` → `[aaa] lead crucero`.
- Conversiones personalizadas Meta: `[prefijo] producto evento` → `[aaa] crucero lead`.

## CRM

- Estado: `[prefijo] lead`, `[prefijo] cliente`
- Canal: `[prefijo] web`, `[prefijo] whatsapp`, `[prefijo] meta ads`
- Producto: `[prefijo] producto detalle`
- Segmentos guardados: igual que el público que alimentan.

## Públicos

`[prefijo] fuente descripción ventana` → `[aaa] web visitantes crucero 30d`, `[aaa] crm clientes`, `[aaa] crm consultas vivas 30d`

## Fuentes de datos (BI)

`[prefijo] plataforma - contenido` → `[aaa] crm - oportunidades`, `[grupo] blend - embudo cruceros`
