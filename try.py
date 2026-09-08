import glob
from bs4 import BeautifulSoup

from walk import walk
from extractors import (
    extract_page_header,
    extract_more_to_explore,
    extract_why,
    extract_page_divider,
    group_loose,
)

BACKUPS = r'C:\Users\prest\OneDrive\Desktop\TNTDENTAL\TNT2ASTRO\bridgerortho-backup'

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


for path in glob.glob(BACKUPS + r'\*.html'):
    page_name = path.split('\\')[-1]
    sections = convert_page(path, page_name)

    print(f"\n{page_name}  ({len(sections)} sections)")
    for s in sections:
        name = s['_component'].split('/')[-1]
        label = s.get('heading') or s.get('eyebrow') or ''
        print(f"   {name:18} {label[:55]}")