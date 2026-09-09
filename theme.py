"""Extract a legacy site's brand colors and fonts, and write them as
CSS custom property overrides for the Astro base."""

import re
from collections import Counter
from pathlib import Path

SOCIAL = {'#4d70a8', '#3b5998', '#dc4e41', '#1da1f2', '#ff0000', '#dd0000',
          '#5897fb', '#25d366', '#e60023', '#0077b5'}

# Icon fonts, never a site's text font.
ICON_FONTS = {'fontello', 'icomoon', 'fontawesome', 'font awesome', 'glyphicons'}


def normalize(h):
    """#abc -> #aabbcc, lowercase."""
    h = h.lower().lstrip('#')
    if len(h) == 3:
        h = ''.join(c * 2 for c in h)
    return '#' + h


def is_gray(h):
    r, g, b = int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16)
    return max(r, g, b) - min(r, g, b) < 25


def close(a, b, tol=30):
    """True if two hex colors are visually near-identical."""
    return all(abs(int(a[i:i + 2], 16) - int(b[i:i + 2], 16)) < tol
               for i in (1, 3, 5))


def extract_colors(css_text, top=3):
    """Distinct brand colors, most used first, near-duplicates merged."""
    counts = Counter()
    for raw in re.findall(r'#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})\b', css_text):
        h = normalize(raw)
        if is_gray(h) or h in SOCIAL:
            continue
        counts[h] += 1

    distinct = []
    for h, _ in counts.most_common():
        if any(close(h, kept) for kept in distinct):
            continue
        distinct.append(h)
        if len(distinct) == top:
            break

    return distinct


def button_color(css_text):
    """The .btn background is usually the true brand color."""
    m = re.search(r'\.btn\b[^{]*\{[^}]*background[^;]*?(#[0-9a-fA-F]{3,6})',
                  css_text, re.I)
    return normalize(m.group(1)) if m else ''


def extract_theme(css_text):
    """Return {'brand', 'accent'} for one site."""
    colors = extract_colors(css_text)
    if not colors:
        return {'brand': '', 'accent': ''}

    brand = button_color(css_text) or colors[0]
    if is_gray(brand):
        brand = colors[0]

    accent = next((c for c in colors if not close(c, brand)), brand)
    return {'brand': brand, 'accent': accent}


def is_icon_font(stack):
    return any(name in stack.lower() for name in ICON_FONTS)


def fonts_from_link(html_text):
    """Font names from the Google Fonts <link>, in order."""
    m = re.search(r'href="(https://fonts\.googleapis\.com/css2?\?[^"]+)"', html_text)
    if not m:
        return '', []

    url = m.group(1).replace('&amp;', '&')
    names = [n.replace('+', ' ') for n in re.findall(r'family=([^:&|]+)', url)]
    # older css?family=A|B|C syntax packs several into one param
    if len(names) == 1 and '|' in url:
        first = re.search(r'family=([^&]+)', url).group(1)
        names = [p.split(':')[0].replace('+', ' ') for p in first.split('|')]

    return url, names


def font_rule(css_text, selector):
    """First font-family declared for a selector, ignoring icon fonts."""
    pattern = selector + r'\b[^{]*\{[^}]*?font-family\s*:\s*([^;}]+)'
    for m in re.finditer(pattern, css_text, re.I):
        stack = m.group(1).strip()
        if not is_icon_font(stack):
            return stack
    return ''


def extract_fonts(html_text, css_text):
    """Return {'body', 'headings', 'link'}."""
    url, names = fonts_from_link(html_text)

    body = font_rule(css_text, 'body')
    headings = font_rule(css_text, 'h1') or font_rule(css_text, 'h2')

    # Fall back to whatever the Google Fonts link loads.
    if not body and names:
        body = f'"{names[0]}", sans-serif'
    if not headings:
        headings = f'"{names[0]}", sans-serif' if names else body

    return {'body': body, 'headings': headings, 'link': url}


def write_theme(theme, fonts, out_dir):
    """Write _site.pcss into the scaffolded site."""
    lines = []
    if fonts.get('link'):
        lines.append(f'@import url("{fonts["link"]}");\n')

    lines.append(':where(:root) {')
    if fonts.get('body'):
        lines.append(f'  --font-body: {fonts["body"]};')
    if fonts.get('headings'):
        lines.append(f'  --font-headings: {fonts["headings"]};')
    lines.append('}\n')

    lines.append(':where([data-theme="default"]) {')
    lines.append(f'  --color-brand: {theme["brand"]};')
    lines.append(f'  --color-brand-muted: {theme["accent"]};')
    lines.append(f'  --color-link: {theme["brand"]};')
    lines.append(f'  --color-link-hover: {theme["accent"]};')
    lines.append('}')

    path = Path(out_dir) / 'src' / 'styles' / '_site.pcss'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text('\n'.join(lines), encoding='utf-8')
    return path