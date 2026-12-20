from pathlib import Path
import subprocess
import sys

def require(ok):
    if not ok:
        sys.exit("Governance check failed. Review policy and tracked content locally.")

files = set(subprocess.check_output(["git", "ls-files", "-z"]).decode().strip("\0").split("\0"))
for name in ("README.md", "GOVERNANCE.md", "SECURITY.md"):
    require(Path(name).read_text().startswith("# "))
require(files == {"GOVERNANCE.md","SECURITY.md",".github/workflows/governance.yml","README.md","tests/check.py"})
for name in files:
    require(not Path(name).is_symlink())
    require(Path(name).stat().st_size < 65536)
print("Public file policy passed")
