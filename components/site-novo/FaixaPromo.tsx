'use client'

import { useEffect, useState } from 'react'
import { useLocale } from 'next-intl'
import { campanhaAtiva, type Campanha } from '@/lib/promocoes'

/**
 * Faixa laranja acima do menu. A campanha é escolhida no navegador, pela data
 * de hoje, porque as páginas são geradas no build e a faixa precisa trocar
 * sozinha quando uma campanha começa ou termina, sem novo deploy.
 *
 * A altura vai para --faixa, que o body usa como respiro no topo.
 */
export function FaixaPromo() {
  const locale = useLocale() as 'pt' | 'en' | 'es'
  const [c, setC] = useState<Campanha | undefined>()

  useEffect(() => { setC(campanhaAtiva()) }, [])
  useEffect(() => {
    document.documentElement.style.setProperty('--faixa', c ? '36px' : '0px')
    return () => { document.documentElement.style.setProperty('--faixa', '0px') }
  }, [c])

  if (!c) return null
  const texto = c.texto[locale] ?? c.texto.pt
  const href = c.link ? (c.link.startsWith('http') ? c.link : `/${locale}${c.link}`) : undefined
  return (
    <div className="flex h-9 items-center justify-center gap-3 overflow-hidden bg-sol px-4 text-center text-[12px] font-semibold text-verde sm:text-[13px]">
      <span className="truncate">{texto}</span>
      {c.cupom && <span className="shrink-0 rounded-full bg-verde px-2.5 py-0.5 text-[11px] tracking-[0.08em] text-menta">{c.cupom}</span>}
      {href && c.chamada && (
        <a href={href} className="hidden shrink-0 underline underline-offset-2 sm:inline">{c.chamada[locale] ?? c.chamada.pt}</a>
      )}
    </div>
  )
}
