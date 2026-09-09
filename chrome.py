from helpers import rewrite_link
import json
from pathlib import Path

def nav_items(ul):
  items = []

  for li in ul.find_all('li', recursive=False):
    a = li.find('a', recursive=False)
    if a is None:
      continue

    child_ul = li.find('ul', recursive=False)

    items.append({
            'name': a.get_text(' ', strip=True),
            'path': rewrite_link(a.get('href', '')),
            'children': nav_items(child_ul) if child_ul else [],
        })
  return items

def extract_nav(soup):

  header = soup.find('header')

  if header is None:
    return None

  ul = header.find('ul')
  logo = header.find('img')

  return {
        'logoSource': '/images/' + logo['src'].rsplit('/', 1)[-1] if logo else '',
        'logoAlt': logo.get('alt', '') if logo else '',
        'navData': nav_items(ul) if ul else [],
        'buttonSections': [],
    }

def write_chrome(nav, out_dir):
    path = Path(out_dir) / 'src' / 'data' / 'mainNav.json'
    path.write_text(json.dumps(nav, indent=2), encoding='utf-8')
    return path