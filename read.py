import glob
from collections import Counter                          # <- NEW
from bs4 import BeautifulSoup

KNOWN = {'page-divider', 'why', 'more-to-explore', 'refer', 'lp-appointment-form'}
CONTAINERS = {'div', 'section', 'main', 'article'}

candidates = Counter()                                    # <- NEW
candidate_pages = {}                                      # <- NEW
VERBOSE = False                                           # <- NEW: flip to True for per-page output


def walk(element, page_name, depth=0):                    # <- page_name added
  for el in element.find_all(recursive=False):
    text = el.get_text(strip=True)

    names = set(el.get('class') or [])
    if el.get('id'):
      names.add(el['id'])

    if not text:
      continue

    if names & KNOWN:
      label = (names & KNOWN).pop()
      if VERBOSE:
        print(' ' * depth, 'BLOCK:', label)
      continue

    if el.name not in CONTAINERS:
      if VERBOSE:
        print('  ' * depth, 'content:', el.name)
      continue

    label = el.get('id') or (el.get('class') or [None])[0]     # <- NEW
    if label:                                                  # <- NEW
      candidates[label] += 1                                   # <- NEW
      candidate_pages.setdefault(label, set()).add(page_name)  # <- NEW

    if VERBOSE:
      print(' ' * depth, 'wrapper:', label or el.name)
    walk(el, page_name, depth + 1)


for path in glob.glob(r'C:\Users\prest\OneDrive\Desktop\TNTDENTAL\TNT2ASTRO\bridgerortho-backup\*.html'):
    page_name = path.split('\\')[-1]
    if VERBOSE:
      print('=' * 60)
      print(page_name)

    html = open(path, encoding='utf-8', errors='replace').read()
    soup = BeautifulSoup(html, 'lxml')

    main = soup.find('main')
    if main is None:
        print('   no <main>', page_name)
        continue

    walk(main, page_name)


print()                                                   # <- NEW: the report
# print(f"{'candidate':28}{'uses':>6}{'pages':>7}")
# print('-' * 41)
# for name, count in candidates.most_common(25):
#     print(f"{name:28}{count:6}{len(candidate_pages[name]):7}")