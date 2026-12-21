"""Builds the Lite entry point study prototypes (study-a, study-b) from src/study.html.
Reuses the shared CSS, icons and content from src/template.html. Run: python3 build_study.py"""
import os
t = open('src/template.html').read()
css = t[t.index('<style>') + 7:t.index('</style>')]
js = t[t.index('const I = {'):t.index('/* Entry name and icon')]
s = open('src/study.html').read().replace('/*__BASE_CSS__*/', css).replace('//__BASE_JS__', js)
# Study images are light only, so the prototypes stay light whatever the phone's theme
s = s.replace('@media (prefers-color-scheme: dark)', '@media not all').replace("matchMedia('(prefers-color-scheme: dark)')", "matchMedia('not all')")
cut = s.index('<div class="stage">')
head_part, body_part = s[:cut], s[cut:]
META = '<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n<meta name="robots" content="noindex, nofollow">\n<meta name="theme-color" content="#f6f8f9">\n<meta name="color-scheme" content="light">\n'
V = {
 'study-a': ('a', 'iHeart prototype A', 'Design A · Mini player opens Lite', 'Tap the mini player'),
 'study-b': ('b', 'iHeart prototype B', 'Design B · Discover | Lite on Home', 'Tap Lite at the top of Home'),
}
for folder, (design, title, name, hint) in V.items():
    sub = lambda x: x.replace('__TITLE__', title).replace('__NAME__', name).replace('__HINT__', hint).replace('__DESIGN__', design)
    os.makedirs(folder, exist_ok=True)
    open(f'{folder}/index.html', 'w').write(f'<!doctype html>\n<html lang="en">\n<head>\n{META}<base href="../">\n{sub(head_part)}</head>\n<body>\n{sub(body_part)}</body>\n</html>\n')
print('built study-a, study-b')

# One page listing every study link, for whoever sets up the UserTesting study
BASE = 'https://thamada-cloud.github.io/lite-mode-prototypes/'
links = [
 ('Part 1 image', 'Lite screen, iOS, Lite text removed', 'img/study/lite_screen.png'),
 ('Part 1 image', 'Now Playing screen, iOS', 'img/study/nowplaying_screen.png'),
 ('Part 1 image', 'Lite screen and Now Playing side by side, iOS, Lite text removed', 'img/study/lite_and_nowplaying.png'),
 ('Part 2 prototype', 'Design A, mini player opens Lite. Opens with Z100 playing. Every task runs in this one link', 'study-a/'),
 ('Part 2 prototype', 'Design B, Discover | Lite toggle on Home. Opens with Z100 playing. Every task runs in this one link', 'study-b/'),
 ('Part 3 image', 'Design A and Design B entry points side by side', 'img/study/entry_a_vs_b.png'),
 ('Part 3 image', 'Discover | Lite toggle close up', 'img/study/lite_toggle_closeup.png'),
]
rows = ''.join(f'<tr><td>{p}</td><td>{d}</td><td><a href="{u}">{BASE}{u}</a></td></tr>' for p, d, u in links)
os.makedirs('study', exist_ok=True)
open('study/index.html', 'w').write(f'''<!doctype html><html lang="en"><head>{META}<title>Lite entry point study links</title><base href="../">
<style>body{{font-family:-apple-system,system-ui,sans-serif;margin:40px auto;max-width:980px;padding:0 16px;color:#27292d}}table{{border-collapse:collapse;width:100%}}td{{padding:8px 10px;border-bottom:1px solid #e6eaed;font-size:14px;vertical-align:top}}td:first-child{{white-space:nowrap;color:#717276}}a{{color:#0054b7;word-break:break-all}}</style></head>
<body><h1>Lite entry point study, images and prototypes</h1><table>{rows}</table></body></html>''')
print('built study index')
