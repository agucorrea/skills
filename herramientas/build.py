#!/usr/bin/env python3
"""
build.py — genera el sitio del directorio de skills a partir de catalogo.json.

Genera, para cada skill del catálogo:
  descargas/<slug>.zip       carpeta del skill en la raíz del zip (Claude, Claude Code y herramientas con SKILL.md)
  descargas/<slug>.plugin    el skill empaquetado como plugin de Claude
  <slug>/index.html          guía web (SKILL.md + módulos + plantillas)
Y en la raíz:
  index.html                 directorio
  llms.txt                   índice para IAs

Uso (desde la raíz del repo):
  pip install markdown
  python3 herramientas/build.py
"""
import html
import io
import json
import re
import zipfile
from pathlib import Path

import markdown

RAIZ = Path(__file__).resolve().parent.parent
CAT = json.loads((RAIZ / "catalogo.json").read_text(encoding="utf-8"))
BASE = CAT["url_base"].rstrip("/")
DESC = RAIZ / "descargas"
DESC.mkdir(exist_ok=True)

ESTILO = """
:root{--bg:#f4f4f4;--fg:#121c25;--card:#fff;--muted:#5a6670;--line:rgba(18,28,37,.15);--acc:#0b63ce;--code:#eef1f4}
@media (prefers-color-scheme:dark){:root{--bg:#1a1a1a;--fg:#f2f2f2;--card:#232323;--muted:#a9b0b6;--line:rgba(255,255,255,.12);--acc:#6cb0ff;--code:#2c2c2c}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font-family:Arial,Helvetica,sans-serif;line-height:1.55}
a{color:var(--acc)}
.wrap{max-width:860px;margin:0 auto;padding:40px 16px 64px}
h1{margin:0 0 8px;line-height:1.15}
p.lead{margin:0 0 28px;color:var(--muted)}
ul.lista{list-style:none;padding:0;margin:0;display:grid;gap:12px}
ul.lista>li{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:18px 20px}
ul.lista h2{margin:0 0 4px;font-size:20px}
ul.lista p{margin:0 0 10px;color:var(--muted);font-size:15px}
.links a{margin-right:16px;font-weight:bold;display:inline-block}
.tags{margin:0 0 10px;display:flex;flex-wrap:wrap;gap:6px}
.tags span{font-size:12px;border:1px solid var(--line);border-radius:99px;padding:2px 9px;color:var(--muted)}
.caja{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 20px;margin:0 0 24px}
.caja h2{margin:0 0 8px;font-size:18px}
.caja table{border-collapse:collapse;width:100%;font-size:14.5px}
.caja td{border-top:1px solid var(--line);padding:8px 8px 8px 0;vertical-align:top}
.caja td:first-child{font-weight:bold;white-space:nowrap;padding-right:16px}
code{background:var(--code);padding:1px 5px;border-radius:4px;font-size:.92em}
pre{background:var(--code);padding:12px 14px;border-radius:8px;overflow-x:auto}
pre code{background:none;padding:0}
article table{border-collapse:collapse;width:100%;font-size:14.5px;margin:12px 0;display:block;overflow-x:auto}
article th,article td{border:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}
article h1{font-size:26px;margin-top:8px}
article h2{border-top:1px solid var(--line);padding-top:16px}
nav.indice{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 20px;margin:0 0 24px}
nav.indice ol{margin:6px 0 0;padding-left:20px}
section.modulo{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:8px 24px 16px;margin:0 0 18px}
.fuente{font-size:13px;color:var(--muted);margin:8px 0 0}
footer{margin-top:32px;font-size:14px;color:var(--muted)}
"""


def leer_frontmatter(md):
    m = re.match(r"^---\n(.*?)\n---\n", md, re.S)
    datos, cuerpo = {}, md
    if m:
        cuerpo = md[m.end():]
        for linea in m.group(1).splitlines():
            if ":" in linea:
                k, v = linea.split(":", 1)
                datos[k.strip()] = v.strip()
    return datos, cuerpo


def md_a_html(texto):
    return markdown.markdown(texto, extensions=["tables", "fenced_code", "sane_lists"])


def empaquetar(skill, carpeta):
    slug = skill["slug"]
    archivos = sorted(p for p in carpeta.rglob("*") if p.is_file() and not p.name.startswith(".") and p.name != "index.html")
    # zip del skill: la carpeta en la raíz
    with zipfile.ZipFile(DESC / f"{slug}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for p in archivos:
            z.write(p, f"{slug}/{p.relative_to(carpeta).as_posix()}")
    # plugin de Claude: manifiesto + skills/<slug>/
    manifiesto = {
        "name": slug,
        "version": skill.get("version", "1.0.0"),
        "description": skill["resumen"],
        "author": {"name": CAT.get("autor", "")},
        "homepage": f"{BASE}/{slug}/",
        "repository": CAT.get("repo", ""),
        "keywords": skill.get("etiquetas", []),
    }
    with zipfile.ZipFile(DESC / f"{slug}.plugin", "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(".claude-plugin/plugin.json", json.dumps(manifiesto, ensure_ascii=False, indent=2))
        z.writestr("README.md", f"# {skill['nombre']}\n\n{skill['resumen']}\n\nGuía web: {BASE}/{slug}/\n")
        for p in archivos:
            z.write(p, f"skills/{slug}/{p.relative_to(carpeta).as_posix()}")


def bloque_instalacion(slug):
    u = f"{BASE}/{slug}"
    filas = [
        ("Claude (web, escritorio)", f'Bajá <a href="../descargas/{slug}.plugin">{slug}.plugin</a> y subilo en Configuración → Plugins → Agregar → Subir plugin. O bajá el <a href="../descargas/{slug}.zip">.zip</a> y subilo en la sección de Skills.'),
        ("Claude Code", f"Descomprimí el .zip en <code>~/.claude/skills/</code> (personal) o en <code>.claude/skills/</code> del proyecto."),
        ("Codex (OpenAI)", "Descomprimí el .zip en <code>~/.codex/skills/</code>."),
        ("GitHub Copilot / VS Code", "Descomprimí el .zip en <code>.github/skills/</code> del repositorio."),
        ("Gemini CLI", "Descomprimí el .zip en <code>.gemini/skills/</code>."),
        ("Otras herramientas con SKILL.md", "Copiá la carpeta del .zip en el directorio de skills que indique la herramienta: el formato es el mismo."),
        ("ChatGPT, Gemini u otros asistentes", f'Pegá el contenido de <a href="{u}/SKILL.md">SKILL.md</a> en las instrucciones (GPT, Gem, proyecto) y subí los archivos del .zip como conocimiento. Con acceso web, alcanza con pasarle la URL de esta página o del <a href="{BASE}/llms.txt">llms.txt</a>.'),
    ]
    tr = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in filas)
    return f'<div class="caja"><h2>Cómo usarlo</h2><table>{tr}</table></div>'


def pagina_skill(skill, carpeta):
    slug = skill["slug"]
    fm, cuerpo = leer_frontmatter((carpeta / "SKILL.md").read_text(encoding="utf-8"))
    refs = sorted((carpeta / "references").glob("*.md")) if (carpeta / "references").exists() else []
    plantillas = sorted(p for d in ("templates", "examples") if (carpeta / d).exists() for p in (carpeta / d).rglob("*") if p.is_file())

    indice = ['<li><a href="#skill">Resumen y forma de trabajo</a></li>']
    secciones = [f'<section class="modulo" id="skill"><article>{md_a_html(cuerpo)}</article><p class="fuente">Fuente: <a href="SKILL.md">SKILL.md</a></p></section>']
    for r in refs:
        texto = r.read_text(encoding="utf-8")
        t = re.search(r"^#\s+(.+)$", texto, re.M)
        titulo = t.group(1) if t else r.stem
        ancla = r.stem
        indice.append(f'<li><a href="#{ancla}">{html.escape(titulo)}</a></li>')
        secciones.append(f'<section class="modulo" id="{ancla}"><article>{md_a_html(texto)}</article><p class="fuente">Fuente: <a href="references/{r.name}">references/{r.name}</a></p></section>')
    if plantillas:
        items = "".join(f'<li><a href="{p.relative_to(carpeta).as_posix()}">{p.relative_to(carpeta).as_posix()}</a></li>' for p in plantillas)
        indice.append('<li><a href="#archivos">Plantillas y ejemplos</a></li>')
        secciones.append(f'<section class="modulo" id="archivos"><article><h1>Plantillas y ejemplos</h1><ul>{items}</ul></article></section>')

    tags = "".join(f"<span>{html.escape(t)}</span>" for t in skill.get("etiquetas", []))
    doc = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(skill['nombre'])} · {html.escape(CAT['titulo'])}</title>
<meta name="description" content="{html.escape(skill['resumen'])}">
<style>{ESTILO}</style></head><body><div class="wrap">
<p><a href="../">← {html.escape(CAT['titulo'])}</a></p>
<h1>{html.escape(skill['nombre'])}</h1>
<p class="lead">{html.escape(skill['resumen'])}</p>
<div class="tags">{tags}</div>
<p class="links"><a href="../descargas/{slug}.zip">Descargar .zip</a><a href="../descargas/{slug}.plugin">Plugin para Claude</a><a href="SKILL.md">SKILL.md</a><a href="{CAT.get('repo','')}/tree/main/{slug}">Ver en GitHub</a></p>
{bloque_instalacion(slug)}
<nav class="indice"><strong>Contenido</strong><ol>{''.join(indice)}</ol></nav>
{''.join(secciones)}
<footer>Versión {html.escape(skill.get('version',''))} · Formato abierto Agent Skills (SKILL.md) · Para IA: <a href="{BASE}/llms.txt">llms.txt</a></footer>
</div></body></html>"""
    (carpeta / "index.html").write_text(doc, encoding="utf-8")


def pagina_directorio():
    items = []
    for s in CAT["skills"]:
        slug = s["slug"]
        tags = "".join(f"<span>{html.escape(t)}</span>" for t in s.get("etiquetas", []))
        items.append(f"""<li><h2>{html.escape(s['nombre'])}</h2><p>{html.escape(s['resumen'])}</p><div class="tags">{tags}</div>
<div class="links"><a href="{slug}/">Guía web</a><a href="{slug}/SKILL.md">SKILL.md</a><a href="descargas/{slug}.zip">.zip</a><a href="descargas/{slug}.plugin">Plugin Claude</a></div></li>""")
    doc = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(CAT['titulo'])}</title><meta name="description" content="{html.escape(CAT['descripcion'])}">
<style>{ESTILO}</style></head><body><div class="wrap">
<h1>{html.escape(CAT['titulo'])}</h1>
<p class="lead">{html.escape(CAT['descripcion'])} Cada skill tiene guía web, el archivo SKILL.md para asistentes de IA y descargas listas para instalar.</p>
<ul class="lista">{''.join(items)}</ul>
<div class="caja" style="margin-top:24px"><h2>¿Funcionan en cualquier IA?</h2>
<p style="margin:0">Están en el formato abierto <strong>Agent Skills</strong> (una carpeta con un <code>SKILL.md</code>), que leen Claude, Claude Code, Codex, GitHub Copilot, Gemini CLI, Cursor y muchas otras herramientas. El <code>.plugin</code> es solo para Claude. En asistentes sin soporte de skills, el SKILL.md se pega como instrucciones. Cada guía web explica cómo instalarlo en cada herramienta.</p></div>
<footer>Para IA: <a href="llms.txt">llms.txt</a> · Código fuente: <a href="{CAT.get('repo','')}">GitHub</a></footer>
</div></body></html>"""
    (RAIZ / "index.html").write_text(doc, encoding="utf-8")


def llms_txt():
    lineas = [f"# {CAT['titulo']}", "", f"> {CAT['descripcion']} Cada skill es una carpeta con un SKILL.md (instrucciones principales) y módulos en references/ que se leen solo cuando hacen falta.", "", "## Skills", ""]
    for s in CAT["skills"]:
        lineas.append(f"- [{s['nombre']}]({BASE}/{s['slug']}/SKILL.md): {s['resumen']}")
    lineas += ["", "## Módulos", ""]
    for s in CAT["skills"]:
        carpeta = RAIZ / s["slug"] / "references"
        for r in sorted(carpeta.glob("*.md")):
            t = re.search(r"^#\s+(.+)$", r.read_text(encoding="utf-8"), re.M)
            lineas.append(f"- [{s['nombre']} · {t.group(1) if t else r.stem}]({BASE}/{s['slug']}/references/{r.name})")
    lineas += ["", "## Descargas", ""]
    for s in CAT["skills"]:
        lineas.append(f"- [{s['nombre']} · .zip]({BASE}/descargas/{s['slug']}.zip): carpeta del skill lista para copiar en el directorio de skills de cualquier herramienta compatible")
    (RAIZ / "llms.txt").write_text("\n".join(lineas) + "\n", encoding="utf-8")


def readme():
    """Actualiza la tabla de skills del README (entre los marcadores) con links a SKILL.md, .plugin y .zip."""
    ruta = RAIZ / "README.md"
    texto = ruta.read_text(encoding="utf-8")
    filas = ["| Skill | Qué hace | Descargas |", "|---|---|---|"]
    for s in CAT["skills"]:
        slug = s["slug"]
        filas.append(
            f"| **{s['nombre']}** · [guía web]({BASE}/{slug}/) | {s['resumen']} "
            f"| [SKILL.md]({slug}/SKILL.md) · [Plugin para Claude]({BASE}/descargas/{slug}.plugin) · [.zip]({BASE}/descargas/{slug}.zip) |"
        )
    tabla = "\n".join(filas)
    ini, fin = "<!-- skills:inicio -->", "<!-- skills:fin -->"
    if ini not in texto:
        raise SystemExit("Falta el marcador <!-- skills:inicio --> en README.md")
    antes, resto = texto.split(ini, 1)
    _, despues = resto.split(fin, 1)
    ruta.write_text(f"{antes}{ini}\n{tabla}\n{fin}{despues}", encoding="utf-8")


def main():
    for s in CAT["skills"]:
        carpeta = RAIZ / s["slug"]
        fm, _ = leer_frontmatter((carpeta / "SKILL.md").read_text(encoding="utf-8"))
        if fm.get("name") != s["slug"]:
            raise SystemExit(f"El name del SKILL.md de {s['slug']} no coincide con la carpeta")
        empaquetar(s, carpeta)
        pagina_skill(s, carpeta)
        print("✓", s["slug"])
    pagina_directorio()
    llms_txt()
    readme()
    (RAIZ / ".nojekyll").touch()
    print("✓ index.html, llms.txt, README.md")


if __name__ == "__main__":
    main()
