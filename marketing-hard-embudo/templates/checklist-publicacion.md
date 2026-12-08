# Checklist antes de publicar

## Tags (GTM)
- [ ] No hay código de seguimiento pegado en el HTML de las páginas afectadas
- [ ] Consentimiento: `denied` por defecto en Consent Initialization; `granted` al aceptar
- [ ] Cada etiqueta dispara **una sola vez** y en el momento correcto (Preview)
- [ ] Parámetros con valores correctos (`marca`, `producto`, `ubicacion`); nada de texto en `value`
- [ ] Mismo `event_id` en Píxel y CAPI (si aplica)
- [ ] GA4 DebugView recibe el evento; parámetros registrados como dimensiones personalizadas
- [ ] Meta Probar eventos recibe el evento (y deduplicado si hay CAPI)
- [ ] Conversión de Google Ads creada con categoría y conteo correctos
- [ ] Nombres según convención; versión publicada con descripción

## Públicos
- [ ] Regla con "contiene" y ventana definida
- [ ] Exclusiones configuradas (convertidos / clientes)
- [ ] Datos de CRM normalizados y hasheados
- [ ] Tamaño coherente con el CRM o la web
- [ ] Campañas de prospección excluyen clientes

## Tablero
- [ ] Fechas en Período, no en Dimensiones; cada tabla con su fecha correcta
- [ ] Uniones por dimensión o ID, nunca por métricas
- [ ] Dimensión de campaña incluida en cada tabla que se filtra
- [ ] `IFNULL` en sumas y denominador seguro en divisiones
- [ ] Totales cruzados con cada plataforma de origen para un mes cerrado
- [ ] Al cambiar cada filtro, todas las tarjetas responden

## Automatización
- [ ] Probado con un solo registro
- [ ] Filtra solo pendientes; marca "Procesado" por `row_number`
- [ ] *Values to update* solo con la columna de control
- [ ] *Execute Once* en el estado correcto para el flujo
- [ ] Upsert (no duplica) en el CRM
- [ ] Paginación, pausas y *Retry on Fail* configurados
- [ ] Credenciales en el gestor, no en código
- [ ] IDs (público, segmento, planilla) propagados hasta el nodo que los usa

## Documentación
- [ ] Cambio registrado: qué, dónde, por qué, quién, fecha
- [ ] Matriz de cuentas e IDs actualizada
