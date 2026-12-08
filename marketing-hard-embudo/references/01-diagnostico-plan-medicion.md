# Módulo 1: Diagnóstico y plan de medición (Fase 0)

Objetivo: saber qué existe, qué está roto y qué hay que medir, **antes** de tocar cualquier tag.

## Paso 1. Inventario de activos

Relevar por cada unidad de negocio o marca:

| Activo | Qué relevar |
|---|---|
| Dominios y subdominios | Lista completa, landings propias (`/producto/`), sitios en otras plataformas (Wix, WordPress, Tiendanube, Shopify) |
| Motores externos | Reservas, checkout, formularios de terceros, chat. ¿Corren en iframe o en otro dominio? ¿Emiten eventos al dataLayer? |
| Tag management | ¿Hay GTM? ¿Cuántos contenedores? ¿Quién es administrador? |
| Código pegado en el HTML | Buscar `gtag(`, `fbq(`, `GTM-`, `G-`, `AW-` en el código fuente de cada plantilla |
| Analítica | Propiedades GA4 existentes (y viejas de UA), flujos de datos, eventos clave marcados |
| Publicidad | Cuentas de Google Ads, Business Manager de Meta, cuentas publicitarias, píxeles, conjuntos de datos |
| CRM | Herramienta, cómo entran los leads (formulario, WhatsApp, redes, carga manual), etiquetas y campos existentes, pipelines |
| Reportes | Tableros actuales, conectores, quién los usa y para qué decisión |
| Automatizaciones | Integraciones activas, tokens, quién las mantiene |

**Cómo hacerlo rápido**
- Tag Assistant o la extensión Meta Pixel Helper en cada plantilla del sitio (home, producto, formulario, gracias).
- "Ver código fuente" y buscar los IDs. Cada ID encontrado fuera de GTM es candidato a eliminar.
- En GA4: Administrar → Flujos de datos. En Meta: Administrador de eventos → Conjuntos de datos.
- **Agente de IA con acceso al navegador:** pedirle que recorra el sitio y liste contenedores, IDs, scripts duplicados, eventos que empuja cada página al dataLayer y el flujo de URLs de formularios y motores externos (ver `templates/prompts-agentes-ia.md`). Es muy útil para motores de reservas o checkout, donde los botones no son enlaces y la navegación ocurre en iframes.
- **Agente de IA con acceso al código** (si el sitio es propio): limpieza de código pegado, instalación correcta de GTM en todas las plantillas y creación de páginas de gracias.
- **Asistente nativo de GA4** (si está disponible): revisar configuración de eventos clave y flujos.

**Límites del agente de IA:** puede auditar, leer configuración, redactar expresiones regulares y código. No debe hacer cambios de administración sin supervisión (retención de datos, filtros de flujo, consentimiento, borrado de propiedades): un clic equivocado puede perder datos históricos de forma irreversible.

**Casos especiales del inventario**
- **Contenedores o propiedades de un motor externo** (el proveedor de reservas o checkout carga su propio GTM o GA4): son del proveedor, no interfieren si no comparten ID con los propios. Confirmarlo con el proveedor, documentarlos y no tocarlos.
- **Dominios viejos que redirigen al actual:** el flujo de datos de GA4 debe apuntar al dominio vigente; el viejo se documenta como redirección.
- **Propiedades heredadas sin uso:** identificar cuál está realmente en GTM (comparar el ID de medición) antes de decidir cuál queda.
- **Herramientas de gestión de redes vs. analítica social:** la herramienta para programar y publicar no necesita alimentar el BI. La de analítica social lee las métricas directamente de la API de cada red, sin importar desde dónde se publicó, así que no se pierden datos (solo quedan afuera borradores, historial de edición y registros del equipo).

**Entregable:** inventario técnico por marca, con un "estado" por fila (OK / duplicado / obsoleto / falta).

## Paso 2. Definir el embudo del negocio

Para cada etapa definir: **qué la representa, dónde queda registrada y con qué fecha se cuenta**.

| Etapa | Ejemplo lead-gen / servicios | Ejemplo e-commerce | Registro | Fecha |
|---|---|---|---|---|
| Clic | Clic en anuncio | Clic en anuncio | Google Ads, Meta | Día |
| Visita | `page_view` | `page_view`, `view_item` | GA4, Píxel | Día |
| Intención | `click_whatsapp`, inicio de formulario | `add_to_cart`, `begin_checkout` | GA4, Píxel | Día |
| Consulta / lead | `generate_lead` / `Lead` | — | GA4, Ads, Meta, CRM | `ultimo_contacto` |
| Oportunidad | Deal creado en el CRM | — | CRM | Creación del deal |
| Venta | Deal ganado | `purchase` | CRM / plataforma; conversión offline | `fecha_cierre` |

Preguntas clave para el cliente:
- ¿Qué cuenta como "consulta"? ¿Un formulario, un WhatsApp, una llamada?
- ¿Quién califica la consulta y cuándo pasa a oportunidad?
- ¿Dónde se registra la venta y con qué monto?
- ¿Qué productos o líneas hay que poder filtrar por separado?

## Paso 3. Plan de medición

Completar `templates/plan-de-medicion.md`. Por cada evento: nombre, disparador técnico, parámetros, plataformas de destino, si es conversión principal o secundaria y cómo se valida.

Reglas:
- Usar **eventos estándar** cuando existan (GA4 recomendados: `generate_lead`, `purchase`; Meta: `Lead`, `Contact`, `Purchase`, `Schedule`). Los personalizados solo para lo que no tenga equivalente.
- Una sola conversión **principal** por objetivo de campaña en Google Ads. Las otras van como secundarias para no confundir a la puja automática.
- Parámetros comunes en todos los eventos: `marca`, `producto`, `ubicacion` (o `landing`).

## Paso 4. Convención de nombres

Definirla **antes** de crear nada (ver `templates/convencion-de-nombres.md`):
- Prefijo por unidad: `[abc]` en minúsculas.
- Formato de campaña: `[prefijo] producto año segmento objetivo` → `[abc] crucero 2027 caribe lead`.
- UTMs siempre en minúsculas, con vocabulario cerrado.
- Nombres de tags GTM: `Plataforma - Tipo - Detalle` → `GA4 - Evento - Lead Cruceros`.

## Paso 5. Plan de limpieza

Antes de implementar, listar qué se elimina: código pegado, contenedores duplicados, propiedades viejas, píxeles sin uso, conversiones duplicadas. **Nunca borrar sin antes tener el reemplazo publicado y validado en GTM**; primero se publica lo nuevo y después se quita lo viejo, idealmente el mismo día para minimizar el hueco o la duplicación.

## Paso 6. Pedidos a proveedores

Si el sitio o el motor externo lo modifica un proveedor, juntar **todos** los cambios en un solo pedido, claro y verificable:

```
Asunto: Ajustes técnicos de medición: {{SITIO}}

Hola {{NOMBRE}},
Estamos configurando la medición del sitio. Necesitamos estos cambios:

1. Eliminar del código fuente los scripts de seguimiento pegados manualmente: {{LISTA DE IDs}}.
   Debe quedar solo el contenedor {{GTM_ID}} (fragmento en <head> y <noscript> después de <body>).
2. Crear la página {{URL_GRACIAS}} con el diseño del sitio (encabezado, pie y botón "Volver"), sin indexar.
   El formulario / motor debe redirigir ahí después de un envío exitoso.
3. Mantener sin cambios los nombres de eventos del dataLayer: {{EVENTOS}}.
4. {{OTROS: enlaces reales en botones de redes, atributo data- en botones de WhatsApp, etc.}}

Cuando esté listo, avisanos para validar. ¡Gracias!
```

## Cómo validar la fase

- Cada etapa del embudo tiene evento, plataforma y fecha asignados.
- El cliente aprobó el plan de medición y la convención de nombres.
- Hay un responsable y un acceso de administrador para cada cuenta del inventario.
