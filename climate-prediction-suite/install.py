import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)
sources = json.loads(Path("sources.json").read_text(encoding="utf8"))

def sync(item):
    name, spec = item
    def git(*args):
        return subprocess.check_output(["git", "-C", name, *args], text=True).strip()
    path = Path(name)
    if not path.exists():
        path.mkdir()
        git("init", "-q")
        git("remote", "add", "origin", spec["url"])
    if not (path / ".git").is_dir() or git("remote", "get-url", "origin") != spec["url"]:
        raise RuntimeError(f"Unexpected source directory: {name}")
    if git("status", "--porcelain"):
        raise RuntimeError(f"Local changes in {name}. Save them before updating.")
    if "--latest" in sys.argv:
        git("fetch", "-q", "--depth=1", "origin", "refs/heads/" + spec["branch"])
        git("checkout", "-q", "--detach", "FETCH_HEAD")
    elif not (path / ".git/HEAD").read_text().strip().startswith(spec["commit"]):
        head = subprocess.run(["git","-C",name,"rev-parse","--verify","-q","HEAD"],capture_output=True)
        if head.returncode:
            git("fetch", "-q", "--depth=1", "origin", spec["commit"])
            git("checkout", "-q", "--detach", spec["commit"])
    print(name, git("rev-parse", "--short", "HEAD"))

with ThreadPoolExecutor(4) as pool:
    list(pool.map(sync, sources.items()))
subprocess.run([sys.executable, "build_attribution.py"], check=True)
for f in ("published/data/latest/manifest.json","korea-climate-attribution/site/data/index.json"):
    meta=json.loads(Path(f).read_text(encoding="utf8"))
    print(f,meta.get("issued") or meta["latest"])
