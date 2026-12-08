# Módulo 2: Cuentas, accesos, vínculos y objetivos (Fase 1)

Objetivo: que todas las cuentas existan, sean propiedad de la empresa, estén vinculadas entre sí y que los objetivos de conversión estén ordenados antes de medir.

## Principio: la empresa es la dueña

- Cada cuenta se crea con un usuario corporativo (no personal) y con al menos **dos administradores**.
- Agencias, proveedores y freelancers reciben acceso como socios o usuarios, nunca como propietarios.
- Guardar todos los IDs en la matriz de cuentas (al final de este módulo). **Nunca** guardar tokens ni contraseñas ahí.

## Google Tag Manager
1. Crear cuenta (empresa) → contenedor **Web** por dominio raíz. Las landings del mismo dominio van en el mismo contenedor, separadas por activadores de ruta.
2. Si un embudo cruza dominios (sitio + motor externo en otro dominio), evaluar medición entre dominios en la etiqueta de Google.
3. Permisos: Publicar solo para el responsable técnico; Editar para colaboradores.

## Google Analytics 4
1. Una **propiedad por marca o sitio** (o una propiedad con flujos separados si la dirección necesita ver todo junto; decidirlo en el plan).
2. Flujo de datos web sobre el **dominio vigente** → copiar el ID de medición `G-...`.
3. Zona horaria y moneda correctas; retención de datos en 14 meses; excluir tráfico interno; señales de Google activadas si se usará remarketing.
4. Marcar como **eventos clave** solo los del plan de medición.
5. Vincular con Google Ads (Administrar → Vínculos de productos) y, si se usa, con Search Console.
6. Propiedades obsoletas: documentar y dejar de enviarles datos.

## Google Ads

### Cuenta y etiqueta
1. Varias marcas en una misma cuenta es posible: separarlas por prefijo en campañas y conversiones. Si se necesita facturación o accesos separados, usar una cuenta de administrador (MCC) con una cuenta por marca.
2. Etiquetado automático (gclid) **activado**.
3. El ID de la cuenta para etiquetas (`AW-XXXXXXXXX`) está en Herramientas → Administrador de datos → Productos conectados → Etiqueta de Google (o en la etiqueta de cualquier conversión).
4. Vincular GA4 y, si corresponde, Merchant Center.

### Limpieza de objetivos
Las cuentas acumulan conversiones automáticas (vistas de YouTube, participación, obtener indicaciones, vistas de página) que confunden a la puja automática.
- **No eliminarlas: pasarlas a "Acción secundaria (solo observación)"** (Editar configuración → Optimización de acciones de conversión). Así no se usan para optimizar pero se conserva el historial en "Todas las conversiones".
- "Quitar como objetivo predeterminado" no alcanza: si la acción sigue siendo principal, puede seguir sumando en campañas que la tengan asignada.
- Si no deja pasarla a secundaria:
  1. Es la única principal de un objetivo predeterminado → **crear primero la nueva conversión principal** y después reintentar.
  2. La usa una campaña con objetivos específicos → cambiar la campaña a la configuración de la cuenta.
  3. Es una conversión automática (por ejemplo, local) → cambiarla desde "Editar objetivo" de la categoría, no desde la acción.
- Eliminar las secundarias solo después de unas semanas de confirmar que las nuevas registran datos.

### Crear conversiones de sitio web (manual, para GTM)
1. Objetivos → Conversiones → **+ Nueva acción de conversión**.
2. Elegir la categoría: Enviar formulario de clientes potenciales, Contacto, Reservar cita, Compra, etc.
3. Si el asistente pide la URL y propone eventos detectados o importar desde GA4, **no elegir nada**: bajar hasta el final y entrar en **"Añadir una acción de conversión manualmente"** (o "con código").
4. Si esa opción no aparece: entrar desde la fila de la categoría en el resumen de conversiones (enlace "+ Añadir acción"), o buscar el selector "Manual / con código" junto a "Automáticamente sin código".
5. Configuración:

| Tipo | Valor | Recuento | Ventana post-clic |
|---|---|---|---|
| Lead / formulario | Sin valor (o valor fijo de referencia) | **Una** | 30 días |
| Contacto (WhatsApp, llamada) | Sin valor | **Una** | 30 días |
| Inicio de reserva o checkout | Sin valor | Una | 30 días |
| Compra / reserva | Valor dinámico (o fijo de referencia) | **Todas** | 30–90 días |

Modelo de atribución: basado en datos. Nombre con prefijo: `[abc] lead web`, `[abc] whatsapp`.
6. Guardar y continuar → **"Utilizar Google Tag Manager"** → copiar **ID de conversión** (solo números) y **etiqueta de conversión** (label).

### Remarketing
Herramientas → Administrador de públicos (o Administrador de datos) → Fuentes de datos → Etiqueta de Google Ads → Configurar → "Recopilar datos genéricos de visitas" → Usar Google Tag Manager. El ID de conversión de remarketing suele ser el mismo número de la cuenta.

### Estado "Inactiva" o "Sin conversiones recientes"
- La etiqueta puede estar bien aunque la conversión figure inactiva: Google Ads solo atribuye conversiones precedidas por un **clic en un anuncio**. Sin campañas activas, no cambia de estado.
- Verificar: Tag Assistant muestra la etiqueta disparada en la página de gracias; dentro de la conversión, "Última detección" tiene fecha reciente; diagnóstico de la etiqueta sin errores.

## Meta (Business Manager)
1. Business Manager de la empresa con el dominio **verificado** (Configuración del negocio → Seguridad de la marca → Dominios).
2. **Un conjunto de datos (Píxel) por marca o sitio.** Una sola cuenta publicitaria para varias marcas es posible: la separación se logra con prefijos en las campañas y **conversiones personalizadas** por marca (regla por URL o por parámetro `marca`).
3. Para API de Conversiones o públicos por API:
   - **Usuario del sistema** (Configuración del negocio → Usuarios → Usuarios del sistema), rol administrador, con activos asignados: app, cuenta publicitaria y píxeles, con control total.
   - Token con permisos `ads_management` y `ads_read` (y `business_management` si se requiere), caducidad "nunca". Un mismo token puede tener permiso sobre varios píxeles: lo que separa las marcas es el ID del píxel en cada envío.
   - Alternativa simple para CAPI: Administrador de eventos → Configuración del píxel → API de conversiones → **Generar token de acceso**.
   - El token se muestra **una sola vez**: guardarlo directamente en el gestor de credenciales de la herramienta que lo usa. Pegarlo en una sola línea (un salto de línea invisible rompe la autenticación). **Nunca** en chats, documentos o planillas; si se filtró, revocarlo y generar otro.
4. Revisar en Administrador de eventos → Información general la columna **Integración / Método de conexión**: "Navegador" solo indica que falta CAPI; el objetivo es "Navegador • Servidor".

## CRM
1. Usuario administrador para integraciones (también necesario para que algunos conectores de BI vean todas las etapas y pipelines).
2. Token de API desde la configuración de integraciones del CRM, guardado en el gestor de credenciales.
3. Integraciones nativas con Meta Lead Ads, WhatsApp e Instagram: **revisar qué etiquetas crean automáticamente** y desactivar las que generan basura (IDs numéricos de anuncio o conjunto). Preferir el etiquetado por nombre de campaña (ver "efecto espejo" en el módulo 4).
4. Script de seguimiento del CRM en el sitio (vía GTM) si se usan reglas de "página visitada".

## Herramienta de analítica social
- Una **marca o perfil por unidad de negocio**: cada una con sus redes, su cuenta publicitaria y su propiedad de GA4. Así los datos no se mezclan.
- Muchas herramientas permiten un solo perfil por red por marca: dos cuentas de Instagram de una misma unidad = dos marcas.
- El plan contratado puede limitar la cantidad de marcas: verificarlo antes de sumar unidades.
- Si la cuenta publicitaria es compartida entre marcas, la herramienta trae todas las campañas: filtrar por prefijo.
- Si ofrece un script de seguimiento web, instalarlo vía GTM (HTML personalizado, All Pages), nunca pegado en el sitio.

## Herramienta de BI y conectores
- Acceso de lectura a las fuentes con un usuario corporativo, no personal.
- Conector de datos para Meta Ads (no suele haber nativo): evaluar soporte de **conversiones personalizadas**, ventana de atribución configurable, frecuencia de actualización, estabilidad ante cambios de API y precio. Probarlo en el período de prueba con un informe real (por ejemplo, ROAS por campaña) y medir la velocidad de carga.
- Alternativa sin costo de conector: la plataforma de automatización escribe los datos en una planilla o base de datos que el BI lee con conector nativo (módulo 7).

## Plataforma de automatización
- Credenciales centralizadas en su gestor; OAuth2 o cuenta de servicio para planillas.

## Matriz de cuentas (completar)

| Marca | Plataforma | Nombre de la cuenta | ID | Propietario | Admins | Vinculada con | Verificado |
|---|---|---|---|---|---|---|---|
| `[abc]` | GTM | | `GTM-...` | | | Sitio | ☐ |
| `[abc]` | GA4 | | `G-...` | | | Google Ads | ☐ |
| `[abc]` | Google Ads | | `AW-...` | | | GA4 | ☐ |
| `[abc]` | Meta Píxel | | | | | Cuenta publicitaria | ☐ |
| `[abc]` | CRM | | | | | Meta, web | ☐ |
| `[abc]` | Analítica social | | | | | Redes, GA4 | ☐ |

## Cómo validar

- Cada vínculo aparece activo **en ambas plataformas** (por ejemplo, GA4 ↔ Google Ads en las dos).
- En Google Ads solo quedan como principales las conversiones del plan.
- El usuario del sistema de Meta ve la app, la cuenta publicitaria y los píxeles en "Activos asignados".
- Ningún activo depende de una cuenta personal; ningún token está escrito fuera de un gestor de credenciales.

## Errores frecuentes

- Meta `Object with ID ... does not exist` o falta de permisos: el usuario del sistema no tiene asignados los activos, o el token tiene un salto de línea.
- Google Ads no deja pasar una acción a secundaria: falta una principal nueva (ver arriba).
- El asistente de conversiones no muestra "Sitio web": usar el camino manual.
