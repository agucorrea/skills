# Módulo 9: Checklist y errores frecuentes

## Checklist de la guía
- [ ] Primera línea "Usá solo la información de esta guía…"
- [ ] Datos básicos con CTA y links exactos
- [ ] Nombre: forma correcta, forma corta y variantes prohibidas
- [ ] Logos vigentes listados, con versión por formato y fondo; logos viejos declarados como no vigentes
- [ ] Paleta con rol, HEX, variable y uso; colores restringidos explícitos
- [ ] Tipografías con pesos y respaldo
- [ ] Formatos con zona segura
- [ ] Voz con ejemplos reales y palabras prohibidas
- [ ] Reglas de contenido (qué no se muestra)
- [ ] Proceso de imágenes con IA con prompt base y negativo
- [ ] Sección "Para asistentes de IA"
- [ ] Todos los links abren

## Checklist de cada plantilla
- [ ] Tamaño fijo y `data-marco` en el elemento raíz
- [ ] Todos los colores y fuentes salen del tema
- [ ] Campos documentados; opcionales vacíos se ocultan sin hueco
- [ ] Textos largos se achican; nada se desborda ni pisa el logo
- [ ] Zonas seguras respetadas
- [ ] `data-listo` si ajusta con JavaScript
- [ ] Vista previa PNG generada y enlazada

## Errores frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| La IA usa un logo viejo o inventado | La guía no declara los vigentes, o la IA buscó en internet | Primera línea de la guía + lista de logos vigentes + "nunca generar el logo" |
| Logos o textos deformes en imágenes generadas | Se pidió a la IA que los dibuje | Generar solo la escena con zonas libres y superponer los reales |
| Colores "parecidos" pero distintos en cada pieza | La guía describe colores con palabras | HEX exactos con rol |
| Captura con la fuente de respaldo | No se esperó la carga de fuentes | `display=block` + esperar `document.fonts.ready` |
| Captura con el texto sin ajustar | No se esperó el script | Esperar `data-listo` |
| Hueco vacío en la pieza | Campo opcional vacío sin regla CSS | Ocultar con `[data-campo=""] { display:none }` |
| `{{campo}}` visible en la imagen | El campo aparece varias veces y se reemplazó una | Reemplazar todas las apariciones (el render falla si falta un dato) |
| Caracteres raros o HTML roto | Valores sin escapar | Escapar `& < > "` |
| Rutas del tema rotas | `url()` en variables resueltas desde la plantilla | Registrar con `@property … '<url>'` |
| Fotos con cabezas cortadas | Encuadre por defecto | Ajustar `imagen_pos` (`center 20%`) |
| Contenido tapado por la interfaz de la app | Sin zona segura | Tabla de formatos y zonas seguras |
| La IA aplica una campaña terminada | Sigue listada como activa | Moverla a anteriores y sacarla del `llms.txt` |
| Precios o clientes en una pieza | La regla no estaba escrita, o la plantilla tenía espacio para eso | Regla explícita + plantilla sin campo |
