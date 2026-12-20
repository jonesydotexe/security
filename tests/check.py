from pathlib import Path
import subprocess
import sys

def require(ok):
    if not ok:
        sys.exit("Governance check failed. Review policy and tracked content locally.")

files = set(subprocess.check_output(["git", "ls-files", "-z"]).decode().strip("\0").split("\0"))
for name in ("README.md", "GOVERNANCE.md", "SECURITY.md"):
    require(Path(name).read_text().startswith("# "))
require(files == {"GOVERNANCE.md","SECURITY.md",".github/workflows/governance.yml","README.md","tests/check.py","tests/browser.py","site/index.html","site/style.css"})
for name in files:
    require(not Path(name).is_symlink())
    require(Path(name).stat().st_size < 65536)
print("Public file policy passed")

import hashlib
approved = {
    "site/index.html": "78b1bb954eb5123295619eb402b27aad95d52eb2ae03e90806230acf03933ed8",
    "site/style.css": "32c3a4431d4d91d851a7bd431cf2b73265658d18f7eba927739d2d4f409b10cc",
}

def publishable(bundle):
    return {k: hashlib.sha256(v).hexdigest() for k, v in bundle.items()} == approved

bundle = {str(p): p.read_bytes() for p in Path("site").rglob("*") if p.is_file()}
require(publishable(bundle))
require(not publishable({}))
require(not publishable({**bundle, "site/extra.json": b"{}"}))
require(not publishable({**bundle, "site/index.html": b"unreviewed"}))
print("Snapshot integrity and negative checks passed")
