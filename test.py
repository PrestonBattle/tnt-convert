from bs4 import BeautifulSoup
from extractors import split_into_groups
html = open(r'C:\Users\prest\OneDrive\Desktop\TNTDENTAL\TNT2ASTRO\bridgerortho-backup\traditional-braces.html', encoding='utf-8', errors='replace').read()
soup = BeautifulSoup(html, 'lxml')

divider = soup.find(class_='page-divider')
for g in split_into_groups(divider):
    kinds = [c.name for c in g['rest']]
    print(g['heading'].get_text(strip=True)[:40], '->', kinds)