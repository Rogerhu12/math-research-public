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
  "computations/terminal-run26-retention98-complete-provenance.json",
  "computations/legacy-artifact-fetch-receipts-retention-38-provenance.json",
  "computations/legacy-condensed-intents-retention-35-provenance.json",
  "computations/legacy-condensed-intents-retention-36-provenance.json",
  "computations/legacy-derived-grid-recovery-retention-52-provenance.json",
  "computations/legacy-derived-json-retention-49-provenance.json",
  "computations/legacy-exact-derived-reports-retention-68-source-input-provenance.json",
  "computations/legacy-exact-generated-outputs-retention-59-provenance.json",
  "computations/legacy-exact-generated-outputs-retention-60-part2-provenance.json",
  "computations/legacy-fine-design-comparison-retention-48-provenance.json",
  "computations/legacy-finite-warm-screens-retention-77-complete-provenance.json",
  "computations/legacy-five-exact-outputs-retention-80-complete-provenance.json",
  "computations/legacy-gauss-certificates-retention-70-complete-provenance.json",
  "computations/legacy-generated-records-retention-43-provenance.json",
  "computations/legacy-generated-results-retention-61-part2-provenance.json",
  "computations/legacy-launch-array-metadata-retention-55-provenance.json",
  "computations/legacy-native-generated-metadata-retention-53-provenance.json",
  "computations/legacy-native-generated-metadata-retention-54-provenance.json",
  "computations/legacy-prefix-cache-identity-retention-83-provenance.json",
  "computations/legacy-q090-response-warm-diagnostics-provenance.json",
  "computations/legacy-small-core-request-metadata-retention-57-provenance.json",
  "computations/terminal-public-actions-retention-62-complete-provenance.json",
  "computations/terminal-runs27-33-retention99-complete-provenance.json"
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
