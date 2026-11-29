// Checks one page without a full site build: Vue compiles it, containers balance, images and anchors exist.
// Usage: node scripts/check-page.mjs chapters/ch02.md
import fs from 'node:fs'
import path from 'node:path'
import { createMarkdownRenderer } from 'vitepress'
import { parse } from '@vue/compiler-dom'

const root = path.resolve(import.meta.dirname, '..')
const file = process.argv[2]
const src = fs.readFileSync(path.join(root, file), 'utf8')
const md = await createMarkdownRenderer(root, {}, '/')
const body = src.replace(/^---[\s\S]*?---\n/, '')
const env = { path: path.join(root, file), relativePath: file }
const problems = []

// Code includes (<<< @/path) exist.
for (const m of body.matchAll(/^<<<\s+@\/([^\s{#]+)/gm)) {
  if (!fs.existsSync(path.join(root, m[1]))) problems.push('MISSING SNIPPET: ' + m[1])
}

let html = ''
try { html = md.render(body, env) } catch (e) { problems.push('RENDER: ' + e.message) }

// Vue must be able to compile the rendered page.
try { parse(`<div>${html}</div>`, { onError: (e) => problems.push('VUE: ' + e.message + ' near ' + JSON.stringify(html.slice(Math.max(0, e.loc?.start.offset - 60), e.loc?.start.offset + 40))) }) }
catch (e) { problems.push('VUE: ' + e.message) }

// Containers balanced.
let depth = 0
for (const line of body.split('\n')) {
  if (/^:{3,}\s*[^:\s]/.test(line)) depth++
  else if (/^:{3,}\s*$/.test(line)) depth--
}
if (depth !== 0) problems.push(`CONTAINERS: unbalanced by ${depth}`)

// Images exist.
for (const m of body.matchAll(/!\[[^\]]*\]\((\/[^)\s]+\.(?:png|jpe?g|svg|webp|gif))[^)]*\)/gi)) {
  if (!fs.existsSync(path.join(root, 'public', decodeURIComponent(m[1])))) problems.push('MISSING IMAGE: ' + m[1])
}

// Same-page anchors exist.
const ids = new Set([...html.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]))
for (const m of body.matchAll(/\]\(#([^)\s]+)\)/g)) if (!ids.has(m[1])) problems.push('DEAD ANCHOR: #' + m[1])

// Leftovers from conversion.
for (const [re, label] of [[/@@/, 'converter marker'], [/^\*\*\s{2,}/m, 'bold-wrapped code line?'], [/^\s*·\s/m, 'Word bullet glyph']]) {
  const hit = body.match(re); if (hit) problems.push('LEFTOVER ' + label + ': ' + JSON.stringify(body.slice(hit.index, hit.index + 80)))
}
console.log(problems.length ? problems.join('\n') : 'OK ' + file)
process.exit(problems.length ? 1 : 0)
