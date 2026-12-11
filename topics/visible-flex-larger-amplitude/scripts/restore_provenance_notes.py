"""Expand the archived JSON provenance notes with their original relative paths.

Run from any directory with Python 3, giving a destination directory.
The destination can be a separate tree or the topic itself.
Files with different contents are never overwritten.
"""
from pathlib import Path
import gzip, sys
names=[
  "computations/legacy-R90-green-retention-32-provenance.json",
  "computations/legacy-current576-snapshot-retention-29-provenance.json",
  "computations/legacy-domain-manifests-retention-28-provenance.json",
  "computations/legacy-four-publication-receipts-retention-81-complete-provenance.json",
  "computations/legacy-prelaunch-window-metadata-retention-56-provenance.json",
  "computations/legacy-preparation-descriptions-retention-67-complete-provenance.json",
  "computations/legacy-request-identity-retention-58-provenance.json",
  "computations/terminal-run26-retention98-complete-provenance.json"
]
def restore(destination):
    root=Path(__file__).resolve().parents[1]
    for name in names:
        src=root/(name+".gz")
        body=gzip.decompress(src.read_bytes())
        target=destination/name
        target.parent.mkdir(exist_ok=True,parents=True)
        if target.exists():
            if target.read_bytes()!=body:raise FileExistsError(target)
        else:
            with target.open("xb") as f:f.write(body)
if __name__=="__main__":
    if len(sys.argv)!=2:raise SystemExit("usage: restore_provenance_notes.py destination")
    restore(Path(sys.argv[1]))
