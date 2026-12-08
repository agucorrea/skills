# Módulo 6: Reportes y BI (Fase 5)

Objetivo: un tablero que muestre costo por etapa del embudo (CPL, CPO, CAC), filtrable por marca, fuente y producto, con números que coincidan con cada plataforma de origen.

Los pasos describen conceptos que existen en cualquier herramienta de BI: combinación de fuentes (blending, relaciones o joins), rango de fechas por tabla, campos calculados y filtros. Preguntá cuál usa la empresa y traducí cada paso a su interfaz. Las fórmulas están en la sintaxis tipo SQL que usan la mayoría de las herramientas de informes en la nube; en herramientas de modelo tabular se escriben como medidas.

## Paso 1. Fuentes de datos

| Dato | Fuente | Conector |
|---|---|---|
| Inversión y clics Google | Google Ads | Nativo |
| Inversión y clics Meta | Meta Ads | Conector de terceros, herramienta de analítica social o planilla alimentada por automatización |
| Comportamiento web | GA4 | Nativo |
| Contactos y oportunidades | CRM | Conector propio del CRM, de terceros, o planilla / base de datos alimentada por automatización |
| Redes orgánicas | Herramienta de analítica social | Conector de la herramienta |
| Datos manuales (metas, diccionarios) | Google Sheets | Nativo |

Reglas:
- **Renombrar los campos en la fuente** con nombres limpios (`Costo_Meta`, `Clics_Meta`, `Consultas_CRM`). Evita errores de sintaxis por espacios y caracteres especiales.
- Para planillas: no cambiar nombres ni orden de columnas; si se agregan columnas, usar "Actualizar campos" en la fuente sin borrarla.
- Ajustar la frecuencia de actualización de cada fuente según la necesidad (no todo necesita 15 minutos).
- Si el conector del CRM limita etapas o campos, revisar que el usuario conectado sea administrador.

## Paso 2. Combinaciones (data blending) sin productos cartesianos

1. **Las fechas no van en "Dimensiones" de una combinación.** Cada tabla define su propia fecha como **campo de rango de fechas** (en algunas herramientas se llama "Período" o "dimensión de fecha" de la tabla):
   - Tablas de Ads: fecha del día (Día / Date).
   - Contactos del CRM: fecha de última interacción.
   - Oportunidades: fecha de creación (oportunidades nacidas) o fecha de cierre (ventas).
2. **Unir siempre por dimensión,** nunca por métricas: `Día == Date` entre plataformas publicitarias (combinación externa completa / full outer join) o por ID único (ID de contacto) entre tablas del CRM.
3. **Incluir la dimensión de texto que se va a filtrar** (nombre de campaña) dentro de cada tabla de la combinación. Si no está, el filtro por marca devuelve vacío o $0.
4. Para cruzar inversión total con totales del CRM sin multiplicar filas, combinar a nivel de totales (sin dimensiones intermedias) o por un ID estricto.

## Paso 3. Vistas por producto o marca

No usar filtros de página globales tipo "etiqueta contiene crucero": filtran una tabla y rompen las demás tarjetas (inversión, oportunidades).

Solución: **duplicar la combinación** (por ejemplo "Embudo - Cruceros") y aplicar filtros internos en cada tabla:
- Google Ads: Campaña contiene `crucero`
- Meta Ads: Nombre de campaña contiene `crucero`
- Contactos CRM: etiqueta contiene `crucero` (con fecha = última interacción)
- Oportunidades CRM: nombre o pipeline contiene `crucero`

Esto funciona solo si la convención de nombres se respetó en todas las plataformas.

## Paso 4. Fórmulas defensivas

Toda suma con `IFNULL`; toda división con denominador seguro:

```sql
-- Inversión total
IFNULL(SUM(Costo_Google), 0) + IFNULL(SUM(Costo_Meta), 0)

-- Costo por consulta (CPL, demanda viva)
(IFNULL(SUM(Costo_Google), 0) + IFNULL(SUM(Costo_Meta), 0))
  / CASE WHEN SUM(Consultas_CRM) > 0 THEN SUM(Consultas_CRM) ELSE 1 END

-- Costo por oportunidad (CPO)
(IFNULL(SUM(Costo_Google), 0) + IFNULL(SUM(Costo_Meta), 0))
  / CASE WHEN SUM(Oportunidades_CRM) > 0 THEN SUM(Oportunidades_CRM) ELSE 1 END

-- Costo por venta / CAC
(IFNULL(SUM(Costo_Google), 0) + IFNULL(SUM(Costo_Meta), 0))
  / CASE WHEN SUM(Ventas_CRM) > 0 THEN SUM(Ventas_CRM) ELSE 1 END

-- Tasa de conversión clic → consulta
SUM(Consultas_CRM) / (IFNULL(SUM(Clics_Google), 0) + IFNULL(SUM(Clics_Meta), 0) + 0.001)
```

Notas:
- Si un campo ya viene agregado por la combinación, no volver a envolverlo en `SUM` (doble agregación).
- Campos con espacios: entre comillas invertidas (`` `Meta Ads > Cost` ``) o, mejor, renombrados en la fuente.
- Campañas compartidas entre marcas: dividir el costo según la regla acordada (por ejemplo, 50/50) y documentarlo.

## Paso 5. Clasificación en cascada (cuando falta un dato)

Cuando un registro puede clasificarse por varias fuentes (etiqueta de la interacción actual, etiqueta histórica, pipeline), usar una tercera tabla de **contactos históricos sin campo de fecha** (diccionario sin filtro de fecha) unida por ID de contacto, y un campo calculado en cascada:

```sql
CASE
  WHEN REGEXP_CONTAINS(LOWER(IFNULL(tag_actual, IFNULL(tag_historico, ''))), 'segmento_a|alias_a')
    OR REGEXP_CONTAINS(LOWER(IFNULL(pipeline, '')), 'segmento_a')
    THEN 'Segmento A'
  WHEN REGEXP_CONTAINS(LOWER(IFNULL(tag_actual, IFNULL(tag_historico, ''))), '\\bpalabra\\b')
    THEN 'Segmento B'
  ELSE 'Otros'
END
```

- En muchas herramientas las barras invertidas dentro de un texto se duplican (`\\b`, `\\[`); probar la expresión con pocos registros.
- Usar límites de palabra (`\\b`) para siglas cortas: evita falsos positivos (una sigla contenida dentro de otra palabra).

## Paso 6. Contenido del tablero

1. **Resumen ejecutivo:** inversión, consultas, oportunidades, ventas, CPL, CPO, CAC, con comparación contra el período anterior.
2. **Embudo por marca y producto:** una vista por línea de negocio.
3. **Por fuente/canal:** Google vs. Meta vs. orgánico vs. directo.
4. **Por responsable o segmento especial**, si aplica.
5. **Redes orgánicas:** alcance, interacciones (sumando explícitamente los Reels si el conector los omite) e historias. Para métricas negativas (tasa de abandono de historias = `SUM(Salidas)/SUM(Alcance)`), invertir los colores de la comparación (rojo cuando sube).
6. Control de fecha global y filtros por marca / producto / fuente.

## Cómo validar

- La inversión de un mes en el tablero coincide con la de Google Ads y Meta Ads para ese mes.
- Las consultas del mes coinciden con el segmento del CRM filtrado por última interacción.
- Al cambiar el filtro de marca, **todas** las tarjetas cambian (si alguna queda fija, falta la dimensión en su combinación).
- Ninguna tarjeta muestra "No hay datos" en un día sin inversión de una plataforma.
