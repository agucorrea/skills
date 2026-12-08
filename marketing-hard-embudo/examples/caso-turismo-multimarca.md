# Caso real (anonimizado): empresa de turismo multimarca

Referencia del nivel de detalle esperado. Los IDs, dominios, herramientas y nombres de socios fueron reemplazados.

## Contexto

Una empresa institucional con tres unidades comerciales, cada una con sitio, redes y pipeline propios, que comparten **una cuenta de Google Ads y una cuenta publicitaria de Meta**:

| Unidad | Prefijo | Sitio | Embudo | CRM |
|---|---|---|---|---|
| Turismo técnico (viajes grupales de capacitación) | `[tec]` | Sitio propio (código editable) | Lead → oportunidad → pasajero | CRM compartido |
| Turismo vacacional (con landing de cruceros) | `[vac]` | Sitio en migración + landing `/cruceros/` | Lead → oportunidad → pasajero | CRM compartido |
| Complejo de cabañas | `[hot]` | Sitio mantenido por un proveedor + motor de reservas externo | Búsqueda de tarifas → reserva | Sistema del motor de reservas |

Otras piezas: herramienta de gestión de redes (para publicar), herramienta de analítica social (fuente de datos de redes y de Meta Ads para el BI), plataforma de automatización y herramienta de BI.

Orden de trabajo: infraestructura antes que visualización, una unidad por vez (`[tec]` completa, después `[hot]`, después `[vac]`).

## Fase 1: auditoría (con agente de IA)

- `[tec]`: el contenedor GTM aparecía varias veces en el HTML; formularios del CRM embebidos que mostraban un mensaje sin cambiar de URL (Google Ads no tomaba el evento); eventos de prueba duplicados (`form_submitted` y `Form submitted`); eventos de Meta con nombres inventados y error de formato.
- `[hot]`: dos contenedores GTM (uno propio y otro del motor de reservas, que es del proveedor y no se toca), tres propiedades de analítica (una vigente, una vieja asociada al dominio anterior que redirige y una de Universal Analytics), botón "Ver tarifas" que era un `div` que disparaba un formulario, y la página de gracias del motor daba 404.
- CRM: más de 500 etiquetas con mayúsculas, tildes, IDs de anuncios y URLs.

Entregables: inventario por unidad, convención de prefijos, plan de limpieza y un pedido único para el proveedor del sitio `[hot]`.

## Fase 2: cuentas y objetivos

- Google Ads: objetivos automáticos (vistas de YouTube, participación, obtener indicaciones, vistas de página) pasados a **secundarios**; recién se pudo después de crear las nuevas principales.
- Conversiones creadas por el camino manual (el asistente no ofrecía "sitio web"): `[tec] lead web` (formulario, recuento "una"), `[hot] clic whatsapp` (contacto, "una"), `[hot] inicio reserva` (reservar cita, "una"), `[hot] reserva exitosa` (compra, valor de referencia, "todas").
- Públicos viejos de marcas inactivas: se conservaron como históricos.
- Meta: un píxel por unidad, conversiones personalizadas por parámetro `marca` para separar los leads en la cuenta compartida, token de CAPI con permiso sobre los píxeles de todas las unidades.
- Analítica social: una "marca" por unidad, con sus redes, su cuenta publicitaria y su GA4; script de seguimiento instalado vía GTM.

## Fase 3: tracking

**`[tec]`**
- Limpieza de código con un agente sobre el repositorio del sitio; GTM una sola vez por página.
- Formularios del CRM cambiados a "redirigir a URL" → página de gracias real con diseño del sitio y botón "Volver" (no `#gracias`), con push al dataLayer de `marca` y `programa`.
- Borrados los activadores viejos de "clic en formulario" y "clic en descargar itinerario".
- Capa base: Etiqueta de Google (GA4), Etiqueta de Google con `AW-` (sin ella GTM marcaba "Requiere atención"), vinculador de conversiones, remarketing de Google Ads (ID solo número), Píxel base, script del CRM, tracker de analítica social.
- En la página de gracias: conversión de Google Ads, `generate_lead`, `Lead` del Píxel con `eventID` y CAPI por plantilla comunitaria con el mismo Event ID (solo "send server event").
- La conversión de Ads siguió "inactiva" con la etiqueta funcionando: no había campañas activas.

**`[hot]`**
- Activadores de **evento personalizado** sobre el dataLayer del motor: `search_submit` (inicio de reserva) y `form_success` (reserva exitosa); WhatsApp por `Click URL contiene wa.me`.
- **Traducción en GTM:** los eventos propios del motor (contexto, búsqueda, confirmación, con campos de valor, moneda, ID de transacción y producto) se leen con variables de capa de datos y se reenvían como eventos estándar: `purchase` en GA4 con `value`/`currency`/`transaction_id`, conversión de compra en Google Ads con valor dinámico e ID de transacción, y `Purchase` en Meta. Así Google Ads y Meta pueden optimizar por reservas reales.
- Pedido al proveedor: crear la página de gracias del motor y mantener los nombres de eventos.

**`[vac]` / cruceros**
- Landing en el contenedor de `[vac]`, separada por `Page Path contiene /cruceros/`; formulario con redirección a `/cruceros/gracias.html`; `generate_lead` y `click_whatsapp` con parámetros `marca`, `producto`, `landing`/`ubicacion`; conversión personalizada `[vac] cruceros lead` en Meta.
- Descartado: scripts manuales en el `<head>` (doble conteo y errores 503).

## Fase 4: CRM

- Hoja de ruta en planilla para varias personas: etiqueta actual → acción (fusionar, eliminar, manual, automatización) → etiqueta destino; y una pestaña de etiquetas nuevas.
- Taxonomía final (de 500+ a unas 40): `[tec] lead`, `[tec] pasajero`, `[tec] {{viaje}} {{año}} lead`, `[tec] {{viaje}} {{año}} pasajero`, `[tec] web`, `[tec] whatsapp`, `[tec] meta ads`, genéricas `meta ads` / `whatsapp` para orígenes sin marca identificable, y se mantuvieron los grupos de zonas y agentes.
- "Consulta" se reemplazó por "lead"; el año en cada viaje para saber antigüedad y repetición.
- IDs de anuncios ambiguos resueltos con segmentos cruzados y acción masiva.
- Integración con Meta Lead Ads etiquetando por nombre de campaña; campañas nombradas igual que la etiqueta (`[tec] china 2026 lead`).
- El CRM no permitía disparadores con "contiene": un disparador por etiqueta vieja hacia la misma acción.
- Workflows: entrada → `lead`; oportunidad ganada → `pasajero` y quita `lead`; borrado de etiquetas de URL.
- Descartado: enviar `status: "cliente"` por API (quedaba como lead frío); se usa el valor en inglés.

## Fase 5: automatizaciones

1. **Planillas de inscriptos → CRM:** panel de control con una fila por viaje → lectura dinámica de cada planilla → mapeo (email y teléfono normalizados, documentos, `status: customer`) → upsert por email → marca `Procesado` por `row_number`.
2. **Sincronización de 5 públicos CRM → Meta:** matriz `segment_id` ↔ `meta_audience_id` (pasajeros y leads de `[tec]` y `[vac]`, y un público de convenios corporativos) → paginación del segmento → filtro de 30 días por última interacción en los de leads → SHA-256 → `POST /{audience_id}/users`. Cada 15 días; modo manual para la carga histórica.
- Descartados: lógica de paginación en campos de expresión (errores de sintaxis) y un parámetro de segmento equivocado que devolvía la base completa.

## Fase 6: públicos

- Meta: los 5 públicos de CRM sincronizados, más públicos web por URL.
- Google Ads: visitantes de `/cruceros/` en 30 días, excluyendo `/cruceros/gracias.html`.
- Pasajeros usados como exclusión en prospección y como semilla de similares.

## Fase 7: BI

- Fuentes: Google Ads y GA4 nativos, Meta Ads y redes vía la herramienta de analítica social, CRM (contactos y oportunidades), planillas.
- Combinaciones: plataformas publicitarias unidas por fecha (combinación externa completa); contactos con fecha = última interacción; oportunidades con fecha de creación o de cierre.
- Vista de cruceros: combinación duplicada con filtros internos por "contiene crucero" en cada tabla. Descartado: filtro de página global (rompía inversión y oportunidades).
- Atribución por convenio corporativo: tabla histórica de contactos sin fecha, unida por ID, y clasificación en cascada con expresiones regulares y límites de palabra.
- Métricas: CPC, CPL, CPO, CAC con `IFNULL` y denominador seguro; campañas compartidas entre unidades con división 50/50.
- Redes: Reels sumados explícitamente, historias deduplicadas con clave compuesta, tasa de abandono de historias con colores invertidos.

## Lecciones que se volvieron reglas

Infraestructura antes que tableros · contenedor único sin código manual · página de gracias real · prefijos y efecto espejo · normalización en código · filtrar con "contiene" · cada métrica con su fecha · uniones por dimensión o ID · `IFNULL` siempre · upsert y columna de control · hash SHA-256 · tokens solo en gestores de credenciales · validar antes de publicar.
