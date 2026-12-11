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
  return metadataDe('calendario-2027', locale, '/calendario-2027')
}

export default async function Page({ params }: Props) {
  const { locale } = await params
  return <Pagina pagina="calendario-2027" locale={locale} />
}
