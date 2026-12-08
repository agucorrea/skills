# Módulo 8: Errores frecuentes y control (Fase 7)

Catálogo de fallas reales, con síntoma, causa y solución. Antes de publicar cualquier cambio, pasar `templates/checklist-publicacion.md`.

## Tracking web

| Síntoma | Causa | Solución | Prevención |
|---|---|---|---|
| Sesiones o eventos duplicados, métricas infladas, errores 503 | Scripts de GA4/Píxel pegados en el HTML + GTM; varios contenedores; propiedades viejas activas | Eliminar código manual, un solo contenedor por dominio, una propiedad por sitio | Auditoría de código fuente antes de implementar |
| Formularios sin conversiones | Mensaje AJAX sin cambio de URL, iframe de terceros, script del formulario roto | Redirección a página de gracias propia o evento en dataLayer | Probar cada formulario en GTM Preview |
| Eventos de Meta raros o sin datos | `fbq('track', 'NombreInventado')`; texto en `value` | `trackCustom` para personalizados; parámetros de marca en campos personalizados | Usar eventos estándar siempre que existan |
| Conversiones modeladas en cero, avisos en Ads | Banner de cookies sin Consent Mode | Consent Mode v2 con default `denied` antes de GTM | Revisar la pestaña Consent en Preview |
| Clics en redes no medibles | Enlaces con `href="#"` | Enlaces reales | Revisión de plantillas |
| Parámetros invisibles en informes de GA4 | No registrados como dimensiones personalizadas | Registrarlos en Administrar → Definiciones personalizadas | Incluirlo en el paso de publicación |
| GTM: "No se encontró etiqueta de Google" / "Requiere atención" | Falta la Etiqueta de Google con `AW-` | Crearla en All Pages | Incluirla en la capa base |
| Etiqueta de Ads no funciona | Se puso `AW-` en el ID de una etiqueta de conversión o remarketing | Solo el número en esas etiquetas; `AW-` solo en la Etiqueta de Google | — |
| Conversión de Ads "inactiva" aunque la etiqueta dispara | No hubo clics en anuncios (sin campañas activas) | Ninguna: se activa con el primer lead que llega desde un anuncio | Verificar con Tag Assistant y "Última detección" |
| No se puede pasar una conversión vieja a secundaria | Es la única principal del objetivo o la usa una campaña | Crear primero la nueva principal; revisar objetivos de campaña | — |
| No aparece la opción de conversión de sitio web | El asistente fuerza detección automática o importación | Camino manual (módulo 2) | — |
| Clics en botones de un motor externo no se miden | Los botones son `div`, no enlaces | Usar los eventos del dataLayer del motor | Mapear el motor con un agente de IA |
| Las reservas del motor no aparecen en GA4 ni en Ads, aunque el motor "manda datos" | El motor usa eventos propios que las plataformas no interpretan | Traducirlos en GTM a eventos estándar (módulo 3, paso 5b) | Tabla de traducción en el plan de medición |
| Valor de compra en cero o vacío | `value` llega como texto o con símbolos | Variable JS que lo convierte a número | Revisar el dataLayer real antes de configurar |
| La página de gracias del motor da 404 | El proveedor nunca la creó | Pedírsela al proveedor | Incluirla en el pedido único |
| Lead duplicado en Meta | Píxel y CAPI sin el mismo `event_id` | Variable Event ID compartida | Probar eventos tras cada cambio |
| Dos píxeles "peleándose" | Plantilla de CAPI con envío de navegador e inicialización activados | Dejar solo "Send server event" | — |

## CRM

| Síntoma | Causa | Solución | Prevención |
|---|---|---|---|
| Cientos de etiquetas sucias o numéricas | Etiquetado automático por URL o por ID de campaña de Meta; carga sin normalizar | Fusionar en maestras, apagar el etiquetado automático, workflow que borra basura | Vocabulario cerrado + normalización en código |
| `[ABC] Brasil 2026` ≠ `[abc] brasil 2026` | Mayúsculas, tildes, espacios | `toLowerCase()`, `trim()`, quitar tildes antes de cargar | Filtrar siempre con "contiene" |
| Contactos cargados como "Lead frío" | Valor de estado traducido (`cliente` en lugar de `customer`) | Usar los valores de la API | Leer la documentación de la API |
| Contactos duplicados | Alta sin upsert | Upsert por email | — |
| La cantidad de etiquetas no baja después de limpiar | Se desasociaron en lugar de fusionarse (quedan vacías) | Fusionar en la maestra | — |
| Etiquetas de anuncios sin marca identificable | La integración etiqueta por ID | Segmento cruzado con otra etiqueta u origen; si no, etiqueta genérica | Etiquetar por nombre de campaña ("efecto espejo") |
| La automatización no puede filtrar "contiene" | Limitación del CRM | Un disparador por etiqueta, todos a la misma acción | — |

## Seguridad

| Síntoma | Causa | Solución |
|---|---|---|
| Token o clave visible en un chat, documento o planilla | Se pegó para "tenerlo a mano" | Revocarlo y generar uno nuevo; guardarlo solo en el gestor de credenciales |

## Reportes / BI

| Síntoma | Causa | Solución |
|---|---|---|
| "No hay datos" en tarjetas | Suma con un `NULL` (día sin gasto en una plataforma) | `IFNULL(campo, 0)` en toda métrica |
| Montos duplicados o triplicados | Producto cartesiano: varios calendarios en una combinación o join cruzado sin ID | Fecha solo como rango de fechas de cada tabla; unir por `Día == Date` o por ID |
| Filtro por marca vacío o $0 | La combinación no incluye la dimensión de campaña | Agregar el nombre de campaña en cada tabla |
| Informe destruido | Condición de unión sobre métricas (`Costo == Costo`) | Unir por dimensiones |
| `Syntax error: Expected ')' but got identifier` | Nombres con espacios o caracteres especiales tipeados a mano | Comillas invertidas, renombrar en la fuente o arrastrar el campo |
| Error de agregación | `SUM()` sobre un campo ya agregado | Quitar el `SUM` |
| Consultas del tablero muy por debajo de lo que ve el equipo comercial | Se mide por fecha de creación del contacto | Medir consultas por última interacción |
| Registros clasificados como "Otros" | La tabla viva no tiene la etiqueta en ese período | Tabla histórica sin filtro de fecha + cálculo en cascada |
| Falsos positivos en clasificación | Regex con siglas cortas sin límites de palabra | `\\bsigla\\b` |
| Filtro de página rompe otras tarjetas | El filtro aplica a una sola tabla | Duplicar la combinación con filtros internos |
| Interacciones subcontadas | El conector omite Reels | Sumar Reels explícitamente con `IFNULL` |
| Historias duplicadas | Sin ID único de historia | Clave compuesta (`CONCAT(Fecha, Miniatura)`) con recuento distinto |

## Automatizaciones

Ver tabla de errores del módulo 7.

## Públicos

| Síntoma | Causa | Solución |
|---|---|---|
| Público de CRM muy chico | Datos sin normalizar antes del hash; pocos teléfonos con código de país | Normalizar; agregar código de país |
| Se paga por clientes en prospección | Falta la exclusión | Excluir siempre `[abc] clientes` |
| El público no coincide con el tablero | Regla o fecha distinta | Misma regla y misma fecha (última interacción, 30 días) en ambos |

## Reglas de cuidado del dato (resumen)

1. Un contenedor por dominio, nada pegado en el HTML.
2. Prefijo de marca y vocabulario cerrado en todo.
3. Normalizar en código antes de cargar.
4. Filtrar con "contiene".
5. Cada métrica con su fecha: consultas por última interacción, nacimientos por creación, ventas por fecha de cierre.
6. Unir por dimensiones o IDs, nunca por métricas; fecha como rango de cada tabla.
7. `IFNULL` en toda suma, denominador seguro en toda división.
8. Deduplicar: `event_id`, upsert, columna de control.
9. Hash SHA-256 y consentimiento para datos personales.
10. Validar en vista previa y documentar cada publicación.
