from helpers import rewrite_link, to_markdown, rewrite_image_path
"""
Function: extract_page_headers
Author: Preston Battle
Variables: blocks (page section)
Returns: yaml of page header
"""
def extract_page_header(blocks): 
  heading = '' 
  eyebrow = ''
  subtext = ''
  image_src = ''
  image_alt = ''

  if blocks and blocks[0].get('tag') == 'h1':
    heading = blocks[0]['el'].get_text(' ', strip=True)
    blocks.pop(0)

  if blocks and blocks[0].get('tag') == 'h2' and blocks[0].get('id') == 'append':
    eyebrow = blocks[0]['el'].get_text(' ', strip=True)
    blocks.pop(0)

  if blocks and blocks[0].get('label') == 'main-img':
      img = blocks[0]['el'].find('img')
      if img:
          image_src = img.get('src', '')
          image_alt = img.get('alt', '')
      blocks.pop(0)

  if blocks and blocks[0].get('tag') == 'p':
    subtext = blocks[0]['el'].get_text(' ', strip=True)
    blocks.pop(0)

  if eyebrow == heading:
    eyebrow = ''

  section = {
    '_component': 'page-sections/heroes/hero-split' if image_src else 'page-sections/heroes/hero-center',
    'heading': heading,
    'eyebrow': eyebrow,
    'subtext': subtext,
}

  if image_src:
    section['imageSource'] = rewrite_image_path(image_src)
    section['imageAlt'] = image_alt

  return section 




"""
Function: extract_more_to_explore
Author: Preston Battle
Variables: blocks (page section)
Returns: yaml of page header
"""

def extract_more_to_explore(el):
  links = []

  span = el.find('span')
  heading = span.get_text(' ', strip=True) if span else ''

  for a in el.find_all('a'):
    href = rewrite_link(a.get('href', ''))
    text = a.get_text(' ', strip=True)

    link = {
      '_component': 'building-blocks/core-elements/button',
      'text': text,
      'link': href,
      'variant': 'secondary' if 'btn-alt' in (a.get('class') or []) else 'primary',     
      'size': 'md',
      'iconName': '',
      'iconPosition': 'before',
      'hideText': False,
    }

    links.append(link)

  return {
    '_component': 'page-sections/ctas/cta-center',
    'heading': heading,
    'headingLevel': 'h2',
    'subtext': '',
    'buttonSections': links,
    'colorScheme': 'inherit',
    'backgroundColor': 'base',
  }

"""
Function: extract_why
Author: Preston Battle
Variables: blocks (page section)
Returns: yaml of page header
"""

def extract_why(el):
  h2 = el.find('h2')
  heading = h2.get_text(' ', strip=True) if h2 else ''
  features = []

  for li in el.find_all('li'):
    features.append({
        '_component': 'page-sections/features/feature-grid/feature-item',
        'title': li.get_text(' ', strip=True),
        'description': '',
        'iconName': '',
        'iconColor': 'default',
    })

  return {
        '_component': 'page-sections/features/feature-grid',
        'eyebrow': '',
        'heading': heading,
        'headingLevel': 'h2',
        'subtext': '',
        'features': features,
        'gap': 'xl',
        'minItemWidth': 280,
        'maxItemWidth': 360,
        'colorScheme': 'inherit',
        'backgroundColor': 'base',
    }
  



"""
Function: extract_more_to_explore
Author: Preston Battle
Variables: blocks (page section)
Returns: yaml of page header
"""

def make_prose_section(run):
    parts = [to_markdown(b['el']) for b in run]

    return {
        '_component': 'page-sections/builders/custom-section',
        'label': '',
        'contentSections': [
            {
                '_component': 'building-blocks/core-elements/text',
                'text': '\n\n'.join(parts),
                'alignX': 'start',
            }
        ],
        'maxContentWidth': '2xl',
        'paddingHorizontal': 'md',
        'paddingVertical': 'md',
        'colorScheme': 'inherit',
        'backgroundColor': 'base',
    }


"""
Function: extract_more_to_explore
Author: Preston Battle
Variables: blocks (page section)
Returns: yaml of page header
"""

def group_loose(blocks):
    out = []
    run = []

    for b in blocks:
        if b['label'] == 'loose':
            run.append(b)
        else:
            if run:
                out.append(make_prose_section(run))
                run = []
            out.append(b)

    if run:
        out.append(make_prose_section(run))

    return out

def extract_page_divider(el):
    groups = split_into_groups(el)
    return [extract_group(g, i) for i, g in enumerate(groups)]

def extract_group(group, index):
   heading = group['heading'].get_text(' ', strip=True)

   image_src = ''
   image_alt = ''
   body = []
   bullets = []

   for el in group['rest']:
      if el.name == 'div' and 'elem' in (el.get('class') or []):
         img = el.find('img')
         if img:
            image_src = img.get('src', '')
            image_alt = img.get('alt', '')
      elif el.name == 'p':
         body.append(el.get_text(' ', strip=True))
      elif el.name == 'ul':
         for li in el.find_all('li'):
            bullets.append(li.get_text(' ', strip=True))
   return {
        '_component': 'page-sections/features/feature-split',
        'heading': heading,
        'subtext': '\n\n'.join(body),
        'imageSource': rewrite_image_path(image_src),
        'imageAlt': image_alt,
        'reverse': index % 2 == 1,
        '_bullets': bullets,
    }

def split_into_groups(divider):
   groups = []
   current = None

   for child in divider.find_all(recursive=False):
      if child.name == 'h2':
         current = {'heading': child, 'rest': []}
         groups.append(current)
      elif current is not None:
         current['rest'].append(child)

   return groups


    

      

 

