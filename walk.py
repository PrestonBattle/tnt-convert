"""Walk a legacy TNT page and return its content blocks in document order."""

from collections import Counter

KNOWN = {'page-divider', 'why', 'more-to-explore', 'refer',
         'lp-appointment-form', 'main-img', 'banner'}
CONTAINERS = {'div', 'section', 'main', 'article'}

candidates = Counter()
candidate_pages = {}


def walk(element, page_name, found=None):
    """Return a flat list of blocks: {'label', 'tag', 'id', 'el'}.

    Known blocks stop the descent. Content tags are labelled 'loose'.
    Unrecognized containers are recursed into.
    """
    if found is None:
        found = []

    for el in element.find_all(recursive=False):
        text = el.get_text(strip=True)

        names = set(el.get('class') or [])
        if el.get('id'):
            names.add(el['id'])

        if not text and not el.find('img'):
            continue

        if names & KNOWN:
            label = (names & KNOWN).pop()
            found.append({'label': label, 'id': el.get('id'), 'el': el})
            continue

        if el.name not in CONTAINERS:
            found.append({'label': 'loose', 'tag': el.name,
                          'id': el.get('id'), 'el': el})
            continue

        label = el.get('id') or (el.get('class') or [None])[0]
        if label:
            candidates[label] += 1
            candidate_pages.setdefault(label, set()).add(page_name)

        walk(el, page_name, found)

    return found