"""Reconstruct the corrected independent-parameter integral program."""
from pathlib import Path
from hashlib import sha256
import sys
src=Path(__file__).with_name("powers.py").read_text()
src=src.replace("A(.097985,0,0,0,.00033501)","A(.097985,0,0,.00033501,0)")
a=src.index("Q,M=96,144")
b=src.index("    raw=('%d 0 %d",a)
src=src[:a]+"import io,zipfile\nparent=\"repos/Rogerhu12/math-research-public/actions\"\ndef gh(x):\n    return subprocess.check_output([\"gh\",\"api\",parent+x])\nrun=\"48641247524\"\ndata=json.loads(gh(\"/runs/\"+run+\"/artifacts?per_page=100\"))[\"artifacts\"]\nref,=[x for x in data if x[\"name\"]==\"larger-powered-closed-forms-%d-\"%w+run]\nwith zipfile.ZipFile(io.BytesIO(gh(\"/artifacts/%d/zip\"%ref[\"id\"]))) as f:\n    raw=f.read(\"powers.json\")\norig=json.loads(raw)\ntags=orig['coeff']\nrow=dict(i=i,p=p,axis=axis,old=hashlib.sha256(raw).hexdigest())\nassert i==1 and p>2\nrows=[]\nfor Q,N in [(840,792)]:\n"+src[b:]
assert sha256(src.encode()).hexdigest()=="d8ba6c5568d9229489db8d7abb9b44b06a963aa58b223978395b701b464b820f"
Path(sys.argv[1]).write_text(src)
