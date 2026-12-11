/**
 * Faixa de promoções no topo do site.
 *
 * Aparece a primeira campanha cujo período inclui o dia de hoje (horário de
 * Brasília). Sem campanha ativa, a faixa some. Para criar uma nova: copie um
 * bloco, mude as datas, o texto nos três idiomas e, se tiver, o cupom.
 *
 * Exemplos de uso: Black Friday, fim de ano, abertura de agenda, temporada.
 * Nunca escrever desconto que não foi decidido.
 */
export interface Campanha {
  id: string
  /** Primeiro e último dia, AAAA-MM-DD, inclusive. */
  inicio: string
  fim: string
  texto: { pt: string; en: string; es: string }
  /** Cupom opcional, mostrado em destaque ao lado do texto. */
  cupom?: string
  /** Caminho sem idioma (ex.: '/conteudo#datas') ou link completo. */
  link?: string
  chamada?: { pt: string; en: string; es: string }
}

export const CAMPANHAS: Campanha[] = [
  {
    id: 'agenda-jan-fev-2027',
    inicio: '2026-12-01',
    fim: '2027-02-19',
    texto: {
      pt: 'Agenda de captação de janeiro e fevereiro aberta: Taíba, Cumbuco, Floripa, Capão, Porto Alegre e São Paulo.',
      en: 'January and February filming schedule open: Taíba, Cumbuco, Floripa, Capão, Porto Alegre and São Paulo.',
      es: 'Agenda de grabación de enero y febrero abierta: Taíba, Cumbuco, Floripa, Capão, Porto Alegre y São Paulo.',
    },
    link: '/conteudo#datas',
    chamada: { pt: 'Ver datas', en: 'See dates', es: 'Ver fechas' },
  },
]

/** Data de hoje em Brasília, AAAA-MM-DD. */
export function hojeBrasilia(agora = new Date()): string {
  return new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Sao_Paulo' }).format(agora)
}

export function campanhaAtiva(hoje = hojeBrasilia()): Campanha | undefined {
  return CAMPANHAS.find(c => c.inicio <= hoje && hoje <= c.fim)
}
