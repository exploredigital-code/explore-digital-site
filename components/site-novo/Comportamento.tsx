'use client'

import { useEffect } from 'react'
import { usePathname } from 'next/navigation'
import { useLocale } from 'next-intl'

const WA = 'https://wa.me/+5585991043067?text='

const TXT: Record<string, { pedido: string; cidade: string; mes: string; nome: string; whats: string; enviado: string; banner: string; reel: string }> = {
  pt: { pedido: 'Oi! Quero verificar disponibilidade para o pacote de 4 vídeos.', cidade: 'Cidade', mes: 'Mês', nome: 'Nome', whats: 'WhatsApp', enviado: 'Abrindo o WhatsApp', banner: 'Banner', reel: 'Reel' },
  en: { pedido: 'Hi! I want to check availability for the 4-video package.', cidade: 'City', mes: 'Month', nome: 'Name', whats: 'WhatsApp', enviado: 'Opening WhatsApp', banner: 'Banner', reel: 'Reel' },
  es: { pedido: '¡Hola! Quiero consultar disponibilidad para el paquete de 4 videos.', cidade: 'Ciudad', mes: 'Mes', nome: 'Nombre', whats: 'WhatsApp', enviado: 'Abriendo WhatsApp', banner: 'Banner', reel: 'Reel' },
}

/**
 * O comportamento do rascunho, ligado ao HTML gerado: aparição suave dos
 * blocos, carrossel de banners da home, formulário de datas (manda para o
 * WhatsApp com os dados preenchidos) e reels do Vimeo que só carregam o
 * player depois do toque. Roda de novo a cada troca de página.
 */
export function Comportamento() {
  const pathname = usePathname()
  const locale = useLocale()

  useEffect(() => {
    const t = TXT[locale] ?? TXT.pt
    const limpar: (() => void)[] = []
    const raiz = document.querySelector('main.sn')
    if (!raiz) return
    document.documentElement.classList.add('js')

    // Aparição dos blocos
    const els = raiz.querySelectorAll<HTMLElement>('.rv')
    if ('IntersectionObserver' in window) {
      const io = new IntersectionObserver(es => es.forEach(x => {
        if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target) }
      }), { threshold: 0.08 })
      els.forEach(el => io.observe(el))
      limpar.push(() => io.disconnect())
    } else els.forEach(el => el.classList.add('in'))
    const seguranca = window.setTimeout(() => els.forEach(el => el.classList.add('in')), 2500)
    limpar.push(() => clearTimeout(seguranca))

    // Formulário de datas: abre o WhatsApp com o pedido montado
    const f = raiz.querySelector<HTMLFormElement>('#f')
    if (f) {
      const onSubmit = (e: Event) => {
        e.preventDefault()
        const d = new FormData(f)
        const msg = [t.pedido, `${t.cidade}: ${d.get('c') ?? ''}`, `${t.mes}: ${d.get('m') ?? ''}`, `${t.nome}: ${d.get('n') ?? ''}`, `${t.whats}: ${d.get('w') ?? ''}`].join('\n')
        window.open(WA + encodeURIComponent(msg), '_blank', 'noopener,noreferrer')
        const ok = raiz.querySelector<HTMLElement>('#ok')
        if (ok) ok.style.display = 'block'
      }
      f.addEventListener('submit', onSubmit)
      limpar.push(() => f.removeEventListener('submit', onSubmit))
    }

    // Carrossel de banners
    const sl = raiz.querySelector<HTMLElement>('#slides')
    const dots = raiz.querySelector<HTMLElement>('#dots')
    if (sl && dots) {
      const n = sl.children.length
      let i = 0
      let timer: number | undefined
      dots.innerHTML = ''
      const rm = matchMedia('(prefers-reduced-motion: reduce)').matches
      const mark = () => [...dots.children].forEach((d, k) => d.setAttribute('aria-current', k === i ? 'true' : 'false'))
      const rs = () => { clearInterval(timer); if (!rm) timer = window.setInterval(() => go(i + 1), 7000) }
      const go = (k: number) => { i = (k + n) % n; sl.scrollTo({ left: sl.clientWidth * i, behavior: 'smooth' }); mark(); rs() }
      for (let k = 0; k < n; k++) {
        const d = document.createElement('button')
        d.type = 'button'
        d.setAttribute('aria-label', `${t.banner} ${k + 1}`)
        d.addEventListener('click', () => go(k))
        dots.appendChild(d)
      }
      const onScroll = () => { const k = Math.round(sl.scrollLeft / sl.clientWidth); if (k !== i) { i = k; mark() } }
      const onKey = (e: KeyboardEvent) => {
        const alvo = e.target as HTMLElement | null
        if (alvo && /INPUT|SELECT|TEXTAREA/.test(alvo.tagName)) return
        if (e.key === 'ArrowRight') go(i + 1)
        if (e.key === 'ArrowLeft') go(i - 1)
      }
      const parar = () => clearInterval(timer)
      sl.addEventListener('scroll', onScroll, { passive: true })
      sl.addEventListener('mouseenter', parar)
      sl.addEventListener('mouseleave', rs)
      document.addEventListener('keydown', onKey)
      const prev = raiz.querySelector<HTMLElement>('#prev'), next = raiz.querySelector<HTMLElement>('#next')
      const p = () => go(i - 1), nx = () => go(i + 1)
      prev?.addEventListener('click', p); next?.addEventListener('click', nx)
      mark(); rs()
      limpar.push(() => {
        clearInterval(timer)
        sl.removeEventListener('scroll', onScroll); sl.removeEventListener('mouseenter', parar); sl.removeEventListener('mouseleave', rs)
        document.removeEventListener('keydown', onKey)
        prev?.removeEventListener('click', p); next?.removeEventListener('click', nx)
      })
    }

    // Reels do Vimeo: capa pelo oEmbed, player só no toque
    raiz.querySelectorAll<HTMLButtonElement>('.vimeo[data-vimeo]').forEach(b => {
      const id = b.dataset.vimeo
      if (!id) return
      fetch(`https://vimeo.com/api/oembed.json?url=https://vimeo.com/${id}&width=480`)
        .then(r => (r.ok ? r.json() : null))
        .then(d => { if (d?.thumbnail_url) b.style.backgroundImage = `url(${d.thumbnail_url})` })
        .catch(() => {})
      const tocar = () => {
        if (b.classList.contains('on')) return
        b.classList.add('on')
        const fr = document.createElement('iframe')
        fr.src = `https://player.vimeo.com/video/${id}?autoplay=1&title=0&byline=0&portrait=0&dnt=1`
        fr.allow = 'autoplay; fullscreen; picture-in-picture'
        fr.title = `${t.reel}`
        b.appendChild(fr)
      }
      b.addEventListener('click', tocar)
      limpar.push(() => b.removeEventListener('click', tocar))
    })

    // Portfólio da home: setas e barra de progresso da rolagem lateral
    const tr = raiz.querySelector<HTMLElement>('#ptrack')
    if (tr) {
      const prev = raiz.querySelector<HTMLButtonElement>('#pprev')
      const next = raiz.querySelector<HTMLButtonElement>('#pnext')
      const bar = raiz.querySelector<HTMLElement>('#pbar')
      const passo = () => {
        const c = tr.querySelector<HTMLElement>('.pcard')
        return c ? c.offsetWidth + parseFloat(getComputedStyle(tr).columnGap || '24') : tr.clientWidth
      }
      const atualizar = () => {
        const max = tr.scrollWidth - tr.clientWidth
        const vis = tr.scrollWidth ? tr.clientWidth / tr.scrollWidth : 1
        if (bar) {
          bar.style.width = `${Math.min(100, vis * 100)}%`
          bar.style.left = `${max > 0 ? (tr.scrollLeft / max) * (100 - vis * 100) : 0}%`
        }
        if (prev) prev.disabled = tr.scrollLeft <= 2
        if (next) next.disabled = tr.scrollLeft >= max - 2
      }
      const ir = (d: number) => () => tr.scrollBy({ left: d * passo(), behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' })
      const voltar = ir(-1), avancar = ir(1)
      prev?.addEventListener('click', voltar)
      next?.addEventListener('click', avancar)
      tr.addEventListener('scroll', atualizar, { passive: true })
      window.addEventListener('resize', atualizar)
      atualizar()
      limpar.push(() => {
        prev?.removeEventListener('click', voltar)
        next?.removeEventListener('click', avancar)
        tr.removeEventListener('scroll', atualizar)
        window.removeEventListener('resize', atualizar)
      })
    }

    return () => limpar.forEach(fn => fn())
  }, [pathname, locale])

  return null
}
