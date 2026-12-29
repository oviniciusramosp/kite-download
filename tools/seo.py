# Cabeçalho de SEO das páginas do site (início e documentação), nos dois idiomas.
# Endereço canônico, hreflang, Open Graph, cartão do X, ícones e dados estruturados (JSON-LD).
# INDEXAR = False põe de volta o noindex em todas as páginas.
import json, html, os

BASE = 'https://savannabrowser.com/'
INDEXAR = True
NOME = 'Savanna Browser'
LOCALE = {'en': 'en_US', 'pt': 'pt_BR'}
HREFLANG = {'en': 'en', 'pt': 'pt-BR'}

def esc(s):
    return html.escape(s, quote=True)

def head(k, path, title, desc, r, image, image_alt, ld):
    """k: 'en' ou 'pt'. path: {'en': 'docs/', 'pt': 'pt/docs/'}, relativo a BASE. r: prefixo até a raiz do site.
    image: caminho da imagem de OG a partir da raiz. ld: lista de objetos JSON-LD."""
    url = BASE + path[k]
    outro = 'pt' if k == 'en' else 'en'
    linhas = [
        f'<meta name="robots" content="{"index, follow, max-image-preview:large" if INDEXAR else "noindex"}">',
        f'<title>{esc(title)}</title>',
        f'<meta name="description" content="{esc(desc)}">',
        f'<link rel="canonical" href="{url}">',
        f'<link rel="alternate" hreflang="en" href="{BASE + path["en"]}">',
        f'<link rel="alternate" hreflang="pt-BR" href="{BASE + path["pt"]}">',
        f'<link rel="alternate" hreflang="x-default" href="{BASE + path["en"]}">',
        f'<meta name="application-name" content="{NOME}">',
        f'<meta name="apple-mobile-web-app-title" content="Savanna">',
        '<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">',
        '<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">',
        f'<link rel="icon" href="{r}favicon.ico?v=3" sizes="32x32">',
        f'<link rel="icon" href="{r}favicon.png?v=3" type="image/png" sizes="64x64" media="(prefers-color-scheme: light)">',
        f'<link rel="icon" href="{r}favicon-dark.png?v=3" type="image/png" sizes="64x64" media="(prefers-color-scheme: dark)">',
        f'<link rel="icon" href="{r}icon-192.png?v=3" type="image/png" sizes="192x192">',
        f'<link rel="apple-touch-icon" href="{r}apple-touch-icon.png?v=3">',
        f'<link rel="manifest" href="{r}site.webmanifest">',
        '<meta property="og:type" content="website">',
        f'<meta property="og:site_name" content="{NOME}">',
        f'<meta property="og:title" content="{esc(title)}">',
        f'<meta property="og:description" content="{esc(desc)}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:locale" content="{LOCALE[k]}">',
        f'<meta property="og:locale:alternate" content="{LOCALE[outro]}">',
        f'<meta property="og:image" content="{BASE + image}?v=2">',
        '<meta property="og:image:type" content="image/png">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{esc(image_alt)}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{esc(title)}">',
        f'<meta name="twitter:description" content="{esc(desc)}">',
        f'<meta name="twitter:image" content="{BASE + image}?v=2">',
        f'<meta name="twitter:image:alt" content="{esc(image_alt)}">',
    ]
    for obj in ld:
        dado = json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
        linhas.append(f'<script type="application/ld+json">{dado}</script>')
    return '\n'.join(linhas)

def app(k, desc, version, faq=None):
    """O app (SoftwareApplication) e, se houver, as perguntas da página (FAQPage)."""
    url = BASE + ('' if k == 'en' else 'pt/')
    obj = {
        '@context': 'https://schema.org', '@type': 'SoftwareApplication',
        'name': NOME, 'alternateName': ['Savanna'],
        'description': desc, 'url': url, 'inLanguage': HREFLANG[k],
        'applicationCategory': 'BrowserApplication', 'operatingSystem': 'macOS 14 or later',
        'processorRequirements': 'Apple silicon', 'softwareVersion': version,
        'downloadUrl': 'https://github.com/oviniciusramosp/kite-download/releases/latest/download/Savanna.dmg', 'image': BASE + 'icon.png',
        'screenshot': BASE + 'telas/01-janela.webp',
        'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'},
    }
    site = {'@context': 'https://schema.org', '@type': 'WebSite', 'name': NOME, 'alternateName': 'Savanna', 'url': BASE, 'inLanguage': HREFLANG[k]}
    out = [site, obj]
    if faq:
        out.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]})
    return out

def docs(k, title, desc, path, raiz, assuntos, nome):
    """Uma página da documentação (TechArticle) com o caminho Início > Documentação > Assunto.
    raiz: o título da documentação. assuntos: [(pasta, título)] na abertura, None nas outras. nome: o título do assunto."""
    inicio = BASE + ('docs/' if k == 'en' else 'pt/docs/')
    url = BASE + path
    home = BASE + ('' if k == 'en' else 'pt/')
    return [
        {'@context': 'https://schema.org', '@type': 'TechArticle', 'headline': title if assuntos else nome, 'description': desc, 'url': url,
         'inLanguage': HREFLANG[k], 'image': BASE + ('og-docs-en.png' if k == 'en' else 'og-docs-pt.png'),
         'about': {'@type': 'SoftwareApplication', 'name': NOME, 'operatingSystem': 'macOS', 'applicationCategory': 'BrowserApplication'},
         **({'hasPart': [{'@type': 'TechArticle', 'name': n, 'url': inicio + s} for s, n in assuntos]} if assuntos else {'isPartOf': {'@type': 'TechArticle', 'name': raiz, 'url': inicio}})},
        {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': NOME, 'item': home},
            {'@type': 'ListItem', 'position': 2, 'name': raiz, 'item': inicio}]
            + ([] if assuntos else [{'@type': 'ListItem', 'position': 3, 'name': nome, 'item': url}])},
    ]

def robots():
    """robots.txt: tudo liberado para os buscadores e as IAs, menos os arquivos que geram o site."""
    regra = 'Disallow: /tools/' if INDEXAR else 'Disallow: /'
    return f'User-agent: *\n{regra}\n\nSitemap: {BASE}sitemap.xml\n'

def paginas():
    """A inicial, a abertura da documentação e uma página por assunto (as pastas de docs/)."""
    docs = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs')
    pags = [{'en': '', 'pt': 'pt/'}, {'en': 'docs/', 'pt': 'pt/docs/'}]
    for d in sorted(os.listdir(docs)):
        arq = os.path.join(docs, d, 'index.html')
        if os.path.isfile(arq):
            # O endereço em português é outro: está no hreflang da própria página.
            pt = open(arq, encoding='utf-8').read().split(f'hreflang="pt-BR" href="{BASE}')[1].split('"')[0]
            pags.append({'en': f'docs/{d}/', 'pt': pt})
    return pags

def sitemap(data):
    """sitemap.xml com as duas línguas de cada página ligadas por hreflang."""
    urls = []
    for pag in paginas():
        alt = ''.join(f'<xhtml:link rel="alternate" hreflang="{HREFLANG[k]}" href="{BASE + pag[k]}"/>' for k in ('en', 'pt'))
        alt += f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE + pag["en"]}"/>'
        for k in ('en', 'pt'):
            urls.append(f'<url><loc>{BASE + pag[k]}</loc><lastmod>{data}</lastmod>{alt}</url>')
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(urls) + '\n</urlset>\n')

def manifest():
    return json.dumps({'name': NOME, 'short_name': 'Savanna', 'start_url': './', 'display': 'browser',
                       'background_color': '#f5f5f7', 'theme_color': '#ffffff',
                       'icons': [{'src': 'icon-192.png', 'sizes': '192x192', 'type': 'image/png'},
                                 {'src': 'icon.png', 'sizes': '512x512', 'type': 'image/png'}]}, indent=1) + '\n'

if __name__ == '__main__':
    import datetime
    site = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    open(os.path.join(site, 'sitemap.xml'), 'w').write(sitemap(datetime.date.today().isoformat()))
    open(os.path.join(site, 'site.webmanifest'), 'w').write(manifest())
    open(os.path.join(site, 'robots.txt'), 'w').write(robots())
    print('ok sitemap.xml, site.webmanifest, robots.txt')
