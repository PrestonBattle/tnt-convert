import glob
import os
from theme import extract_theme, extract_fonts

ROOT = r'C:\Users\prest\OneDrive\Desktop\TNTDENTAL\TNT2ASTRO'

for folder in sorted(glob.glob(ROOT + r'\*-backup')):
    site = os.path.basename(folder)

    css = ''
    for f in sorted(glob.glob(os.path.join(folder, '*.css'))):
        css += open(f, encoding='utf-8', errors='replace').read() + '\n'
    if not css:
        print(site, '- no css found')
        continue

    html_path = os.path.join(folder, 'index.html')
    if not os.path.exists(html_path):
        print(site, '- no index.html')
        continue
    html = open(html_path, encoding='utf-8', errors='replace').read()

    theme = extract_theme(css)
    fonts = extract_fonts(html, css)

    print(f'\n=== {site}')
    print('   brand    :', theme['brand'])
    print('   accent   :', theme['accent'])
    print('   body     :', fonts['body'][:60])
    print('   headings :', fonts['headings'][:60])
    print('   link     :', fonts['link'][:70])