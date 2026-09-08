import shutil
from pathlib import Path


def scaffold_site(base_dir, backup_dir, out_dir):
    """Copy the component base, then the legacy images, into out_dir."""
    base_dir, backup_dir, out_dir = Path(base_dir), Path(backup_dir), Path(out_dir)

    if not out_dir.exists():
        shutil.copytree(base_dir, out_dir,
                        ignore=shutil.ignore_patterns('.git', 'node_modules', 'dist'))

    src_images = backup_dir / 'assets' / 'images'
    dst_images = out_dir / 'src' / 'assets' / 'images'

    if src_images.is_dir():
        dst_images.mkdir(parents=True, exist_ok=True)
        for f in src_images.iterdir():
            if f.is_file():
                shutil.copy2(f, dst_images / f.name)