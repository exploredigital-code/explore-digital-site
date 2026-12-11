import type { MetadataRoute } from 'next'
import { LOCALES, SITE_URL, languageAlternates } from '@/lib/site'
import { paginas } from '@/components/site-novo/fragmento'
import { blogPosts } from '@/data/blog-posts'

/**
 * Mapa do site para os três idiomas.
 *
 * O blog EN/ES fica de fora enquanto os 60 posts existirem só em português:
 * publicar a mesma URL traduzida na interface mas com o texto em PT é conteúdo
 * duplicado e desperdiça orçamento de rastreio.
 */

type Entry = {
  path: string
  priority: number
  changeFrequency: MetadataRoute.Sitemap[number]['changeFrequency']
  /** Fora do sitemap em EN/ES (conteúdo ainda não traduzido). */
  ptOnly?: boolean
}

export default function sitemap(): MetadataRoute.Sitemap {
  const lastModified = new Date()

  // Site novo: home, os quatro produtos e o portfólio. Serviços, consultoria,
  // plano de ação, sobre e carreiras saíram e respondem 301 (next.config.ts).
  const staticPages: Entry[] = [
    { path: '',                    priority: 1.0, changeFrequency: 'weekly'  },
    { path: '/conteudo',           priority: 0.9, changeFrequency: 'monthly' },
    { path: '/sites',              priority: 0.9, changeFrequency: 'monthly' },
    { path: '/estrategia-90-dias', priority: 0.9, changeFrequency: 'monthly' },
    { path: '/setup-de-abertura',  priority: 0.9, changeFrequency: 'monthly' },
    { path: '/calendario-2027',    priority: 0.8, changeFrequency: 'monthly' },
    { path: '/portfolio',          priority: 0.8, changeFrequency: 'monthly' },
    { path: '/blog',               priority: 0.7, changeFrequency: 'weekly', ptOnly: true },
  ]

  // Um case por página gerada em content/site-novo.
  const projectPages: Entry[] = paginas()
    .filter(p => p.pagina.startsWith('portfolio-'))
    .map(p => ({ path: `/portfolio/${p.pagina.slice('portfolio-'.length)}`, priority: 0.7, changeFrequency: 'monthly' }))

  const blogPages: Entry[] = blogPosts.map(p => ({
    path: `/blog/${p.slug}`,
    priority: 0.6,
    changeFrequency: 'monthly',
    ptOnly: true,
  }))

  const all = [...staticPages, ...projectPages, ...blogPages]

  return all.flatMap(entry =>
    LOCALES
      .filter(locale => !entry.ptOnly || locale === 'pt')
      .map(locale => ({
        url: `${SITE_URL}/${locale}${entry.path}`,
        lastModified,
        changeFrequency: entry.changeFrequency,
        priority: entry.priority,
        ...(entry.ptOnly ? {} : { alternates: { languages: languageAlternates(entry.path) } }),
      }))
  )
}
