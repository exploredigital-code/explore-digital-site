'use client'

import Script from 'next/script'
import { useEffect, useRef } from 'react'
import { usePathname } from 'next/navigation'
import { PIXEL_ID, rastrear } from '@/lib/pixel'

/**
 * Pixel da Meta para os anúncios.
 *
 * Eventos:
 * - PageView em toda troca de página (o Next troca de página sem recarregar).
 * - Contact em qualquer clique num link do WhatsApp, em todo o site e na /bio.
 *   Um ouvinte só no documento cobre os links gerados e os de React.
 * - Lead quando alguém se cadastra na isca (disparado no formulário).
 */
export function PixelMeta() {
  const pathname = usePathname()

  // A primeira visualização sai no próprio script; daqui em diante, a cada troca.
  const primeira = useRef(true)
  useEffect(() => {
    if (primeira.current) { primeira.current = false; return }
    rastrear('PageView')
  }, [pathname])

  useEffect(() => {
    if (!PIXEL_ID) return
    const onClick = (e: MouseEvent) => {
      const a = (e.target as HTMLElement | null)?.closest?.('a')
      if (a && /wa\.me|whatsapp\.com/.test(a.href)) rastrear('Contact', { origem: location.pathname })
    }
    document.addEventListener('click', onClick, true)
    return () => document.removeEventListener('click', onClick, true)
  }, [])

  if (!PIXEL_ID) return null
  return (
    <Script id="pixel-meta" strategy="afterInteractive">
      {`!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init','${PIXEL_ID}');fbq('track','PageView');`}
    </Script>
  )
}
