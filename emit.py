"""Write converted sections out as Astro page files.

Each legacy .html page becomes one .md file in src/content/pages/ with
YAML frontmatter the base's [...slug].astro route renders.
"""
from pathlib import Path

import yaml


def slug_for(page_name):
    """traditional-braces.html -> traditional-braces ; index.html -> index"""
    return page_name.rsplit('.', 1)[0]


def title_for(sections, slug):
    """Use the first heading we can find, else the slug."""
    for s in sections:
        if s.get('heading'):
            return s['heading']
        if s.get('eyebrow'):
            return s['eyebrow']
    return slug.replace('-', ' ').title()


def strip_private(value):
    """Remove _bullets, _anchors and friends. Keeps _component.

    Recurses so nested lists (buttonSections, features) get cleaned too.
    """
    if isinstance(value, dict):
        return {
            k: strip_private(v)
            for k, v in value.items()
            if k == '_component' or not k.startswith('_')
        }
    if isinstance(value, list):
        return [strip_private(v) for v in value]
    return value


def emit_page(sections, page_name, out_dir):
    """Write one page. Returns the path written."""
    slug = slug_for(page_name)

    data = {
        '_schema': 'default',
        'title': title_for(sections, slug),
        'pageSections': strip_private(sections),
    }

    body = yaml.dump(
        data,
        sort_keys=False,        # keep _component first, document order intact
        allow_unicode=True,     # smart quotes and (R) survive as themselves
        width=88,               # wrap long text into >- folded blocks
        default_flow_style=False,
    )

    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f'{slug}.md'
    out_path.write_text('---\n' + body + '---\n', encoding='utf-8')
    return out_path