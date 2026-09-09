import glob
import os
from theme import extract_theme, extract_fonts

from bs4 import BeautifulSoup
from chrome import extract_nav
import json

ROOT = r'C:\Users\prest\OneDrive\Desktop\TNTDENTAL\TNT2ASTRO'

html = open(r'C:\Users\prest\OneDrive\Desktop\TNTDENTAL\TNT2ASTRO\bridgerortho-backup\index.html', encoding='utf-8', errors='replace').read()
soup = BeautifulSoup(html, 'lxml')

footer = soup.find('footer') or soup.find(id='fo-contents')
print(footer.prettify()[:2500])