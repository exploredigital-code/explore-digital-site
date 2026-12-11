import fs from 'node:fs'
import path from 'node:path'

/**
 * Páginas do site novo: o HTML de cada uma é gerado por
 * scripts/site-novo/gerar.py (português) e scripts/site-novo/traduzir.py
 * (inglês e espanhol), e lido aqui no build. Sem tradução, cai no português.
 */
const PASTA = path.join(process.cwd(), 'content', 'site-novo')
const WA = 'https://wa.me/+5585991043067?text='

export type Meta = Record<string, Record<string, [string, string]>>

export function lerFragmento(pagina: string, locale: string, waMsg: string): string | null {
  for (const l of [locale, 'pt']) {
    const f = path.join(PASTA, l, `${pagina}.html`)
    if (fs.existsSync(f)) {
      return fs.readFileSync(f, 'utf8')
        .replaceAll('__L__', locale)
        .replaceAll('__WA__', WA + encodeURIComponent(waMsg))
    }
  }
  return null
}

export function paginas(): { pagina: string; titulo: string; descricao?: string }[] {
  return JSON.parse(fs.readFileSync(path.join(PASTA, 'paginas.json'), 'utf8'))
}

export function meta(pagina: string, locale: string): { titulo: string; descricao: string } | null {
  const m: Meta = JSON.parse(fs.readFileSync(path.join(PASTA, 'meta.json'), 'utf8'))
  const v = m[pagina]?.[locale] ?? m[pagina]?.pt
  return v ? { titulo: v[0], descricao: v[1] } : null
}
