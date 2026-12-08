# Módulo 3: Tracking web y privacidad con GTM (Fase 2)

Objetivo: medir visitas y conversiones en todas las plataformas desde **un solo contenedor propio**, sin duplicados y respetando el consentimiento.

## Paso 0. Limpieza previa

1. Instalar el fragmento de GTM (`<head>` + `<noscript>` justo después de `<body>`) en **todas** las plantillas, una sola vez por página.
2. Recrear en GTM todo lo que hoy esté pegado en el HTML (gtag, fbq, scripts de Ads, script del CRM o de analítica social).
3. Publicar GTM, validar, y **recién entonces** borrar el código manual del sitio.
4. Limpiar el contenedor: etiquetas y activadores viejos o redundantes (por ejemplo, "clic en botón de formulario" cuando ya se mide la página de gracias: duplica y cuenta clics sin envío). Ante la duda, pausar antes de borrar.

## Paso 1. Consentimiento (Consent Mode v2)

Opciones:
- **Recomendada:** CMP con plantilla de GTM disparada en **Consent Initialization – All Pages**.
- **Manual:** estado por defecto antes de GTM y actualización al aceptar el banner.

```html
<!-- Antes del fragmento de GTM -->
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('consent', 'default', {
    'ad_storage': 'denied',
    'analytics_storage': 'denied',
    'ad_user_data': 'denied',
    'ad_personalization': 'denied',
    'wait_for_update': 500
  });
</script>
```

```js
// Cuando el usuario acepta en el banner
gtag('consent', 'update', {
  'ad_storage': 'granted',
  'analytics_storage': 'granted',
  'ad_user_data': 'granted',
  'ad_personalization': 'granted'
});
```

El Píxel de Meta no lee Consent Mode: condicionar su disparo al consentimiento (activador con condición sobre la variable de consentimiento, o `fbq('consent', 'revoke')` / `fbq('consent', 'grant')`).

**Validación:** vista previa de GTM, pestaña *Consent*: `denied` en la inicialización y `granted` después de aceptar.

## Paso 2. Variables

| Variable | Tipo | Valor |
|---|---|---|
| `CONST - GA4 ID` | Constante | `{{GA4_ID}}` |
| `CONST - AW ID` | Constante | `{{AW_ID}}` (solo números) |
| `CONST - Pixel ID` | Constante | `{{PIXEL_ID}}` |
| `Event ID` | Plantilla de la galería comunitaria "Unique Event ID" (o JavaScript personalizado) | ID único por evento, compartido por Píxel y CAPI |
| `DLV - ...` | Variable de capa de datos | `value`, `currency`, `transaction_id`, `product_name`, `marca`, `programa` según el dataLayer |
| Integradas | — | Page Path, Page URL, Click URL, Click Element, Click Classes, Click ID |

"Unique Event ID" no es una variable integrada: Variables → Nueva → "Descubrir más tipos en la Galería de plantillas comunitaria" → buscar *Unique Event ID* → añadir. Si se prefiere sin plantilla:

```js
// JavaScript personalizado: ID estable dentro del mismo evento de GTM
function() {
  return 'ev_' + {{Container Version}} + '_' + google_tag_manager[{{Container ID}}].dataLayer.get('gtm.uniqueEventId');
}
```

## Paso 3. Etiquetas base (All Pages)

| Etiqueta | Tipo | ID | Activador |
|---|---|---|---|
| `Google - Tag - GA4` | Etiqueta de Google | `{{GA4_ID}}` (`G-...`) | Initialization – All Pages |
| `Google - Tag - Ads` | Etiqueta de Google | `AW-{{AW_ID}}` (**con** prefijo `AW-`) | Initialization – All Pages |
| `Google Ads - Vinculador de conversiones` | Conversion Linker | — | All Pages |
| `Google Ads - Remarketing` | Remarketing de Google Ads | `{{AW_ID}}` (**solo números**) | All Pages |
| `Meta - Pixel base` | HTML personalizado o plantilla de Meta | `{{PIXEL_ID}}` | All Pages (con consentimiento) |
| `CRM - Script de seguimiento` | HTML personalizado | según el CRM | All Pages (si se usan reglas de página visitada) |
| `Social - Tracker` | HTML personalizado | según la herramienta | All Pages (si aplica) |

- Si GTM avisa "No se encontró ninguna etiqueta de Google en este contenedor" o marca la etiqueta de Ads como "Requiere atención", falta la **Etiqueta de Google con `AW-`**: crearla en All Pages.
- El vinculador de conversiones preserva el `gclid` en cookies propias aunque el navegador bloquee cookies de terceros (Safari/iOS).

```html
<!-- Meta - Pixel base -->
<script>
!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?
n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;
n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;
t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,
document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('init', '{{CONST - Pixel ID}}');
fbq('track', 'PageView');
</script>
```

## Paso 4. Página de gracias

Es la forma más robusta de medir formularios, sobre todo si están embebidos (iframe) o son de un tercero.

- **Página real, no ancla:** `/gracias` o `/gracias.html`, no `#gracias`. Un ancla puede dispararse dos veces o ninguna (recargas, botón atrás) y no aparece como página en GA4.
- Con el diseño del sitio (encabezado y pie), mensaje de confirmación y botón "Volver" o "Seguir navegando".
- `noindex` para que no aparezca en buscadores ni la visite tráfico orgánico.
- Una por producto o línea (`/producto/gracias`), o una sola que reciba el producto por parámetro o dataLayer.
- Opcional: empujar datos al dataLayer al cargarla para enriquecer los eventos:
  ```html
  <script>
    window.dataLayer = window.dataLayer || [];
    dataLayer.push({event: 'lead_confirmado', marca: '{{PREFIJO}}', programa: '{{PRODUCTO}}'});
  </script>
  ```
- En el formulario (CRM u otro): cambiar la acción posterior al envío de "Mostrar mensaje" a **"Redirigir a URL"**.

## Paso 5. Activadores de conversión

### Formularios

| Comportamiento | Activador recomendado |
|---|---|
| Redirige a página de gracias | Vista de página, `Page Path contiene /gracias` |
| Mensaje AJAX sin cambio de URL | Evento personalizado empujado al dataLayer (`form_success`) o visibilidad del mensaje de éxito |
| iframe de terceros | `postMessage` del proveedor, o configurar redirección a página de gracias propia |
| Envío de formulario nativo | "Envío de formulario" con "Comprobar validación" activado |

### WhatsApp, teléfono y correo
- Tipo: Clic – Solo enlaces.
- Condición: `Click URL contiene wa.me` **o** `Click URL contiene api.whatsapp.com` (más robusto que depender de clases CSS). Para llamadas `tel:` y correo `mailto:`.
- Si hay varios botones (vendedores, ubicaciones), sumar condición por `Page Path` o leer un atributo `data-` del botón para el parámetro `ubicacion`.

### Motores externos (reservas, checkout)
- Los botones de estos motores muchas veces **no son enlaces ni botones** (son `div` que disparan un formulario), así que el activador de clic no sirve.
- Pedirle a un agente de IA que mapee el flujo: URLs de cada paso, iframes, y **eventos que el motor empuja al dataLayer** (por ejemplo `search_submit` al buscar tarifas, `form_success` o `purchase` al reservar).
- Crear activadores de **evento personalizado** con el nombre exacto del evento (respetando mayúsculas y guiones bajos) y leer `value`, `currency`, `transaction_id` con variables de capa de datos.
- Si el motor redirige a una página de gracias propia que no existe (error 404), pedir al proveedor que la cree.
- El motor puede cargar su propio contenedor GTM y propiedades: son del proveedor, no se tocan.

## Paso 5b. Traducir los eventos de un motor externo a eventos estándar

Los motores de reservas, checkout o formularios de terceros suelen empujar al dataLayer **eventos con nombres y estructura propios** (por ejemplo `px_context`, `search_submit`, `form_success`, con campos como `value`, `currency`, `transaction_id`, `product_name`, `start_date`). GA4, Google Ads y Meta no los entienden así. GTM actúa como **traductor**: escucha el evento propietario, toma sus datos y los reenvía con el nombre y el formato estándar de cada plataforma.

### 1. Relevar el diccionario del motor
Con un agente de IA (`templates/prompts-agentes-ia.md`, pedido 2) o con la pestaña *Data Layer* de la vista previa de GTM, listar:
- Cada evento que empuja el motor y **cuándo** se dispara (carga, búsqueda, selección, formulario, confirmación, sin disponibilidad).
- Los campos de cada evento y un ejemplo real de valores (fijarse si `value` llega como texto o número y en qué moneda).
- Si algún evento ocurre **dentro de un iframe** (llega al dataLayer del sitio por `postMessage` o no llega).

### 2. Armar la tabla de traducción

| Paso del embudo | Evento del motor (ejemplo) | GA4 (estándar) | Google Ads | Meta |
|---|---|---|---|---|
| Ve disponibilidad / resultados | evento de contexto o resultados | `view_item_list` o `view_item` | — (o secundaria) | `ViewContent` |
| Inicia búsqueda de fechas | `search_submit` | `search` o evento propio `buscar_tarifas` | `[abc] inicio reserva` (secundaria o principal según el plan) | `Search` |
| Selecciona producto | `add_to_cart` | `add_to_cart` | — | `AddToCart` |
| Abre el formulario de datos | `form_view` | `begin_checkout` | — | `InitiateCheckout` |
| Confirma la compra o reserva | `form_success` / evento de compra | `purchase` | `[abc] reserva exitosa` (principal, **valor dinámico**) | `Purchase` |
| Sin disponibilidad | `no_inventory` | evento propio `sin_disponibilidad` | — | — (sirve para públicos o informes) |

Usar los nombres estándar de cada plataforma siempre que exista uno equivalente; los propios, solo para lo que no tenga equivalente.

### 3. Crear las variables de capa de datos
Una por campo que se vaya a reenviar: `DLV - motor - value`, `DLV - motor - currency`, `DLV - motor - transaction_id`, `DLV - motor - product_name`, `DLV - motor - start_date`, etc. (Versión de capa de datos 2.)

Si `value` llega como texto, convertirlo a número con una variable de JavaScript personalizado:
```js
function() {
  var v = {{DLV - motor - value}};
  if (v === undefined || v === null || v === '') return undefined;
  var n = parseFloat(String(v).replace(/[^0-9.,-]/g, '').replace(',', '.'));
  return isNaN(n) ? undefined : n;
}
```
Si `currency` puede venir vacía, usar una variable de búsqueda con un valor por defecto (por ejemplo, la moneda de la cuenta).

### 4. Crear un activador por evento propietario
Tipo **Evento personalizado**, con el nombre **exacto** del evento del motor (`form_success`, `search_submit`). Si el mismo nombre se dispara en contextos distintos, sumar condiciones (por ejemplo `Page Path` o un campo del evento).

### 5. Crear las etiquetas traductoras

**GA4 - Evento - purchase (motor)**
- Nombre del evento: `purchase`
- Parámetros: `transaction_id` = `{{DLV - motor - transaction_id}}`, `value` = `{{JS - motor - value número}}`, `currency` = `{{DLV - motor - currency}}`, `marca` = `{{PREFIJO}}`
- Si se dispone del detalle, `items` con `item_name` = `{{DLV - motor - product_name}}`
- Activador: evento propietario de confirmación
- En GA4: `purchase` como evento clave. Así aparece en los informes de comercio electrónico y se puede importar o usar en Google Ads.

**Google Ads - Conversión - reserva exitosa (motor)**
- ID y etiqueta de la conversión de compra
- **Valor** = `{{JS - motor - value número}}`, **moneda** = `{{DLV - motor - currency}}`, **ID de transacción** = `{{DLV - motor - transaction_id}}` (evita contar dos veces la misma reserva si el evento se repite)
- En Google Ads, la acción configurada con "usar valores distintos para cada conversión" y recuento "Todas".
- Activador: el mismo evento propietario

**Meta - Purchase (motor)**
```html
<script>
  fbq('track', 'Purchase', {
    value: {{JS - motor - value número}},
    currency: '{{DLV - motor - currency}}',
    content_name: '{{DLV - motor - product_name}}',
    marca: '{{PREFIJO}}'
  }, {eventID: '{{DLV - motor - transaction_id}}'});
</script>
```
Usar el ID de transacción como `eventID` permite deduplicar con CAPI si después se envía la misma venta por servidor.

Repetir el patrón para los pasos intermedios (inicio de reserva, selección, formulario) con sus eventos estándar.

### 6. Cuidados
- **Contenedor del proveedor:** si el motor carga su propio GTM, puede enviar sus propios eventos a una propiedad del proveedor. Confirmar que no envía a **nuestros** IDs (si lo hiciera, habría doble conteo) y coordinar con el proveedor qué mide cada contenedor.
- **Eventos dentro de iframes:** si la confirmación ocurre en un iframe y el evento no llega al dataLayer del sitio, usar la página de gracias del motor (pedirla al proveedor si da 404) o pedir que el motor envíe el evento por `postMessage`.
- **Página de gracias + evento:** si existen las dos, elegir **una sola** como disparador de la conversión, para no contar doble.
- **Repeticiones:** si el evento de confirmación se dispara más de una vez (recarga), el ID de transacción en Google Ads y el `eventID` en Meta evitan el doble conteo; en GA4, `transaction_id` también deduplica compras.
- **Nombres del motor:** pedirle al proveedor que no los cambie (incluirlo en el pedido único del módulo 1); un cambio de nombre rompe la traducción sin aviso.

### Cómo validar
1. Vista previa de GTM: recorrer el motor hasta la confirmación (con una reserva de prueba acordada con el proveedor, o con el modo de prueba si existe).
2. En cada paso, el evento propietario aparece en *Data Layer* y dispara las etiquetas traductoras **una vez**, con las variables completas (`value` numérico, `currency`, `transaction_id`).
3. GA4 DebugView: llega `purchase` con valor y moneda; a las 24–48 h aparece en informes de comercio electrónico.
4. Meta Probar eventos: llega `Purchase` con valor.
5. Google Ads: la conversión registra el valor (recordar que solo se atribuye si hubo clic en un anuncio).

## Paso 6. Etiquetas de eventos

Una etiqueta por plataforma y por evento del plan. Ejemplo para "lead" de un producto:

**GA4 - Evento - Lead {{Producto}}**
- Tipo: Evento de GA4, nombre `generate_lead`
- Parámetros: `marca: {{PREFIJO}}`, `producto: {{producto}}`, `landing: {{landing}}`
- Activador: Gracias {{Producto}}
- En GA4: marcar `generate_lead` como evento clave y registrar `marca`, `producto`, `landing` como **dimensiones personalizadas** de evento (si no, no aparecen en informes).

**Google Ads - Conversión - Lead {{Producto}}**
- Tipo: Seguimiento de conversiones de Google Ads; ID de conversión `{{CONST - AW ID}}` (solo números); etiqueta `{{AW_LABEL}}`
- Conversiones avanzadas: activar con email y teléfono del formulario (desde variables de dataLayer o selectores CSS)
- Activador: Gracias {{Producto}}

**Meta - Lead {{Producto}}**
```html
<script>
  fbq('track', 'Lead', {
    content_name: '{{producto}}',
    content_category: '{{PREFIJO}}',
    marca: '{{PREFIJO}}'
  }, {eventID: '{{Event ID}}'});
</script>
```

**Meta - Contacto WhatsApp**
```html
<script>
  fbq('track', 'Contact', {content_name: 'whatsapp', marca: '{{PREFIJO}}'},
      {eventID: '{{Event ID}}'});
</script>
```

Reglas para Meta:
- Eventos estándar con `fbq('track', ...)`; personalizados **solo** con `fbq('trackCustom', 'nombre_evento', {...})`. Un `fbq('track', 'Nombre Inventado')` genera eventos con error de formato.
- Marca o producto van como parámetros personalizados, **nunca** en `value` (es monetario) ni `currency`.
- En el Administrador de eventos, "Lead" aparece como **"Cliente potencial"**.
- Para separar marcas en una cuenta compartida, crear **conversiones personalizadas**: evento Cliente potencial + regla por parámetro (`marca` es igual a `{{PREFIJO}}`) o por URL (`contiene /producto/`). Nombre: `[abc] lead web`.

## Paso 7. API de Conversiones (CAPI) de Meta

Opciones, de menor a mayor esfuerzo:
1. **Integración nativa** de la plataforma del sitio, la tienda o el CRM (si existe).
2. **Configuración sin código de Meta** (Gateway de API de Conversiones o integraciones del Administrador de eventos).
3. **Plantilla comunitaria de GTM web** para CAPI (las hay de proveedores especializados en tracking del lado del servidor). GTM muestra una advertencia de permisos por ser de terceros: es normal. Configuración:
   - Pixel ID y Access Token (el token, idealmente, desde una variable o configuración protegida; quien tenga acceso al contenedor podrá verlo).
   - Event Name: `Lead` (o el que corresponda).
   - **Manual Event ID:** activado, con `{{Event ID}}` (el mismo que usa la etiqueta del Píxel).
   - Parámetros: identificar la marca en `content_name` o en parámetros personalizados; **`value` vacío** si no hay monto.
   - Opciones avanzadas: **desmarcar** "Send browser event", "Initialize Pixel" e "Inject Base Code" si el Píxel del navegador ya está en otra etiqueta; dejar solo "Send server event".
   - Activador: el mismo del Píxel (página de gracias).
4. **GTM del lado del servidor** con la plantilla oficial de CAPI (más robusto, requiere servidor).
5. **Desde la plataforma de automatización** cuando la conversión ocurre en el CRM (venta offline): `POST https://graph.facebook.com/{{VERSION}}/{{PIXEL_ID}}/events` con `event_name`, `event_time`, `action_source`, `event_id` y `user_data` hasheado.

Validar en Administrador de eventos → **Probar eventos**: el evento llega por navegador y servidor y figura deduplicado. Revisar la calidad de coincidencia.

## Paso 8. UTMs

- `utm_source`: `google`, `facebook`, `instagram`, `email`, `whatsapp`
- `utm_medium`: `cpc`, `paid_social`, `email`, `social`, `referral`
- `utm_campaign`: igual al nombre de la campaña, en minúsculas: `[abc] crucero 2027 caribe lead`
- `utm_content`: anuncio o pieza

Google Ads: etiquetado automático (gclid) activado. Meta: parámetros dinámicos de URL (`{{campaign.name}}`, `{{ad.name}}`).

Si el CRM debe guardar el origen, capturar UTMs y gclid/fbclid en campos ocultos del formulario.

## Paso 9. Validación antes de publicar

1. GTM → **Vista previa**: recorrer home → producto → formulario → gracias → clic WhatsApp. Cada etiqueta dispara **una vez** y en el momento correcto. En la página de gracias revisar la pestaña *Data Layer*.
2. GA4 → Administrar → **DebugView**: llegan los eventos con sus parámetros (con la vista previa abierta).
3. Meta → **Probar eventos**: `PageView`, `Lead` / Cliente potencial, `Contact`; si hay CAPI, deduplicados.
4. Google Ads → estado y "Última detección" de cada conversión (ver módulo 2: sin clics en anuncios no pasa a activa).
5. Código fuente: no queda ningún ID fuera de GTM.
6. **Enviar → Publicar** con nombre y descripción de versión (qué cambió y por qué). Sin publicar, nada de lo configurado existe en el sitio.
7. Volver a revisar a los pocos días: eventos duplicados (por ejemplo, restos de pruebas viejas con nombres parecidos) y conversiones que no registran.

## Errores frecuentes

- Doble conteo por código manual + GTM, o el mismo contenedor cargado varias veces.
- Formularios AJAX o en iframe sin activador válido: el lead nunca se mide.
- Enlaces de redes o botones con `href="#"`: el clic no se puede medir por URL.
- Banner de cookies "cosmético" sin Consent Mode: se pierde la conversión modelada.
- Parámetros de GA4 no registrados como dimensiones personalizadas.
- `AW-` en el campo de ID de una etiqueta de conversión o remarketing (va solo el número), o falta de la Etiqueta de Google con `AW-`.
- Texto en el campo `value` de Meta.
