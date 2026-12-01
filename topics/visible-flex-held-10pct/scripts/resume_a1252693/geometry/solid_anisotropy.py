"""Outward all-box flux integral for the genuine R152 body's horizontal second moment."""
import argparse,hashlib,json
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import tensor_interval_geometry as g
import mpmath as mp

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('tensor','geometry','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--quadrant',type=int,default=96);a=p.parse_args();N=a.quadrant
    sha=hashlib.sha256(a.tensor.read_bytes()).hexdigest()
    assert sha=='8a22e8937614ee28c619a33ca5a3c5afa95e1cb581bdb6c92a9a315a01decc07'
    v=np.load(a.tensor);geom=json.loads(a.geometry.read_text());diag=geom['center_diagnostics']
    assert geom['data_sha256']==sha and geom['success'] and geom['angular_quadrant_boxes']==1024
    assert np.max(diag['center_delta_abs_bounds'])<2.4e-10 and np.max(diag['whole_box_delta_second_abs_bounds'])<.00511
    knots,jets,odd,even=[v[k] for k in ('knots','jets','odd','even')]
    assert float(v['lift_width'])==.04
    coeff=[g.hermite_bernstein(knots,jets,i) for i in (0,1)]
    coeff=[(c[0].min(axis=0),c[1].max(axis=0)) for c in coeff]
    co,si=g.trig_intervals(odd,N);ce,se=g.trig_intervals(even,N)
    n=len(odd);ix=(slice(0,n),slice(n,2*n),slice(2*n,None));bases=[]
    for nu in (0,1):
        fodd=odd[:,None];feven=even[:,None]
        bx,by,bz=(co,si,ce) if nu==0 else (g.scale(g.neg(si),fodd),g.scale(co,fodd),g.scale(g.neg(se),feven))
        const=g.exact(np.ones((1,N)) if nu==0 else np.zeros((1,N)))
        bz=tuple(np.concatenate((const[j],bz[j])) for j in (0,1));bases.append((bx,by,bz))
    total=g.exact(0.);widths=g.sub(g.exact(knots[1:]),g.exact(knots[:-1]))
    for i in range(0,len(knots)-1,12):
        sl=slice(i,i+12);center=(knots[:-1][sl]<.04)[:,None,None];fields=[]
        for radial,angular,budget in ((0,0,6.0e-8),(1,0,5.6e-6),(0,1,1.35e-4)):
            c=coeff[radial];out=[]
            for cut,b in zip(ix,bases[angular]):
                out.append(g.linear_field((c[0][cut,sl],c[1][cut,sl]),b))
            F=g.stack(out,-1);fields.append(g.add(F,(-budget*center,budget*center)))
        X,Xs,Xp=fields;normal=g.cross(Xp,Xs);x=g.take((X[0].transpose(2,0,1),X[1].transpose(2,0,1)),0)
        y=(X[0][:,:,1],X[1][:,:,1]);integrand=g.mul(g.sub(g.square(x),g.square(y)),g.dot(X,normal))
        cells=g.mul(integrand,(widths[0][sl,None],widths[1][sl,None]))
        total=g.add(total,g.interval_sum_terms(g.interval_sum_terms(cells,1),0))
    # Four angular quadrants, reflected lower half, and the factor 1/5 from the divergence.
    mp.iv.dps=60;fac=4*mp.iv.pi/(5*N);total=g.mul(total,(g.dn(float(fac.a)),g.up(float(fac.b))))
    result=dict(tensor_sha256=sha,quadrant=N,spans=len(knots)-1,complete_shoulder_flux=[float(total[0]),float(total[1])])
    a.out.write_text(json.dumps(result,indent=2)+'\n');print(result,flush=True)
if __name__=='__main__':main()
