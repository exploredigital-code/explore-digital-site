"""
Gerador das páginas do site novo (home, produtos, portfólio e cases).

Escreve um fragmento HTML por página em content/site-novo/pt/. As páginas do
Next leem esses fragmentos e colocam o menu e o rodapé em volta. O CSS fica em
app/site-novo.css e o comportamento (carrossel, formulário, vídeos) em
components/site-novo/Comportamento.tsx.

Para mudar um texto: edite aqui, rode `python3 scripts/site-novo/gerar.py` e
depois `node scripts/site-novo/traduzir.mjs` para gerar EN e ES.

Marcadores trocados na hora de renderizar:
  __L__   idioma da página (pt, en, es)
  __WA__  link do WhatsApp com mensagem pronta
"""
import os, html, re, json
RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OUT = os.path.join(RAIZ, 'content', 'site-novo', 'pt') + '/'
os.makedirs(OUT, exist_ok=True)

# Slug de cada case. Mantém os endereços que o portfólio já tinha.
SLUG = {'noworries': 'no-worries', 'trips': 'explore-trips', 'batevento': 'bate-vento', 'looping': 'looping',
        'tripzkite': 'tripz-kite-club', 'cabare': 'cabare-du-vento', 'maresiasdoleme': 'maresias-do-leme',
        'villaconduru': 'villa-conduru', 'laduna': 'la-duna-beach-club'}

# Reels do Vimeo que o portfólio antigo já usava (data/portfolio.ts).
_pf = open(os.path.join(RAIZ, 'data', 'portfolio.ts'), encoding='utf-8').read()
VIDEOS = {}
for m in re.finditer(r"slug: '([a-z0-9-]+)'.*?videoIds: \[([^\]]*)\]", _pf, re.S):
    ids = [x for x in re.findall(r"'(\d*)'", m.group(2)) if x]
    if ids: VIDEOS[m.group(1)] = ids

def reels(slug, titulo='Alguns conteúdos.', lead='Reels que produzimos para o perfil. Toque para assistir.'):
    ids = VIDEOS.get(slug, [])
    if not ids: return ''
    cells = ''.join(f'<button type="button" class="pic g vimeo" data-vimeo="{i}" aria-label="Assistir reel {n+1}"><span class="playb"><svg><use href="#i-play"/></svg></span></button>' for n,i in enumerate(ids))
    return f'<section class="sec dark"><div class="wrap"><div class="c rv"><span class="eb">Galeria</span><h2>{titulo}</h2><p class="lead">{lead}</p></div><div class="gal">{cells}</div></div></section>'

PAGINAS = []
NAV = [('conteudo.html', 'Conteúdo'), ('sites.html', 'Sites'),
       ('estrategia-90-dias.html', 'Estratégia'), ('setup-de-abertura.html', 'Setup'), ('portfolio.html', 'Portfólio')]

ICONS = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
<symbol id="i-globe" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></symbol>
<symbol id="i-chat" viewBox="0 0 24 24"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/></symbol>
<symbol id="i-play" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="4"/><path d="M10 9l5 3-5 3z"/></symbol>
<symbol id="i-book" viewBox="0 0 24 24"><path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5M9 7h6"/></symbol>
<symbol id="i-code" viewBox="0 0 24 24"><path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/></symbol>
<symbol id="i-bolt" viewBox="0 0 24 24"><path d="M13 2L4 14h7l-1 8 9-12h-7z"/></symbol>
<symbol id="i-cal" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/></symbol>
<symbol id="i-chart" viewBox="0 0 24 24"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></symbol>
<symbol id="i-key" viewBox="0 0 24 24"><circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3"/></symbol>
<symbol id="i-check" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7"/></symbol>
</svg>'''

def ic(name): return f'<span class="ic"><svg><use href="#i-{name}"/></svg></span>'
CK = '<span class="ck"><svg><use href="#i-check"/></svg></span>'

def page(fn, title, desc, body, cur=None):
    body = body + '''<section class="sec cta c" id="contato"><div class="wrap rv">
  <h2>Vamos olhar o seu negócio juntos?</h2>
  <p class="lead">15 minutos no WhatsApp. Você sai sabendo o que fazer primeiro, contratando ou não.</p>
  <div class="ctas"><a class="btn" href="#contato">Falar com a Explore</a></div>
</div></section>'''
    out = ICONS + body
    out = out.replace('href="#contato"', 'href="__WA__" target="_blank" rel="noopener"')
    for k, v in SLUG.items():
        out = out.replace(f'case-{k}.html', f'/__L__/portfolio/{v}')
    out = re.sub(r'href="index\.html#', 'href="/__L__#', out)
    out = out.replace('href="index.html"', 'href="/__L__"')
    out = re.sub(r'href="([a-z0-9-]+)\.html', r'href="/__L__/\1', out)
    out = out.replace('assets/cases/', '/site-novo/cases/').replace('assets/', '/site-novo/')
    nome = fn[:-5]
    for k, v in SLUG.items():
        if nome == f'case-{k}': nome = f'portfolio-{v}'
    if nome == 'index': nome = 'home'
    open(OUT + nome + '.html', 'w', encoding='utf-8').write(out)
    PAGINAS.append({'pagina': nome, 'titulo': title.replace(', portfólio Explore Digital', ' · Explore Digital')})

def offer(name, pt, rows, price, pay, btn, href, hl=False, solo=False, more=None):
    lis = ''.join(f'<li>{a}<b>{b}</b></li>' for a,b in rows)
    m = f'<a class="more" href="{more[1]}">{more[0]}</a>' if more else ''
    cls = 'offer glass rv' + (' hl' if hl else '') + (' solo' if solo else '')
    return f'<article class="{cls}"><h3 style="font-size:clamp(24px,2.4vw,30px)">{name}</h3><p class="pt">{pt}</p><ul>{lis}</ul><div class="foot"><div class="price">{price}</div><div class="pay">{pay}</div><a class="btn wide" href="{href}">{btn}</a>{m}</div></article>'

def offer_home(name, pt, rows, price, pay, btn, href, hl=False, solo=False, more=None):
    # home sem preço: o valor aparece só na página do produto
    lis = ''.join(f'<li>{a}<b>{b}</b></li>' for a,b in rows)
    cls = 'offer glass rv' + (' hl' if hl else '')
    dest = more[1] if more else href
    return f'<article class="{cls}"><h3 style="font-size:clamp(24px,2.4vw,30px)">{name}</h3><p class="pt">{pt}</p><ul>{lis}</ul><div class="foot"><a class="btn wide" href="{dest}">Ver preço e detalhes</a></div></article>'

def faq(items):
    return '<div class="faq">' + ''.join(f'<details class="q"{" open" if i==0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(items)) + '</div>'

DATES = [('Pipa, RN','Dezembro a março'),('Cumbuco, CE','Dezembro a março'),('Taíba, CE','Dezembro a março'),('Capão da Canoa, RS','Dezembro a março'),('Porto Alegre, RS','Dezembro a março')]
def book(home=False):
    dl = ''.join(f'<div><span>{c}</span><small>{d}</small></div>' for c,d in DATES)
    opts = ''.join(f'<option>{c}</option>' for c,_ in DATES) + '<option>Outra cidade</option>'
    return f'''<div class="book">
  <div class="glass rv"><h3>Destinos abertos para captação</h3><p class="note" style="margin:6px 0 14px">Gravamos até 3 negócios por cidade em cada data. {'É isso que deixa o pacote acessível.' if home else 'É isso que mantém o preço em R$ 970.'}</p>
    <div class="dl">{dl}<div><span>Sua cidade não está aqui?</span><small>Peça uma data</small></div></div></div>
  <form class="glass rv" id="f"><h3>Verificar disponibilidade</h3>
    <label>Cidade<select name="c">{opts}</select></label>
    <label>Mês<select name="m"><option>Dezembro</option><option>Janeiro</option><option>Fevereiro</option><option>Março</option></select></label>
    <label>Seu nome<input name="n" required></label>
    <label>WhatsApp<input name="w" required inputmode="tel" placeholder="(85) 9 0000-0000"></label>
    <button class="btn" type="submit">Verificar</button>
    <p class="ok" id="ok">Recebido. Respondemos em até 2 dias úteis. A vaga só é confirmada quando o captador da sua cidade estiver garantido.</p></form>
</div>'''

def phero(eb, h1, lead, price, pay, btn, img, f1, f2):
    return f'''<header class="hero phero"><div class="wrap">
  <div class="rv"><span class="eb">{eb}</span><h1>{h1}</h1><p class="lead">{lead}</p>
    <div class="pricepill"><b>{price}</b>{pay}</div>
    <div class="ctas"><a class="btn" href="#contato">{btn}</a><a class="more" href="#inclui">O que vem</a></div></div>
  <div class="stage rv"><div class="pic"><img src="assets/{img}" alt=""></div>
    <div class="float glass f1">{ic(f1[0])}<span><b>{f1[1]}</b><small>{f1[2]}</small></span></div>
    <div class="float glass f2">{ic(f2[0])}<span><b>{f2[1]}</b><small>{f2[2]}</small></span></div></div>
</div></header>'''

def forwho(title, items):
    cards = ''.join(f'<article class="card glass rv"><span class="n">{n}</span><h3>{h}</h3><p>{p}</p></article>' for n,h,p in items)
    return f'''<section class="sec light"><div class="orb" style="width:520px;height:520px;background:var(--luz);left:-180px;top:-120px"></div><div class="wrap">
  <div class="c rv"><span class="eb">Para quem é</span><h2>{title}</h2></div><div class="g3">{cards}</div></div></section>'''

def includes(title, lead, items):
    cells = ''.join(f'<div class="glass rv">{CK}<span><b>{a}</b><span>{b}</span></span></div>' for a,b in items)
    return f'''<section class="sec dark" id="inclui"><div class="orb" style="width:600px;height:600px;background:var(--medio);right:-220px;top:-120px;opacity:.6"></div><div class="wrap">
  <div class="c rv"><span class="eb">O que vem</span><h2>{title}</h2><p class="lead">{lead}</p></div><div class="inc">{cells}</div></div></section>'''

def howto(title, steps):
    cells = ''.join(f'<div class="glass rv"><b>{a}</b><span>{b}</span>{f"<small>{c}</small>" if c else ""}</div>' for a,b,c in steps)
    return f'''<section class="sec light"><div class="orb" style="width:480px;height:480px;background:var(--ceu);right:-160px;bottom:-160px;opacity:.3"></div><div class="wrap">
  <div class="c rv"><span class="eb">Como funciona</span><h2>{title}</h2></div><div class="tl" style="--n:{len(steps)}">{cells}</div></div></section>'''

def pricing(card, faqs):
    return f'''<section class="sec deep"><div class="orb" style="width:520px;height:520px;background:var(--ceu);left:-200px;top:10%;opacity:.25"></div><div class="wrap">
  <div class="c rv"><span class="eb">Preço</span><h2>Sem surpresa no fim.</h2></div>{card}</div></section>
<section class="sec light"><div class="wrap"><div class="c rv"><h2>Perguntas</h2></div>{faq(faqs)}</div></section>'''

def nextstep(h, p, btn, href):
    return f'<section class="sec dark" style="padding-bottom:0"><div class="wrap"><div class="next glass rv"><div><span class="eb" style="margin-bottom:10px">Depois disso</span><h3 style="font-size:clamp(24px,2.6vw,32px)">{h}</h3><p>{p}</p></div><a class="btn" href="{href}">{btn}</a></div></div></section>'

# ---------------- HOME ----------------
SITES = [
 ('noworries','No Worries','Pipa (RN) · Hostel e suítes','https://noworries.com.br','Hostel no centro de Pipa para surfistas, aventureiros e nômades digitais. Site com reserva, páginas de quartos e um guia de Pipa que atrai visita pelo Google.',['Site','Reserva direta','Blog e guia local','Social media'],'Site com reserva direta e guia de Pipa'),
 ('trips','Explore Trips','Viagens em grupo e esportes de aventura','https://www.exploretrips.com.br','Comunidade de viagens em grupo. Criamos a marca, o site em três idiomas e as redes sociais, e fazemos a gestão da marca.',['Marca','Site em 3 idiomas','Redes sociais','Gestão da marca'],'Marca, site e redes do zero'),
 ('batevento','Bate Vento','Ilha do Guajirú (CE) · Pousada de kite','','Pousada na Ilha do Guajirú para quem vive de vento. Site institucional com busca de disponibilidade, quartos e guia da região.',['Site institucional','Busca de disponibilidade','4 idiomas'],'Site institucional com busca de disponibilidade'),
 ('tripzkite','Tripz Kite Club','Litoral do Ceará · Escola de kitesurf','','Site institucional otimizado para busca e conversão, com cursos, calendário de kitetrips e reserva.',['Site','Landing page','Calendário de viagens'],'Site com cursos e calendário de kitetrips'),
]
CONT = [
 ('cabare','Cabaré du Vento','Preá, Cruz (CE) · Beach club, pousada e restaurante','De 20 mil a 41 mil seguidores em 1 ano','Estratégia de conteúdo e campanhas de Meta Ads que levaram a marca ao público nacional e internacional.',['Social media','Meta Ads','Conteúdo'],True),
 ('maresiasdoleme','Maresias do Leme','Rio de Janeiro (RJ) · Hostel','De 27 mil a 110 mil seguidores em 2 anos','Vídeos dinâmicos que constroem comunidade e vendem. Hoje o hostel tem fila de espera na alta temporada.',['Produção de conteúdo','Social media'],True),
 ('villaconduru','Villa Conduru','Preá, Cruz (CE) · Casas de temporada','','Conteúdo e Meta Ads que colocaram a marca no radar do público de kitesurf.',['Social media','Meta Ads'],True),
 ('laduna','La Duna Beach Club','Litoral do Ceará · Beach club','','Conteúdo que comunica a atmosfera do lugar e consolidou o espaço como destino de fim de semana.',['Social media','Conteúdo'],False),
 (None,'Pousada Catavento','Pousada','','Social media mensal, com reels e stories, para uma pousada que vende direto pelo Instagram.',['Social media'],False),
 (None,'Livento Group','Real Estate e Experience','','Duas marcas do mesmo grupo, imóveis e experiências, com social media para cada uma.',['Social media'],False),
]


# carrossel de projetos da home: todos os cases com página, 3 por vez no desktop
FOTO_HOME = {'noworries':'noworries.jpg','tripzkite':'tripzkite.jpg'}
def strip_home():
    itens = []
    for img,n,loc,res,d,tags,page_ in CONT:
        if page_: itens.append((img, n, loc, res or d, 'Conteúdo', f'{img}.jpg'))
    for k,n,loc,url,d,tags,hl in SITES:
        itens.append((k, n, loc, hl, 'Site', FOTO_HOME.get(k)))
    out = ''
    for k, n, loc, linha, tipo, foto in itens:
        pic = f'<img src="assets/{foto}" alt="{n}" loading="lazy">' if foto else f'<img src="assets/cases/{k}-d.jpg" alt="{n}" loading="lazy" style="object-position:top">'
        nv = len(VIDEOS.get(SLUG[k], []))
        vid = f'<span class="pv">{ic("play")}{nv} vídeos</span>' if nv else ''
        out += f'<a class="pcard glass" href="case-{k}.html"><div class="pic">{pic}<span class="pt">{tipo}</span>{vid}</div><div class="bd"><span class="loc">{loc}</span><h3>{n}</h3><p>{linha}</p><span class="more">Ver o projeto</span></div></a>'
    return out
REELS4 = [('villaconduru.jpg','Hospedagem','center'),('comida.jpg','Gastronomia','center'),('tripzkite.jpg','Depoimentos','35% center'),('noworries.jpg','Destino','center')]
def reels4(cls, tag=True):
    r = ''.join(f'<div class="reel pic"><img src="assets/{f}" alt="" style="object-position:{pos}">' + (f'<span class="tagr">{t}</span>' if tag else '') + '</div>' for f,t,pos in REELS4)
    return f'<div class="{cls}">{r}</div>'

home = f'''
<header class="hero bannerz" aria-roledescription="carrossel" aria-label="Ofertas">
  <div class="slides" id="slides">
    <section class="slide s-brand"><div class="wrap sl"><div><span class="eb">Explore Digital</span><h2 class="bh">Seja encontrado.<br><span class="l">Seja escolhido.</span><br>Venda direto.</h2><p class="lead">Site, vídeo e automação para negócio local. Feitos por quem já esteve atrás do balcão.</p><div class="ctas"><a class="btn" href="#contato">Falar com a Explore</a><a class="more" href="#etapas">Ver soluções</a></div></div>
      <div class="sp"><div class="pic"><img src="assets/hero.jpg" alt="" style="object-position:center 60%"></div><div class="float glass f1">{ic('globe')}<span><b>suapousada.com.br no ar</b><small>Aparecendo no Google</small></span></div><div class="float glass f2">{ic('chat')}<span><b>Nova mensagem</b><small>"Tem vaga para 12 de fevereiro?"</small></span></div></div></div></section>
    <section class="slide"><div class="wrap sl"><div><span class="eb">Conteúdo</span><h2 class="bh">Quatro vídeos.<br><span class="l">Um dia de gravação.</span></h2><p class="lead">Roteiro, captação no seu negócio, edição e entrega. Sem contrato.</p><div class="bp"><b>1 dia</b>de captação, 4 vídeos prontos</div><div class="ctas"><a class="btn" href="conteudo.html#datas">Ver destinos</a><a class="more" href="conteudo.html">Saiba mais</a></div></div>
      {reels4('sp reels4')}</div></section>
    <section class="slide"><div class="wrap sl"><div><span class="eb">Sites</span><h2 class="bh">Um site que vende<br><span class="l">enquanto você atende.</span></h2><p class="lead">Landing page em 10 dias ou site completo com reserva direta em 30.</p><div class="bp"><b>10 dias</b>para a landing page ficar no ar</div><div class="ctas"><a class="btn" href="sites.html">Ver sites</a><a class="more" href="portfolio.html#p-sites">Ver portfólio</a></div></div>
      <div class="sp"><div class="devices mini"><div class="laptop"><div class="lbar"><i></i><i></i><i></i></div><div class="screen" style="background-image:url(assets/cases/batevento-d.jpg)"></div></div><div class="phone"><div class="screen" style="background-image:url(assets/cases/batevento-m.jpg)"></div></div></div></div></div></section>
    <section class="slide"><div class="wrap sl"><div><span class="eb">Estratégia 90 dias</span><h2 class="bh">Pare de testar.<br><span class="l">Saiba o que funciona.</span></h2><p class="lead">Diagnóstico de 8 frentes, plano escrito e três meses de acompanhamento.</p><div class="bp"><b>8 frentes</b>analisadas no diagnóstico</div><div class="ctas"><a class="btn" href="estrategia-90-dias.html">Ver estratégia</a></div></div>
      <div class="sp"><div class="pic"><img src="assets/tripzkite.jpg" alt=""></div><div class="float glass f1">{ic('chart')}<span><b>Plano dos 90 dias</b><small>Entregue no mês 1</small></span></div></div></div></section>
    <section class="slide"><div class="wrap sl"><div><span class="eb">Setup de abertura</span><h2 class="bh">Vai abrir?<br><span class="l">Abra pronto.</span></h2><p class="lead">Site, Instagram, vídeos, Google e plano de lançamento em até 60 dias.</p><div class="bp"><b>60 dias</b>do zero ao lançamento</div><div class="ctas"><a class="btn" href="setup-de-abertura.html">Ver o setup</a></div></div>
      <div class="sp"><div class="pic"><img src="assets/laduna.jpg" alt=""></div><div class="float glass f2">{ic('key')}<span><b>Abertura em 60 dias</b><small>Tudo pronto antes do primeiro cliente</small></span></div></div></div></section>
    <section class="slide"><div class="wrap sl"><div><span class="eb">Conhecimento</span><h2 class="bh">Prefere fazer<br><span class="l">você mesmo?</span></h2><p class="lead">Templates, guias e roteiros com o que aplicamos nos clientes.</p><div class="bp"><b>4 materiais</b>em preparação</div><div class="ctas"><a class="btn" href="#cursos">Ver materiais</a></div></div>
      <div class="sp"><div class="pic"><img src="assets/maresiasdoleme.jpg" alt=""></div></div></div></section>
  </div>
  <div class="wrap bctl"><button class="arr" id="prev" aria-label="Anterior">‹</button><div class="dots" id="dots"></div><button class="arr" id="next" aria-label="Próximo">›</button></div>
</header>

<section class="sec light" id="etapas"><div class="orb" style="width:520px;height:520px;background:var(--luz);left:-160px;top:-120px"></div><div class="orb" style="width:460px;height:460px;background:var(--ceu);right:-140px;bottom:-160px;opacity:.35"></div><div class="wrap">
  <div class="c rv"><span class="eb">Soluções</span><h2>Três momentos decidem<br>se o cliente compra de você.</h2><p class="lead">A gente cuida dos três. Cada um é um projeto com escopo, preço e data de entrega.</p></div>
  <div class="steps">
    <article class="step glass rv"><span class="n">1 · Encontrado</span><h3>Aparecer quando procuram.</h3><p>Quem busca no Google ou no Instagram precisa achar você antes do concorrente.</p>
      <div class="prod"><a href="sites.html">Landing page</a><a href="sites.html">Site completo</a></div></article>
    <article class="step glass rv"><span class="n">2 · Escolhido</span><h3>Convencer em segundos.</h3><p>Quem chega no seu perfil decide pelo que vê. Vídeo bom mostra o que foto e texto não mostram.</p>
      <div class="prod"><a href="conteudo.html">Pacote 4 vídeos</a><a href="estrategia-90-dias.html">Estratégia 90 dias</a></div></article>
    <article class="step glass rv"><span class="n">3 · Venda direto</span><h3>Comprar sem atrito.</h3><p>Reserva, pagamento e WhatsApp ligados ao site. Sem comissão de plataforma, sem cliente perdido no caminho.</p>
      <div class="prod"><a href="sites.html">Integrações no site</a><a href="setup-de-abertura.html">Setup de abertura</a></div></article>
  </div></div></section>

<section class="sec dark" id="videos"><div class="orb" style="width:600px;height:600px;background:var(--medio);right:-200px;top:-100px;opacity:.6"></div><div class="wrap">
  <div class="vid"><div class="rv"><span class="eb">Conteúdo · Pacote 4 vídeos</span><h2>1 dia de gravação.<br>4 conteúdos que vendem <span class="l">a experiência do seu lugar.</span></h2>
      <p class="lead">Sem contrato e sem mensalidade. Se gostar, repete no mês seguinte.</p>
      <div class="specs passos"><div class="glass"><b>1</b><span><strong>Roteiro</strong>Você aprova os 4 roteiros antes</span></div><div class="glass"><b>2</b><span><strong>Captação</strong>Um dia de gravação no seu negócio</span></div><div class="glass"><b>3</b><span><strong>Edição</strong>Vídeos verticais para Reels e TikTok</span></div><div class="glass"><b>4</b><span><strong>Entrega</strong>Os 4 conteúdos prontos para postar</span></div></div>
      <div class="ctas" style="justify-content:flex-start"><a class="btn" href="conteudo.html#datas">Ver destinos</a><a class="more" href="conteudo.html">Conhecer o pacote</a></div></div>
    {reels4('reels q4 rv')}</div>
  {book(home=True)}
</div></section>

<section class="sec light" id="sites"><div class="orb" style="width:520px;height:520px;background:var(--luz);right:-180px;top:-80px"></div><div class="wrap">
  <div class="c rv"><span class="eb">Sites</span><h2>Um site que vende<br>enquanto você atende.</h2><p class="lead">Reserva, WhatsApp e pagamento ligados desde o primeiro dia. Primeiro ano de hospedagem incluso.</p></div>
  <div class="offers">
    {offer_home('Landing page','Uma página, um objetivo: levar o cliente ao seu WhatsApp.',[('Seções','até 6'),('Prazo','até 10 dias'),('Rodadas de ajuste','1'),('Pixel Meta e Google','incluso'),('Hospedagem do 1º ano','inclusa')],'10x R$ 117','sem juros, ou R$ 1.170 à vista','Quero a minha','sites.html',more=('Ver detalhes','sites.html'))}
    {offer_home('Site completo','O site inteiro, pronto para receber reserva sem comissão.',[('Páginas','até 10'),('Prazo','até 30 dias'),('Idiomas','2'),('Reserva, mapa, Instagram','integrados'),('SEO e Perfil Google','configurados')],'10x R$ 287','sem juros, ou R$ 2.870 à vista','Quero o meu','sites.html',hl=True,more=('Ver detalhes','sites.html'))}
  </div></div></section>

<section class="sec dark" id="estrategia"><div class="orb" style="width:520px;height:520px;background:var(--ceu);left:-200px;top:20%;opacity:.25"></div><div class="wrap">
  <div class="c rv"><span class="eb">Projetos maiores</span><h2>Quando o problema é maior<br>que uma peça.</h2></div>
  <div class="offers">
    {offer_home('Estratégia 90 dias','Para quem já tentou de tudo. Três meses para descobrir o que funciona no seu negócio.',[('Mês 1','diagnóstico e plano'),('Mês 2','você executa, a gente alinha'),('Mês 3','números e próximo plano'),('Reuniões','3, uma por mês'),('WhatsApp no dia a dia','não')],'10x R$ 267','sem juros, ou R$ 2.670 à vista','Quero a estratégia','estrategia-90-dias.html',more=('Ver detalhes','estrategia-90-dias.html'))}
    {offer_home('Setup de abertura','Você investiu na obra. Agora o cliente precisa chegar no primeiro dia.',[('Site completo','incluso'),('Conta Meta e Instagram','configurados'),('Publicações','36, para 3 meses'),('Ensaio fotográfico','incluso'),('Perfil no Google','configurado'),('Plano de lançamento','90 dias'),('Prazo','até 60 dias')],'Sob consulta','','Vou abrir um negócio','setup-de-abertura.html',more=('Ver tudo o que vem','setup-de-abertura.html'))}
  </div></div></section>

<section class="sec deep"><div class="orb" style="width:520px;height:520px;background:var(--ceu);left:-200px;top:20%;opacity:.28"></div><div class="orb" style="width:420px;height:420px;background:var(--luz);right:-160px;bottom:-120px;opacity:.2"></div><div class="wrap">
  <div class="c rv"><span class="eb">O que está por trás</span><h2>Conhecimento de quem opera.<br>Tecnologia de quem constrói.</h2><p class="lead">É por isso que entregamos em dias o que costuma levar meses.</p></div>
  <div class="g3 pil">
    <article class="glass rv">{ic('book')}<h3>Conhecimento</h3><p>Já tocamos hostel e escola de surf. Antes de criar qualquer peça, entendemos a sua operação.</p><ul><li>Alta e baixa temporada</li><li>De onde vem cada cliente</li><li>Quanto custa cada reserva</li></ul></article>
    <article class="glass rv">{ic('code')}<h3>Tecnologia</h3><p>Sites em código próprio, rápidos no celular. Planejamento numa ferramenta que nós mesmos construímos.</p><ul><li>SEO e pixel desde o primeiro dia</li><li>Seu domínio, seus dados</li><li>Processo de produção padronizado</li></ul></article>
    <article class="glass rv">{ic('bolt')}<h3>Automação</h3><p>O que é repetitivo roda sozinho. Você fica com o que só você faz: atender bem.</p><ul><li>Formulário que cai no WhatsApp certo</li><li>Reserva e pagamento sem intermediário</li><li>Resumo mensal que chega pronto</li></ul></article>
  </div></div></section>

<section class="sec light" id="cursos"><div class="orb" style="width:480px;height:480px;background:var(--luz);left:-160px;bottom:-160px"></div><div class="wrap">
  <div class="c rv"><span class="eb">Conhecimento</span><h2>Prefere fazer você mesmo?</h2><p class="lead">O que aplicamos nos clientes, em materiais curtos e diretos.</p></div>
  <div class="courses">
    <a class="course glass rv" href="calendario-2027.html"><span class="tg on">Disponível</span><h3>Calendário do turismo 2027</h3><p>Feriados, eventos e temporadas mês a mês, com o que postar e o que vender.</p><span class="more">Ver o calendário</span></a>
    <div class="course glass rv"><span class="tg">Em breve</span><h3>Templates para pousadas</h3><p>Posts e stories editáveis no Canva para a temporada inteira.</p></div>
    <div class="course glass rv"><span class="tg">Em breve</span><h3>Reservas diretas</h3><p>Como depender menos do Booking com site, Google e WhatsApp.</p></div>
    <div class="course glass rv"><span class="tg">Em breve</span><h3>Roteiros de vídeo</h3><p>Roteiros prontos para negócio local gravar com o celular.</p></div>
    <div class="course glass rv"><span class="tg">Em breve</span><h3>Políticas da pousada</h3><p>Check-in, cancelamento, pets e crianças, prontos para adaptar.</p></div>
  </div>
  <div class="free glass rv"><div><h3>Feriados e datas importantes 2027, grátis</h3><p>Os 10 feriadões do ano e as 40 datas que movem o turismo no Brasil.</p></div><form class="isca" id="isca" action="/api/lista" method="post"><input type="hidden" name="origem" value="feriados-2027"><label class="isca-campo"><span class="vh">Seu e-mail</span><input name="email" type="email" required autocomplete="email" placeholder="seu@email.com"></label><button class="btn" type="submit">Receber por e-mail</button><small class="isca-ok" role="status" aria-live="polite"></small></form></div>
  <p class="isca-lgpd rv">Usamos seu e-mail só para enviar o calendário e novidades da Explore. Você sai da lista quando quiser.</p>
</div></section>

<section class="sec dark" style="padding-bottom:clamp(64px,8vw,104px)">
  <div class="wrap c rv"><span class="eb">Portfólio</span><h2>Negócios que já passaram por aqui.</h2></div>
  <div class="pstrip"><div class="ptrack" id="ptrack" tabindex="0" aria-label="Projetos">{strip_home()}</div>
  <div class="wrap pnav"><button class="arr" id="pprev" type="button" aria-label="Projetos anteriores">‹</button><div class="pbar"><i id="pbar"></i></div><button class="arr" id="pnext" type="button" aria-label="Próximos projetos">›</button></div></div>
  <div class="wrap c" style="margin-top:32px"><a class="more" href="portfolio.html">Ver todos os projetos</a></div>
</section>

<section class="sec light" id="sobre"><div class="orb" style="width:520px;height:520px;background:var(--ceu);right:-200px;top:-120px;opacity:.3"></div><div class="wrap">
  <div class="about">
    <div class="rv"><span class="eb">Sobre</span><h2>Antes do marketing, a gente estava do outro lado do balcão.</h2>
      <p class="lead">A Explore nasceu no Ceará porque os negócios do litoral já pediam isso: marketing feito por quem entende a operação. Antes, a gente tocou hostel e escola de surf. Sabemos o que é depender do Booking e perder reserva no WhatsApp.</p></div>
    <div class="duo rv">
      <div class="glass"><img src="assets/joao.jpg" alt="João Teixeira"><b>João Teixeira</b><span>Engenheiro de produção, estrategista de marketing e inteligência artificial</span></div>
      <div class="glass"><img src="assets/pablo.jpg" alt="Pablo"><b>Pablo</b><span>Advogado, comercial, inteligência artificial e atendimento</span></div>
    </div></div>
  {faq([('Como eu pago?','No cartão em até 10x sem juros ou à vista no Pix. O pacote de conteúdo é 50% na marcação e 50% na entrega.'),('Vocês atendem fora do Nordeste?','Sim. Sites, estratégia e cursos são feitos a distância. A captação de vídeo vai até a sua cidade nas datas da agenda.'),('O que acontece depois do primeiro ano do site?','Você pode assinar o plano de cuidado, que mantém o site no ar e atualizado, ou levar o site para onde quiser.'),('Vocês fazem tráfego pago?','Com parceiros de confiança. Fale com a gente e indicamos.')])}
</div></section>
'''
page('index.html', 'Explore Digital, home v4', 'Rascunho da home de uma agência de marketing para negócio local, em três etapas: ser encontrado, ser escolhido e vender direto. Verde profundo com cartões de vidro fosco, seções em menta e botões laranja, estilo página de produto premium.', home)

# ---------------- VÍDEOS ----------------
b = phero('Conteúdo · Pacote 4 vídeos', 'Quatro vídeos.<br><span class="l">Um dia de gravação.</span>', 'A gente vai até o seu negócio, grava e entrega quatro vídeos prontos para postar. Sem contrato e sem mensalidade.', 'R$ 970', 'por pacote', 'Ver destinos abertos', 'noworries.jpg', ('play','Reel 1 de 4 entregue','Pronto para Reels e TikTok'), ('cal','Agenda aberta','Pipa, Cumbuco e Taíba'))
b = b.replace('href="#contato">Ver datas', 'href="#datas">Ver datas')
b += forwho('Para quem não tem tempo, equipe ou paciência para gravar.', [('1','Seu perfil não mostra o melhor do lugar.','Você sabe que o espaço é bonito, mas as fotos e vídeos do perfil não fazem jus.'),('2','Não tem quem grave.','Contratar videomaker por conta e editar sozinho toma um tempo que você não tem.'),('3','Não quer contrato.','Já pagou agência todo mês sem ver resultado. Aqui você paga por entrega.')])
b += includes('Tudo o que precisa para postar.', 'Do roteiro ao arquivo pronto, sem você precisar pensar em nada técnico.', [('4 roteiros aprovados antes','Escritos a partir das perguntas que seus clientes já fazem.'),('1 dia de captação','Um captador da nossa rede vai até o seu negócio.'),('4 vídeos editados','Corte, legenda, trilha e capa, no formato vertical.'),('Pronto para Reels e TikTok','Você recebe os arquivos e as legendas para postar.'),('1 rodada de ajuste','Se algo não ficou como você queria, a gente ajusta.'),('Sem fidelidade','Gostou, repete no mês seguinte. Não gostou, não paga mais nada.')])
b += howto('Do pedido ao vídeo pronto em 4 passos.', [('Escolha a data','Veja a agenda da sua cidade ou peça uma nova data.','Até 3 negócios por data'),('Reserve a vaga','50% na marcação da data, 50% na entrega dos vídeos.',''),('Aprove os roteiros','A gente manda os 4 roteiros antes da gravação.','Até 3 dias antes'),('Receba os vídeos','Arquivos editados, prontos para postar.','Em até 7 dias')])
b += f'<section class="sec dark" id="datas"><div class="wrap"><div class="c rv"><span class="eb">Agenda</span><h2>Destinos abertos para captação.</h2><p class="lead">A agenda abre por cidade. Quando juntamos 3 negócios, a data é confirmada.</p></div>{book()}</div></section>'
b += pricing(offer('Pacote 4 vídeos','Roteiro, captação, edição e entrega.',[('Vídeos','4 verticais'),('Captação','1 dia no seu negócio'),('Roteiros','aprovados antes'),('Entrega','até 7 dias'),('Contrato','nenhum')],'R$ 970','50% na marcação, 50% na entrega','Ver destinos','#datas',solo=True), [('E se minha cidade não estiver na agenda?','Peça uma data no formulário. Quando juntarmos 3 negócios na cidade, abrimos a agenda e avisamos você.'),('Quem grava?','Um captador da nossa rede na sua região. A direção, o roteiro e a edição são nossos.'),('Posso postar em qualquer rede?','Sim. Os vídeos são seus, no formato vertical, para Instagram, TikTok e YouTube Shorts.'),('E se chover no dia?','Remarcamos para a próxima data disponível na sua cidade, sem custo.')])
b += nextstep('Coloque os vídeos para trabalhar num site.', 'Com uma landing page, quem vê o vídeo cai direto no seu WhatsApp.', 'Ver landing page', 'sites.html')
page('conteudo.html', 'Conteúdo, Explore Digital', 'Página de produto de um pacote de quatro vídeos verticais com captação no local, roteiro e edição, com agenda de datas por cidade e formulário de disponibilidade.', b, 'conteudo.html')

# ---------------- SITES ----------------
CMPT = [('Objetivo','Levar o cliente ao seu WhatsApp','Vender e receber reserva direto'),('Páginas','1, com até 6 seções','até 10'),('Idiomas','1','2 (+R$ 470 por extra)'),
 ('Botão de WhatsApp ou formulário','✓','✓'),('Pixel Meta e Google','✓','✓'),('Mapa e Instagram integrados','–','✓'),('Motor de reservas','–','✓'),('Pagamento pelo site','–','opcional'),
 ('SEO básico e Perfil Google','–','✓'),('Rodadas de ajuste','1','2'),('Prazo','até 10 dias','até 30 dias'),('Hospedagem do 1º ano','✓','✓'),('Plano de cuidado depois','R$ 97 por mês','R$ 177 por mês')]
rows = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a,b,c in CMPT)
b = phero('Sites', 'Uma página ou o site inteiro.<br><span class="l">Os dois vendem.</span>', 'A landing page leva o cliente ao seu WhatsApp. O site completo recebe a reserva sozinho. Escolha pelo momento do seu negócio.', '10x R$ 117', 'landing, ou 10x R$ 287 o site', 'Me ajude a escolher', 'villaconduru.jpg', ('globe','suapousada.com.br','No ar em 10 dias'), ('key','Reserva direta','Sem comissão de plataforma'))
b = b.replace('href="#inclui">O que vem','href="#comparar">Comparar os dois')
b += f"""<section class="sec light" id="escolha"><div class="orb" style="width:520px;height:520px;background:var(--luz);left:-180px;top:-120px"></div><div class="wrap">
  <div class="c rv"><span class="eb">Duas opções</span><h2>Qual é a sua?</h2><p class="lead">Se você ainda não existe na internet, comece pela landing. Se já tem nome e quer parar de pagar comissão, vá de site.</p></div>
  <div class="offers">
    {offer('Landing page','Para quem precisa existir na internet e receber contato. Uma página, um objetivo.',[('Ideal para','negócio que está começando'),('Páginas','1, com até 6 seções'),('Prazo','até 10 dias'),('Rodadas de ajuste','1'),('Hospedagem do 1º ano','inclusa')],'10x R$ 117','sem juros, ou R$ 1.170 à vista','Quero a landing','#contato')}
    {offer('Site completo','A versão premium. Para quem quer vender direto, em dois idiomas, sem depender de plataforma.',[('Ideal para','negócio que já tem nome'),('Páginas','até 10, em 2 idiomas'),('Reserva e pagamento','integrados'),('Prazo','até 30 dias'),('Rodadas de ajuste','2')],'10x R$ 287','sem juros, ou R$ 2.870 à vista','Quero o site','#contato',hl=True)}
  </div></div></section>
<section class="sec dark" id="comparar"><div class="orb" style="width:600px;height:600px;background:var(--medio);right:-220px;top:-120px;opacity:.6"></div><div class="wrap">
  <div class="c rv"><span class="eb">Comparar</span><h2>Lado a lado.</h2></div>
  <div class="glass rv cmpt-w"><table class="cmpt"><thead><tr><th></th><th>Landing page</th><th>Site completo</th></tr></thead><tbody>{rows}</tbody></table></div>
</div></section>"""
b += forwho('Para quem é cada um.', [('Landing page','Ninguém te acha no Google.','Quem procura seu tipo de negócio na sua cidade encontra o concorrente. A landing resolve isso em 10 dias.'),('Landing page','Vai anunciar e não tem para onde mandar.','Anúncio sem página boa queima dinheiro. A landing é o destino certo.'),('Site completo','Paga comissão em toda reserva.','Booking e Airbnb ficam com uma parte de cada hóspede. O site recebe a reserva direto, em dois idiomas.')])
b += includes('O que vem nos dois.', 'A base é a mesma. O site completo soma páginas, idiomas e integrações.', [('Sua identidade visual','Cores, fontes e fotos da sua marca. Não é modelo genérico.'),('Feito primeiro para o celular','Onde está a maioria das visitas.'),('Texto escrito por nós','A partir do seu Instagram e da conversa de briefing.'),('WhatsApp, pixel Meta e Google','Pronto para medir e anunciar desde o primeiro dia.'),('Domínio no seu nome','O site é seu. Se quiser sair, leva tudo.'),('1º ano no ar','Hospedagem inclusa e ajustes no primeiro mês.')])
b += howto('Do briefing ao site no ar.', [('Briefing','20 minutos para entender o seu negócio.','Dia 1'),('Primeira versão','Estrutura e texto a partir do seu Instagram.','Landing: dia 6 · Site: semana 2'),('Ajustes','Você revisa e pede mudanças.','Landing: 1 rodada · Site: 2'),('No ar','Domínio, hospedagem, pixel e integrações.','Landing: dia 10 · Site: dia 30')])
b += f"""<section class="sec light"><div class="wrap"><div class="c rv"><h2>Perguntas</h2></div>{faq([('Não sei qual escolher.','Fale com a gente. Em 15 minutos dizemos qual faz sentido para o seu momento, sem empurrar o mais caro.'),('Posso começar pela landing e depois fazer o site?','Pode. O valor da landing é abatido se você fechar o site completo em até 6 meses.'),('Preciso ter domínio?','Não. Se não tiver, registramos no seu nome.'),('Vocês integram com meu motor de reservas?','Sim, com os mais usados. Se ainda não tem, indicamos um.'),('E depois do primeiro ano?','Você assina o plano de cuidado (R$ 97 por mês a landing, R$ 177 o site) ou leva o site para onde quiser.')])}</div></section>"""
b += nextstep('Site pronto. E agora, o que fazer?', 'Na Estratégia 90 dias você sai com um plano para atrair gente para o site.', 'Ver estratégia', 'estrategia-90-dias.html')
page('sites.html', 'Sites, Explore Digital', 'Página de produto que compara landing page e site completo para negócio local, com tabela lado a lado, preços parcelados e prazos.', b, 'sites.html')

# ---------------- ESTRATÉGIA ----------------
b = phero('Estratégia 90 dias', 'Pare de testar.<br><span class="l">Saiba o que funciona.</span>', 'Três meses com a gente do lado. Diagnóstico, plano escrito e acompanhamento, sem contrato mensal e sem grupo de WhatsApp.', '10x R$ 267', 'sem juros, ou R$ 2.670 à vista', 'Quero a estratégia', 'tripzkite.jpg', ('chart','Plano dos 90 dias','Entregue no mês 1'), ('cal','Reunião de alinhamento','Uma por mês'))
b += forwho('Para quem já tentou de tudo.', [('1','Já pagou agência e não viu resultado.','O dinheiro saiu todo mês e ninguém soube dizer o que funcionou.'),('2','Faz tudo sozinho.','Posta, responde, anuncia e não sabe se está no caminho certo.'),('3','Não sabe onde investir.','Site, vídeo, anúncio, Google. Tudo parece urgente e o caixa é um só.')])
DIAG = [('Instagram e Google','Perfil, conteúdo, avaliações e o que aparece quando procuram você.'),('Site e caminho até a compra','Onde o cliente desiste entre ver você e falar com você.'),
 ('Concorrência','Os 5 concorrentes diretos: preço, presença e o que fazem melhor.'),('Público','Quem compra de você hoje, de onde vem e quanto gasta.'),
 ('Preço e posicionamento','Se o seu preço conversa com o que você mostra.'),('Canais de venda','Quanto vem de plataforma, indicação, Instagram e Google.'),
 ('Sazonalidade','Alta, baixa e os meses em que dá para vender mais.'),('Operação','Atendimento, tempo de resposta e o que se perde no WhatsApp.')]
dg = ''.join(f'<div class="glass rv"><b>{x}</b><span>{y}</span></div>' for x,y in DIAG)
b += f"""<section class="sec dark" id="inclui"><div class="orb" style="width:600px;height:600px;background:var(--medio);right:-220px;top:-120px;opacity:.6"></div><div class="wrap">
  <div class="c rv"><span class="eb">Mês 1 · Diagnóstico</span><h2>8 frentes analisadas<br>antes de qualquer recomendação.</h2><p class="lead">Nada de achismo. O plano sai do que os números e a sua operação mostram.</p></div>
  <div class="diag">{dg}</div></div></section>"""
b += includes('O que você recebe.', 'Tudo por escrito, seu para sempre, mesmo que você não continue com a gente.', [('Dossiê do negócio','O diagnóstico das 8 frentes num documento só, com o que corrigir primeiro.'),('Plano de 90 dias','Metas por mês, ações por semana e quanto investir em cada canal.'),('Calendário de conteúdo','90 dias de temas e formatos, pensados para a sua sazonalidade.'),('Painel de métricas','Os 5 números que importam para o seu negócio e onde ver cada um.'),('3 reuniões gravadas','Uma por mês, com pauta antes e resumo depois.'),('Plano do próximo ciclo','No fim do mês 3, os próximos 90 dias já planejados.')])
b = b.replace('<section class="sec dark" id="inclui"><div class="orb" style="width:600px;height:600px;background:var(--medio);right:-220px;top:-120px;opacity:.6"></div><div class="wrap">\n  <div class="c rv"><span class="eb">O que vem</span><h2>O que você recebe.','<section class="sec deep"><div class="orb" style="width:600px;height:600px;background:var(--ceu);left:-220px;top:-120px;opacity:.25"></div><div class="wrap">\n  <div class="c rv"><span class="eb">Entregáveis</span><h2>O que você recebe.')
b += howto('Três meses, um mês de cada vez.', [('Mês 1: entender','Diagnóstico das 8 frentes, dossiê e plano de 90 dias, apresentados em reunião.','Entrega: dossiê, plano e calendário'),('Mês 2: executar','Você coloca o plano em prática. Reunião de alinhamento para corrigir a rota.','Entrega: ajustes no plano'),('Mês 3: medir','Leitura dos números do período e plano dos próximos 90 dias.','Entrega: painel e próximo ciclo')])
VS = [('Contrato','12 meses','3 meses, sem renovação automática'),('Investimento','R$ 2.000 a 3.500 por mês','10x R$ 267, uma vez só'),('Quem executa','A agência','Você ou sua equipe, com o plano na mão'),('O que fica com você','Nada, se o contrato acabar','Dossiê, plano, calendário e painel'),('Contato','Grupo de WhatsApp todo dia','3 reuniões com pauta')]
vr = ''.join(f'<tr><th scope="row">{x}</th><td>{y}</td><td>{z}</td></tr>' for x,y,z in VS)
b += f"""<section class="sec dark"><div class="wrap"><div class="c rv"><span class="eb">Comparar</span><h2>Por que não uma agência mensal?</h2><p class="lead">Porque você paga uma vez, aprende o caminho e fica com tudo.</p></div>
  <div class="glass rv cmpt-w"><table class="cmpt"><thead><tr><th></th><th>Agência mensal</th><th>Estratégia 90 dias</th></tr></thead><tbody>{vr}</tbody></table></div>
  <p class="note c">Faixa de mensalidade com base nos contratos de gestão de redes que a própria Explore praticava.</p></div></section>"""
b += pricing(offer('Estratégia 90 dias','Três meses para descobrir o que funciona no seu negócio.',[('Duração','3 meses'),('Diagnóstico','8 frentes'),('Dossiê, plano e calendário','no mês 1'),('Painel de métricas','incluso'),('Reuniões gravadas','3, uma por mês'),('Plano do próximo ciclo','no mês 3')],'10x R$ 267','sem juros, ou R$ 2.670 à vista','Quero a estratégia','#contato',solo=True), [('Vocês executam por mim?','Não. A estratégia é para você executar. Se precisar de site ou vídeo, temos os produtos separados.'),('Serve para qualquer negócio?','Para negócio local com pelo menos alguns meses de operação. Se ainda vai abrir, veja o Setup.'),('Como funciona o pagamento?','Em até 10x sem juros no cartão, ou à vista no Pix.'),('E se eu quiser continuar depois?','Você pode fazer um novo ciclo de 90 dias com o plano que sai do mês 3.')])
b += nextstep('Vai abrir um negócio novo?', 'O Setup de abertura entrega site, Instagram, vídeos e plano antes de você abrir as portas.', 'Ver setup', 'setup-de-abertura.html')
page('estrategia-90-dias.html', 'Estratégia 90 dias, Explore Digital', 'Página de produto de uma consultoria de marketing de 90 dias com diagnóstico, plano e três reuniões mensais.', b, 'estrategia-90-dias.html')

# ---------------- SETUP ----------------
b = phero('Setup de abertura', 'Você investiu na obra.<br><span class="l">Agora o cliente precisa chegar.</span>', 'Site, Instagram, vídeos e plano de lançamento prontos em até 60 dias, antes de abrir as portas.', 'Sob consulta', 'orçamento conforme o tamanho do projeto', 'Vou abrir um negócio', 'laduna.jpg', ('key','Abertura em 60 dias','Tudo pronto antes do primeiro cliente'), ('globe','Site e Instagram no ar','Desde o primeiro dia'))
b += forwho('Para quem está abrindo e não pode errar.', [('1','Já gastou com obra, móveis e equipe.','O dinheiro foi para a estrutura e o marketing ficou para depois.'),('2','Abre em poucas semanas.','Não dá tempo de contratar três fornecedores e coordenar todo mundo.'),('3','Quer começar do jeito certo.','Marca, site e perfil coerentes desde o primeiro post.')])
b += includes('Tudo o que vem no Setup.', 'Um pacote só, um responsável só, uma data de entrega.', [('Site completo','Até 10 páginas, 2 idiomas, reservas e integrações.'),('Conta Meta configurada','Business Suite, Instagram e Facebook ligados e prontos para anunciar.'),('Perfil do Instagram construído','Bio, destaques com capas e link para o WhatsApp.'),('3 meses de publicações','36 posts: 12 vídeos, 12 carrosséis e 12 fotos do ensaio fotográfico.'),('Ensaio fotográfico','Fotos profissionais do espaço, dos quartos, da comida e da equipe.'),('Perfil no Google','Criado e configurado, com fotos, horários e categoria certa.'),('Estratégia e plano de lançamento','O que fazer nos primeiros 90 dias, semana a semana.'),('Assessoria de operação','Canais de reserva, políticas e atendimento pelo WhatsApp, de quem já tocou hostel.')])
b += howto('Pronto em até 60 dias.', [('Imersão','Visita ou chamada, briefing e levantamento do que já existe.','Semanas 1 e 2 · dias 1 a 14'),('Marca e conteúdo','Textos, fotos, roteiros e o dia de captação dos vídeos.','Semanas 3 e 4 · dias 15 a 30'),('Site, Instagram e Google','Construção, primeiros posts e perfil no Google, com sua revisão.','Semanas 5 e 6 · dias 31 a 45'),('Ajustes e lançamento','Última revisão, plano de lançamento entregue e tudo no ar.','Semanas 7 e 8 · dias 46 a 60')])
# quanto custaria contratar cada parte separado (valores das páginas de produto; os 3 novos a confirmar com o João)
SEPARADO = [('Site completo','R$ 2.870'),('Conta Meta configurada (Instagram e Facebook)','R$ 470'),('Perfil do Instagram construído, com destaques','R$ 670'),('Ensaio fotográfico (12 fotos para o feed)','R$ 1.470'),('12 vídeos editados','R$ 2.870'),('12 carrosséis','R$ 1.170'),('Perfil no Google configurado','R$ 970'),('Estratégia e plano de lançamento de 90 dias','R$ 2.670'),('Assessoria de operação','R$ 1.970')]
_tot = sum(int(v.replace('R$ ','').replace('.','')) for _,v in SEPARADO)
_rows = ''.join(f'<tr><th>{a}</th><td>{v}</td></tr>' for a,v in SEPARADO) + f'<tr class="tot"><th>Total contratando separado</th><td>R$ {_tot:,}'.replace(',','.') + '</td></tr>'
b += f'''<section class="sec dark"><div class="wrap"><div class="c rv"><span class="eb">Valores</span><h2>Quanto custaria separado.</h2><p class="lead">Cada parte do Setup também é vendida sozinha. No Setup você paga menos que a soma e tem um responsável só.</p></div>
<div class="glass rv cmpt-w setupt"><table class="cmpt"><thead><tr><th>Parte do Setup</th><th>Separado</th></tr></thead><tbody>{_rows}</tbody></table></div></div></section>'''
b += pricing(offer('Setup de abertura','Tudo pronto antes de abrir as portas.',[('Site completo','incluso'),('Conta Meta e perfil do Instagram','configurados'),('Publicações','36, para 3 meses'),('Ensaio fotográfico','incluso'),('Perfil no Google','configurado'),('Plano de lançamento','90 dias'),('Assessoria de operação','inclusa'),('Prazo','até 60 dias')],'Sob consulta','orçamento conforme o tamanho do projeto','Pedir orçamento','#contato',solo=True), [('Por que sob consulta?','O valor muda com o tamanho do projeto: número de páginas, idiomas e se a captação exige deslocamento. Em 15 minutos de conversa fechamos o orçamento.'),('Preciso continuar com vocês depois?','Não. Depois da abertura você segue com quem quiser. Se quiser, temos o plano de cuidado do site.'),('Vocês fazem a marca do zero?','Se ainda não tiver identidade visual, orçamos junto.'),('Atendem fora do Nordeste?','Sim. A captação entra na agenda da cidade mais próxima ou com deslocamento orçado.')])
b += nextstep('Abriu? Mantenha o ritmo.', 'Com o Pacote 4 vídeos você renova o conteúdo todo mês, sem contrato.', 'Ver pacote de vídeos', 'conteudo.html')
page('setup-de-abertura.html', 'Setup de abertura, Explore Digital', 'Página de produto de um pacote completo de marketing para negócio que está abrindo: site, Instagram, vídeos, Google e plano de lançamento em 60 dias.', b, 'setup-de-abertura.html')

# ---------------- CALENDÁRIO DO TURISMO 2027 (infoproduto) ----------------
# Link do checkout da Hotmart: enquanto estiver vazio, o botão abre o WhatsApp com a mensagem de compra.
HOTMART_CALENDARIO = ''
_cal_wa = 'https://wa.me/+5585991043067?text=' + 'Oi!%20Quero%20comprar%20o%20Calend%C3%A1rio%20do%20turismo%202027.'
_cal_href = HOTMART_CALENDARIO or _cal_wa
_cal_btn = f'<a class="btn" href="{_cal_href}" target="_blank" rel="noopener">Quero o calendário</a>'
def _isca_form(origem):
    return f'<form class="isca" id="isca" action="/api/lista" method="post"><input type="hidden" name="origem" value="{origem}"><label class="isca-campo"><span class="vh">Seu e-mail</span><input name="email" type="email" required autocomplete="email" placeholder="seu@email.com"></label><button class="btn" type="submit">Receber por e-mail</button><small class="isca-ok" role="status" aria-live="polite"></small></form>'
b = f"""<header class="hero phero cal"><div class="wrap">
  <div class="rv"><span class="eb">Infoproduto · Edição 2027</span><h1>Quem enche a casa no feriado <span class="l">vendeu o feriado meses antes.</span></h1>
    <p class="lead">O Calendário do turismo 2027 mostra, mês a mês, o que postar e o que já precisa estar à venda. Para pousadas, hostels e negócios de turismo de todo o Brasil.</p>
    <div class="pricepill"><b>R$ 29,90</b>pagamento único, acesso imediato</div>
    <div class="ctas">{_cal_btn}<a class="more" href="#dentro">O que tem dentro</a></div></div>
  <div class="calcapa rv"><img src="assets/calendario/capa-quadrada.jpg" alt="Capa do Calendário do turismo 2027"></div>
</div></header>
<section class="sec dark" id="dentro"><div class="wrap"><div class="c rv"><span class="eb">O que tem dentro</span><h2>17 páginas para planejar o ano inteiro.</h2><p class="lead">PDF em A4, para ler no celular ou imprimir.</p></div>
<div class="kpis"><div class="kpi glass rv"><b>12</b><span>meses comentados</span></div><div class="kpi glass rv"><b>10</b><span>feriadões com a data para começar a vender</span></div><div class="kpi glass rv"><b>15</b><span>grandes eventos que lotam destinos</span></div><div class="kpi glass rv"><b>10</b><span>destinos com a temporada mês a mês</span></div></div>
<div class="inc" style="margin-top:28px">
 <div class="glass rv">{CK}<span><b>Os feriadões de 2027</b><span>Cada um com a data para começar a vender. Réveillon e Carnaval, com 4 a 6 meses de antecedência.</span></span></div>
 <div class="glass rv">{CK}<span><b>Grandes eventos</b><span>Carnaval, Lollapalooza, São João, Parintins, The Town, GP de Fórmula 1, Réveillon e outros.</span></span></div>
 <div class="glass rv">{CK}<span><b>Temporada por destino</b><span>Do litoral do Ceará à serra gaúcha e a Alter do Chão, mês a mês.</span></span></div>
 <div class="glass rv">{CK}<span><b>12 meses comentados</b><span>Datas, clima por região, o que postar, uma legenda pronta e o que vender.</span></span></div>
</div></div></section>
<section class="sec deep"><div class="wrap"><div class="c rv"><span class="eb">Por dentro</span><h2>Veja algumas páginas.</h2></div>
<div class="calpags rv"><figure><img src="assets/calendario/como-usar.jpg" alt="Página Como usar" loading="lazy"><figcaption>Como usar</figcaption></figure><figure><img src="assets/calendario/ano.jpg" alt="Página O ano numa página" loading="lazy"><figcaption>O ano numa página</figcaption></figure><figure><img src="assets/calendario/eventos.jpg" alt="Página Grandes eventos" loading="lazy"><figcaption>Grandes eventos</figcaption></figure><figure><img src="assets/calendario/janeiro.jpg" alt="Página do mês de janeiro" loading="lazy"><figcaption>Um mês por página</figcaption></figure></div></div></section>"""
b += forwho('Para quem vive de turismo.', [('1','Pousadas, hostels e hotéis','Para vender o feriado antes de ele chegar, sem depender só das plataformas.'),('2','Agências de passeio e escolas','Kite, surf e passeios: saiba quando cada destino enche.'),('3','Restaurantes e beach clubs','Use as datas como gancho de conteúdo o ano inteiro.')])
b += pricing(offer('Calendário do turismo 2027','O plano do ano, mês a mês.',[('Formato','PDF, 17 páginas'),('Entrega','imediata, pela Hotmart'),('Garantia','7 dias'),('Pagamento','único')],'R$ 29,90','pagamento único','Quero o calendário',_cal_href,solo=True), [('Serve para a minha região?','Sim. Feriados e eventos são nacionais, e cada mês tem o resumo do Nordeste, do Sul e Sudeste e do Norte e Centro-Oeste.'),('Como recebo?','O PDF fica disponível logo depois da compra, na sua área da Hotmart.'),('Posso imprimir?','Sim, é em A4.'),('E se eu não gostar?','Você tem 7 dias de garantia e recebe o valor de volta.')])
b += f"""<section class="sec light" id="gratis"><div class="wrap"><div class="free glass rv"><div><h3>Comece pelo grátis: Feriados e datas importantes 2027</h3><p>Os 10 feriadões do ano e as 40 datas que movem o turismo no Brasil.</p></div>{_isca_form('feriados-2027')}</div><p class="isca-lgpd rv">Usamos seu e-mail só para enviar o material e novidades da Explore. Você sai da lista quando quiser.</p></div></section>"""
b += nextstep('Quer que a gente faça por você?', 'Com o Pacote 4 vídeos você grava num dia o conteúdo das datas que importam para o seu negócio.', 'Ver pacote de vídeos', 'conteudo.html')
page('calendario-2027.html', 'Calendário do turismo 2027, Explore Digital', 'Página de venda de um infoproduto em PDF: calendário do turismo de 2027 para pousadas e negócios de turismo, com capa, páginas de amostra, preço e formulário do material grátis.', b, 'calendario-2027.html')

# ---------------- PORTFÓLIO ----------------

DET = {
 'noworries': dict(
  stats=[('3','idiomas: PT, EN e ES'),('21','posts no blog, em 3 idiomas'),('8','guias de praias de Pipa'),('0','comissão na reserva direta')],
  feats=[('Busca de disponibilidade','Check-in, check-out e pessoas, direto no motor de reservas do hostel.'),('Tábua de maré oficial','Dados da Marinha do Brasil, atualizados sozinhos todo dia, com a tábua do mês.'),('Uma página por quarto','Dormitórios e suíte com fotos, comodidades e botão de reserva.'),('Guia de Pipa','Páginas de praias e passeios que trazem visita pelo Google.'),('Blog em 3 idiomas','Posts sobre Pipa que atraem quem ainda está planejando a viagem.'),('WhatsApp com mensagem pronta','Cada botão abre a conversa já dizendo de onde a pessoa veio.')],
  integ=['HQBeds (motor de reservas)','Tábua de maré da Marinha (DHN)','GitHub Actions (atualização diária)','WhatsApp','Vimeo','Google Maps','Instagram','Dados estruturados e hreflang','Vercel']),
 'trips': dict(
  stats=[('3','idiomas: PT, EN e ES'),('1','página por trip'),('24h','trip encerrada sai do ar sozinha'),('0','framework, carrega rápido')],
  feats=[('Catálogo de trips','Cada viagem com página própria: roteiro, datas, preço e o que está incluso.'),('Próprias e parceiras','O site separa a trip que a Explore opera da que só divulga, com o botão certo para cada uma.'),('Calendário que se atualiza','Uma rotina diária tira do ar a trip que já passou, sem ninguém mexer.'),('3 idiomas no mesmo build','Português, inglês e espanhol, com seletor no menu.'),('Blog e equipe','Posts das viagens e quem está por trás de cada trip.'),('Marca completa','Manual de marca, símbolos por esporte e paleta própria.')],
  integ=['WhatsApp e grupo da comunidade','Instagram','Vimeo','Vercel Cron (rebuild diário)','Pipeline de imagens WebP','Headers de segurança','Vercel']),
 'batevento': dict(
  stats=[('4','idiomas: PT, EN, ES e FR'),('4,6','nota no Google, mostrada no site'),('2','canais de reserva: motor e WhatsApp'),('0','link para o Booking.com')],
  feats=[('Reserva direta','Barra de datas que leva ao motor de reservas já com check-in, noites e hóspedes.'),('WhatsApp com mensagem pronta','A conversa abre com datas e quarto escolhidos, no idioma do hóspede.'),('Quartos detalhados','Fotos, capacidade e o que tem em cada quarto.'),('Kitesurf e downwind','Página para o público do vento, com a lagoa e as rotas.'),('Restaurante La Famiglia','Página própria com horário e QR code do cardápio.'),('Avaliações reais','Notas do Google e do Booking e depoimentos com a fonte.')],
  integ=['Beds24 (motor de reservas)','WhatsApp','Google Maps (Place ID)','Vimeo','Instagram','Dados estruturados (JSON-LD)','Testes de acessibilidade e LGPD','Vercel']),
 'tripzkite': dict(
  stats=[('3','idiomas: PT, EN e ES'),('4','cursos com preço no site'),('2','downwinds no calendário'),('20+','países de alunos (dado da escola)')],
  feats=[('Cursos com preço','Do primeiro voo à evolução guiada, com horas e valor.'),('Calendário de kitetrips','Expedições de downwind com datas, roteiro e perguntas frequentes.'),('Formulário para o WhatsApp','O pedido chega no WhatsApp já organizado.'),('O spot','Por que a lagoa é segura e o vento é constante, em blocos curtos.'),('Galeria e depoimentos','Fotos reais e relatos de alunos.'),('Animações leves','Entrada suave dos blocos, sem pesar no celular.')],
  integ=['WhatsApp','Instagram','Vimeo','React e Vite','Vercel']),
}
def case_extra(k):
    d = DET[k]
    st = ''.join(f'<div class="kpi glass rv"><b>{a}</b><span>{b}</span></div>' for a,b in d['stats'])
    ft = ''.join(f'<div class="glass rv">{CK}<span><b>{a}</b><span>{b}</span></span></div>' for a,b in d['feats'])
    it = ''.join(f'<span>{x}</span>' for x in d['integ'])
    return f"""<section class="sec dark"><div class="wrap"><div class="c rv"><span class="eb">Destaques</span><h2>O projeto em números.</h2></div><div class="kpis">{st}</div></div></section>
<section class="sec deep"><div class="wrap"><div class="c rv"><span class="eb">Funções</span><h2>O que o site faz.</h2><p class="lead">Cada função existe para levar o visitante até a reserva.</p></div><div class="inc">{ft}</div></div></section>
<section class="sec dark"><div class="wrap"><div class="c rv"><span class="eb">Integrações</span><h2>Conectado ao que o negócio já usa.</h2></div><div class="integ rv">{it}</div></div></section>"""

def device(k, url='', nome=''):
    # mockup clicável: abre o visualizador com o site inteiro para rolar
    return f'''<div class="devices rv" data-viewer role="button" tabindex="0" aria-label="Abrir o site em tela grande"><div class="laptop"><div class="lbar"><i></i><i></i><i></i></div><div class="screen" style="background-image:url(assets/cases/{k}-d.jpg)"></div></div><div class="phone"><div class="screen" style="background-image:url(assets/cases/{k}-m.jpg)"></div></div><span class="vtip glass">Clique para navegar</span></div>
<div class="ctas" style="margin-top:64px"><button type="button" class="more vopen" data-viewer>Navegar pelo site em tela grande</button></div>
<dialog class="viewer" id="viewer" aria-label="Site {nome}"><div class="vbar"><div class="vseg" role="group" aria-label="Tela"><button type="button" data-modo="d" aria-pressed="true">Computador</button><button type="button" data-modo="m" aria-pressed="false">Celular</button></div><span class="vnome">{nome}</span><button type="button" class="vclose" aria-label="Fechar">×</button></div>
<div class="vstage"><div class="vframe d"><div class="lbar"><i></i><i></i><i></i></div><div class="vscroll" tabindex="0"><img data-d="assets/cases/{k}-full-d.jpg" data-m="assets/cases/{k}-full-m.jpg" alt="Página inicial do site {nome}"></div></div></div><p class="vhint">Role dentro da tela para ver o site inteiro.</p></dialog>'''
sc = ''
for k,n,loc,url,d,tags,hl in SITES:
    sc += f'<a class="case glass rv" href="case-{k}.html"><div class="pic shot" style="background-image:url(assets/cases/{k}-d.jpg)"></div><div class="bd"><span class="loc">{loc}</span><h3>{n}</h3><p>{hl}</p><span class="more" style="margin-top:auto">Ver o projeto</span></div></a>'
cc = ''
for img,n,loc,res,d,tags,page_ in CONT:
    r = f'<div class="res">{res}</div>' if res else ''
    t = ''.join(f'<span>{x}</span>' for x in tags)
    pic = f'<div class="pic"><img src="assets/{img}.jpg" alt="{n}" loading="lazy"></div>' if img else f'<div class="pic ph"><span>{n}</span><small>Foto a enviar</small></div>'
    tagname = 'a' if page_ else 'article'
    href = f' href="case-{img}.html"' if page_ else ''
    lk = '<span class="more">Ver o projeto</span>' if page_ else '<span class="soon">Página do projeto em breve</span>'
    cc += f'<{tagname} class="case glass rv"{href}>{pic}<div class="bd"><span class="loc">{loc}</span><h3>{n}</h3>{r}<p>{d}</p><div class="tags">{t}</div>{lk}</div></{tagname}>'
b = f"""<header class="hero c"><div class="wrap"><span class="eb">Portfólio</span><h1>Negócios que já<br><span class="l">passaram por aqui.</span></h1>
<p class="lead">Pousadas, hostels, beach clubs e escolas de kite. Separados pelo que fizemos: sites ou conteúdo.</p>
<div class="seg"><a href="#p-sites">Sites</a><a href="#p-conteudo">Conteúdo</a></div></div></header>
<section class="sec dark" id="p-sites" style="padding-top:clamp(40px,6vw,72px)"><div class="wrap"><div class="c rv"><span class="eb">Sites</span><h2>Sites que fizemos.</h2><p class="lead">Clique em um projeto para navegar pelo site.</p></div><div class="cases">{sc}</div></div></section>
<section class="sec deep" id="p-conteudo"><div class="wrap"><div class="c rv"><span class="eb">Conteúdo</span><h2>Perfis que cuidamos.</h2><p class="lead">Números só onde o cliente confirmou.</p></div><div class="cases">{cc}</div></div></section>"""
b += nextstep('Quer o seu negócio aqui?', 'Comece pelo produto que resolve o seu problema de hoje.', 'Ver soluções', 'index.html#etapas')
page('portfolio.html', 'Portfólio, Explore Digital', 'Página de portfólio de uma agência de marketing separada em sites e conteúdo, com cartões clicáveis para a página de cada projeto.', b, 'portfolio.html')

for k,n,loc,url,d,tags,hl in SITES:
    t = ''.join(f'<span>{x}</span>' for x in tags)
    visit = f'<a class="btn" href="{url}" target="_blank" rel="noopener">Visitar o site</a>' if url else '<span class="soon">Link do site a confirmar</span>'
    b = f"""<header class="hero c"><div class="wrap"><a class="more back" href="portfolio.html#p-sites">Portfólio</a><span class="eb">{loc}</span><h1>{n}</h1><p class="lead">{d}</p>
<div class="ctas">{visit}<a class="more" href="sites.html">Quero um site assim</a></div>
{device(k, nome=n)}
<div class="tags" style="justify-content:center;margin-top:36px">{t}</div></div></header>"""
    b += case_extra(k)
    b += reels(SLUG[k], 'Conteúdo que também fizemos.', 'Além do site, cuidamos do perfil. Toque para assistir.')
    b += nextstep('Quer um site como este?', 'Landing page a partir de 10x R$ 117. Site completo a partir de 10x R$ 287.', 'Ver sites', 'sites.html')
    page(f'case-{k}.html', f'{n}, portfólio Explore Digital', f'Página de case de um site feito pela agência, com o site rolando dentro de um notebook e de um celular e um botão para visitar.', b, 'portfolio.html')

for img,n,loc,res,d,tags,page_ in CONT:
    if not page_: continue
    t = ''.join(f'<span>{x}</span>' for x in tags)
    big = f'<div class="bignum glass rv">{res}</div>' if res else ''
    ph = ''.join(f'<div class="pic g ph"><span>{x}</span><small>A selecionar do Instagram</small></div>' for x in ['Reel 1','Reel 2','Reel 3','Carrossel','Foto','Reel 4'])
    gal = reels(SLUG[img]) or f'<section class="sec dark"><div class="wrap"><div class="c rv"><span class="eb">Galeria</span><h2>Alguns conteúdos.</h2><p class="lead">Reels, carrosséis e fotos que entram aqui depois da seleção.</p></div><div class="gal">{ph}</div></div></section>'
    b = f"""<header class="hero c"><div class="wrap"><a class="more back" href="portfolio.html#p-conteudo">Portfólio</a><span class="eb">{loc}</span><h1>{n}</h1><p class="lead">{d}</p>
{big}
<div class="pic rv" style="aspect-ratio:16/8;margin-top:48px"><img src="assets/{img}.jpg" alt="{n}"></div>
<div class="tags" style="justify-content:center;margin-top:28px">{t}</div></div></header>
{gal}"""
    b += nextstep('Quer conteúdo assim no seu perfil?', 'Pacote de 4 vídeos com captação no seu negócio por R$ 970.', 'Ver conteúdo', 'conteudo.html')
    page(f'case-{img}.html', f'{n}, portfólio Explore Digital', 'Página de case de social media com número de crescimento, foto principal e galeria de conteúdos.', b, 'portfolio.html')
_desc = {f'portfolio-{SLUG[k]}': d for k,n,loc,url,d,tags,hl in SITES}
_desc.update({f'portfolio-{SLUG[img]}': d for img,n,loc,res,d,tags,page_ in CONT if img})
for p_ in PAGINAS:
    if p_['pagina'] in _desc: p_['descricao'] = _desc[p_['pagina']]
json.dump(PAGINAS, open(os.path.join(RAIZ, 'content', 'site-novo', 'paginas.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(PAGINAS), 'páginas')
