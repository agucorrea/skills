# Plan de medición: {{EMPRESA}}

Fecha: {{FECHA}} · Responsable: {{RESPONSABLE}} · Versión: 1

## 1. Unidades de negocio

| Unidad / marca | Prefijo | Dominio(s) | Productos o líneas a medir por separado |
|---|---|---|---|
| | `[ ]` | | |

## 2. Embudo

| Etapa | Qué la representa | Plataforma donde se registra | Campo de fecha | Meta mensual |
|---|---|---|---|---|
| Clic | | Google Ads / Meta | Día | |
| Visita | | GA4 / Píxel | Día | |
| Consulta / lead | | GA4, Ads, Meta, CRM | `ultimo_contacto` | |
| Oportunidad | | CRM | Creación | |
| Venta | | CRM / plataforma | `fecha_cierre` | |

## 3. Eventos

| Evento (GA4) | Evento Meta | Conversión Google Ads | Disparador técnico | Parámetros | ¿Principal? | Cómo se valida |
|---|---|---|---|---|---|---|
| `generate_lead` | `Lead` | `[ ] lead {{producto}}` | Página `/gracias` | `marca`, `producto`, `landing` | Sí | Preview + DebugView + Probar eventos |
| `click_whatsapp` | `Contact` | `[ ] whatsapp {{producto}}` | Clic URL contiene `wa.me` | `marca`, `producto`, `ubicacion` | No | Ídem |
| `purchase` / venta CRM | `Purchase` | `[ ] venta` (offline) | Oportunidad ganada / checkout | `value`, `currency`, `transaction_id` | Sí | Conversiones offline |

## 4. Públicos

| Público | Fuente | Regla | Exclusión | Ventana | Uso |
|---|---|---|---|---|---|
| | | | | | |

## 5. Reportes

| Tablero | Público destinatario | Decisión que apoya | Métricas | Filtros |
|---|---|---|---|---|
| | | | CPL, CPO, CAC | marca, fuente, producto |

## 6. Consentimiento y privacidad

- Herramienta de consentimiento (CMP):
- Datos personales que se envían a plataformas (siempre hasheados):
- Responsable legal o de privacidad:

## 7. Pendientes y decisiones abiertas

-
