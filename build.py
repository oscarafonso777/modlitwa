import markdown,os,sys
SRC='/home/user/app-modlitwa/docs/legal'; OUT='/home/user/modlitwa'
BASE='https://oscarafonso777.github.io/modlitwa'
CSS="""body{margin:0;background:#FBF5E3;color:#2A2420;font:19px/1.6 'EB Garamond',Georgia,serif}
main{max-width:720px;margin:0 auto;padding:32px 20px 64px}h1{font-family:'Cormorant Garamond',Georgia,serif;color:#7A1F2B;font-size:34px;line-height:1.2}
h2{font-family:'Cormorant Garamond',Georgia,serif;color:#7A1F2B;font-size:24px;margin-top:32px;border-bottom:1px solid #D9CBA8}
a{color:#2E4A7D}table{border-collapse:collapse;width:100%;font-size:16px}td,th{border:1px solid #D9CBA8;padding:6px 8px;vertical-align:top;text-align:left}th{background:#F3EACF}
nav{font-size:16px;margin-bottom:8px}nav a{margin-right:14px}footer{margin-top:48px;font-size:14px;color:#6B5E52}
@media(prefers-color-scheme:dark){body{background:#1E1A16;color:#EDE3CC}h1,h2{color:#D98579}a{color:#7C97C9}th{background:#2A241E}td,th,h2{border-color:#4A4034}}"""
FONT=''
NAV=f'<nav><a href="{BASE}/">Modlitwa za dzieci</a><a href="{BASE}/prywatnosc/">Prywatność</a><a href="{BASE}/regulamin/">Regulamin</a><a href="{BASE}/usuwanie-konta/">Usuwanie konta</a></nav>'
def page(title,body):
    return f'<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title>{FONT}<style>{CSS}</style></head><body><main>{NAV}{body}<footer>© 2026 Modlitwa za dzieci · oskar.app.support@gmail.com</footer></main></body></html>'
date=sys.argv[1] if len(sys.argv)>1 else '16 grudnia 2026'
for src,slug,title in [('polityka-prywatnosci.md','prywatnosc','Polityka prywatności – Modlitwa za dzieci'),('regulamin.md','regulamin','Regulamin – Modlitwa za dzieci'),('usuwanie-konta.md','usuwanie-konta','Usuwanie konta – Modlitwa za dzieci')]:
    md=open(f'{SRC}/{src}').read().replace('[ADRES STRONY]',BASE).replace('[DATA PUBLIKACJI]',date)
    html=markdown.markdown(md,extensions=['tables'])
    os.makedirs(f'{OUT}/{slug}',exist_ok=True); open(f'{OUT}/{slug}/index.html','w').write(page(title,html))
idx='<h1>Modlitwa za dzieci</h1><p>Aplikacja, która pomaga rodzicom codziennie modlić się za swoje dzieci.</p><ul><li><a href="prywatnosc/">Polityka prywatności</a></li><li><a href="regulamin/">Regulamin</a></li><li><a href="usuwanie-konta/">Usuwanie konta</a></li></ul><p>Kontakt: <a href="mailto:oskar.app.support@gmail.com">oskar.app.support@gmail.com</a></p>'
open(f'{OUT}/index.html','w').write(page('Modlitwa za dzieci',idx))
open(f'{OUT}/README.md','w').write('# Modlitwa za dzieci · strona\n\nPolityka prywatności, regulamin i usuwanie konta (GitHub Pages).\nGenerowane z `docs/legal/*.md` repozytorium app-modlitwa skryptem `build.py`.\n')
