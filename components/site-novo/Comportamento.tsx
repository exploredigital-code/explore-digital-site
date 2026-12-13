'use client'

import { useEffect } from 'react'
import { usePathname } from 'next/navigation'
import { useLocale } from 'next-intl'
import { rastrear } from '@/lib/pixel'

const WA = 'https://wa.me/+5585991043067?text='

const TXT: Record<string, { pedido: string; cidade: string; mes: string; nome: string; whats: string; enviado: string; banner: string; reel: string; lista_ok: string; lista_erro: string; lista_wa: string; lista_baixar: string }> = {
  pt: { pedido: 'Oi! Quero verificar disponibilidade para o pacote de 4 vídeos.', cidade: 'Cidade', mes: 'Mês', nome: 'Nome', whats: 'WhatsApp', enviado: 'Abrindo o WhatsApp', banner: 'Banner', reel: 'Reel', lista_ok: 'Pronto! O material também vai para o seu e-mail.', lista_baixar: 'Baixar agora', lista_erro: 'Não deu certo agora. Tente de novo em instantes.', lista_wa: 'Oi! Quero receber o material grátis Feriados e datas importantes 2027.' },
  en: { pedido: 'Hi! I want to check availability for the 4-video package.', cidade: 'City', mes: 'Month', nome: 'Name', whats: 'WhatsApp', enviado: 'Opening WhatsApp', banner: 'Banner', reel: 'Reel', lista_ok: 'Done! The guide is also on its way to your inbox.', lista_baixar: 'Download now', lista_erro: 'That did not work. Please try again in a moment.', lista_wa: 'Hi! I would like to get the free 2027 holidays and key dates guide.' },
  es: { pedido: '¡Hola! Quiero consultar disponibilidad para el paquete de 4 videos.', cidade: 'Ciudad', mes: 'Mes', nome: 'Nombre', whats: 'WhatsApp', enviado: 'Abriendo WhatsApp', banner: 'Banner', reel: 'Reel', lista_ok: '¡Listo! El material también llega a tu correo.', lista_baixar: 'Descargar ahora', lista_erro: 'No funcionó ahora. Inténtalo de nuevo en un momento.', lista_wa: '¡Hola! Quiero recibir el material gratis Feriados y fechas importantes 2027.' },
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
    // Aparição dos blocos.
    //
    // O HTML chega pronto e visível do servidor. Se a classe `js` entrasse
    // antes de marcar o que já está na tela, tudo sumiria no momento em que
    // o JavaScript termina de carregar e voltaria com o fade: na primeira
    // visita, com a rede lenta, isso parecia o site travado. Por isso o que
    // já está à vista recebe `in` primeiro, e só o que está abaixo da dobra
    // (que ninguém viu ainda) fica escondido para aparecer na rolagem.
    const els = raiz.querySelectorAll<HTMLElement>('.rv')
    const altura = window.innerHeight
    els.forEach(el => { if (el.getBoundingClientRect().top < altura) el.classList.add('in') })
    document.documentElement.classList.add('js')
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

    // Cases de site: o mockup abre o site inteiro numa tela grande para rolar
    const dlg = raiz.querySelector<HTMLDialogElement>('#viewer')
    if (dlg) {
      const img = dlg.querySelector<HTMLImageElement>('img')
      const frame = dlg.querySelector<HTMLElement>('.vframe')
      const scroll = dlg.querySelector<HTMLElement>('.vscroll')
      const botoes = Array.from(dlg.querySelectorAll<HTMLButtonElement>('[data-modo]'))
      const modo = (m: string) => {
        if (img) img.src = img.dataset[m] || ''
        frame?.classList.toggle('d', m === 'd')
        frame?.classList.toggle('m', m === 'm')
        botoes.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.modo === m)))
        if (scroll) scroll.scrollTop = 0
      }
      const abrir = () => {
        modo(matchMedia('(max-width: 700px)').matches ? 'm' : 'd')
        dlg.showModal()
        scroll?.focus()
      }
      const teclado = (e: KeyboardEvent) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); abrir() } }
      const fechar = () => dlg.close()
      const fora = (e: MouseEvent) => { if (e.target === dlg) dlg.close() }
      const gatilhos = Array.from(raiz.querySelectorAll<HTMLElement>('[data-viewer]'))
      const porModo = botoes.map(b => { const f = () => modo(b.dataset.modo || 'd'); b.addEventListener('click', f); return [b, f] as const })
      gatilhos.forEach(g => { g.addEventListener('click', abrir); g.addEventListener('keydown', teclado) })
      const fecha = dlg.querySelector<HTMLButtonElement>('.vclose')
      fecha?.addEventListener('click', fechar)
      dlg.addEventListener('click', fora)
      limpar.push(() => {
        gatilhos.forEach(g => { g.removeEventListener('click', abrir); g.removeEventListener('keydown', teclado) })
        porModo.forEach(([b, f]) => b.removeEventListener('click', f))
        fecha?.removeEventListener('click', fechar)
        dlg.removeEventListener('click', fora)
        if (dlg.open) dlg.close()
      })
    }

    // Isca: e-mail vai para a lista (rota /api/lista)
    const isca = raiz.querySelector<HTMLFormElement>('#isca')
    if (isca) {
      const aviso = isca.querySelector<HTMLElement>('.isca-ok')
      const enviar = async (e: SubmitEvent) => {
        e.preventDefault()
        const btn = isca.querySelector<HTMLButtonElement>('button')
        if (btn) btn.disabled = true
        try {
          const r = await fetch('/api/lista', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ ...Object.fromEntries(new FormData(isca)), idioma: locale }) })
          if (r.status === 503) {
            // lista ainda não configurada: segue pelo WhatsApp
            window.open(WA + encodeURIComponent(t.lista_wa), '_blank', 'noopener')
            return
          }
          if (!r.ok) throw new Error(String(r.status))
          rastrear('Lead', { conteudo: 'feriados-2027' })
          isca.reset()
          if (aviso) {
            // além do e-mail, o PDF grátis já fica disponível para baixar
            aviso.textContent = t.lista_ok + ' '
            const a = document.createElement('a')
            a.href = '/site-novo/materiais/feriados-2027-gratis.pdf'
            a.download = ''
            a.textContent = t.lista_baixar
            aviso.appendChild(a)
          }
        } catch {
          if (aviso) aviso.textContent = t.lista_erro
        } finally {
          if (btn) btn.disabled = false
        }
      }
      isca.addEventListener('submit', enviar)
      limpar.push(() => isca.removeEventListener('submit', enviar))
    }

    return () => limpar.forEach(fn => fn())
  }, [pathname, locale])

  return null
}
