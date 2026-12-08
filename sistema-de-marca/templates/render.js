#!/usr/bin/env node
// render.js — rellena plantillas HTML con datos y genera PNG.
// ---------------------------------------------------------------------------
// Requisitos:  Node 18+  y  npm i playwright && npx playwright install chromium
//
// Uso:
//   node render.js piezas.json salida/
//
// piezas.json es una lista de piezas:
//   [
//     { "plantilla": "plantillas/placa.html", "salida": "placa-01.png",
//       "datos": { "titulo": "…", "texto": "", "etiqueta": "Novedad", "cta": "", "imagen": "fotos/a.jpg",
//                  "imagen_pos": "center 30%", "firma": "marca.com" } }
//   ]
// - Las rutas de plantilla e imagen son relativas al JSON (o URLs / data URLs).
// - Falta un campo de la plantilla → error (los opcionales se pasan como "").
// - Se abre el HTML junto a la plantilla para que las rutas ../tema/ funcionen.
// - Se espera la carga de fuentes y, si la plantilla lo usa, el atributo data-listo.
// ---------------------------------------------------------------------------
const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

const esc = v => String(v).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

function rellenar(html, datos, nombre) {
  return html.replace(/\{\{(\w+)\}\}/g, (_, k) => {
    if (!(k in datos)) throw new Error(`Falta el dato "${k}" para ${nombre}`);
    return esc(datos[k]);
  });
}

function resolverImagenes(datos, baseDir) {
  const out = { ...datos };
  for (const [k, v] of Object.entries(out)) {
    if (/^(imagen|foto)(_\d+)?$/.test(k) && v && !/^(https?|file|data):/i.test(v)) {
      out[k] = pathToFileURL(path.resolve(baseDir, v)).href;
    }
  }
  return out;
}

async function main() {
  const [jsonPath, salida = 'salida'] = process.argv.slice(2);
  if (!jsonPath) { console.error('Uso: node render.js piezas.json carpeta-salida'); process.exit(1); }
  const baseDir = path.dirname(path.resolve(jsonPath));
  const piezas = JSON.parse(fs.readFileSync(jsonPath, 'utf8'));
  fs.mkdirSync(salida, { recursive: true });

  const browser = await chromium.launch();
  const page = await browser.newPage({ deviceScaleFactor: 1 });
  try {
    for (const p of piezas) {
      const plantilla = path.resolve(baseDir, p.plantilla);
      const html = rellenar(fs.readFileSync(plantilla, 'utf8'), resolverImagenes(p.datos, baseDir), p.plantilla);
      const tmp = path.join(path.dirname(plantilla), `.render-${process.pid}.html`);
      fs.writeFileSync(tmp, html);
      try {
        await page.goto(pathToFileURL(tmp).href, { waitUntil: 'networkidle' });
        await page.evaluate(() => document.fonts.ready);
        const usaListo = /data-listo/.test(html);
        if (usaListo) await page.waitForSelector('html[data-listo]', { timeout: 10000 });
        const marco = await page.$('[data-marco]');
        if (!marco) throw new Error(`${p.plantilla} no tiene un elemento con data-marco`);
        const destino = path.join(salida, p.salida || path.basename(p.plantilla, '.html') + '.png');
        await marco.screenshot({ path: destino });
        console.log('✓', destino);
      } finally {
        fs.unlinkSync(tmp);
      }
    }
  } finally {
    await browser.close();
  }
}

main().catch(e => { console.error(e.message); process.exit(1); });
