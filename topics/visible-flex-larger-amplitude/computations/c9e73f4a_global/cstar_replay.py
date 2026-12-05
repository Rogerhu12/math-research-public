"""Re-solve the full material harmonics on the prescribed, two-mode physical perturbation."""
import argparse
import json
from pathlib import Path
import numpy as np
from native_adjoint import run
from c9e73f4a_transport_parent import reopen

def main():
    p=argparse.ArgumentParser()
    for name in ('source','warm','collar','state','sha','mix','guide'):
        p.add_argument(name)
    a=p.parse_args()
    g,*_=reopen(Path(a.source),Path(a.warm),Path(a.collar),Path(a.state),a.sha,Path(a.mix),Path(a.guide))
    field=np.zeros(16)
    field[10]=.0004372087049776007
    field[11]=-.00048509070063597603
    for level in (4,8):
        val=run(g,64*level,8*level,field,1.)
        print(json.dumps(dict(scale=level,shape_direction=field.tolist(),values=val.tolist())),flush=True)

if __name__=='__main__':
    main()
