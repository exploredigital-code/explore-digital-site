/**
 * Pixel da Meta. Só existe quando NEXT_PUBLIC_META_PIXEL_ID está na Vercel;
 * sem a variável, `rastrear` não faz nada e nenhum script da Meta carrega.
 */
export const PIXEL_ID = process.env.NEXT_PUBLIC_META_PIXEL_ID ?? ''
/** Google Analytics 4 (G-XXXXXXX). Mesma regra: sem a variável, nada carrega. */
export const GA_ID = process.env.NEXT_PUBLIC_GA_ID ?? ''

type Fbq = (acao: 'track' | 'trackCustom', evento: string, dados?: Record<string, unknown>) => void

type Gtag = (acao: 'event', evento: string, dados?: Record<string, unknown>) => void

// Nomes equivalentes no GA4: Lead = generate_lead, Contact = contato_whatsapp.
const NO_GA: Record<string, string> = { Lead: 'generate_lead', Contact: 'contato_whatsapp' }

/** Manda o evento para a Meta e, quando houver equivalente, para o GA4. */
export function rastrear(evento: string, dados?: Record<string, unknown>) {
  const w = window as unknown as { fbq?: Fbq; gtag?: Gtag }
  if (PIXEL_ID && w.fbq) w.fbq('track', evento, dados)
  if (GA_ID && w.gtag && NO_GA[evento]) w.gtag('event', NO_GA[evento], dados)
}
