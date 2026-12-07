"""Directed time-dependent primitive for the finite moderate-shell weak loads."""
import json
from pathlib import Path
import numpy as np
import moderate_shell_lock as g
from moderate_shell_lock import Ball,E,R,H,L,EW,Z,PI
from r508_material_scalar import AngleField,root_table

if g.N!=2048:raise ValueError('the strip alias uses N=2048')
g.controls=(7.76e-7,7.439e-6)
AF=AngleField(Z,g.N,arcs=False)
cy,sy=root_table(g.N)
warp=Ball(.43)
den=1+warp*warp+2*warp*cy
cx=((1+warp*warp)*cy+2*warp)/den
sx=(1-warp*warp)*sy/den
co=[Ball(np.ones(g.N))];si=[Ball(np.zeros(g.N))]
for j in range(7):
    co.append(co[-1]*cx-si[-1]*sx)
    si.append(si[-1]*cx+co[-2]*sx)
source=g.base/'2026-12-07-e68bc6c3-R487-broad-phase-control-receipt.json'
selected=json.loads(source.read_text())['selected'];shapes={}
for row in selected:
    c=row['heldCoefficients']
    shapes[row['m']]=[sum((h*co[j] for j,h in enumerate(c)),Ball(0.)),
         sum((-3*j*h*si[j] for j,h in enumerate(c)),Ball(0.)),
         sum((-9*j*j*h*co[j] for j,h in enumerate(c)),Ball(0.))]

def moment(z,m):
    v=z/AF.jac
    raw=[(v*co[j]).sum()/g.N+Ball(0.,1e-15) for j in range(m+1)]
    return Ball(np.array([t.c for t in raw]),np.array([t.r for t in raw]))
def norm(v):
    b=np.asarray(v.mag());return float(np.sqrt(b[0]**2+2*(b[1:]@b[1:]))*(1+2e-13)+1e-290)
def observe(l,r):
    lr=E(l,r);i=int(np.searchsorted(Z.times,(l+r)/2)-1)
    if not Z.times[i]<=l<=r<=Z.times[i+1]:raise ValueError('clock crossing')
    (v,a,aa),(p,pa,paa),(q,_,_)=g.finite_fields(AF,i,lr)
    u,k,kp,w=g.metric(None,lr);w2=w*w;K=k/w2
    W=2*v-(p*p+a*a)/w2
    C=(aa+u*p)/w2-1;M=(pa-u*a)/w2;S=(q-u*p)/w2-1
    F=S*C-M*M-K*W
    Wt=2*p-2*(p*q+a*pa)/w2+2*u*(p*p+a*a)/w2
    Ct=(paa-k*p+u*q)/w2-2*u*(C+1)
    J=(W*W.sqrt()).recip();out={}
    for m,(A,Ad,Add) in shapes.items():
        alpha=(W+A*C)*J
        beta=((A*u+p)*(S-C)-2*M*(Ad-a)+2*K*p*A+3*F*p*A/W)*J
        at=(A*Ct-(.5+1.5*A*C/W)*Wt)*J
        Wg=2*A-2*Ad*a/w2+2*(2*v-W)
        G=(S*Add+2*M*u*Ad+w2*(-2*C*(S+1)-2*S*(C+1)+4*M*M+2*K*W-K*Wg+F*(2-1.5*Wg/W)))*J
        out[m]=[moment(z,m) for z in (alpha,beta-at,G)]
    return out

lo=g.lower(R)-H*(max(g.design)+4*L+EW)-2e-14
hi=g.upper(R)-H*min(g.design)+2e-14
def main():
    pts=np.linspace(lo,hi,9)
    snap=[observe(t,t) for t in pts]
    edges=sorted(set([lo,hi,*pts,*[t for t in Z.times if lo<t<hi],*np.linspace(lo,hi,801)]))
    stats={m:{ch:np.zeros(4) for ch in (1,2,4,8)} for m in shapes}
    for l,r in zip(edges,edges[1:]):
        obs=observe(l,r)
        for panels in (1,2,4,8):
            step=8//panels
            i=min(panels-1,np.searchsorted(pts[::step],(l+r)/2)-1)*step
            if not pts[i]<=l<=r<=pts[i+step]:raise ValueError('primitive patch crossing')
            for m in shapes:
                # Any chosen vectors work. Their binary64 centers are frozen as exact dyadics here.
                left=Ball(snap[i][m][1].c);right=Ball(snap[i+step][m][1].c)
                slope=(right-left)/(Ball(pts[i+step])-Ball(pts[i]))
                affine=left+(E(l,r)-Ball(pts[i]))*slope
                A,B,G=obs[m]
                upper=[norm(A),norm(affine),norm(B-affine),norm(G-slope)]
                stats[m][panels]=np.maximum(stats[m][panels],upper)
    result=[]
    for m,group in stats.items():
        x,y=(4.752e-7,4.515e-6) if m==3 else (7.737e-7,7.439e-6)
        # Integral bounds of the shifted and smoothed three-sign shape; convolution costs unit mass.
        d1sq=np.sqrt(4*H**3*L**3/3);d0sq=np.sqrt(2*H**5*L**5)
        d1int=2*H**2*L**2;d0int=2*H**3*L**3
        prices=[]
        for panel,(a,q,b,g0) in group.items():
            unit=(a*d1sq+q*d0sq+1.000008*(b*d1int+g0*d0int))*(1+5e-13)+1e-240
            prices.append(dict(patches=panel,A=float(a),Q=float(q),BminusQ=float(b),GminusQprime=float(g0),unitWeak=float(unit)))
        price=min(p['unitWeak'] for p in prices)
        baseline=3.454e-12 if m==3 else 3.292e-12
        result.append(dict(m=m,patches=prices,controlWeak=(x+y)*price*(1+1e-12),
          entireSignedWeak=(baseline+(x+y)*price)*(1+1e-12)))
    print(json.dumps(dict(scalar='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',
      angleGrid=g.N,closedTimeCells=len(edges)-1,patchNodes=pts.tolist(),rows=result),separators=(',',':')),flush=True)

if __name__=='__main__':
    main()
