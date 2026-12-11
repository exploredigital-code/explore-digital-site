"""
Prende o CSS do rascunho (estilo.css) dentro de .sn, para não vazar para o
blog e as outras páginas que ainda usam o visual antigo. Saída: app/site-novo.css.
Rode depois de mudar estilo.css: python3 scripts/site-novo/escopo.py
"""
import os, re
RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
css = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'estilo.css'), encoding='utf-8').read()
css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
FORA = ('nav', 'footer', '.draft', '.lang')

def sel(s):
    s = s.strip()
    if s.startswith(FORA) or s.split()[0] in FORA: return None
    if s == ':root' or s == 'body': return '.sn'
    if s == 'html': return 'html'
    if s == '*': return '.sn,.sn *'
    if s.startswith('.js '): return '.js .sn ' + s[4:]
    if s.startswith('html '): return s
    return '.sn ' + s

def bloco(txt):
    out, i = [], 0
    while i < len(txt):
        j = txt.find('{', i)
        if j < 0: break
        cab = txt[i:j].strip()
        prof, k = 1, j + 1
        while prof:
            if txt[k] == '{': prof += 1
            elif txt[k] == '}': prof -= 1
            k += 1
        corpo = txt[j+1:k-1]
        if cab.startswith('@media') or cab.startswith('@supports'):
            dentro = bloco(corpo)
            if dentro: out.append(cab + '{' + dentro + '}')
        elif cab.startswith('@'):
            out.append(cab + '{' + corpo + '}')
        else:
            ss = [x for x in (sel(p) for p in cab.split(',')) if x]
            if ss: out.append(','.join(ss) + '{' + corpo + '}')
        i = k
    return '\n'.join(out)

res = '/* Gerado por scripts/site-novo/escopo.py a partir de estilo.css. Não editar aqui. */\n' + bloco(css) + '\n'
open(os.path.join(RAIZ, 'app', 'site-novo.css'), 'w', encoding='utf-8').write(res)
print('ok', res.count('{'), 'regras')
