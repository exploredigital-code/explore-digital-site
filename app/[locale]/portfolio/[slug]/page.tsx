import type { Metadata } from 'next'
import { notFound } from 'next/navigation'
import { Pagina, metadataDe } from '@/components/site-novo/Pagina'
import { paginas } from '@/components/site-novo/fragmento'
import { LOCALES } from '@/lib/site'

interface Props { params: Promise<{ slug: string; locale: string }> }

const cases = () => paginas().filter(p => p.pagina.startsWith('portfolio-'))

export function generateStaticParams() {
  return LOCALES.flatMap(locale => cases().map(p => ({ locale, slug: p.pagina.slice('portfolio-'.length) })))
}

// Só os cases gerados existem. Slug antigo que saiu do portfólio tem 301 no next.config.
export const dynamicParams = false

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug, locale } = await params
  const c = cases().find(p => p.pagina === `portfolio-${slug}`)
  if (!c) return {}
  return metadataDe(`portfolio-${slug}`, locale, `/portfolio/${slug}`, { titulo: c.titulo, descricao: c.descricao ?? c.titulo })
}

export default async function Page({ params }: Props) {
  const { slug, locale } = await params
  if (!cases().some(p => p.pagina === `portfolio-${slug}`)) notFound()
  return <Pagina pagina={`portfolio-${slug}`} locale={locale} />
}
