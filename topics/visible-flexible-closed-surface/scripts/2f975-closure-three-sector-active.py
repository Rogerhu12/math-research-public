"""All-phase exterior tube screening with co-rotating data and independent world-sector bounds."""
import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import numpy as np


def load(name):
    p=Path(__file__).with_name(name+'.py');s=importlib.util.spec_from_file_location(name,p)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m


L=load('2f975-closure-r436-local-tube');U,F,C,T,S,I=L.U,L.F,L.C,L.T,L.S,L.I
zero=I(0);one=I(1);rat=C.rat

def mag(x):return I(np.maximum(-x.l,x.h))
def hi(x):return I(x.h)
def bounded(x):return I(np.maximum(x.l,0.),np.maximum(x.h,0.))
def imax(x,y):return I(np.maximum(x.l,y.l),np.maximum(x.h,y.h))
def reach_window(x,a,b):
    z=(x-rat(a))/rat(b-a);t=I(np.clip(z.l,0.,1.),np.clip(z.h,0.,1.))
    def value(q):return S.powi(q,3)*(10-15*q+6*q.square())
    lo=value(I(t.l)).l;high=value(I(t.h)).h
    comp=I(np.maximum(0.,S.D.down(1-high)),np.minimum(1.,S.D.up(1-lo)))
    # Clip at the exactly constant cases, including both one-sided joins.
    comp=I(np.where(z.h<=0,1.,np.where(z.l>=1,0.,comp.l)),
           np.where(z.h<=0,1.,np.where(z.l>=1,0.,comp.h)))
    active=I(np.asarray((z.h>0)&(z.l<1),dtype=float))
    k=t*(1-t);first=hi(30*k.square()/rat(b-a))*active
    second=hi(60*mag(k*(1-2*t))/rat((b-a)**2))*active
    return hi(comp),first,second


def offset_bounds(r,z):
    ar=mag(r);az=I(np.maximum(0.,np.maximum(z.l,-z.h)),np.maximum(-z.l,z.h));height=rat(S.c*S.fz)
    d=az-height+I(-1e-13,1e-13);ad=I(np.maximum(0.,np.maximum(d.l,-d.h)),np.maximum(-d.l,d.h))
    R,R1,R2=reach_window(r,Q(11,10),Q(13,10))
    H,H1,H2=reach_window(ad,Q(2,25),Q(4,25))
    g0=R*H;g1=H*R1+R*H1;g2=H*imax(R2,R1/r)+R*H2+2*R1*H1
    k=rat(Q(float(.004)));w=I(0);lam=I(0);hes=I(0);pad=rat(Q(1,10**40))
    for cosmax in [rat(Q(1)),rat(Q(1,2))]:
        # Ordered projections of three equally spaced directions. The
        # second largest is at most rho/2 and the third is nonpositive.
        t=hi(bounded(cosmax*r-rat(Q(51,100))));th=k*S.powi(t,3);v=3*k*t.square();a=6*k*t
        move=k*S.powi(t,4)/4+hi(ad)*th+pad
        gr=2*th+hi(ad)*v+pad;hh=3*v+hi(ad)*(a+v.square())+pad
        w=w+g0*move;lam=lam+g0*gr+g1*move;hes=hes+g0*hh+2*g1*gr+g2*move
    off=(R.h==0)|(H.h==0)
    return w,lam,hes,off


def parent_six(ph,side,ang,y):
    cn,sn=ang[:2];e=rat(S.eps)
    r,rv,rvv,z,zv,zvv,B,Bv,Bvv,C0,Cv,Cvv=ph
    P=(r-3*e*B*cn,e*B*sn,z+e*C0*cn)
    V=(rv-3*e*Bv*cn,e*Bv*sn,zv+e*Cv*cn);Utheta=(8*e*B*sn,r,-3*e*C0*sn)
    A=(rvv-3*e*Bvv*cn,e*Bvv*sn,zvv+e*Cvv*cn)
    M=(8*e*Bv*sn,rv,-3*e*Cv*sn);D=(24*e*B*cn-r,8*e*B*sn,-9*e*C0*cn)
    return [[a+b for a,b in zip(v,w)] for v,w in zip((P,V,Utheta,A,M,D),y)]


def classify(ph,side,ang,y,R,changed):
    X,V,A0,B,M,D=parent_six(ph,side,ang,y);rho=S.norm2(X[:2]).sqrt();ax=rat(S.axis)
    w,lam,hes,off=offset_bounds(rho,X[2])
    n=S.cross(A0,V);nn=S.norm2(n).sqrt();n=[(-1 if side else 1)*q/nn for q in n]
    E=S.norm2(V);G=S.norm2(A0);g=S.dot(V,A0);sv=S.dot(B,n);sm=S.dot(M,n);sa=S.dot(D,n)
    keff=I((((I(1)/R)*(1-lam).square()-hes)/(1+lam)).l)
    ks=[]
    for sign in [-1,1]:
        a=keff*E+sign*sv;b=keff*g+sign*sm;d=keff*G+sign*sa
        ks.extend([a.l,(a*d-b.square()).l])
    first=np.minimum.reduce(ks);nr=2*lam/(1-lam);r1=rho-w
    sup=S.dot(X,n)-ax*S.dot(X[:2],n[:2])/rho-w*(1+ax/r1)-((rho-ax).square()+X[2].square()).sqrt()*nr
    tang=mag(X[0]*n[1]-X[1]*n[0])+rho*nr+w
    order=ax*tang.square()/S.powi(r1-R,3)
    margin=np.minimum.reduce([first,sup.l-R.h-1e-10,2-order.h,r1.l-R.h-1e-10,X[0].l-w.h-.8625000001])
    passed=margin>0
    if not changed:passed=passed|off
    return bool(np.all(passed)),float(np.min(margin)),int(np.count_nonzero(~passed)),float(np.min(keff.l))


def ranges(a,b):
    with np.load(a) as p,np.load(b) as q:
        if [F.sha(a),F.sha(b)]!=['b4b01e5c84908174bdda341ad933756cb94ef089fbb832b723990fb7d492d1a8','f584457a436ac46902203ac8d4cb2cfdb31f4158ac65a3d151204296a3e897b6']:raise ValueError('wrong overlays')
        for k in p.files:
            if k!='c' and not np.array_equal(q[k],p[k]):raise ValueError('changed representation')
        n=int(p['spans']);mu=int(p['equator_multiplicity']);nf=2*len(p['ks'])+1
        rows=np.flatnonzero(np.any(p['c'].reshape(-1,nf,3)!=q['c'].reshape(-1,nf,3),axis=(1,2)))+3
        knots=sorted([Q(0)]*5+[Q(i,n) for i in range(n+1)]+[Q(1)]*5+[Q(1,2)]*(mu-1));combined=[]
        for i in rows:
            l,h=knots[i],knots[i+6]
            if combined and combined[-1][1]>=l:combined[-1]=(combined[-1][0],max(h,combined[-1][1]))
            else:combined.append((l,h))
        return combined


def run(o):
    T.Arc=lru_cache(maxsize=1)(T.Arc);f=F.Family(o.native,o.reference,o.overlay,o.arc);r=rat(Q('.36976'))
    su=ranges(o.original,o.overlay);eg=sorted({Q(i,o.rad) for i in range(o.rad+1)}|{S.d,f.v,Q(1,10),Q(1,4),Q(1,2),Q(3,4)})
    exact=4*f.v;paid=Q(0);hist=[];root=S.F.Bound()
    rows=[(s,fl,h,l,b) for s in [True,False] for fl in [True,False] for h in [0,1] for l,b in zip(eg,eg[1:]) if not(fl and b<=f.v)]
    ident=dict(physical='e6e2a96d50810408540daacbd823e58d59bb289fd8682ae74e873e4a4b8610a5',metric='89388d37bd663644a222282a698f848093db547cdf58abd48bba89fe4a33f178',native=F.sha(o.native),reference=F.sha(o.reference),original=F.sha(o.original),overlay=F.sha(o.overlay),source=F.sha(__file__),rad=o.rad,arc=o.arc,levels=o.angles)
    if o.out.exists():
        state=json.loads(o.out.read_text())
        if state['identity']!=ident:raise ValueError('foreign checkpoint')
        paid=Q(state['paid']);hist=state['history'];rows=[(s,fl,h,Q(l),Q(b)) for s,fl,h,l,b in state['pending']]
    for n in o.angles[len(hist):]:
        if not rows:break
        new=[];start=len(rows);worst=None
        for half in [0,1]:
            ang=[S.D.trig_table(n,k,c)*((-1)**(half*k)) for k,c in ((3,True),(3,False),(1,True),(1,False))]
            tabs=[T.angle_table(n,z.ks,half,0) for z in (f.orig,f.corr)]
            for side,flat,hh,l,b in rows:
                if hh!=half:continue
                sub=[(l,b)];ph=C.parts(root,sub,side,flat,b<=S.d);y=f.jet(sub,ph,side,flat,*tabs)
                ch=L.active(f,side,flat,l,b,su)
                good,margin,bad,keff=classify(ph,side,ang,y,r,ch)
                if good:paid+=b-l
                else:
                    if worst is None or margin<worst[0]:worst=[margin,side,flat,half,float(l),float(b),bad,keff]
                    new.extend([(side,flat,half,l,(l+b)/2),(side,flat,half,(l+b)/2,b)])
        rows=new
        if exact+paid+sum((b-l for _,_,_,l,b in rows),Q(0))!=8:raise ValueError('radial cover')
        hist.append(dict(angles=n,input=start,pending=len(rows),paid=str(paid),worst=worst))
        rec=dict(identity=ident,shoulder=str(exact),paid=str(paid),history=hist,pending=[[s,fl,h,str(l),str(b)] for s,fl,h,l,b in rows],whole=not rows)
        tmp=o.out.with_suffix('.tmp');tmp.write_text(json.dumps(rec));tmp.replace(o.out);print(json.dumps(hist[-1]),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('native','reference','original','overlay','out'):p.add_argument(k,type=Path)
    p.add_argument('--arc',type=int,default=8192);p.add_argument('--rad',type=int,default=96);p.add_argument('--angles',nargs='+',type=int,default=[96,192,384,768]);run(p.parse_args())
