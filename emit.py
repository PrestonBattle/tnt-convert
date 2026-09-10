
from pathlib import Path

import yaml


def slug_for(page_name):
    
    return page_name.rsplit('.', 1)[0]


def title_for(sections, slug):
    
    for s in sections:
        if s.get('heading'):
            return s['heading']
        if s.get('eyebrow'):
            return s['eyebrow']
    return slug.replace('-', ' ').title()


def strip_private(value):
    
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
  
    slug = slug_for(page_name)

    data = {
        '_schema': 'default',
        'title': title_for(sections, slug),
        'pageSections': strip_private(sections),
    }

    body = yaml.dump(
        data,
        sort_keys=False,        
        allow_unicode=True,     
        width=88,               
        default_flow_style=False,
    )

    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f'{slug}.md'
    out_path.write_text('---\n' + body + '---\n', encoding='utf-8')
    return out_path