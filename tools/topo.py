# A barra do topo, a mesma na página inicial e na documentação, nos dois idiomas.
# Marca à esquerda, pílulas no meio (a da página atual marcada) e, à direita, o idioma (PT-BR ou EN), o tema e Baixar.
DMG = 'https://github.com/oviniciusramosp/kite-download/releases/latest/download/Savanna.dmg'
TXT = {
 'en': dict(features='Features', faq='FAQ', docs='Docs', dl='Download', theme='Light or Dark Theme', lang='Language', other=('PT-BR', 'pt-BR', 'Português')),
 'pt': dict(features='Recursos', faq='Perguntas', docs='Documentação', dl='Baixar', theme='Tema Claro ou Escuro', lang='Idioma', other=('EN', 'en', 'English')),
}

def topo(k, r, hp, other_href, atual, version, icon, dl_icon):
    """k: 'en' ou 'pt'. r: caminho até a raiz do site. hp: caminho até a página inicial do idioma ('' nela mesma).
    other_href: a mesma página no outro idioma. atual: 'home' ou 'docs'. icon(nome): o SVG do Tabler."""
    t = TXT[k]
    def pill(href, nome, chave):
        on = ' aria-current="page"' if chave == atual else ''
        return f'<a class="tp-pill" href="{href}"{on}>{nome}</a>'
    marca = (f'<span class="appimg"><img class="light" src="{r}icon.png" alt="" width="32" height="32">'
             f'<img class="dark" src="{r}icon-dark.png?v=3" alt="" width="32" height="32"></span>')
    # Idioma: um dropdown com o atual marcado. O botão mostra a sigla curta (EN ou PT-BR).
    LINGUAS = {'en': ('EN', 'en', 'English'), 'pt': ('PT-BR', 'pt-BR', 'Português')}
    atual_l = LINGUAS[k]
    def item(l, chave):
        if chave == k:
            return f'<li><a role="menuitem" href="#" aria-current="true" lang="{l[1]}"><span>{l[2]}</span><small>{l[0]}</small>{icon("check")}</a></li>'
        return f'<li><a role="menuitem" href="{other_href}" hreflang="{l[1]}" lang="{l[1]}"><span>{l[2]}</span><small>{l[0]}</small>{icon("check")}</a></li>'
    menu = ''.join(item(LINGUAS[c], c) for c in ('en', 'pt'))
    lingua = (f'<div class="tp-lang"><button class="tp-langbtn" type="button" aria-haspopup="true" aria-expanded="false" aria-label="{t["lang"]}" title="{t["lang"]}">'
              f'{icon("world")}<span>{atual_l[0]}</span>{icon("chevron-down")}</button><ul class="tp-menu" role="menu" hidden>{menu}</ul></div>')
    return f'''<header class="top">
<a class="tp-brand" href="{hp or './'}">{marca}Savanna <small>Beta {version}</small></a>
<nav class="tp-links">{pill(hp + '#features', t['features'], 'features')}{pill(hp + '#faq', t['faq'], 'faq')}{pill(hp + 'docs/', t['docs'], 'docs')}</nav>
<div class="tp-actions">{lingua}<button class="tp-ic tp-theme" type="button" aria-label="{t['theme']}" title="{t['theme']}">{icon('sun')}{icon('moon')}</button><a class="tp-dl" href="{DMG}">{dl_icon}<span>{t['dl']}</span></a></div>
</header>'''
