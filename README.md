# Skills de marketing

Skills públicos en el formato abierto **Agent Skills** (`SKILL.md`), con su página directorio publicada en GitHub Pages: https://agucorrea.github.io/skills/

<!-- skills:inicio -->
| Skill | Qué hace | Descargas |
|---|---|---|
| **Marketing Hard: embudo de conversión** · [guía web](https://agucorrea.github.io/skills/marketing-hard-embudo/) | Configurar el embudo de conversión completo con datos trazables de punta a punta: tracking web (GTM, GA4), Meta Pixel y API de Conversiones, Google Ads, CRM, públicos y remarketing, informes y automatizaciones. | [SKILL.md](marketing-hard-embudo/SKILL.md) · [Plugin para Claude](https://agucorrea.github.io/skills/descargas/marketing-hard-embudo.plugin) · [.zip](https://agucorrea.github.io/skills/descargas/marketing-hard-embudo.zip) |
| **Sistema de marca para personas y para IAs** · [guía web](https://agucorrea.github.io/skills/sistema-de-marca/) | Crear y mantener el sistema de diseño de una marca: guía en Markdown y web, logos, paleta, tipografías, voz, formatos con zonas seguras, plantillas HTML con render automático, imágenes con IA sin logos inventados, campañas que heredan y directorio con llms.txt. | [SKILL.md](sistema-de-marca/SKILL.md) · [Plugin para Claude](https://agucorrea.github.io/skills/descargas/sistema-de-marca.plugin) · [.zip](https://agucorrea.github.io/skills/descargas/sistema-de-marca.zip) |
<!-- skills:fin -->

**Instalar en Claude:** bajar el *Plugin para Claude* y subirlo en Configuración → Plugins → Agregar → Subir plugin.
**Otras IAs:** el `.zip` trae la carpeta del skill para copiar en el directorio de skills de cada herramienta; en asistentes sin soporte de skills, pegar el `SKILL.md` como instrucciones. Detalle por herramienta en cada guía web.

## Estructura

```
catalogo.json            Lista de skills (nombre, resumen, versión, etiquetas) y URL del sitio
<skill>/                 Carpeta del skill: SKILL.md + references/ + templates/ (+ examples/)
<skill>/index.html       Guía web (generada)
descargas/               .zip y .plugin de cada skill (generados)
index.html, llms.txt     Directorio y su índice para IAs (generados)
herramientas/build.py    Genera todo lo marcado como "generado"
```

## Agregar o actualizar un skill

1. Crear o editar la carpeta del skill. El `name` del frontmatter de `SKILL.md` tiene que ser igual al nombre de la carpeta.
2. Si es nuevo, sumarlo a `catalogo.json`. Si cambió, subir su `version`.
3. Generar el sitio:
   ```bash
   pip install markdown
   python3 herramientas/build.py
   ```
4. Commit y push. GitHub Pages publica solo (Settings → Pages → rama `main`, carpeta raíz).

## Reglas

- Todo lo que se publica acá es público: nada de IDs, tokens, dominios ni datos de clientes. Usar marcadores (`{{GA4_ID}}`).
- Editar siempre acá; las copias instaladas en cada herramienta se reemplazan con las descargas nuevas.
