def to_markdown(el):
    if el.name in ('h1', 'h2', 'h3', 'h4'):
        level = int(el.name[1])
        return '#' * level + ' ' + el.get_text(' ', strip=True)

    if el.name == 'ul':
        lines = []
        for li in el.find_all('li'):
            lines.append('- ' + li.get_text(' ', strip=True))
        return '\n'.join(lines)

    return el.get_text(' ', strip=True)

def rewrite_link(href):
    if not href:
        return ''

    if href.startswith(('http', 'mailto:', 'tel:', '#')):
        return href

    fragment = ''
    if '#' in href:
        href, fragment = href.split('#', 1)
        fragment = '#' + fragment

    if href.endswith('.html'):
        return '/' + href[:-5] + '/' + fragment

    return href + fragment

def rewrite_image_path(src):
    
    if not src:
        return ''
    if src.startswith('http'):
        return src                          
    filename = src.rsplit('/', 1)[-1]       
    return '/src/assets/images/' + filename