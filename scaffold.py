"""Copy the Astro component base into a per-site output folder,
bring the legacy images across, and wire up the per-site stylesheet."""

import shutil
from pathlib import Path


def scaffold_site(base_dir, backup_dir, out_dir):
    """Create out_dir from the base, then copy in the legacy images."""
    base_dir = Path(base_dir)
    backup_dir = Path(backup_dir)
    out_dir = Path(out_dir)

    if not out_dir.exists():
        shutil.copytree(
            base_dir,
            out_dir,
            ignore=shutil.ignore_patterns('.git', 'node_modules', 'dist', '.astro'),
        )

    copy_images(backup_dir, out_dir)
    add_site_import(out_dir)
    return out_dir


def copy_images(backup_dir, out_dir):
    """Legacy assets/images/* -> src/assets/images/*"""
    src = Path(backup_dir) / 'assets' / 'images'
    dst = Path(out_dir) / 'src' / 'assets' / 'images'

    if not src.is_dir():
        print('no assets/images in', backup_dir)
        return

    dst.mkdir(parents=True, exist_ok=True)
    count = 0
    for f in src.iterdir():
        if f.is_file():
            shutil.copy2(f, dst / f.name)
            count += 1
    print(f'copied {count} images')


def add_site_import(out_dir):
    """Make sure style.pcss imports our per-site overrides, last."""
    style = Path(out_dir) / 'src' / 'styles' / 'style.pcss'

    if not style.exists():
        print('no style.pcss found at', style)
        return

    text = style.read_text(encoding='utf-8')
    line = '@import url("_site.pcss");'

    if line not in text:
        style.write_text(text.rstrip() + '\n' + line + '\n', encoding='utf-8')
        print('added _site.pcss import')