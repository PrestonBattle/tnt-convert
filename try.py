"""Convert a legacy TNT site backup into an Astro site."""

import glob
from bs4 import BeautifulSoup
from theme import extract_theme, extract_fonts, write_theme

from walk import walk
from extractors import (
    extract_page_header,
    extract_more_to_explore,
    extract_why,
    extract_page_divider,
    group_loose,
)
from emit import emit_page
from scaffold import scaffold_site

ROOT = r'C:\Users\prest\OneDrive\Desktop\TNTDENTAL\TNT2ASTRO'
BASE = ROOT + r'\astro-component-base'
BACKUPS = ROOT + r'\bridgerortho-backup'
OUT = ROOT + r'\output\bridgerortho'

EXTRACTORS = {
    'why': extract_why,
    'more-to-explore': extract_more_to_explore,
    'page-divider': extract_page_divider,
}


def convert_page(path, page_name):
    """Return a list of section dicts for one legacy page."""
    html = open(path, encoding='utf-8', errors='replace').read()
    soup = BeautifulSoup(html, 'lxml')

    main = soup.find('main')
    if main is None:
        return []

    blocks = walk(main, page_name)
    sections = [extract_page_header(blocks)]
    blocks = group_loose(blocks)

    for b in blocks:
        if '_component' in b:
            sections.append(b)
            continue

        fn = EXTRACTORS.get(b['label'])
        if fn is None:
            print('      unhandled:', b['label'])
            continue

        result = fn(b['el'])
        if isinstance(result, list):
            sections.extend(result)
        else:
            sections.append(result)

    return sections


scaffold_site(BASE, BACKUPS, OUT)

css = ''
for f in sorted(glob.glob(BACKUPS + r'\*.css')):
    css += open(f, encoding='utf-8', errors='replace').read() + '\n'
html = open(BACKUPS + r'\index.html', encoding='utf-8', errors='replace').read()

write_theme(extract_theme(css), extract_fonts(html, css), OUT)
pages_dir = OUT + r'\src\content\pages'

for path in glob.glob(BACKUPS + r'\*.html'):
    page_name = path.split('\\')[-1]
    sections = convert_page(path, page_name)

    if not sections:
        print('skipped', page_name)
        continue

    emit_page(sections, page_name, pages_dir)
    print(f'{page_name:40} {len(sections)} sections')