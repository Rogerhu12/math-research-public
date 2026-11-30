"""A continuous all-phase metric bound on the equatorial material charts of a fixed rolled image."""
from bisect import bisect_right
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json

import numpy as np

def module(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

N=module('3f95_strong_waist_rolled_outer_native_gram')
X,M,B,I=N.X,N.M,N.B,N.I
S=M.S;rat=M.rat
Arc=module('3f95_short_waist_rolled_exact_arc_cells')
Arc.G,Arc.S,Arc.I,Arc.rat=B,S,I,rat

def weights(knots,t):
    n=len(knots)-6;i=max(5,min(n-1,bisect_right(knots,t)-1))
    row=[[Q(k==j) for k in range(n)] for j in range(i-5,i+1)]
    for r in range(1,6):
        for j in range(5,r-1,-1):
            a=i-5+j
            f=(t-knots[a])/(knots[a+6-r]-knots[a])
            row[j]=[(1-f)*v+f*w for v,w in zip(row[j-1],row[j])]
    return row[5]

class Chart:
    def __init__(self,c,cut):
        n=len(c)+1;self.cut=cut
        knots=[Q(0)]*5+list(map(Q,np.linspace(0.,1.,n+1)))+[Q(1)]*5
        rows=[Q(i,5) for i in range(6)]
        inv=B.T.inv_q([[comb(5,j)*z**j*(1-z)**(5-j) for j in range(6)] for z in rows])
        net=np.pad(c,((3,3),(0,0),(0,1)))
        self.breaks=knots[5:-5];self.polys=[]
        for a,b in zip(self.breaks,self.breaks[1:]):
            W=[weights(knots,a+q*(b-a)) for q in rows]
            coef=[]
            for j in range(6):
                factors=[sum(inv[j][i]*w[i] for i in range(6)) for w in zip(*W)]
                coef.append(sum((rat(w)*I(z) for w,z in zip(factors,net) if w),I(np.zeros(net.shape[1:]))))
            C=B.T.stack(coef)
            C1=rat(5/((b-a)*(1-cut)))*(C[1:]-C[:-1]);C2=rat(4/((b-a)*(1-cut)))*(C1[1:]-C1[:-1])
            self.polys.append(((C,C1),(B.T.floorv(C1),B.T.floorv(C2))))
    def table(self,l,h,upper):
        tlo,thi=(1-h,1-l) if upper else (l,h)
        qlo,qhi=(tlo/(1-self.cut),thi/(1-self.cut)) if upper else ((tlo-self.cut)/(1-self.cut),(thi-self.cut)/(1-self.cut))
        assert Q(0)<=qlo<=qhi<=1
        out=[]
        for a,b,(cs,der) in zip(self.breaks,self.breaks[1:],self.polys):
            left,right=max(a,qlo),min(b,qhi)
            if left>right:continue
            mid=rat(((left+right)/2-a)/(b-a));rad=rat((right-left)*(1-self.cut)/2)
            values=[]
            for coeff,d in zip(cs,der):
                z=coeff
                while len(z.l)>1:z=(1-mid)*z[:-1]+mid*z[1:]
                values.append(z[0]+I(-rad.h,rad.h)*d)
            out=values if not out else [I(np.minimum(x.l,y.l),np.maximum(x.h,y.h)) for x,y in zip(out,values)]
        assert len(out)==2
        return [I(z.l[None,:,:],z.h[None,:,:]) for z in out]

def radial_metric(data):
    r,v,a,z,w,b,h,d,dd,p,e,ee=data
    s=rat(S.eps).square();half=rat(Q(1,2))
    E=v.square()+w.square()+s*half*(10*d.square()+e.square())
    G=r.square()+s*half*(64*h.square()+9*p.square())
    Ev=2*(v*a+w*b)+s*(10*d*dd+e*ee)
    Gv=2*r*v+s*(64*h*d+9*p*e)
    return E,G,Ev,Gv

def mag(x):return I(np.maximum(-x.l,x.h))
def uniform(c,k,d=0):
    orders=np.r_[0,k,k]**d
    return [sum((int(w)*mag(c[0,j,i]) for j,w in enumerate(orders)),I(0)) for i in range(2)]

def cell(ctx,a,b):
    field,charts,ks,chartks,views,root,cut,den=ctx
    co,sn,ct,st,phi,psi=views
    v,native=M.T.radial_root([(a,b)],'outer',root,False)
    rho,rv,_,z,zv,_,bc,bv,_,cc,cv,_=native
    assert a>=cut and native[0].l>M.rat(M.T.outside).h
    ev,gv,evp,gvp=radial_metric(native)
    eps=rat(S.eps);half=rat(Q(1,2))
    V=M.T.add([rv,I(0),zv],[-3*eps*bv*ct,eps*bv*st,eps*cv*ct])
    U=[8*eps*bc*st,rho,-3*eps*cc*st]
    old=(eps.square()*(8*bv.square()+cv.square())*(ct.square()-half),eps.square()*(-24*bv*bc-3*cv*cc)*ct*st,eps.square()*(64*bc.square()+9*cc.square())*(st.square()-half))
    dr=dv=I(0)
    assert all(not a<k<b for k in (Q(706,1000),Q(906,1000)))
    if a>=Q(706,1000) and b<=Q(906,1000):
        t=(v-rat(Q(806,1000)))/rat(Q(1,10));w=1-t.square()
        dr=rat(Q(1,2000))*w*w*w;dv=rat(Q(-3,100))*t*w.square()
    high=0.
    for chart,upper in zip(charts,(True,False)):
        sign=-1 if upper else 1
        vs,ds,_=field.factors('outer',upper,(a,b),native,True)
        jets=[]
        for c,d in ((ds,0),(vs,1)):
            x,y,z=B.T.series(c,phi[d]);jets.append([x*co+y*sn,-x*sn+y*co,z if upper else -z])
        dV=M.T.add(jets[0],[dv,I(0),I(0)]);dU=M.T.add(jets[1],[I(0),dr,I(0)])
        err=(old[0]+2*S.dot(V,dV)+S.norm2(dV),old[1]+S.dot(U,dV)+S.dot(V,dU)+S.dot(dV,dU),old[2]+2*S.dot(U,dU)+S.norm2(dU))
        C,Ct=chart.table(a,b,upper);delta=B.T.series(C,psi[0])[0]*sign
        At,Bt,_=B.T.series(Ct,psi[0]);Au,Bu,_=B.T.series(C,psi[1])
        # Coordinate derivatives in increasing physical v; the upper material t is 1-v.
        Au=sign*Au;Bt=sign*Bt
        dvmax=uniform(C,chartks)[0];width=Q(float(dvmax.h))
        left,right=max(cut,a-width),min(Q(1),b+width)
        parts=[]
        for lo,hi,*_ in root.pieces:
            if max(lo,left)<=min(hi,right):
                ext=M.T.radial_root([(max(lo,left),min(hi,right))],'outer',root,False)[1]
                parts.append(radial_metric(ext)[2:])
        assert parts
        Epr,Gpr=[I(np.minimum.reduce([x.l for x in vals]),np.maximum.reduce([x.h for x in vals])) for vals in zip(*parts)]
        de=delta*evp;dg=delta*gvp
        E=ev+de;G=gv+dg
        diff=(de+E*(2*At+At.square())+G*Bt.square(),E*(1+At)*Au+G*Bt*(1+Bu),dg+E*Au.square()+G*(2*Bu+Bu.square()))
        nodal=float(np.max(M.score(tuple(x-y for x,y in zip(err,diff)),(ev,gv))))
        mt,nt=uniform(Ct,chartks);mu,nu=uniform(C,chartks,1)
        re=dvmax*(I(Epr.h)-I(Epr.l));rg=dvmax*(I(Gpr.h)-I(Gpr.l))
        remainder=re*((1+mt).square()/ev+mu.square()/gv)+rg*(nt.square()/ev+(1+nu).square()/gv)
        evd=dvmax*mag(Epr);gvd=dvmax*mag(Gpr)
        Ehi=ev+evd;Ghi=gv+gvd
        d0=evd+Ehi*(2*mt+mt.square())+Ghi*nt.square()
        d1=Ehi*(1+mt)*mu+Ghi*nt*(1+nu)
        d2=gvd+Ehi*mu.square()+Ghi*(2*nu+nu.square())
        cone=max(float(q) for q in M.score((d0,d1,d2),(ev,gv)).ravel())
        assert cone<.5
        high=max(high,float(np.max(((I(nodal)/den+remainder)/(1-I(cone))).h)))
    return high

def main(o):
    with np.load(o.field) as f:co=f['c'];ks=f['ks'];sp=int(f['spans']);assert str(f['target'])=='R395-original-angular-mean-and-original-inner-marks' and str(f['physics'])==M.E.expected
    with np.load(o.chart) as f:z=f['map'];cut=Q(float(f['cut']));assert str(f['field'])==hashlib.sha256(co.tobytes()).hexdigest() and str(f['target'])=='R395-original-angular-mean-and-original-inner-marks'
    id=dict(field=X.digest(o.field),chart=X.digest(o.chart),seed=X.digest(o.seed),arc=o.arc,source=X.digest(__file__),native=X.digest(N.__file__),arc_source=X.digest(Arc.__file__))
    assert id['seed']==M.E.expected and np.array_equal(ks,np.arange(1,len(ks)+1)) and o.angles%6==0
    old=json.loads(o.prior.read_text()) if o.prior else None
    root=S.F.Bound()
    if old:
        assert old['identity']==id and old['threshold']==o.goal
        rows=[(Q(a),Q(b)) for a,b in old['unresolved']]
        assert Q(old['paid'])+sum((b-a for a,b in rows),Q(0))==1-cut
        rows=[p for a,b in rows for p in ((a,(a+b)/2),((a+b)/2,b))]
    else:
        knots=sorted({cut,Q(1),Q(706,1000),Q(906,1000)}|{a for a,b,*_ in root.pieces if cut<a<1}|{Q(j,o.rad) for j in range(o.rad) if cut<Q(j,o.rad)<1})
        rows=list(zip(knots,knots[1:]))
    ck=np.arange(1,(z.shape[2]-1)//2+1);degree=max(2*(int(ks[-1])+1),3*int(ck[-1]))
    den=1-(M.E.PI*degree/o.angles).square()/2;assert den.l>.8
    field=B.Band(co.reshape(2,sp+1,len(ks)*2+1,3)[0],sp,ks,Arc.Arc(True,o.arc))
    angles=N.exact_nodes(o.angles,ks);views=(*angles,N.exact_nodes(o.angles,ck)[-1])
    ctx=field,[Chart(p,cut) for p in z],ks,ck,views,root,cut,den
    bad=[];payment=old['paid_upper'] if old else 0.;peak=0.
    for a,b in rows:
        value=cell(ctx,a,b);peak=max(peak,value)
        if value>=o.goal:bad.append((str(a),str(b)))
        else:payment=max(payment,value)
    paid=1-cut-sum((Q(h)-Q(l) for l,h in bad),Q(0))
    out=dict(identity=id,threshold=o.goal,source_domain='both outer halves v in [cut,1]',total_width=str(1-cut),paid=str(paid),unresolved=bad,paid_upper=payment,tested=len(rows),peak=peak,degree=degree,angles=o.angles)
    o.out.write_text(json.dumps(out)+'\n');print(json.dumps({**out,'unresolved':len(bad)}),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for arg in ('seed','field','chart','out'):p.add_argument(arg,type=Path)
    p.add_argument('--rad',type=int,default=192);p.add_argument('--angles',type=int,default=768);p.add_argument('--arc',type=int,default=32768)
    p.add_argument('--goal',type=float,default=.003975);p.add_argument('--prior',type=Path);main(p.parse_args())
