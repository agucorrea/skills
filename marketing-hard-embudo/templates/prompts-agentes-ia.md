# Pedidos para agentes de IA

Pedidos listos para usar con un agente que tenga acceso al navegador (auditar un sitio en vivo) o al código (editar un sitio propio). Reemplazar los marcadores. Los resultados se validan siempre con la vista previa de GTM antes de dar algo por bueno.

## 1. Auditoría de tracking de un sitio (agente con navegador)

```
Auditá el tracking del sitio {{URL}}. Recorré la home, una página de producto, la página de contacto o formulario y, si existe, la página de gracias.

Para cada página informá:
1. Contenedores de Google Tag Manager detectados (ID y cuántas veces carga cada uno).
2. IDs de GA4 (G-), Google Ads (AW-), píxeles de Meta y otros scripts de seguimiento, indicando si cargan desde GTM o están pegados en el HTML.
3. Eventos que se empujan al dataLayer al cargar la página y al interactuar (copiá el objeto completo de cada push).
4. Cómo funcionan los formularios: ¿redirigen a otra URL, muestran un mensaje sin cambiar de URL, están en un iframe? ¿De qué dominio?
5. Botones de WhatsApp, teléfono, correo y redes: tipo de elemento, href, id y clases CSS.
6. Problemas: scripts duplicados, IDs viejos, errores de consola, enlaces con href="#", páginas 404.

Entregá una tabla por página y una lista final de problemas priorizados. No modifiques nada.
```

## 2. Mapeo de un motor externo (reservas, checkout)

```
En {{URL}} hay un motor de {{reservas / checkout}} de un proveedor externo. Simulá el recorrido completo sin confirmar ninguna compra ni reserva real:
1. Paso a paso: URL de cada pantalla, si cambia la URL o sucede dentro de un iframe, y qué dominio sirve cada parte.
2. Botones clave (buscar, seleccionar, reservar): tipo de elemento (button, a, div), id, clases y qué acción disparan (POST a qué URL).
3. Todos los eventos que el motor empuja al dataLayer en cada paso, con el objeto completo.
4. URL de confirmación o gracias a la que redirige al finalizar, y si existe (código de respuesta).
5. Contenedores GTM o propiedades de analítica propias del proveedor.
No modifiques nada.
```

## 3. Limpieza de código (agente con acceso al repositorio del sitio)

```
En este sitio:
1. Buscá en todas las plantillas y archivos cualquier script de seguimiento pegado manualmente: gtag.js, "G-", "UA-", "AW-", fbq, fbevents.js, y otros píxeles. Listalos con archivo y línea, sin borrar todavía.
2. Verificá que el contenedor {{GTM_ID}} esté instalado una sola vez por página: fragmento en <head> lo más arriba posible y <noscript> inmediatamente después de <body>. Si falta en alguna plantilla, agregalo.
3. Después de mi confirmación, eliminá los scripts del punto 1.
4. Informá los cambios realizados por archivo.
```

## 4. Página de gracias (agente con acceso al código)

```
Creá la página {{/gracias}} siguiendo los estándares del sitio:
- Mismo encabezado, pie, tipografía y estilos que el resto.
- Mensaje de confirmación: "{{TEXTO}}" y un botón "Volver al inicio" (o "Seguir navegando").
- <meta name="robots" content="noindex, nofollow">.
- Contenedor {{GTM_ID}} instalado como en el resto de las páginas.
- Antes de cargar GTM, este push al dataLayer: {event: 'lead_confirmado', marca: '{{PREFIJO}}', programa: '{{PRODUCTO o parámetro de la URL}}'}.
- No agregar scripts de seguimiento manuales.
```

## 5. Verificación posterior a una publicación (agente con navegador)

```
Publiqué cambios en el contenedor {{GTM_ID}} del sitio {{URL}}. Verificá:
1. El contenedor carga una sola vez por página.
2. En {{URL_GRACIAS}} se disparan: conversión de Google Ads {{AW_ID}}/{{AW_LABEL}}, evento generate_lead de GA4 y evento Lead del píxel {{PIXEL_ID}}.
3. Al hacer clic en el botón de WhatsApp se dispara el evento de contacto.
4. No hay errores de consola relacionados con los tags.
Informá qué funcionó y qué no.
```
