"""Prepare GitHub Pages and the portable laptop kit from one production build."""
import hashlib
import json
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "app" / "dist"
OUT = ROOT / "out"
PAGES = OUT / "pages"
PORTABLE_ONLY = {"portable.js", "kits.js", "Open Ensemble.html"}


def package():
    files = {p.relative_to(DIST).as_posix(): p for p in DIST.rglob("*") if p.is_file()}
    worker = files["sw.js"].read_text(encoding="utf-8").splitlines()[0]
    cached = {p.removeprefix("./") for p in json.loads(worker.split("list=", 1)[1].rstrip(";"))}
    if cached != files.keys() - PORTABLE_ONLY - {"sw.js"}:
        raise ValueError("The web build differs from its offline manifest")
    if not PORTABLE_ONLY.issubset(files):
        raise ValueError("Missing portable launcher or bundled sets")
    if PAGES.exists():
        if PAGES.resolve().parent != OUT.resolve() or OUT.resolve().parent != ROOT:
            raise ValueError("Unexpected output directory")
        shutil.rmtree(PAGES)
    PAGES.mkdir(parents=True)
    for name in sorted(cached | {"sw.js"}):
        target = PAGES / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(files[name], target)
    (PAGES / ".nojekyll").touch()
    archive = OUT / "Ensemble-Portable.zip"
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED, compresslevel=5) as out:
        for name, path in sorted(files.items()):
            info = zipfile.ZipInfo("Ensemble/" + name, (2026, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            out.writestr(info, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=5)
    with zipfile.ZipFile(archive) as bundle:
        for name, path in files.items():
            if bundle.read("Ensemble/" + name) != path.read_bytes():
                raise ValueError("ZIP verification failed for " + name)
    panel = OUT / "Ensemble-Panel-Trio.zip"
    shutil.copyfile(files[panel.name], panel)
    checks = "".join(hashlib.sha256(p.read_bytes()).hexdigest() + "  " + p.name + "\n" for p in (archive, panel))
    (OUT / "SHA256SUMS.txt").write_text(checks, encoding="ascii")
    print(f"{len(cached)} cached assets, {len(files)} portable files verified")
    print(checks, end="")


if __name__ == "__main__":
    package()
