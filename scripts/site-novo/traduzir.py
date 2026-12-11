"""
Gera as páginas em inglês e espanhol a partir das de português.

Lê content/site-novo/pt/*.html, troca cada texto visível (e alt, aria-label,
placeholder e title) pelo que está em scripts/site-novo/i18n/{en,es}.json e
escreve em content/site-novo/{en,es}/. Texto sem tradução fica em português e
é listado no fim, para não sumir nada da página.

  python3 scripts/site-novo/traduzir.py            # gera EN e ES
  python3 scripts/site-novo/traduzir.py --faltando # lista o que falta traduzir
"""
import os, re, json, sys, html
from html.parser import HTMLParser

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '..', '..'))
PT = os.path.join(RAIZ, 'content', 'site-novo', 'pt')
ATTRS = ('alt', 'aria-label', 'placeholder', 'title')
LETRA = re.compile(r'[A-Za-zÀ-ÿ]')

def textos(src):
    """Devolve a lista de (início, fim, texto) de cada trecho traduzível."""
    out = []
    # texto entre tags, fora de <svg>/<script>/<style>
    pos = 0
    skip = 0
    for m in re.finditer(r'<(/?)([a-zA-Z0-9]+)([^>]*)>|([^<]+)', src):
        if m.group(4) is not None:
            if skip: continue
            t = m.group(4)
            core = t.strip()
            if core and LETRA.search(core):
                ini = m.start(4) + (len(t) - len(t.lstrip()))
                out.append((ini, ini + len(core), core))
        else:
            fecha, tag, resto = m.group(1), m.group(2).lower(), m.group(3)
            if tag in ('svg', 'script', 'style'):
                if fecha: skip = max(0, skip - 1)
                elif not resto.rstrip().endswith('/'): skip += 1
                continue
            if not fecha:
                for a in ATTRS:
                    for am in re.finditer(r'\b' + a + r'="([^"]*)"', resto):
                        v = am.group(1)
                        if v.strip() and LETRA.search(v):
                            ini = m.start(3) + am.start(1)
                            out.append((ini, ini + len(v), v))
    return sorted(out)

def chaves():
    vistos = {}
    for f in sorted(os.listdir(PT)):
        s = open(os.path.join(PT, f), encoding='utf-8').read()
        for _, _, t in textos(s):
            vistos.setdefault(t, f)
    return vistos

def gerar(lang):
    dic = json.load(open(os.path.join(AQUI, 'i18n', f'{lang}.json'), encoding='utf-8'))
    destino = os.path.join(RAIZ, 'content', 'site-novo', lang)
    os.makedirs(destino, exist_ok=True)
    falta = set()
    for f in sorted(os.listdir(PT)):
        s = open(os.path.join(PT, f), encoding='utf-8').read()
        partes, ult = [], 0
        for ini, fim, t in textos(s):
            partes.append(s[ult:ini])
            if t in dic and dic[t]: partes.append(dic[t])
            else: partes.append(t); falta.add(t)
            ult = fim
        partes.append(s[ult:])
        out = ''.join(partes).replace('lang="pt"', f'lang="{lang}"')
        open(os.path.join(destino, f), 'w', encoding='utf-8').write(out)
    return falta

if __name__ == '__main__':
    if '--faltando' in sys.argv or '--chaves' in sys.argv:
        ks = chaves()
        if '--chaves' in sys.argv:
            print(json.dumps(list(ks), ensure_ascii=False, indent=0))
        else:
            for lang in ('en', 'es'):
                p = os.path.join(AQUI, 'i18n', f'{lang}.json')
                d = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}
                print(lang, [k for k in ks if not d.get(k)])
        sys.exit()
    for lang in ('en', 'es'):
        falta = gerar(lang)
        print(lang, 'ok', f'{len(falta)} sem tradução' if falta else 'tudo traduzido')
        for t in sorted(falta)[:20]: print('   ', t[:90])
