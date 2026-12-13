/**
 * Pixel da Meta. Só existe quando NEXT_PUBLIC_META_PIXEL_ID está na Vercel;
 * sem a variável, `rastrear` não faz nada e nenhum script da Meta carrega.
 */
export const PIXEL_ID = process.env.NEXT_PUBLIC_META_PIXEL_ID ?? ''

type Fbq = (acao: 'track' | 'trackCustom', evento: string, dados?: Record<string, unknown>) => void

export function rastrear(evento: string, dados?: Record<string, unknown>) {
  const fbq = (window as unknown as { fbq?: Fbq }).fbq
  if (PIXEL_ID && fbq) fbq('track', evento, dados)
}
