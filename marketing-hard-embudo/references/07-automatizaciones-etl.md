# Módulo 7: Automatizaciones y ETL (Fase 6)

Objetivo: eliminar cargas manuales entre planillas, CRM, plataformas publicitarias y BI, sin duplicar ni sobrescribir datos.

Los pasos usan conceptos comunes a cualquier plataforma de automatización: disparador programado, lectura y escritura de planillas, nodo o paso de código (JavaScript), petición HTTP, iteración y reintentos. Los nombres de opciones entre comillas son orientativos: buscá su equivalente en la herramienta que use la empresa.

## Principios de diseño

1. **Una columna o campo de control** marca qué ya se procesó (`Estado = Procesado`). El flujo solo toma lo pendiente.
2. **Actualizar siempre por identificador único** (`row_number`, ID de contacto, email), nunca por la columna que se está modificando.
3. **Upsert** en el CRM (crear o actualizar por email), nunca solo "crear".
4. **Normalizar antes de cargar:** minúsculas, sin tildes, `trim()`, teléfonos solo dígitos.
5. **Pedir solo lo necesario a las APIs:** consultar segmentos o filtros específicos, no descargar toda la base.
6. **Paginación + pausas + reintentos:** `page_size` acotado (por ejemplo 100), pausa entre páginas (por ejemplo 300 ms), reintentos automáticos ("reintentar si falla") activados en pasos HTTP y de planillas.
7. **Credenciales en el gestor de credenciales** del orquestador, nunca escritas en nodos de código.
8. **Probar con un solo registro** antes de activar el flujo programado.

## Flujo 1: Planilla → CRM (ingesta de inscriptos, clientes o pedidos)

```
[Disparador programado] → [Planilla: leer panel de control] → [Code: filtrar pendientes + normalizar + extraer ID de planilla]
  → [Planilla: leer filas de la planilla destino] → [Code: mapear contacto] → [HTTP: upsert en CRM]
  → [Planilla: marcar fila del panel como "Procesado"]
```

Paso a paso:
1. **Disparador:** programado (por ejemplo, cada 15 minutos o cada hora).
2. **Panel de control:** planilla con una fila por lote (nombre del lote o viaje = etiqueta principal, URL de la planilla de datos, unidad de negocio, `Estado`, `row_number`).
3. **Code – pendientes y normalización:**
   ```js
   const normalizar = s => (s || '').toString().normalize('NFD')
     .replace(/[̀-ͯ]/g, '').toLowerCase().replace(/\s+/g, ' ').trim();

   return $input.all()
     .filter(i => i.json['Estado'] !== 'Procesado')
     .map(i => {
       const url = i.json['URL Planilla'] || '';
       const m = url.match(/\/spreadsheets\/d\/([a-zA-Z0-9-_]+)/);
       return { json: {
         ...i.json,
         etiqueta: normalizar(`[${i.json['Unidad']}] ${i.json['Nombre del lote']}`),
         target_spreadsheet_id: m ? m[1] : null
       }};
     });
   ```
   Validar que la URL sea de una planilla (`/spreadsheets/d/`), no de un formulario (`/forms/d/`).
4. **Planilla – leer datos:** ID del documento como expresión dinámica (`target_spreadsheet_id`); la pestaña **seleccionada explícitamente** o fijada por expresión (si queda como sugerencia en gris, algunas herramientas la toman como vacía y frenan el flujo).
5. **Code – mapeo:** email `trim().toLowerCase()`, teléfono `replace(/[^0-9]/g, '')`, estado en el valor que espera la API (`customer`), etiquetas normalizadas, campos personalizados como array `field/value`.
6. **HTTP – upsert en el CRM** (ver módulo 4).
7. **Planilla – actualizar panel:**
   - Columna para buscar la fila: `row_number` (nunca la columna que se está escribiendo).
   - Valores a actualizar: **solo** `Estado = Procesado` (quitar del paso cualquier otro campo; si no, sobrescribe con vacíos).
   - Opción "ejecutar una sola vez" activada si el paso viene después de procesar N registros de un mismo lote (para marcar la fila una sola vez). **Desactivada** si el paso itera sobre varios lotes que cada uno debe marcarse.

## Flujo 2: CRM → públicos de Meta (sincronización de audiencias)

```
[Disparador programado] → [Matriz de públicos (datos fijos o Code)] → [Code: paginar segmento + filtrar + normalizar + SHA-256]
  → [HTTP: POST a la audiencia de Meta]
```

1. **Disparador:** semanal o quincenal.
2. **Matriz de públicos:** un ítem por público:
   ```json
   [
     {"nombre": "[abc] clientes",         "segment_id": "{{SEG_1}}", "meta_audience_id": "{{AUD_1}}"},
     {"nombre": "[abc] consultas vivas",  "segment_id": "{{SEG_2}}", "meta_audience_id": "{{AUD_2}}"}
   ]
   ```
3. **Code (ejecutar una vez por cada ítem):** pagina el segmento, filtra por fecha si es un público de demanda viva y hashea.
   ```js
   const crypto = require('crypto');
   const sha = v => crypto.createHash('sha256').update(v).digest('hex');
   const MODO_MANUAL = false;       // true = carga histórica completa del segmento
   const DIAS = 30;
   const { segment_id, meta_audience_id } = $json;
   const desde = Date.now() - DIAS * 864e5;

   let page = 1, filas = [];
   while (true) {
     const r = await this.helpers.httpRequest({   // helper HTTP de la plataforma; adaptar
       method: 'GET',
       url: `{{CRM_API}}/contacts/?segment=${segment_id}&page_size=100&page=${page}`,
       headers: { Authorization: `{{AUTH_CRM}}` },   // desde el gestor de credenciales
       json: true
     });
     for (const c of r.results || []) {
       const fecha = new Date(c.last_contact || c.modified || 0).getTime();
       if (!MODO_MANUAL && fecha < desde) continue;
       const email = (c.emails?.[0]?.email || '').trim().toLowerCase();
       const tel = (c.phones?.[0]?.phone || '').replace(/[^0-9]/g, '');
       if (!email && !tel) continue;
       filas.push([email ? sha(email) : '', tel ? sha(tel) : '']);   // vacío como "", nunca null
     }
     if (!r.next) break;
     page++;
     await new Promise(res => setTimeout(res, 300));
   }
   return { json: { meta_audience_id, total: filas.length,
     payload: { schema: ['EMAIL', 'PHONE'], data: filas } } };
   ```
   Ajustar los nombres de campos (`emails`, `phones`, `last_contact`) a la respuesta real del CRM; verificar con una petición de prueba. El parámetro de filtro del segmento debe devolver solo el segmento: si devuelve toda la base, el parámetro es incorrecto.
4. **HTTP – Meta:**
   - `POST https://graph.facebook.com/{{VERSION}}/{{ $json.meta_audience_id }}/users`
   - Header: `Authorization: Bearer {{TOKEN_USUARIO_SISTEMA}}` (desde credenciales)
   - Body: `{ "payload": {{ JSON.stringify($json.payload) }} }`
   - Lotes de hasta 10.000 filas por petición. Para reemplazar el contenido completo del público en lugar de agregar, usar el endpoint de reemplazo (`/usersreplace`) según la documentación vigente.
   - **Propagar `meta_audience_id` en la salida del nodo Code:** si no, llega vacío al HTTP y Meta responde que el objeto no existe.

Equivalente en Google Ads: Customer Match por API de Google Ads o planilla programada.

## Flujo 3 (opcional): Conversiones offline a Meta / Google

Disparador: oportunidad ganada en el CRM (webhook) → normalizar y hashear email/teléfono → `POST /{{PIXEL_ID}}/events` (Meta CAPI) con `event_name: "Purchase"`, `action_source: "system_generated"`, `value`, `currency`, `event_id` = ID de la oportunidad. Para Google Ads, subida de conversiones por `gclid` o por datos de usuario hasheados.

## Flujo 4 (opcional): Auditoría de calidad comercial con IA

Extraer las conversaciones o notas del CRM, pasarlas por un nodo LLM con criterios definidos (tiempo de primera respuesta, calidad de atención, seguimiento) y devolver un semáforo (verde/amarillo/rojo) más un puntaje que se escribe en una planilla o tabla leída por el tablero. Cuidar la privacidad: no enviar datos sensibles que no hagan falta.

## Flujo 5 (opcional): BI sin conectores pagos

Extraer datos de una API (CRM, Meta Ads) a una planilla o base de datos con una ejecución diaria, para que el BI los lea con conector nativo.

## Errores frecuentes en plataformas de automatización

| Síntoma | Causa | Solución |
|---|---|---|
| `Parameter "Sheet" is required` | Pestaña en estado de sugerencia (gris) | Seleccionarla activamente o fijarla por expresión |
| El número de fila llega como `"=2"` | Se escribió `=` delante de `{{ }}` con el modo expresión activo | Quitar el `=` |
| La actualización de fila no cambia nada | La columna de búsqueda es la misma que se escribe | Usar `row_number` |
| Se borran datos de la planilla | Campos vacíos en los valores a actualizar | Dejar solo la columna a modificar |
| Solo se procesa el primer lote | "Ejecutar una sola vez" activado dentro de una iteración | Desactivarlo |
| Error 500, timeouts | Descarga masiva sin paginación o bucles autorreferenciales | Consultar segmentos, paginar, pausas, reintentos |
| 503 intermitente de Google | Cortes temporales de la API | Reintentos automáticos |
| Meta 400 / "does not exist" | ID vacío, token con salto de línea o activos sin asignar | Propagar el ID, limpiar el token, asignar activos al usuario del sistema |
| Meta rechaza el JSON | Valores `null` en `data` | Enviar `""` |
| `invalid syntax` en expresiones | Operadores modernos (por ejemplo `?.`) en campos de expresión | Mover la lógica a un nodo Code |
