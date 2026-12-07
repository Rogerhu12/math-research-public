"""Directed third meridional derivative at the two moved R549 circles."""
import json, math, os, sys
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar,AngleField
from broad_root_field import lo,mag
class T:
    def __init__(self,a):
        self.a=[i if isinstance(i,Ball) else Ball(i) for i in a]
    def wrap(self,x):
        return x if isinstance(x,T) else T([x]+[0.]*(len(self.a)-1))
    def __add__(x,y):
        y=x.wrap(y);return T([a+b for a,b in zip(x.a,y.a)])
    __radd__=__add__
    def __neg__(x):return T([-a for a in x.a])
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return x.wrap(y)+(-x)
    def __mul__(x,y):
        y=x.wrap(y);return T([sum([x.a[k]*y.a[j-k] for k in range(j+1)],Ball(0.)) for j in range(len(x.a))])
    __rmul__=__mul__
    def recip(x):
        b=[x.a[0].recip()]
        for j in range(1,len(x.a)):b.append(-b[0]*sum([x.a[k]*b[j-k] for k in range(1,j+1)],Ball(0.)))
        return T(b)
    def __truediv__(x,y):return x*x.wrap(y).recip()
    def sqrt(x):
        b=[x.a[0].sqrt()]
        for j in range(1,len(x.a)):b.append((x.a[j]-sum([b[k]*b[j-k] for k in range(1,j)],Ball(0.)))/(2*b[0]))
        return T(b)
class Pair:
    """First slot A and second slot B-A for a FINITE perturbation."""
    def __init__(self,a,b):self.a,self.b=a,b
    def co(self,y):return y if isinstance(y,Pair) else Pair(self.a.wrap(y),self.a.wrap(0.))
    def __add__(x,y):
        y=x.co(y);return Pair(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __neg__(x):return Pair(-x.a,-x.b)
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return x.co(y)+(-x)
    def __mul__(x,y):
        y=x.co(y);return Pair(x.a*y.a,x.a*y.b+x.b*(y.a+y.b))
    __rmul__=__mul__
    def recip(x):
        r=x.a.recip();return Pair(r,-x.b*r*(x.a+x.b).recip())
    def __truediv__(x,y):return x*x.co(y).recip()
def determinant(v,p,a,vtt,vaa,vta,w,u,k):
    w2=w*w; W=2*v-(p*p+a*a)/w2
    C=(vaa+u*p)/w2-1;M=(vta-u*a)/w2;X=(vtt-u*p)/w2-1
    return X*C-M*M-k*W/w2,C,W
def bp(z):return Ball.endpoints(*z)
def calc(af,zj,row,i,side):
    interval=bp(row['wide']);z=af.Z; t=z.times[i];h=Ball(z.times[i+1])-Ball(t)
    assert lo(interval-Ball(t))>0 and lo(Ball(z.times[i+1])-interval)>0
    dt=T([interval-Ball(t),1.,0.,0.]);x=dt*(h.recip())
    def ev(co):
        ret=T([co[-1],0,0,0])
        for a in reversed(co[:-1]):ret=ret*x+a
        return ret
    fields=[]
    for j,cs in enumerate(af.base(i)):
        cf=[cs.at(n+2) for n in range(6)]
        v=(ev([b/((j+1)*(j+2)) for j,b in enumerate(cf)])*dt+cs.at(1))*dt+cs.at(0)
        p=ev([b/(j+1) for j,b in enumerate(cf)])*dt+cs.at(1)
        if side:
            le=Ball(6.)-Ball(5.05);a,b=(af.bubbles[j].at(n) for n in range(2))
            v=v+(dt+(Ball(t)-6.))*(le*a/140)+(le*le)*(a/280-b/2520)
            p=p+le*a/140
        fields.append((v,p,ev(cf)))
    u=T(list(map(bp,row['u'])));k=T(list(map(bp,row['k'])));w0=bp(row['w']);ww=[w0]
    for j in range(1,4):ww.append(sum([ww[l]*u.a[j-1-l] for l in range(j)],Ball(0.))/j)
    w=T(ww)
    v,p,pt=fields[0];a,pa,_=fields[1];aa=fields[2][0]
    F,C,W=determinant(v,p,a,pt,aa,pa,w,u,k)
    deriv3=6*mag(F.a[3])
    # The centered difference uses two real values covered by R497. The
    # chosen steps must stay in the SAME original radial polynomial piece.
    hstep=min(2.0e-6,max(1.e-9,(3*1.885e-9/max(1.,deriv3))**(1/3)))
    hstep=math.nextafter(hstep,0.); first=(Ball(1.885000000001e-9)/hstep+Ball(deriv3)*Ball(hstep)*Ball(hstep)/6).mag()
    q0,qt,qth,qtt,qtm,qthth=zj     # physical normalized increments
    wmax=mag(w0);umax=mag(u.a[0])
    # Hessian increments in the original metric. Undo the Christoffel terms.
    inflate=lambda x:x*(1+2.e-13)+1.e-17
    zp=inflate(wmax*qt);za=inflate(wmax*qth)
    zpp=inflate(wmax*wmax*qtt+umax*zp)
    zpa=inflate(wmax*wmax*qtm+umax*za)
    zaa=inflate(wmax*wmax*qthth+umax*zp)
    # q_3 is an additional, already known E_3 quintic with regular root jets.
    qv,qp,qpp,qppp=2.85e-12,3.54e-11,3.07e-9,.000141
    def pair(t,b,d):return Pair(T(t.a[:2]),T([Ball(0.,inflate(b)),Ball(0.,inflate(d))]))
    v1=pair(v,q0+qv,zp+qp);p1=pair(p,zp+qp,zpp+qpp)
    a1=pair(a,za+9*qv,zpa+9*qp)
    pt1=pair(pt,zpp+qpp,qppp) # unknown z_ttt is restored through the full compressed coefficient
    aa1=pair(aa,zaa+81*qv,9*zpa+81*qp)
    pa1=pair(pa,zpa+9*qp,9*(zpp+qpp))
    u1=Pair(T(u.a[:2]),T(list(map(bp,row['du'][:2]))))
    k1=Pair(T(k.a[:2]),T(list(map(bp,row['dk'][:2]))))
    dw=Ball(0.,inflate(wmax*row['dlogw']*(1+1e-9)))
    w1=Pair(T(w.a[:2]),T([dw,dw*(u.a[0]+u1.b.a[0])+w0*u1.b.a[0]]))
    f,c,ww=determinant(v1,p1,a1,pt1,aa1,pa1,w1,u1,k1)
    Wt=ww.a+ww.b;wt=w1.a+w1.b
    J=wt*wt/(Wt*Wt.sqrt());mass=-(c.a+c.b)/(Wt*Wt.sqrt())
    masslo=lo(mass.a[0]);assert masslo>.089
    # Correct unsigned normalized forcing and eliminate by the positive
    # Galerkin mass in L2(dtheta/2pi). In E3, Linfty <= sqrt(7) L2.
    force=J.a[0]*(Ball(0.,first)+f.b.a[1])+J.a[1]*(Ball(0.,1.885000000001e-9)+f.b.a[0])
    # Frozen auxiliary column w^2 sqrt(W)/(4v^2) times a radial-constant
    # cutoff on these root cells and a harmonic profile with |eta|<=2,
    # |eta_t|<2.238. Evaluate the smooth base, with quintic included.
    vbase=pair(v,qv,qp)
    pbase=pair(p,qp,qpp)
    abase=pair(a,9*qv,9*qp)
    Wbase=2*vbase-(pbase*pbase+abase*abase)/(Pair(T(w.a[:2]),T([0.,0.]))*Pair(T(w.a[:2]),T([0.,0.])))
    vb=vbase.a+vbase.b
    kw=T(w.a[:2])*T(w.a[:2])*(Wbase.a+Wbase.b).sqrt()/(4*vb*vb)
    bkw=2*mag(kw.a[1])+2.238*mag(kw.a[0])
    limit=float(mag(force)+3.006e-9*bkw)/masslo
    return [float(masslo),float(deriv3),float(first),float(mag(f.b.a[1])),float(bkw),inflate(float(np.sqrt(7.)*limit))]
def run():
    path=Path(sys.argv[1]);base=Path(sys.argv[2]);zr=json.loads((path/'actual-rows.json').read_text()); rr=json.loads((path/'collar-metric.json').read_text())
    af=AngleField(Scalar(base/'meta.json',base/'jets.bin'),int(os.getenv('ANGLE_CELLS','512')),arcs=True)
    result=[]
    for side in range(2):
        m=[]
        for r in rr[side]:
            c=sum(r['t'])/2;i=np.searchsorted(af.Z.times,c)-1;j=np.searchsorted(zr['groups'],c)-1
            assert zr['groups'][j]<r['wide'][0]<r['wide'][1]<zr['groups'][j+1]
            m.append(calc(af,zr['rows'][j],r,i,side))
        a=np.array(m);result.append({'side':side,'span':[min(x['t'][0] for x in rr[side]),max(x['t'][1] for x in rr[side])],'massLower':float(a[:,0].min()),'FThirdUpper':float(a[:,1].max()),'FFirstUpper':float(a[:,2].max()),'finiteFieldMetricFPrimeChange':float(a[:,3].max()),'frozenAuxiliaryPrimeUpper':float(a[:,4].max()),'zThirdUpper':float(a[:,5].max())})
    print(json.dumps(result,indent=2))
if __name__=='__main__':run()
