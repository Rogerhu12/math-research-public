"""Certify S and D on all radii and real angles of any given pair of genuine refined fixed-H original annulus returns."""
import argparse,json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import fixed_native_annulus_multiplier as old
from affine_macro_model import metric_key,specification
from annulus_lobatto import Q,fl

def run(a):
    rec=json.loads((a.ring/'final.json').read_bytes());g=a.ring/rec['geometry'];f=a.ring/rec['field'];data=json.loads(g.read_bytes())
    assert old.sha(f)==rec['field_sha256']==a.field and old.sha(g)==rec['geometry_file_sha256'] and rec['accepted'] and rec['original_node_mid_boundary_residual']<2e-9
    m=rec['theta_modes'];level=rec['levels_radial'];assert m in (40,48)
    with np.load(f) as z:
        t=z['x'];y=z['y'].T;v=z['dy'].T;coef=z['coefficients'];assert z['geometry'].item()==rec['metric']
    assert data==specification(data['log_bernstein'],coef) and metric_key(data)==rec['metric']
    fl.RO=Q(1,100000);mesh=fl.numerical([(Q(l),Q(h),list(map(Q,c))) for l,h,c in data['log_bernstein']])
    wb=old.metric_bounds(data,t,old.exact(mesh[0]));table=old.cosine_table(m)
    # Exact dyadic scaling sends S to (1+S)/2, allowing reuse of the unchanged R194 original checker.
    assert (y/2*2).tobytes()==y.tobytes() and (v/2*2).tobytes()==v.tobytes()
    half=old.certify(y/2,v/2,t,wb,table)
    def unpack(k):return F(int(half[k]['numerator']),int(half[k]['denominator']))
    low=2*unpack('all_S_lower')-1;high=2*unpack('all_S_upper')-1
    assert low>0 and high<3
    D=F(1)
    for i,w in enumerate(wb):
        h=(old.exact(t[i+1])-old.exact(t[i]))/3;l=[old.exact(q) for q in y[i]];r=[old.exact(q) for q in y[i+1]]
        for b in (l,[a+h*old.exact(z) for a,z in zip(l,v[i],strict=True)],[a-h*old.exact(z) for a,z in zip(r,v[i+1],strict=True)],r):
            p=b[m:];p[0]+=1
            ut=sum(2*j*abs(a) for j,a in enumerate(b[:m],1));amp=sum(abs(a) for a in p)
            D=min(D,1-w*w*(ut*ut+amp*amp))
    assert D>0
    a.out.write_text(json.dumps(dict(source=old.sha(Path(__file__)),R194_verifier=old.sha(Path(old.__file__)),field=old.sha(f),
         geometry=old.sha(g),metric=rec['metric'],original_unit=old.sha(a.ring/'final.json'),order=m,level=level,radial_cells=len(t)-1,
         all_S_lower=old.encode(low),all_S_upper=old.encode(high),all_D_lower=old.encode(D),half_field_check=half),indent=2)+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--ring',type=Path,required=True);p.add_argument('--field',required=True);p.add_argument('--out',type=Path,required=True);run(p.parse_args())
