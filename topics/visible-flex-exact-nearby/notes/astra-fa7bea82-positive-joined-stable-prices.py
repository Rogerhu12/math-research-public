"""Verify all decimal gates of the signed physical stable truncations."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import json,sys
b=Path(sys.argv[1]).read_bytes();assert sha256(b).hexdigest()=='95818e25b350bcd7b1609460a94e2dc7577566f56f1be8d0dc08bd0fe32fb99a'
rates={100:'6991.01',102:'6.241',103:'3.459',104:'.523',105:'.023',106:'.005056',
      107:'.0002053',108:'.00001499',109:'.00000578',110:'.000000755',112:'.00000001464',116:'.0000000000101'}
found={}
for ln in b.splitlines():
    d=json.loads(ln);s=d['cut'];assert s not in found
    q=F(d['original_joint']);assert q<F(rates[s]);found[s]=q
assert set(found)==set(rates);print('strict finite root-error gates',rates)
