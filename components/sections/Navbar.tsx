'use client'

import { useState, useEffect, useRef } from 'react'
import { useLocale, useTranslations } from 'next-intl'
import { usePathname } from 'next/navigation'
import Link from 'next/link'
import { Logo } from '@/components/ui/Logo'
import { motion, AnimatePresence } from 'framer-motion'
import { cn } from '@/lib/utils'
import { Button } from '@/components/ui/Button'
import { LOCALES } from '@/lib/site'

const WA = 'https://wa.me/+5585991043067?text='

/**
 * Menu do site novo (etapa 1).
 *
 * Os quatro produtos ganham página própria na etapa 3. Até lá, cada item
 * aponta para a página atual que trata do assunto, para nenhum link do menu
 * cair em 404. Trocar só o `href` quando as páginas novas existirem.
 *
 * "Sobre", "Blog" e "Carreiras" saíram do menu e vivem no rodapé.
 */
export function Navbar() {
  const t = useTranslations('nav')
  const pathname = usePathname()
  const locale = useLocale()
  const [scrolled, setScrolled] = useState(false)
  const [menuOpen, setMenuOpen] = useState(false)
  const botaoRef = useRef<HTMLButtonElement | null>(null)

  useEffect(() => {
    const handler = () => setScrolled(window.scrollY > 30)
    handler()
    window.addEventListener('scroll', handler, { passive: true })
    return () => window.removeEventListener('scroll', handler)
  }, [])

  useEffect(() => {
    document.body.style.overflow = menuOpen ? 'hidden' : ''
    return () => { document.body.style.overflow = '' }
  }, [menuOpen])

  // Escape fecha o painel e devolve o foco para o hambúrguer.
  useEffect(() => {
    if (!menuOpen) return
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') {
        setMenuOpen(false)
        botaoRef.current?.focus()
      }
    }
    document.addEventListener('keydown', onKey)
    return () => document.removeEventListener('keydown', onKey)
  }, [menuOpen])

  const navLinks = [
    { href: `/${locale}/servicos/captacao-video`, label: t('conteudo') },
    { href: `/${locale}/servicos/web-design`,     label: t('sites') },
    { href: `/${locale}/servicos`,                label: t('estrategia') },
    { href: `/${locale}/servicos#setup`,          label: t('setup') },
    { href: `/${locale}/portfolio`,               label: t('portfolio') },
  ]

  const isActive = (href: string) => {
    const base = href.split('#')[0]
    return base !== `/${locale}/servicos` && pathname.startsWith(base)
  }

  const waHref = WA + encodeURIComponent(t('wa_msg'))

  // Troca o idioma mantendo a página. Navegação completa de propósito: o
  // next-intl relê as mensagens no servidor e o <html lang> muda junto.
  const hrefFor = (loc: string) => {
    const novo = pathname.replace(/^\/(pt|en|es)(?=\/|$)/, `/${loc}`)
    return novo === pathname && !pathname.startsWith(`/${loc}`) ? `/${loc}` : novo
  }

  const LangSwitch = ({ className }: { className?: string }) => (
    <div role="group" aria-label={t('idioma')} className={cn('glass flex items-center gap-0.5 rounded-full p-1', className)}>
      {LOCALES.map(loc => {
        const ativo = loc === locale
        return (
          <a
            key={loc}
            href={hrefFor(loc)}
            hrefLang={loc}
            lang={loc}
            aria-current={ativo ? 'true' : undefined}
            onClick={() => setMenuOpen(false)}
            className={cn(
              'min-w-[34px] rounded-full px-2 py-1.5 text-center text-[12px] font-bold tracking-[0.08em] uppercase transition-colors',
              ativo ? 'bg-menta/15 text-menta' : 'text-menta-fraca hover:text-menta'
            )}
          >
            {loc}
          </a>
        )
      })}
    </div>
  )

  return (
    <>
      <nav
        className={cn(
          'fixed top-0 left-0 right-0 z-50 transition-colors duration-300',
          'flex items-center justify-between gap-3 px-4 sm:px-6 lg:px-14 h-[72px] lg:h-[76px]',
          scrolled || menuOpen ? 'glass-bar' : 'bg-transparent'
        )}
      >
        <Link href={`/${locale}`} className="flex items-center gap-3 shrink-0" aria-label="Explore Digital">
          <Logo priority className="h-[36px] sm:h-[42px]" />
        </Link>

        <div className="hidden lg:flex items-center gap-7">
          {navLinks.map(link => (
            <Link
              key={link.label}
              href={link.href}
              aria-current={isActive(link.href) ? 'page' : undefined}
              className={cn(
                'nav-link text-[15px] font-medium transition-colors duration-200',
                isActive(link.href) ? 'text-menta' : 'text-menta-fraca hover:text-menta'
              )}
            >
              {link.label}
            </Link>
          ))}
        </div>

        <div className="hidden lg:flex items-center gap-4">
          <LangSwitch />
          <Button href={waHref} target="_blank" rel="noopener noreferrer" size="sm" className="rounded-full">
            {t('falar')}
          </Button>
        </div>

        <div className="flex lg:hidden items-center gap-2">
          <LangSwitch />
          <button
            ref={botaoRef}
            onClick={() => setMenuOpen(!menuOpen)}
            className="glass flex h-11 w-11 shrink-0 flex-col items-center justify-center gap-[5px] rounded-full"
            aria-label={menuOpen ? t('menu_close') : t('menu_open')}
            aria-expanded={menuOpen}
            aria-controls="menu-mobile"
          >
            <span className={cn('w-5 h-0.5 bg-menta transition-all duration-300', menuOpen && 'rotate-45 translate-y-[7px]')} />
            <span className={cn('w-5 h-0.5 bg-menta transition-all duration-300', menuOpen && 'opacity-0')} />
            <span className={cn('w-5 h-0.5 bg-menta transition-all duration-300', menuOpen && '-rotate-45 -translate-y-[7px]')} />
          </button>
        </div>
      </nav>

      <AnimatePresence>
        {menuOpen && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.2 }}
            id="menu-mobile"
            role="dialog"
            aria-modal="true"
            aria-label={t('menu_open')}
            className="fixed inset-0 z-40 bg-verde flex flex-col items-center justify-center gap-2 px-6 lg:hidden"
          >
            {navLinks.map((link, i) => (
              <motion.div
                key={link.label}
                initial={{ opacity: 0, y: 24 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: i * 0.05 + 0.08 }}
              >
                <Link
                  href={link.href}
                  onClick={() => setMenuOpen(false)}
                  className="block py-1.5 text-center text-[28px] font-bold text-menta transition-colors hover:text-verde-luz"
                >
                  {link.label}
                </Link>
              </motion.div>
            ))}
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.32 }}
              className="mt-8"
            >
              <Button href={waHref} target="_blank" rel="noopener noreferrer" size="lg" className="rounded-full" onClick={() => setMenuOpen(false)}>
                {t('falar')}
              </Button>
            </motion.div>
          </motion.div>
        )}
      </AnimatePresence>
    </>
  )
}
