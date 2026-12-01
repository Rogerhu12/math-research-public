"""All free R281 seam impulses from the positive GJR/GJO formulas."""
import json,sys
from hashlib import sha256
from pathlib import Path
from fractions import Fraction as Q
from math import inf,nextafter
from flint import arb,ctx
ctx.prec=192
def q(x):
    x=Q(x);return arb(x.numerator)/x.denominator
def read(path,digest):
    b=Path(path).read_bytes();assert sha256(b).hexdigest()==digest
    return json.loads(b)
def upper(x):return nextafter(float(x.upper()),inf)
chart=read(sys.argv[1],'c3e2d35315e6e2d370fb2bccaa6440f9fc76ad1377abf74457adb2b994d4b1f0')
t=Path(__file__).resolve().parents[1]
inputs=[(t/'notes/genuine_root_window_seams_ci/run-46145341825-1/whole-scientific-conclusion.json',
         '47348f89fa2dd8b19c2a5dab4d3719c4ef2adf6f883d36e5d4c43035df6f8f0e','raw_mixed_sum'),
        (t/'notes/genuine_outer_seams_ci/run-46150669215-1/whole-scientific-conclusion.json',
         '7db431ce7fea60a5e46da17641fcefbc8842753430f12a588ee345160c419380','strict_Hminus1_sum')]
state=[read(path,ident) for path,ident,k in inputs]
assert [z['completed_subpieces'] for z in state]==[576,1973]
m=q(state[0][inputs[0][2]]);s=q(state[1][inputs[1][2]])
nat=q('40.72')*m+q('3.828')*s
right=(1+q('.032955845')**2).sqrt()*q('10.611')*q(chart['r1'])/arb(388)**q('1/3')
print(json.dumps(dict(natural_pair=upper(nat),right_weight=upper(right),
                      projected=upper(nat*right)),sort_keys=True,separators=(',',':')))
