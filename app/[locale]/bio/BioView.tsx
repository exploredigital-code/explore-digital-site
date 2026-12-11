'use client'

import Link from 'next/link'
import Image from 'next/image'
import { Logo } from '@/components/ui/Logo'
import { useLocale, useTranslations } from 'next-intl'
import { motion } from 'framer-motion'
import { cn } from '@/lib/utils'
import { SkipLink } from '@/components/ui/SkipLink'

const WA_BASE = 'https://wa.me/+5585991043067?text='
const EMAIL = 'agencia.exploredigital@gmail.com'
const INSTAGRAM = 'https://instagram.com/somosexplore'
const LINKEDIN = 'https://linkedin.com/company/explore-digital'

const NOISE_BG = `url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='200' height='200' filter='url(%23n)'/%3E%3C/svg%3E")`

type BioItem = { key: string; title: string; desc: string; badge?: string }

/* ─────────────────────────────── página ─────────────────────────────── */

export function BioView() {
  const t = useTranslations('bio')
  const locale = useLocale()
  const items = t.raw('items') as BioItem[]

  const produtos = t.raw('produtos') as BioItem[]

  /**
   * Link interno já sai marcado com a origem.
   *
   * Não há analytics instalado ainda, e o parâmetro não muda comportamento
   * nenhum: existe para que, quando entrar, o tráfego do link da bio do
   * Instagram já esteja separado do resto sem precisar mexer nesta página.
   *
   * O WhatsApp fica de fora de propósito. O `wa.me` só aceita `text`, e
   * pendurar um marcador ali sujaria a mensagem que a pessoa envia. A origem
   * já é identificável de outro jeito: a mensagem da agenda é exclusiva daqui.
   */
  const comOrigem = (caminho: string) => `${caminho}?origem=bio`

  const hrefFor = (key: string) => {
    switch (key) {
      case 'calendario': return comOrigem(`/${locale}/calendario-2027`)
      case 'gratis': return comOrigem(`/${locale}/calendario-2027`) + '#gratis'
      case 'whatsapp': return WA_BASE + encodeURIComponent(t('wa_message'))
      default: return comOrigem(`/${locale}`)
    }
  }

  const socials = [
    { href: INSTAGRAM, label: 'Instagram', icon: (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" aria-hidden>
        <rect x="2.5" y="2.5" width="19" height="19" rx="5.5" />
        <circle cx="12" cy="12" r="4.2" />
        <circle cx="17.4" cy="6.6" r="1.1" fill="currentColor" stroke="none" />
      </svg>
    ) },
    { href: LINKEDIN, label: 'LinkedIn', icon: (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden>
        <path d="M4.98 3.5a2.5 2.5 0 100 5 2.5 2.5 0 000-5zM3 9h4v12H3zM10 9h3.8v1.7h.05c.53-.95 1.83-1.95 3.76-1.95C21.4 8.75 22 11 22 14.1V21h-4v-6.1c0-1.45-.03-3.32-2.05-3.32-2.05 0-2.37 1.58-2.37 3.21V21h-3.6z" />
      </svg>
    ) },
    { href: `mailto:${EMAIL}`, label: 'E-mail', icon: (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden>
        <rect x="2.5" y="4.5" width="19" height="15" rx="2.5" />
        <polyline points="3,6 12,13 21,6" />
      </svg>
    ) },
  ]

  return (
    <>
    <SkipLink />
    <main className="min-h-[100dvh] bg-verde relative overflow-hidden flex flex-col">
      <div className="absolute inset-0 bg-[radial-gradient(ellipse_90%_50%_at_50%_0%,#2D5238,transparent_65%)] opacity-60 pointer-events-none" />
      <div className="absolute inset-0 bg-[radial-gradient(ellipse_70%_40%_at_50%_100%,#2A4233,transparent_70%)] opacity-50 pointer-events-none" />
      <div className="absolute inset-0 opacity-[0.05] pointer-events-none" style={{ backgroundImage: NOISE_BG, backgroundSize: '200px' }} />

      <div className="relative z-10 flex-1 flex flex-col justify-center w-full max-w-[480px] mx-auto px-5 py-7 sm:py-12">

        {/* ── topo ── */}
        <motion.div
          initial={false}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5, ease: [0.22, 1, 0.36, 1] }}
          className="flex flex-col items-center text-center mb-7"
        >
          {/* O logo sempre foi o título desta página, só não estava marcado
              como tal: a página inteira não tinha <h1> nenhum.

              O texto do título é o `<span>` escondido, não o `alt` da imagem.
              Um <h1> cujo único conteúdo é uma imagem tem texto vazio para
              qualquer auditoria que leia o DOM, e o `alt` some se a imagem
              carregar mas o CSS não. Com o texto no span, a imagem passa a ser
              decorativa (`alt=""`) e o nome acessível não sai duplicado.

              Nada muda na tela, então a página continua cabendo sem rolagem
              em 390x844. */}
          <h1 className="mb-4">
            <Logo alt="" priority className="h-[46px]" />
            <span className="sr-only">Explore Digital</span>
          </h1>
          <span className="text-[13px] font-semibold tracking-wide text-verde-luz">{t('handle')}</span>
          <p className="text-[14.5px] leading-[1.55] text-menta-fraca mt-2.5 max-w-[300px]">{t('tagline')}</p>
        </motion.div>

        {/* ── links ──
            Lista simples, não cards de site em miniatura. Sem ícone: lupa,
            quadradinho e calendário são genéricos, não distinguem um item do
            outro e comem largura numa tela de 390px.

            Dois links no topo: contato (destaque em laranja cheio, texto verde)
            e as soluções (o site). Abaixo, os produtos em dois blocos com a
            capa do PDF. Ordem e destaque a pedido do João (11/12/2026). */}
        <nav id="conteudo" tabIndex={-1} className="flex flex-col gap-2.5">
          {items.map((item, i) => {
            const destaque = item.key === 'whatsapp'
            const href = hrefFor(item.key)
            const externo = href.startsWith('http')

            const conteudo = (
              <>
                <span className="flex-1 min-w-0">
                  <span className="flex flex-wrap items-center gap-x-2.5 gap-y-1">
                    <span className={cn('text-[16px] font-bold leading-tight', destaque ? 'text-verde' : 'text-menta')}>
                      {item.title}
                    </span>
                    {item.badge && (
                      <span className={cn('shrink-0 rounded-full px-2.5 py-[3px] text-[10px] font-semibold uppercase tracking-[0.06em]', destaque ? 'bg-verde text-menta' : 'bg-verde/60 text-verde-luz')}>
                        {item.badge}
                      </span>
                    )}
                  </span>
                  {item.desc && (
                    <span className={cn('block text-[13px] leading-snug mt-1', destaque ? 'text-verde' : 'text-menta-fraca')}>
                      {item.desc}
                    </span>
                  )}
                </span>
              </>
            )

            const classe = cn(
              'group flex items-center w-full rounded-2xl px-5 py-4 min-h-[64px]',
              'border transition-all duration-200 active:scale-[0.985]',
              destaque
                ? 'bg-sol border-sol hover:bg-[#EC8B48] hover:border-[#EC8B48]'
                : 'bg-white/[0.06] border-white/[0.14] hover:bg-white/[0.11] hover:border-white/30'
            )

            return (
              <motion.div
                key={item.key}
                initial={false}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.4, delay: 0.12 + i * 0.06, ease: [0.22, 1, 0.36, 1] }}
              >
                {externo ? (
                  <a href={href} target="_blank" rel="noopener noreferrer" className={classe}>
                    {conteudo}
                  </a>
                ) : (
                  <Link href={href} className={classe}>
                    {conteudo}
                  </Link>
                )}
              </motion.div>
            )
          })}
        </nav>

        {/* ── produtos: dois blocos com capa ── */}
        <motion.section
          initial={false}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.4, delay: 0.3, ease: [0.22, 1, 0.36, 1] }}
          className="mt-7"
          aria-labelledby="bio-produtos"
        >
          <h2 id="bio-produtos" className="text-[12px] font-semibold uppercase tracking-[0.12em] text-verde-luz mb-3 px-1">
            {t('produtos_titulo')}
          </h2>
          <div className="grid grid-cols-2 gap-2.5">
            {produtos.map(p => (
              <Link
                key={p.key}
                href={hrefFor(p.key)}
                className="group flex flex-col rounded-2xl overflow-hidden border border-white/[0.14] bg-white/[0.06] hover:bg-white/[0.11] hover:border-white/30 transition-all duration-200 active:scale-[0.985]"
              >
                <Image
                  sizes="(max-width: 480px) 45vw, 220px"
                  src={`/site-novo/calendario/capa-bio-${p.key === 'gratis' ? 'feriados' : 'calendario'}.jpg`}
                  alt=""
                  width={420}
                  height={594}
                  className="w-full aspect-[420/594] object-cover object-top"
                />
                <span className="flex flex-col gap-1.5 p-3">
                  <span className="text-[14px] font-bold leading-tight text-menta [text-wrap:balance]">{p.title}</span>
                  {p.badge && (
                    <span className="self-start rounded-full px-2.5 py-[3px] text-[10px] font-semibold uppercase tracking-[0.06em] bg-verde/60 text-verde-luz">
                      {p.badge}
                    </span>
                  )}
                </span>
              </Link>
            ))}
          </div>
        </motion.section>

        {/* ── rodapé ── */}
        <motion.div
          initial={false}
          animate={{ opacity: 1 }}
          transition={{ duration: 0.5, delay: 0.55 }}
          className="flex flex-col items-center gap-3.5 mt-7"
        >
          <div className="flex items-center gap-2">
            {socials.map(s => (
              <a
                key={s.label}
                href={s.href}
                target={s.href.startsWith('http') ? '_blank' : undefined}
                rel={s.href.startsWith('http') ? 'noopener noreferrer' : undefined}
                aria-label={s.label}
                className="w-11 h-11 rounded-full bg-white/[0.05] border border-white/[0.1] flex items-center justify-center text-menta-fraca hover:text-menta hover:bg-white/[0.1] hover:border-white/25 active:scale-95 transition-all duration-200"
              >
                {s.icon}
              </a>
            ))}
          </div>
          <p className="text-[11.5px] text-menta-fraca tracking-wide text-center">
            © {new Date().getFullYear()} Explore Digital · {t('rights')}
          </p>
        </motion.div>
      </div>
    </main>
    </>
  )
}
