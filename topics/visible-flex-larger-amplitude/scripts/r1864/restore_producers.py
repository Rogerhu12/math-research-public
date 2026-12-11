"""Restore the literal original producers. Select 'unrepaired' only to inspect the first type error."""
from pathlib import Path
import sys,json
base=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else Path.cwd()
out.mkdir(parents=True,exist_ok=True)
sources=["tensor-source.json","interval-source.json","developed-trace-source.json","complete-height-source.json"]
for src in sources:
    for name,source in json.loads((base/src).read_text()).items():
        if name=="true_cap_tensor.py" and "unrepaired" not in sys.argv[2:]:
            old="def __mul__(self,o):\n        if not isinstance(o,B):o=B(o)"
            new="def __mul__(self,o):\n        if isinstance(o,Q):return NotImplemented\n        if not isinstance(o,B):o=B(o)"
            assert source.count(old)==1
            source=source.replace(old,new)
        (out/name).write_text(source)
