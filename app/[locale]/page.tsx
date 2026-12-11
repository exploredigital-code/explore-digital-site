import type { Metadata } from 'next'
import { Pagina, metadataDe } from '@/components/site-novo/Pagina'
import { LOCALES } from '@/lib/site'

interface Props { params: Promise<{ locale: string }> }

// Gerada no build: o HTML vem de content/site-novo e não muda por visita.
export function generateStaticParams() {
  return LOCALES.map(locale => ({ locale }))
}

// A home declara o próprio canonical: o do layout vazaria para as filhas.
export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { locale } = await params
  return metadataDe('home', locale, '')
}

export default async function Home({ params }: Props) {
  const { locale } = await params
  return <Pagina pagina="home" locale={locale} />
}
