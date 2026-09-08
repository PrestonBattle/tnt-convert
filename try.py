import glob
from bs4 import BeautifulSoup

from walk import walk, candidates, candidate_pages
from extractors import extract_page_header, extract_more_to_explore, group_loose

BACKUPS = r'C:\Users\prest\OneDrive\Desktop\TNTDENTAL\TNT2ASTRO\bridgerortho-backup'

for path in glob.glob(BACKUPS + r'\*.html'):
    page_name = path.split('\\')[-1]

    html = open(path, encoding='utf-8', errors='replace').read()
    soup = BeautifulSoup(html, 'lxml')

    main = soup.find('main')
    if main is None:
        print('   no <main>', page_name)
        continue

    blocks = walk(main, page_name)
    header = extract_page_header(blocks)
    blocks = group_loose(blocks)

    print(page_name)
    print('   header  :', header['heading'], '|', header['eyebrow'])

    for b in blocks:
        if b.get('label') == 'more-to-explore':
            cta = extract_more_to_explore(b['el'])
            print(f"   cta     : {cta['heading']} ({len(cta['buttonSections'])} buttons)")
            for btn in cta['buttonSections']:
                print('      ', btn['variant'], btn['text'], '->', btn['link'])

        elif b.get('_component', '').endswith('custom-section'):
            text = b['contentSections'][0]['text']
            print(f"   prose   : {len(text)} chars")
            print('      ', text[:80].replace('\n', ' / '))

        else:
            print('   block   :', b.get('label'))