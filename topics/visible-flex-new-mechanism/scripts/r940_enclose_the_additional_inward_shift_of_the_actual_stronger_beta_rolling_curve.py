"""Test the extra inward offset of the genuine enclosed centre curve, without developing the shoulder again."""
import json,hashlib,sys
from pathlib import Path
import numpy as np
from r940_certify_the_stronger_beta_rolling_rim_by_two_orders_of_arclength_integration import certify
cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
f=next(Path(sys.argv[3]).rglob(cfg['member']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha256']
a=np.load(f);rows=[]
for eps in cfg['extra']:
    v=certify(a['lower'],a['upper'],eps);rows.append(v)
    print(json.dumps({k:v[k] for k in ['extra','physical_rim_azimuth_factor','diagonal_derivative_lower','remainder','completed']}),flush=True)
(out/'true-extra-offsets-on-the-new-beta-rim.json').write_text(json.dumps(rows))
