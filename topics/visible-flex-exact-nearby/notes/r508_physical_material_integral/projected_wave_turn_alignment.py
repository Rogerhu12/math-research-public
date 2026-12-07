"""Pull the fixed material Hamiltonian back to the two actual nonlinear turning times."""
import argparse, json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball, Scalar
from r508_material_field import centered, scalar_fields, radial_fields
from r508_material_taylor import poly
from material_positive_poisson import FullAngular, lo, hi, intersect
from whole_material_wronskian import germ_values


class Jet:
    def __init__(self,value,rate=0.):
        self.v=value if isinstance(value,Ball) else Ball(value)
        self.t=rate if isinstance(rate,Ball) else Ball(rate)
    def __neg__(self): return Jet(-self.v,-self.t)
    def __add__(self,z):
        if not isinstance(z,Jet): z=Jet(z)
        return Jet(self.v+z.v,self.t+z.t)
    __radd__=__add__
    def __sub__(self,z): return self+(-z)
    def __mul__(self,z):
        if not isinstance(z,Jet): z=Jet(z)
        return Jet(self.v*z.v,self.t*z.v+self.v*z.t)
    __rmul__=__mul__
    def inv(self):
        v=self.v.recip()
        return Jet(v,-v*v*self.t)
    def __truediv__(self,z): return self*(z if isinstance(z,Jet) else Jet(z)).inv()
    def sqrt(self):
        a=self.v.sqrt()
        return Jet(a,self.t/(2*a))


def prices(F,i,l,r,side):
    # The two-sided R525 and R556/R560 derivative enclosures allow these
    # coarser physical intervals within 1.54e-5 of the old turning time.
    w,u,k,kp=([Ball.endpoints(1.0019,1.0021),Ball.endpoints(.0446,.0448),
               Ball(0.,.00034),Ball(0.,21.)] if side==0 else
              [Ball.endpoints(1.5927,1.5929),Ball.endpoints(.3894,.3897),
               Ball(0.,.000036),Ball(0.,2.30)])
    reg='before' if side==0 else 'after'
    V,P=scalar_fields(F,i,l,r,reg)
    v,a,aa,aaa=[x.rng() for x in V];p,pa,paa,paaa=[x.rng() for x in P]
    h=Ball(F.Z.times[i+1])-Ball(F.Z.times[i])
    x=centered(l,r,Ball(F.Z.times[i]))/h
    q,qa,qaa=[poly([col.at(j+2) for j in range(6)],x).rng() for col in F.base(i)[:3]]
    J=w*w
    C=(aa+u*p)/J-1;M=(pa-u*a)/J
    Cx=(aaa+u*pa)/J;Mx=(paa-u*aa)/J
    Ct=(paa-k*p+u*q)/J-2*u*(C+1);Mt=(qa+k*a-u*pa)/J-2*u*M
    Cxt=(paaa-k*pa+u*qa)/J-2*u*Cx
    Mxt=(qaa+k*aa-u*paa)/J-2*u*Mx
    S=(q-u*p)/J-1;W=2*v-(p*p+a*a)/J
    Wa=-2*(p*M+a*C);Wt=-2*(p*S+a*M)
    Wat=-2*(q*M+p*Mt+pa*C+a*Ct)
    C=Jet(intersect(C,-7.62,-.38),Ct);M=Jet(M,Mt);C1=Jet(Cx,Cxt);M1=Jet(Mx,Mxt)
    W=Jet(intersect(W,.63,4.427),Wt);W1=Jet(Wa,Wat);K=Jet(k,kp);j=Jet(J,2*u*J)
    A=W*W.sqrt()/(-C); c=-M/C; d=-K/(j*(-C)*W.sqrt()); V0=2*K/(W*W.sqrt())
    A1=A*(1.5*W1/W-C1/C);c1=-M1/C+M*C1/(C*C);d1=d*(-C1/C-.5*W1/W)
    op=[A,A1,c,c1,d,d1,V0]
    return [[float(np.nextafter(np.max(v.mag()),np.inf)) for v in col] for col in
            ([t.v for t in op],[t.t for t in op])]


def run(data):
    field=Scalar(data/'meta.json',data/'jets.bin');F=FullAngular(field,1024)
    rows=list(map(json.loads,(data/'metric.ndjson').read_text().splitlines()))
    roots=json.loads((data/'roots.json').read_text())
    left=np.asarray([a['l'] for a in rows]); H=2.**-16
    out=[]
    for side,(r0,delta,mu,muExterior,kp) in enumerate([
        (4.671418214845624,2.501e-11,20.5006,.000021385,21.),
        (6.230920331077978,4.501e-10,2.2586,.001521384,2.30)]):
        sign=1-2*side;root=Ball(r0,3.2e-15)
        width=Ball(H)+2*delta+1e-13
        domain=Ball.endpoints(-2*delta-1e-13,hi(width))*sign+root
        a,b=lo(domain),hi(domain)
        nodes=np.unique(np.r_[a,field.times[(a<field.times)&(field.times<b)],b])
        maximum=np.zeros((2,7))
        for l,r in zip(nodes[:-1],nodes[1:]):
            i=field.times.searchsorted(l,'right')-1
            if r>field.times[i+1]:raise ValueError('uncovered scalar seam')
            maximum=np.maximum(maximum,prices(F,i,l,r,side))
        # Enclose the old root factor up to the beginning of the exterior
        # curvature comparison. The two-sided root derivative price covers
        # t<=1.96e-5, including the entire clock ramp.
        bmax=kp
        fine=np.unique(np.r_[np.linspace(.0000194,.000141,390)*sign+r0,left])
        lower,upper=sorted([r0+sign*.0000194,r0+sign*.000141])
        fine=fine[(fine>=lower)&(fine<=upper)]
        if len(fine)<390:raise ValueError('incomplete collar')
        for l,r in zip(fine[:-1],fine[1:]):
            t=(Ball.endpoints(l,r)-root)*sign
            if hi(t)<.0000198: m=germ_values(roots[side],side,l,r)
            else:
                k=left.searchsorted(l,'right')-1
                if k<0 or r>rows[k]['r']:raise ValueError('clock hole')
                m=radial_fields(rows[k],l,r)
            bmax=max(bmax,hi((-m[1].rng())/t))
        ratio=max(hi((Ball(bmax)/mu*(1+2*Ball(delta)/H)).sqrt()),
                  hi((Ball(1.)/(1-Ball(muExterior))).sqrt()))
        M,B=Ball(maximum[0]),Ball(maximum[1])
        # F itself has an independent directed C0 price. Its pullback
        # difference costs at most twice 3J*maxF/W^(5/2) on the clock support.
        Ffee=Ball(2.)*3*2.55*1.885e-9/(Ball(.63)*.63*Ball(.63).sqrt())
        extra=np.zeros(7);extra[-1]=hi(Ffee);EF=Ball(extra)
        totals=[]
        for length,ramp in [(Ball(H),Ball(1.)),
              (2*(Ball(H)/mu).sqrt(),(Ball(2.)/(Ball(H)*mu)).sqrt())]:
            cost=(B*delta+EF)*length+(M+EF)*(ramp*delta)
            totals.append(np.nextafter(cost.hull()[1],np.inf).tolist())
        out.append(dict(side=side,windows=len(nodes)-1,oldMuMax=bmax,ratioThrough=ratio,
                        sup=maximum[0].tolist(),dt=maximum[1].tolist(),weighted=totals))
    return dict(width=H,columns=['A','Atheta','c','ctheta','d','dtheta','V'],
                weights=['one','invSqrtCurvature'],source='R497 fixed material Hamiltonian at moving R556 roots',halves=out)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('data',type=Path)
    print(json.dumps(run(p.parse_args().data),separators=(',',':')),flush=True)
