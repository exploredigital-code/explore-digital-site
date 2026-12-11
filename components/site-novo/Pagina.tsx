import { notFound } from 'next/navigation'
import { getTranslations } from 'next-intl/server'
import type { Metadata } from 'next'
import { Navbar } from '@/components/sections/Navbar'
import { Footer } from '@/components/sections/Footer'
import { SkipLink } from '@/components/ui/SkipLink'
import { canonical, languageAlternates } from '@/lib/site'
import { lerFragmento, meta } from './fragmento'
import { Comportamento } from './Comportamento'

/** Página do site novo: menu e rodapé em React, corpo gerado do rascunho. */
export async function Pagina({ pagina, locale }: { pagina: string; locale: string }) {
  const t = await getTranslations({ locale, namespace: 'nav' })
  const html = lerFragmento(pagina, locale, t('wa_msg'))
  if (!html) notFound()
  return (
    <>
      <SkipLink />
      <Navbar />
      <main id="conteudo" tabIndex={-1} className="sn" dangerouslySetInnerHTML={{ __html: html }} />
      <Comportamento />
      <Footer />
    </>
  )
}

export function metadataDe(pagina: string, locale: string, caminho: string, fallback?: { titulo: string; descricao: string }): Metadata {
  const m = meta(pagina, locale) ?? fallback
  return {
    ...(m ? { title: m.titulo, description: m.descricao } : {}),
    alternates: { canonical: canonical(locale, caminho), languages: languageAlternates(caminho) },
    openGraph: m ? { title: m.titulo, description: m.descricao, siteName: 'Explore Digital', locale, images: ['/site-novo/hero.jpg'] } : undefined,
  }
}
