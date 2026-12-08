# Módulo 5: Públicos y remarketing (Fase 4)

Objetivo: tener públicos por evento y por etapa del embudo en Google y Meta, alimentados por la web y por el CRM, con exclusiones que eviten pagar por quien ya convirtió.

## Paso 1. Matriz de públicos

Diseñarla antes de crear nada. Una fila por público y por marca:

| Público | Fuente | Regla de inclusión | Exclusión | Ventana | Uso |
|---|---|---|---|---|---|
| `[abc] visitantes producto` | Web (Píxel / GA4) | URL contiene `/producto/` | URL contiene `/producto/gracias` | 30 días | Remarketing a no convertidos |
| `[abc] intención alta` | Web | `click_whatsapp` o `begin_checkout` | Leads / compradores | 14 días | Remarketing de cierre |
| `[abc] leads` | Web (evento) | `generate_lead` / `Lead` | Clientes | 30–90 días | Nutrición, seguimiento |
| `[abc] consultas vivas` | CRM | Etiqueta contiene `[abc]` + última interacción ≤ 30 días | Clientes | 30 días | Remarketing de alta intención |
| `[abc] clientes` | CRM | Etiqueta contiene `[abc] cliente` | — | Toda la base | **Exclusión** de prospección; venta cruzada; base para similares |
| `[abc] segmento especial` | CRM | Etiqueta contiene `grupo` / `convenio` | — | Toda la base | Campañas exclusivas |
| `[abc] similares clientes` | Meta Lookalike / Google segmentos similares o "optimizado" | Basado en `[abc] clientes` | Clientes | — | Prospección |

Criterios:
- Usar el operador **contiene** en las reglas para absorber variantes.
- Los públicos del CRM son los más valiosos; los de la web se llenan solos y sirven para volumen.
- Cada campaña de prospección **excluye clientes** (y, según el objetivo, leads recientes).

## Paso 2. Públicos web en Meta

Administrador de anuncios → Públicos → Crear público personalizado → Sitio web:
1. Origen: el píxel de la marca.
2. Regla: "Personas que visitaron páginas específicas" → URL contiene `/producto/`, o "Eventos" → `Lead` / `Contact`.
3. Excluir: URL contiene `/gracias` o evento `Lead`.
4. Ventana: 30 días (máximo 180).
5. Nombre según convención: `[abc] web visitantes crucero 30d`.

Para públicos por interacción: interacción con perfil de Instagram o página de Facebook, reproducción de video (50 %, 75 %), formularios de Lead Ads abiertos sin enviar.

## Paso 3. Públicos web en Google Ads

Herramientas → Administrador de públicos → Segmentos → Visitantes del sitio web:
1. Regla de inclusión: visitantes de una página con URL que contiene `/producto/`.
2. Regla de exclusión: URL contiene `/producto/gracias`.
3. Duración: 30 días.

Alternativa: crear audiencias en **GA4** (Administrar → Audiencias) por evento o secuencia, que se comparten automáticamente con Google Ads si las cuentas están vinculadas y las señales de Google están activadas. GA4 permite reglas más ricas (secuencias, parámetros como `producto`).

## Paso 4. Públicos de CRM (listas de clientes)

**Opción manual (solo para la carga inicial):** exportar el segmento, normalizar (email en minúsculas sin espacios, teléfono con código de país y solo dígitos) y subir como lista de clientes. Meta y Google hashean al subir.

**Opción recomendada: sincronización automática** (módulo 7, flujo 2):
1. En el CRM, crear un **segmento guardado** por público con su regla (etiqueta contiene ... + fecha).
2. En Meta, crear un público personalizado vacío de tipo "Lista de clientes" y anotar su ID.
3. Armar la matriz `segment_id` ↔ `audience_id` en la automatización.
4. Programar la sincronización (semanal o quincenal) con hashing SHA-256.

En Google Ads: Customer Match (requiere cuenta con historial de cumplimiento y gasto). Se sube por la API de Google Ads, por planilla programada o por integración nativa del CRM.

Considerar las políticas de cada plataforma: Meta limita públicos personalizados en categorías especiales (vivienda, empleo, crédito, temas sociales) y Google exige que los datos de Customer Match se hayan obtenido con consentimiento.

## Paso 5. Públicos similares

- Meta: públicos similares a partir de `[abc] clientes` (1 % para precisión, 3–5 % para volumen). El público semilla necesita un mínimo de 100 personas de un mismo país; ideal 1.000 o más.
- Google: usar las listas de clientes como señal en campañas Performance Max o Demand Gen ("señales de público") y la segmentación optimizada.

## Paso 6. Uso en campañas

| Etapa | Público | Objetivo |
|---|---|---|
| Prospección | Similares, intereses, amplia | Leads / ventas, **excluyendo clientes** |
| Consideración | Visitantes web, interacción en redes | Leads |
| Cierre | Intención alta, consultas vivas | Conversión / mensajes |
| Fidelización | Clientes | Venta cruzada, recompra, referidos |

## Cómo validar

- Los tamaños de los públicos de CRM coinciden (con margen de coincidencia del 40–80 % en Meta) con la cantidad de contactos del segmento.
- El público de consultas vivas coincide 1:1 en cantidad de registros enviados con la métrica de demanda viva del tablero (misma regla, misma fecha).
- Los públicos web se están llenando (Meta: estado "Listo"; Google: tamaño visible en 24–48 h).
- Ninguna campaña de prospección corre sin la exclusión de clientes.
