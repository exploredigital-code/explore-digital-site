import type { Metadata } from 'next'
import { Pagina, metadataDe } from '@/components/site-novo/Pagina'
import { LOCALES } from '@/lib/site'

interface Props { params: Promise<{ locale: string }> }

// Gerada no build: o HTML vem de content/site-novo e não muda por visita.
export function generateStaticParams() {
  return LOCALES.map(locale => ({ locale }))
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { locale } = await params
  return metadataDe('estrategia-90-dias', locale, '/estrategia-90-dias')
}

export default async function Page({ params }: Props) {
  const { locale } = await params
  return <Pagina pagina="estrategia-90-dias" locale={locale} />
}
