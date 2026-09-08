from bs4 import BeautifulSoup
html = open(r'C:\Users\prest\OneDrive\Desktop\TNTDENTAL\TNT2ASTRO\bridgerortho-backup\traditional-braces.html', encoding='utf-8', errors='replace').read()
soup = BeautifulSoup(html, 'lxml')
print(soup.find(class_='page-divider').prettify()[:1500])