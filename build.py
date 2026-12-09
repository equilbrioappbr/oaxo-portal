"""Gera páginas HTML estáticas e indexáveis para os artigos publicados."""
import json, pathlib, html, re
ROOT=pathlib.Path(__file__).parent
articles=json.loads((ROOT/'content/articles.json').read_text(encoding='utf-8'))
classes={'Games':'games','Finanças':'finance','Carreira':'career','Desenvolvimento':'growth'}
for a in articles:
    if a.get('status')!='published':
        continue
    slug=re.sub(r'[^a-z0-9-]+','-',a['id'].lower()).strip('-')
    out=ROOT/'artigos'/slug/'index.html'; out.parent.mkdir(parents=True,exist_ok=True)
    esc=html.escape
    body=''.join(f'<p>{esc(p)}</p>' for p in a.get('body','').split('\n\n') if p.strip())
    cat=esc(a.get('category','OAXO')); title=esc(a['title']); desc=esc(a.get('excerpt',''))
    cover=classes.get(a.get('category'),'oaxo')
    date=esc(a.get('date',''))
    doc=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#090b0f"><meta name="description" content="{desc}"><link rel="canonical" href="https://oaxo.com.br/artigos/{slug}/"><meta property="og:type" content="article"><meta property="og:title" content="{title} | OAXO"><meta property="og:description" content="{desc}"><title>{title} | OAXO</title><link rel="icon" href="../../assets/favicon.svg"><link rel="stylesheet" href="../../assets/styles.css"><script type="application/ld+json">{{"@context":"https://schema.org","@type":"Article","headline":"{title}","description":"{desc}","datePublished":"{date}","author":{{"@type":"Person","name":"{esc(a.get('author','Equipe OAXO'))}"}},"publisher":{{"@type":"Organization","name":"OAXO"}},"mainEntityOfPage":"https://oaxo.com.br/artigos/{slug}/"}}</script></head><body><header class="site-header"><div class="container header-inner"><a class="brand" href="../../"><span class="brand-mark">O</span><span class="brand-word">OAXO<span class="brand-dot">.</span><small>CONHECIMENTO PARA EVOLUIR</small></span></a><a class="article-back" href="../../">← Voltar ao portal</a></div></header><main class="container article-page"><span class="eyebrow">{cat.upper()} · OAXO JOURNAL</span><h1>{title}</h1><p class="lead">{desc}</p><div class="article-meta"><span>{esc(a.get('author','Equipe OAXO'))}</span><i></i><time>{date}</time><i></i>{esc(a.get('readTime','3 min'))} de leitura</div><div class="article-cover article-cover-large cover-{cover}"><span class="cover-mark">O</span><span class="cover-caption">OAXO JOURNAL</span></div><div class="body">{body}</div><div class="article-notice">Este conteúdo é informativo e educativo. Verifique fontes oficiais antes de tomar decisões financeiras ou técnicas.</div></main><footer class="site-footer"><div class="container footer-bottom"><span>© 2026 OAXO.</span><a href="../../">Voltar ao início ↗</a></div></footer></body></html>'''
    out.write_text(doc,encoding='utf-8')
print('Páginas estáticas geradas.')
