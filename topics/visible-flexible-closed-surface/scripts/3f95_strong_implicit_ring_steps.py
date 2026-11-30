"""Take implicit radial substeps on the physical Fourier position, recomputing its true latitude jets each time."""
import argparse
import importlib.util
from pathlib import Path

import numpy as np
from scipy.linalg import solve


HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("ringflow",HERE/"3f95_strong_closed_ring_flow.py")
flow=importlib.util.module_from_spec(spec);spec.loader.exec_module(flow)
A,R,B=flow.A,flow.R,flow.B


def projector(u,desc,filter_start):
    ans=np.zeros((len(u),3,len(desc)))
    for j,(axis,k) in enumerate(desc):
        trig=np.sin(k*u) if axis==1 else np.cos(k*u)
        weight=np.exp(-max(0.,k/filter_start-1.)**6) if filter_start else 1.
        ans[:,axis,j]=trig*((2. if k else 1.)/len(u))*weight
    return ans


class RadiusStep:
    def __init__(self,V,U,D,e,f,g,fu,gs,rate,angular,project,sign):
        self.V,self.U,self.D=V,U,D
        self.e,self.f,self.g=e,f,g
        self.fu,self.gs,self.rate=fu,gs,rate
        self.A1,self.A2=angular
        self.project=project
        self.sign=sign
    def evaluate(self,y,with_jacobian):
        U=self.U+np.einsum("uck,k->uc",self.A1,y)
        D=self.D+np.einsum("uck,k->uc",self.A2,y)
        delta,good,_=flow.speed(self.V[None],U[None],D[None],self.e,self.f,self.g,self.fu,self.gs,self.rate)
        v=self.V+delta[0]
        if not np.all(good):
            return None,None
        det=np.einsum("ui,ui->u",v,np.cross(U,D))
        if (self.sign*det).min()<=1e-5:return None,None
        projected=np.einsum("uck,uc->k",self.project,v-self.V)
        if not with_jacobian:return projected,None
        # Derivatives of |v|^2=e, v.U=f, v.D=fu-Gs/2+lambda(|U|^2-g)/2.
        r1=-np.einsum("uc,uck->uk",v,self.A1)
        r2=self.rate*np.einsum("uc,uck->uk",U,self.A1)-np.einsum("uc,uck->uk",v,self.A2)
        rhs=np.stack((np.zeros_like(r1),r1,r2),axis=1)
        matrix=np.stack((v,U,D),axis=1)
        jac=np.linalg.solve(matrix,rhs)
        return projected,np.einsum("uck,ucj->kj",self.project,jac,optimize=True)
    def advance(self,old,ds):
        y=old.copy();bound=2e-13
        for iteration in range(11):
            val,J=self.evaluate(y,True)
            if val is None:return None,iteration,None
            residual=y-old-ds*val/2;err=float(np.max(abs(residual)))
            if err<bound:return 2*y-old,iteration,err
            correction=solve(np.eye(len(y))-ds*J/2,-residual,assume_a="gen")
            found=False
            for a in (1.,.5,.25,.125,.0625,.015625):
                nxt=y+a*correction;v,_=self.evaluate(nxt,False)
                if v is not None and np.max(abs(nxt-old-ds*v/2))<err:
                    y=nxt;found=True;break
            if not found:return None,iteration,err
        return None,11,err


def fit(F,x,left,right,start,end,edges,coef,modes,kind):
    use=np.flatnonzero((left>=start)&(right<=end))
    if not len(use):return None
    ix=np.searchsorted(edges,x[use]);last=np.searchsorted(edges,end)
    if not np.array_equal(edges[ix],x[use]) or edges[last]!=end:raise ValueError("Missing physical clamped interpolation sites")
    vals=coef[ix].copy()
    if kind=="endpoint":
        vals-=R.smooth((x[use]-start)/(end-start))[:,None]*coef[last]
    else:vals*=R.smooth((end-x[use])/(.32*(end-start)))[:,None]
    vals*=R.smooth((x[use]-start)/min(.005,.1*(end-start)))[:,None]
    block=F.br.radial(x[use],F.n,0)[:,use]
    full=np.zeros((F.n-1,len(R.desc(F.mo))))
    channels=[R.desc(F.mo).index(z) for z in modes]
    temp=solve(block,vals,assume_a="gen")
    if np.max(abs(block@temp-vals))>2e-12:raise ArithmeticError("Bad compact physical projection")
    full[np.ix_(use,channels)]=temp
    return full


def directions(F,settings=((8,12.),(16,12.),(28,24.))):
    x,left=B.greville(F,F.n)
    knots=np.r_[np.zeros(5),np.linspace(0,1,F.n+1),np.ones(5)]
    right=knots[np.arange(F.n-1)+9]
    starts=(0.,.044,.115);ends=(.065,.105,.16,.24,.36)
    edges=np.unique(np.r_[0.,.36,np.linspace(0,.36,409),np.linspace(0,.1,181),np.linspace(0,.0001,25),
                          starts,ends,x[x<=.36],A.HOT])
    mid=(edges[:-1]+edges[1:])/2
    u=(np.arange(139)+.5)*np.pi/(3*139)
    P=A.Tensor(F,mid,u);D,_=flow.angular_acceleration(F,mid,u)
    Fu,Gs=flow.target_derivatives(F,P)
    for m,rate in settings:
        desc=R.desc(m);project=projector(u,desc,0)
        ang=tuple(F.br.angular(desc,u,j) for j in (1,2))
        for start in starts:
            first=np.searchsorted(edges,start)
            if edges[first]!=start:raise ArithmeticError("Different physical start")
            y=np.zeros(len(desc));series=np.zeros((len(edges),len(desc)));done=first
            sign=np.sign(np.median(np.einsum("ui,ui->u",P.V[first],np.cross(P.U[first],D[first]))))
            iterations=0;maxres=0.
            for i in range(first,len(mid)):
                step=RadiusStep(P.V[i],P.U[i],D[i],P.E[i],P.cross[i],P.G[i],Fu[i],Gs[i],rate,ang,project,sign)
                nxt,it,err=step.advance(y,F.L*(edges[i+1]-edges[i]))
                if nxt is None:break
                y=nxt;series[i+1]=y;done=i+1;iterations=max(iterations,it);maxres=max(maxres,err)
            B.emit("actual-implicit-physical-radius-trajectory",start=start,completed_to=float(edges[done]),
                   positions=done-first,modes=m,rate=rate,worst_midpoint_residual=maxres,largest_newton_steps=iterations)
            for end in ends:
                if end<=start+.045 or end>edges[done]:continue
                for kind in ("endpoint","taper"):
                    co=fit(F,x,left,right,start,end,edges,series,desc,kind)
                    if co is not None:yield ("implicit-ring-substeps",start,end,m,rate,kind),co


def fixture():
    br=A.S.module("3f95_short_bridge")
    u=(np.arange(51)+.5)*np.pi/(3*51);desc=R.desc(1)
    ang=tuple(br.angular(desc,u,j) for j in (1,2));pr=projector(u,desc,0)
    c=np.array([.02,.007,.03,.01,-.02]);zero=np.zeros(len(desc));er=np.zeros((len(u),3))
    er[:,0]=1.;eu=np.roll(er,1,axis=1);ez=np.roll(er,2,axis=1)
    val=np.einsum("uck,k->uc",br.angular(desc,u,0),c)
    e1=np.einsum("uck,k->uc",ang[0],c);e2=np.einsum("uck,k->uc",ang[1],c)
    s=.117;U=eu+s**3*e1;D=-er+s**3*e2;V=ez+3*s*s*val
    m=RadiusStep(V,U,D,1.,0.,1.,0.,0.,12.,ang,pr,1.)
    y=.000006*np.arange(len(c));d=np.cos(.32*np.arange(len(c)))
    v,j=m.evaluate(y,True);h=1e-6
    plus,_=m.evaluate(y+h*d,False);minus,_=m.evaluate(y-h*d,False)
    fd=float(np.max(abs((plus-minus)/(2*h)-j@d)))
    if fd>2e-7:raise ArithmeticError(("Closed-ring physical Newton derivative mismatch",fd))
    errors=[]
    for n in (8,16,32):
        span=.18/n
        Y=zero.copy()
        for i in range(n):
            s=(i+.5)*span;step=RadiusStep(ez+3*s*s*val,eu+s**3*e1,-er+s**3*e2,
                                          1.,0.,1.,0.,0.,12.,ang,pr,1.)
            Y,it,err=step.advance(Y,span)
            if Y is None:raise ArithmeticError("True synthetic physical trajectory failed its regular implicit step")
        errors.append(float(np.max(abs(Y+.18**3*c))))
    if not(errors[0]>2.9*errors[1]>2.9**2*errors[2] and errors[-1]<8e-7):
        raise ArithmeticError(("Independent second order physical fixture failed",errors))
    B.emit("nonlinear-radial-position-and-analytic-derivative-fixture",angular_modes=desc,
           jacobian_difference=fd,independent_position_errors=errors)


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--fixture",action="store_true")
    p.add_argument("--continue-marked",action="store_true")
    for k in ("manifest","work","out","github-output"):p.add_argument("--"+k,type=Path)
    p.add_argument("--steps",type=int,default=2);p.add_argument("--exchanges",type=int,default=2)
    o=p.parse_args();fixture()
    if not o.continue_marked:return
    if o.fixture or not(o.manifest and o.work and o.out):p.error("The marked physical continuation needs its selected parent's own manifest")
    import hashlib
    basefile=HERE/"3f95_strong_marked_ring_continuation.py"
    expected="502f69609332635d1092679ba33447827e9926f90eba828e75ee41a37cfc06a6"
    if hashlib.sha256(basefile.read_bytes()).hexdigest()!=expected:raise ArithmeticError("Changed underlying marked whole-space consumer")
    sp=importlib.util.spec_from_file_location("marked",basefile);base=importlib.util.module_from_spec(sp);sp.loader.exec_module(base)
    before=base.columns
    def actual(F,which):
        items=before(F,which)
        if which=="left":items.extend(directions(F))
        return items
    base.columns=actual
    base.SRC=lambda:hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    base.main(o)


if __name__=="__main__":
    main()
