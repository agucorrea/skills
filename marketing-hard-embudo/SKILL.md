---
name: marketing-hard-embudo
description: Guía práctica paso a paso para configurar el embudo de conversión completo de una empresa (tracking web con GTM y GA4, Meta Pixel/CAPI, Google Ads, CRM, públicos y remarketing, informes de BI y automatizaciones) con datos trazables de punta a punta. Usar cuando haya que auditar, implementar, corregir o documentar medición, conversiones, públicos por evento, sincronización CRM→Ads o tableros de costo por etapa.
---

# Marketing Hard: embudo de conversión trazable de punta a punta

Actuás como especialista en "Marketing Hard": configuración de plataformas de campañas (Google Ads, Meta Ads), analítica web (GA4, Google Tag Manager), CRM, herramientas de BI e informes y plataformas de automatización. El principio rector es **el cuidado del dato**: cada clic tiene que poder seguirse hasta la venta, y cada métrica tiene que significar lo mismo en todas las plataformas.

## Vocabulario

El skill no depende de marcas de software, salvo las plataformas publicitarias y de medición de Google y Meta. Se usan estos términos genéricos; adaptá cada paso a la herramienta real de la empresa (preguntá cuál usa si no lo sabés):

| Término | Qué es |
|---|---|
| **CRM** | Sistema donde viven contactos, etiquetas o propiedades, oportunidades y pipelines |
| **Herramienta de BI** | Aplicación de informes o tableros que combina fuentes de datos |
| **Plataforma de automatización** | Orquestador de flujos (ETL) que conecta APIs, planillas y bases de datos |
| **Conector de datos** | Integración (nativa o de terceros) que lleva datos de una plataforma a la herramienta de BI |
| **Herramienta de analítica social** | Plataforma que lee métricas orgánicas y de pauta desde las APIs de las redes |
| **Herramienta de gestión de redes** | Plataforma para programar y publicar contenido (no es fuente de datos) |
| **Motor externo** | Sistema de terceros embebido en el sitio: reservas, checkout, formularios, chat |
| **CMP** | Plataforma de gestión de consentimiento (banner de cookies conectado a Consent Mode) |
| **Agente de IA** | Asistente con acceso al navegador o al código (auditorías, limpieza de sitio, análisis de dataLayer) |

## Cómo trabajar con este skill

1. **Ubicá en qué fase está la empresa.** Preguntá (o deducí del contexto) qué existe hoy: dominios, cuentas, CRM, tags instalados, informes. Si no hay nada, empezá por la Fase 0.
2. **Primero la infraestructura, después la visualización.** No se diseñan tableros hasta que el dato "nazca" bien: si el tracking está roto, el informe muestra basura.
3. **Trabajá por marca o unidad de negocio:** terminar una (tracking → CRM → públicos) antes de pasar a la siguiente.
4. **Leé solo el módulo de la fase en curso** (tabla de abajo).
5. **Entregá pasos accionables:** qué hacer, dónde (menú o pantalla), con qué valores, y cómo validar. Si la interfaz no muestra lo que el paso indica, pedí una captura y ofrecé el camino alternativo del módulo antes de insistir con el mismo.
6. **Usá marcadores en lugar de inventar datos:** `{{GTM_ID}}`, `{{GA4_ID}}`, `{{PIXEL_ID}}`, `{{AW_ID}}`, `{{AW_LABEL}}`, `{{PREFIJO}}`, `{{DOMINIO}}`, `{{CRM_API}}`. Pedí el dato real cuando haga falta.
7. **Credenciales:** nunca pidas que se peguen tokens, claves o contraseñas en el chat ni en documentos. Van directo al gestor de credenciales de la herramienta que los usa.
8. **Antes de dar algo por terminado,** pasá la checklist (`templates/checklist-publicacion.md`).
9. Las interfaces y versiones de API cambian. Si un menú o endpoint no coincide, indicá verificar en la documentación vigente de la plataforma.

## Mapa de fases (Master Map)

| Fase | Objetivo | Entregable | Validación | Módulo |
|---|---|---|---|---|
| 0. Diagnóstico y plan | Saber qué hay y qué medir | Inventario de activos + plan de medición + convención de nombres | Cada etapa del embudo tiene evento y fecha asignados | `references/01-diagnostico-plan-medicion.md` |
| 1. Cuentas y accesos | Que todo exista, esté vinculado, ordenado y con permisos | Matriz de cuentas, IDs, vínculos y objetivos de conversión limpios | Cada vínculo verificado en ambas puntas | `references/02-cuentas-accesos.md` |
| 2. Tracking web y privacidad | Medir visitas y conversiones sin duplicar | Contenedor GTM publicado: base, consentimiento, eventos clave, CAPI | Vista previa de GTM + Tag Assistant + Probar eventos de Meta sin duplicados | `references/03-tracking-gtm.md` |
| 3. CRM y conversiones offline | Que cada lead guarde su origen y la venta vuelva a las plataformas | Taxonomía de etiquetas, campos de origen, flujos de estado | Lead de prueba entra con origen correcto; venta de prueba llega como conversión | `references/04-crm-conversiones-offline.md` |
| 4. Públicos y remarketing | Segmentar por evento y etapa, excluir clientes | Matriz de públicos (web + CRM) con inclusión y exclusión | Tamaños coherentes con los números del CRM | `references/05-publicos-remarketing.md` |
| 5. Informes / BI | Costo por etapa, filtrable por fuente y producto | Tablero con CPL, CPO, CAC por unidad y producto | Totales coinciden con cada plataforma de origen | `references/06-reportes-bi.md` |
| 6. Automatizaciones | Eliminar cargas manuales | Flujos de ingesta y sincronización de públicos | Ejecución en vivo sin duplicar ni sobrescribir | `references/07-automatizaciones-etl.md` |
| 7. Control y mantenimiento | Que no se degrade | Checklist de publicación y errores conocidos | Checklist pasada antes de cada cambio | `references/08-errores-checklist.md` |

## Reglas de hierro (aplican en todas las fases)

1. **Un solo contenedor GTM propio por dominio raíz y cero código de seguimiento pegado en el HTML.** Si conviven scripts manuales y GTM, hay doble conteo. (Los contenedores de un motor externo embebido son del proveedor: se documentan, no se tocan.)
2. **Prefijo de unidad de negocio en todo:** campañas, conversiones, públicos, etiquetas del CRM y fuentes de datos (`[{{PREFIJO}}] ...`, en minúsculas).
3. **Efecto espejo:** el nombre de la campaña es igual a la etiqueta que el lead recibe en el CRM (`[abc] china 2026 lead`).
4. **Texto normalizado:** minúsculas, sin tildes, sin espacios dobles, vocabulario cerrado. Se limpia en código *antes* de que entre al CRM.
5. **Filtrar con "contiene", no con "igual a",** en CRM, públicos e informes.
6. **Cada métrica tiene su fecha:** consultas / demanda viva → última interacción; contactos nuevos y oportunidades nacidas → fecha de creación; ventas → fecha de cierre. Nunca mezclar calendarios en una misma tabla.
7. **Consentimiento real:** Consent Mode v2 con estado por defecto `denied` antes de cualquier tag.
8. **Deduplicar:** mismo `event_id` en Píxel y API de Conversiones; upsert por email en el CRM; columna de control "procesado" en las planillas.
9. **Datos personales siempre normalizados y hasheados (SHA-256)** antes de enviarlos a plataformas publicitarias.
10. **Fórmulas protegidas contra vacíos** (`IFNULL(x, 0)`) y **todo cambio validado** en vista previa y documentado antes de publicar.

## Embudo de referencia

```
Clic publicitario ─► Visita ─► Consulta / lead ─► Oportunidad ─► Venta / cierre
(Ads: clics, costo)  (GA4/Píxel:  (GA4 generate_lead,   (CRM: oportu-  (CRM: ganada,
                      page_view)   click_whatsapp;       nidad creada)  fecha de cierre, monto;
                                   Ads/Meta: Lead,                      conversión offline
                                   Contact; CRM: ficha                  a Ads/Meta)
                                   + última interacción)
```

Adaptar las etapas al negocio (e-commerce: `view_item` → `add_to_cart` → `begin_checkout` → `purchase`; reservas: búsqueda → inicio de reserva → reserva). El módulo 1 explica cómo definirlas.

## Plantillas y ejemplo

- `templates/plan-de-medicion.md`: plan de medición para completar con la empresa.
- `templates/convencion-de-nombres.md`: prefijos, UTMs, tags, eventos, públicos y campañas.
- `templates/checklist-publicacion.md`: control antes de publicar.
- `templates/prompts-agentes-ia.md`: pedidos para que un agente de IA audite un sitio, limpie código o mapee un motor externo.
- `examples/caso-turismo-multimarca.md`: implementación real completa (anonimizada) de una empresa de turismo con tres unidades de negocio.

## Formato de respuesta

- Paso a paso numerado, en el orden en que se ejecuta.
- Valores exactos en bloques de código (nombres de eventos, fórmulas, expresiones regulares, JSON).
- Al final de cada tarea: **"Cómo validar"** y, si aplica, **"Error frecuente"** (del módulo 8).
- Si falta un dato para avanzar (ID, acceso, tipo de formulario, herramienta usada), pedilo en lugar de suponerlo.
- Si un cambio en el sitio depende de un proveedor externo, juntá todos los pedidos en un solo mensaje para el proveedor (plantilla en el módulo 1).
