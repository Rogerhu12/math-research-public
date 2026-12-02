"""Select actual derivative rows from an independently evaluated quadrant grid for a lower-memory training solve."""
import argparse,json
from pathlib import Path
import numpy as np
from arc_port_jet import sha

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('grid','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--theta-stride',type=int,default=3);p.add_argument('--radial-stride',type=int,default=2);a=p.parse_args()
    src=json.loads(a.grid.with_suffix('.json').read_bytes());assert sha(a.grid)==src['arrays']
    with np.load(a.grid) as z:
        assert z['quadrant_only'];ns=len(z['knots']);nt=len(z['theta'])
        t=np.unique(np.r_[np.arange(0,nt,a.theta_stride),nt-1]);s=np.unique(np.r_[np.arange(0,ns,a.radial_stride),ns-1])
        doc={name:z[name][t][:,s] for name in z.files if name.startswith('source_') or name=='target_Gram'}
        doc.update(knots=z['knots'][s],theta=z['theta'][t],quadrant_only=True)
    out=a.out.with_suffix('.npz');np.savez_compressed(out,**doc)
    a.out.write_text(json.dumps(dict(source=sha(Path(__file__)),parent_grid=src['arrays'],arrays=sha(out),tensor=src['tensor'],fixed_target=src['fixed_target'],mesh=[len(t),len(s)]),indent=2)+'\n')
if __name__=='__main__':main()
