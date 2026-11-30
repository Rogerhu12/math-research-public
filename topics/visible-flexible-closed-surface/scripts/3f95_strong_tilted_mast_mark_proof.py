"""All material, radial and time cells of a marked raised-dome actuator."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import numpy as np


def load(name):
    p=Path(__file__).with_name(name+'.py')
    sp=importlib.util.spec_from_file_location(name,p)
    mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod)
    return mod


C=load('3f95_strong_tilted_center_gram')
M=load('3f95_strong_tilted_mast_proof')
# Both independent imports resolve their own interval type. Use the correlated type everywhere.
M.I=C.I;M.G=C.G;M.P=C.P;M.QI=C.G.rat
I=C.I;G=C.G
for name,q in [('ELL',Q(1,2)),('E',Q(1,5)),('D',Q(1,20)),('B',Q(1,20))]:
    setattr(M,name,G.rat(q))


def radial(c,n):
    deg=len(c)-1
    ctrl=[Q(0)]*(deg+7)
    for j,v in enumerate(c):
        ctrl[j+3]=Q(float(v))*math.comb(deg,j)/math.comb(deg+6,j+3)
    center=(I(2*np.arange(n)+1)/(2*n));half=I(1)/(2*n);jets=[]
    for d in range(4):
        p=list(map(G.rat,ctrl))
        while len(p)>1:p=[(1-center)*a+center*b for a,b in zip(p,p[1:])]
        jets.append(p[0])
        ctrl=[(len(ctrl)-1)*(b-a) for a,b in zip(ctrl,ctrl[1:])]
    bound=G.rat(max(map(abs,ctrl)));cover=[None]*4
    for order in reversed(range(4)):
        cover[order]=C.widen(jets[order],half*bound)
        bound=C.absmax(cover[order])
    return cover,jets


def speed(x,jet):
    v=x.v if jet else x
    c=I(np.clip(v.l,0,1),np.clip(v.h,0,1))
    s,ss=M.smooth_derivatives(c)
    if jet:
        ds=-M.B*ss/M.ELL
        return C.Jet(-M.B*s/M.ELL,ds*x.x,ds*x.u)
    return -M.B*s/M.ELL


def evaluate(x,ab,hb,trig,jet):
    def atom(a):
        v,dx,du,dxx,dxu,duu=a
        return (C.Jet(v,dx,du),C.Jet(dx,dxx,dxu),C.Jet(du,dxu,duu)) if jet else (v,dx,du)
    A,ax,au=atom(ab);H,hx,hu=atom(hb)
    c,s=trig
    if jet:
        x=C.Jet(x,1);c,s=C.Jet(c,0,-s),C.Jet(s,0,c)
    darg=A # 2*ELL=1
    if jet:
        exp=M.exponential(darg.v)
        scale=C.Jet(exp,exp*darg.x,exp*darg.u)
        c2=c*(2*H).trig(True)-s*(2*H).trig(False)
    else:
        scale=M.exponential(darg)
        c2=c*C.P.periodic(2*H,True)-s*C.P.periodic(2*H)
    metric=1+speed(x+A,jet).square()*(1-c2)/2
    g=1+speed(x,jet).square()/2
    p=1+ax;k=au;q=2*hx;l=1+2*hu # u physical, differentiation table uses v=2u
    E=(scale*(metric*p.square()+q.square())-g)/g
    F=scale*(metric*p*k+q*l)/g.sqrt()
    GG=scale*(metric*k.square()+l.square())-1
    return (E,F,GG),(p,p*l-q*k)


def main(data,n,m):
    deg,mode=data['degree'],data['modes']
    coeff=np.asarray(data['coefficients']).reshape(2,deg+1,mode)
    a=[radial(z,n) for z in coeff[0].T]
    h=[radial(z,n) for z in coeff[1].T]
    # Even angle v=2u, 0<=v<=pi. All physical positions and times are covered by reflection/conjugacy.
    trig=[(C.exact_trig_table(m,k,True),C.exact_trig_table(m,k,False)) for k in range(mode+1)]
    hx=I(1)/(2*n);hu=G.PI/(2*m)
    lo=hi=0.;det=rad=10.;point=None
    for k0 in range(0,n,12):
        ix=np.arange(k0,min(k0+12,n));whole=(I(ix,ix+1)/n)[:,None];mid=(I(2*ix+1)/(2*n))[:,None]
        out=[]
        for j,x in enumerate((whole,mid)):
            # A contains the same positive frequencies as H, but its coefficients multiply cos.
            aa=[]
            for k,entry in enumerate(a,1):
                cv,sv=trig[k][1][j],trig[k][0][j]
                v,dx,dxx=[z[ix,None] for z in entry[j][:3]]
                aa.append((v*cv,dx*cv,-k*v*sv,dxx*cv,-k*dx*sv,-k*k*v*cv))
            ab=[sum(col,I(0)) for col in zip(*aa)]
            hb=C.angular_sum(h,trig,ix,True,j)
            out.append(evaluate(x,ab,hb,(trig[1][1][j],trig[1][0][j]),j==0))
        full,dd=out[0];center,_=out[1]
        det=min(det,float(np.min(dd[1].v.l)));rad=min(rad,float(np.min(dd[0].v.l)))
        boxes=[C.widen(v,hx*C.absmax(d.x)+hu*C.absmax(d.u)) for v,d in zip(center,full)]
        for j,(e,f,g) in enumerate((boxes,center)):
            peak=(C.P.absolute(e+g)+((e-g).square()+4*f.square()).sqrt())/2
            if j==0:hi=max(hi,float(np.max(peak.h)))
            elif (lower:=float(np.max(peak.l)))>lo:
                lo=lower;u,v=np.unravel_index(np.argmax(peak.l),peak.l.shape);point=[int(ix[u]),int(v)]
    assert min(det,rad)>0
    return dict(radial=n,angular=m,full_upper=hi,actual_lower=lo,point=point,jacobian_lower=det,native_radial_derivative_lower=rad)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('field',type=Path);ap.add_argument('--radial',type=int,default=512);ap.add_argument('--angle',type=int,default=256)
    o=ap.parse_args()
    r=main(json.loads(o.field.read_text()),o.radial,o.angle)
    print(json.dumps(dict(field=hashlib.sha256(o.field.read_bytes()).hexdigest(),source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),**r),sort_keys=True))
