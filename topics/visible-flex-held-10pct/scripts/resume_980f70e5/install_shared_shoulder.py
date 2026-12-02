"""Install one re-normalized common cap jet in the actual finite shoulder and enclose its final dyadic-to-exact seam lift."""
import argparse,json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from arc_port_jet import sha
from arc_port_lift_trial import profile
from cartesian_band_domain import up

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('shoulder','port','widths','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();spec=json.loads(a.widths.read_bytes());assert sha(a.port)==spec['projection'] and sha(a.shoulder)==spec['shoulder']
    with np.load(a.port) as z:goal=z['jets'];oo=z['odd'];ee=z['even'];rs=z['radius_s'].item()
    with np.load(a.shoulder) as z:data={k:z[k] for k in z.files}
    assert np.array_equal(data['odd'],oo) and np.array_equal(data['even'],ee) and rs==data['radius_jets'][1,0,-1]
    assert data['radius_jets'][2,0,-1]==0
    edge=np.stack([goal[b]*rs**b for b in range(3)]);j=data['jets'];k=data['knots'];delta=edge-j[:,:,-1];ws=spec['physical_widths']
    for d in range(3):j[d]+=sum(delta[b,:,None]*profile(k,w,b,d)[None,:] for b,w in enumerate(ws))
    j[:,:,-1]=edge;out=a.out.with_suffix('.npz');np.savez_compressed(out,**data)
    # Add the exact, unevaluated three Fourier residuals with shared endpoint Hermite basis on a single fixed final span of width W.
    # This is a function definition; array-only geometry differs by the first-jet budget enclosed below.
    right=F(k[-1]);left=F(k[np.argmin(abs(k-(k[-1]-.06)))]);w=right-left
    freq=np.r_[oo,oo,0,ee]
    dv=[];dt=[]
    for b in range(3):
        x=[abs(F(g)*F(rs)**b-F(q)) for g,q in zip(goal[b],edge[b])]
        dv.append(sum(x));dt.append(sum(abs(int(m))*t for m,t in zip(freq,x)))
    ds=F(15,8)/w*dv[0]+2*dv[1]+w/4*dv[2]
    dth=dt[0]+F(2,5)*w*dt[1]+w*w/20*dt[2]
    rec=json.loads(a.shoulder.with_suffix('.json').read_bytes());assert rec['arrays']==sha(a.shoulder)
    rec.update(source=sha(Path(__file__)),arrays=sha(out),starting=sha(a.shoulder),shared_corrected_port=sha(a.port),width_trial=sha(a.widths),widths=ws,
               exact_residual_lift=dict(left=str(left),right=str(right),piece='H_b((s-left)/w) w^b times Fourier(rs^b port[b]-stored_edge[b]); zero for s<left',derivative_s=up(ds),derivative_psi=up(dth)),
               scope='Fitted finite shoulder with an explicitly defined exact common full-rim two-jet. Full Gram and geometry checked separately.')
    a.out.write_text(json.dumps(rec,indent=2)+'\n');print(rec['arrays'],ds,dth)
if __name__=='__main__':main()
