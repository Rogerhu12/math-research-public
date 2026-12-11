"""Audit the ten genuine protected endpoints from their saved material directions using positive radius arithmetic."""
from pathlib import Path
import sys,json
import numpy as np
from flint import arb,ctx
from r940_enclose_the_actual_initial_diameter_and_both_registered_signs_at_the_two_exact_gauss_mass_roots import sphere_field,dy,unit
def box(v):return arb(v[0]).union(arb(v[1]))

def rigid(X,Y,weights,sg):
    ids=np.flatnonzero(weights);sw=sum(dy(weights[i]) for i in ids);w=[dy(weights[i])/sw for i in ids]
    A=[];B=[];errs=[];maxrad=[]
    for mesh,arr in ((X,A),(Y,B)):
        e=arb(0);rad=[]
        for j,i in enumerate(ids):
            v=mesh[i];m=[dy(float(x.mid())) for x in v];arr.append(m)
            h=[abs(x-a).upper() for x,a in zip(v,m)]
            assert all(y.is_finite() and y>0 for y in h)
            r=sum(y*y for y in h);assert r.is_finite() and r>0 and w[j]>0
            e+=w[j]*r;rad.append(float(r.sqrt().upper()))
        assert e.is_finite() and e>0
        errs.append(e.sqrt().upper());maxrad.append(max(rad))
    if sg<0:
        for v in B:v[1]=-v[1]
    for arr in (A,B):
        m=[sum(h*v[k] for h,v in zip(w,arr)) for k in range(3)]
        for v in arr:
            for k in range(3):v[k]-=m[k]
    C=[[sum(h*a[i]*b[j] for h,a,b in zip(w,A,B)) for j in range(3)] for i in range(3)]
    E=sum(h*sum(v*v for v in (a+b)) for h,a,b in zip(w,A,B))
    tr=sum(C[k][k] for k in range(3));z=[C[1][2]-C[2][1],C[2][0]-C[0][2],C[0][1]-C[1][0]]
    K=[[tr]+z]+[[z[i]]+[C[i][j]+C[j][i]-(tr if i==j else 0) for j in range(3)] for i in range(3)]
    lam=dy(np.linalg.eigvalsh(np.array([[float(x.mid()) for x in v] for v in K]))[-1]+1e-8)
    G=[[(lam if i==j else arb(0))-K[i][j] for j in range(4)] for i in range(4)]
    # Verified unpivoted LDL of lam*I-K proves an upper bound for every proper rotation.
    for i in range(4):
        assert G[i][i]>0
        for j in range(i+1,4):
            for k in range(i+1,4):G[j][k]-=G[j][i]*G[i][k]/G[i][i]
    a=(E-2*lam).sqrt();r=(a-sum(errs)).lower();assert r.is_finite() and r>0
    return [float(r)-2e-12,float(a.lower())-2e-12]+[float(e)+2e-12 for e in errs]+maxrad

def main():
    ctx.prec=192;q=json.loads(Path(sys.argv[1]).read_text());rt=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    get=lambda n:np.load(next(rt.rglob(n)));marked=get('actual-true-mass-level-registered-diameter-and-signed-mark-interval-data.npz')
    src=get('complete-three-integral-contact-corrected-spherical-motion.npz');dat=get('analytic-reciprocal-sphere-6-0.npz')
    axes=[[dy(x) for x in a] for a in dat['axes']];v=[dy(x) for x in src['donor']];saved=[];record=[]
    for j,k,directions,radius in ((0,0,marked['material'],np.full(len(marked['material']),2e-12)),(1,16,marked['terminal'],marked['terminal_direction_error'])):
        beta=box(q['beta'][j]);s=box(q['scale'][j]);d=box(q['offset'][j]);c=[dy(a)+beta*b for a,b in zip(src['coeff'][k],v)];coords=[]
        for a,b in zip(directions,radius):
            N=unit([dy(x) for x in a]);N=[x+arb(0,float(b)+3e-12) for x in N]
            U,g=sphere_field(N,axes,c);assert U>0
            W=(U*U+sum(x*x for x in g)).sqrt();assert W>0
            X=[s*n/U+d*(U*n+h)/W for n,h in zip(N,g)];coords.append(X)
            record.append([j,[[str(x.lower()),str(x.upper())] for x in X]])
        saved.append(coords)
    vv=[rigid(*saved,w,sg) for sg,w in zip((1,-1),marked['weights'])]
    print('VERIFIED POSITIVE WITNESS RADII AND TEN-MARK SIGNED PHYSICAL DISPLACEMENTS',json.dumps(vv),flush=True)
    (out/'ten-true-endpoint-world-coordinate-boxes-and-verified-marked-bounds.json').write_text(json.dumps(dict(coordinates=record,lower_bounds_and_error_budgets=vv)))
if __name__=='__main__':main()
