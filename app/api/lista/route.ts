import { NextResponse } from 'next/server'

/**
 * Lista de e-mail da isca (Calendário do turismo). Grava o contato numa lista
 * do Brevo, que também dispara o e-mail com o material.
 *
 * Variáveis na Vercel:
 *   BREVO_API_KEY   chave da API (Brevo > SMTP & API > API Keys)
 *   BREVO_LISTA_ID  número da lista que recebe os contatos
 *
 * Sem as variáveis, responde 503 e a página cai no WhatsApp, para o
 * formulário nunca ficar quebrado.
 */
const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/

export async function POST(req: Request) {
  let dados: Record<string, unknown> = {}
  try { dados = await req.json() } catch { /* corpo inválido */ }
  const email = String(dados.email ?? '').trim().toLowerCase()
  if (!EMAIL.test(email) || email.length > 200) {
    return NextResponse.json({ ok: false, erro: 'email' }, { status: 400 })
  }

  const chave = process.env.BREVO_API_KEY
  const lista = Number(process.env.BREVO_LISTA_ID)
  if (!chave || !lista) {
    return NextResponse.json({ ok: false, erro: 'nao_configurado' }, { status: 503 })
  }

  const r = await fetch('https://api.brevo.com/v3/contacts', {
    method: 'POST',
    headers: { 'api-key': chave, 'Content-Type': 'application/json', accept: 'application/json' },
    body: JSON.stringify({
      email,
      listIds: [lista],
      updateEnabled: true,
      attributes: {
        ORIGEM: String(dados.origem ?? 'site').slice(0, 60),
        IDIOMA: String(dados.idioma ?? 'pt').slice(0, 5),
      },
    }),
  })
  if (!r.ok && r.status !== 204) {
    return NextResponse.json({ ok: false, erro: 'provedor' }, { status: 502 })
  }
  return NextResponse.json({ ok: true })
}
