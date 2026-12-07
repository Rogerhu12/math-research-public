"""Complete material density transport coefficients outside both R540 shell supports."""
import importlib.util
import json
import math
import sys
from pathlib import Path
import numpy as np

def load_old():
    path=Path(__file__).with_name("2026-12-07-e68bc6c3-amplitude-negative-band-density-jets.py")
    spec=importlib.util.spec_from_file_location("density_angles",path)
    md=importlib.util.module_from_spec(spec);spec.loader.exec_module(md);return md
old=load_old()
B=old.Ball
def upper(v):
    return float(np.nextafter(np.max(v.c+v.r),np.inf))
def mag(v):
    return float(np.nextafter(np.max(v.mag()),np.inf))
def below(v):
    return float(np.nextafter(np.min(v.c-v.r),-np.inf))
def bp(v):return B.endpoints(*v)
def fee(v,n):return v+B(0.,n*(1+1.e-13)+1.e-19)
class Jet:
    def __init__(self,v,t=0.,x=0.):
        self.v,self.t,self.x=[z if isinstance(z,B) else B(z) for z in (v,t,x)]
    def __neg__(self):return Jet(-self.v,-self.t,-self.x)
    def __add__(a,b):
        if not isinstance(b,Jet):b=Jet(b)
        return Jet(a.v+b.v,a.t+b.t,a.x+b.x)
    __radd__=__add__
    def __sub__(a,b):return a+-b
    def __rsub__(a,b):return -a+b
    def __mul__(a,b):
        if not isinstance(b,Jet):b=Jet(b)
        return Jet(a.v*b.v,a.t*b.v+a.v*b.t,a.x*b.v+a.v*b.x)
    __rmul__=__mul__
    def recip(a):
        i=a.v.recip();return Jet(i,-a.t*i*i,-a.x*i*i)
    def sqrt(a):
        i=a.v.sqrt();return Jet(i,a.t/(2*i),a.x/(2*i))
    def __truediv__(a,b):return a*(b if isinstance(b,Jet) else Jet(b)).recip()
    def __rtruediv__(a,b):return a.recip()*b
    def d(a,s):return a.t+s*a.x

def angular_tables(n,e):
    tr,c,s=old.fourier_table(n,e); a=B(.43); j=3*(1+a*a+2*a*c)/(1-a*a); jy=-6*a*s/(1-a*a);jyy=-6*a*c/(1-a*a)
    k=np.arange(e)
    def angles(co,d):
        y=[old.dot_matrix(co*B(k**l),tr[l%2])*(1 if l%4 in (0,3) else -1) for l in range(d+1)]
        v=[y[0]]
        if d>0:v.append(j*y[1])
        if d>1:v.append(j*j*y[2]+j*jy*y[1])
        if d>2:v.append(j*j*j*y[3]+3*j*j*jy*y[2]+j*(jy*jy+j*jyy)*y[1])
        return v
    return angles
def jerk(Z,i,l,r):
    _,_,h,cf=Z.data(i)
    x=(B.endpoints(l,r)-B(Z.times[i]))/h
    out=old.poly([v*j for j,v in enumerate(cf) if j],x)/h
    if 5.05<=l and r<=6.:
        width=B(6)-5.05;t=(B.endpoints(l,r)-5.05)/width
        for c,coef in [(Z.ca,[0,0,0,1,-3,3,-1]),(Z.cb,[0,0,0,-1,5,-9,7,-2])]:
            out=out+c*old.poly([B(j*v) for j,v in enumerate(coef) if j],t)/width
    return out

def observe(Z,rows,n):
    an=angular_tables(n,Z.jets.shape[1]);out=[];end=4.692
    ell=2.74
    for row in rows:
        l,r,i=row['l'],row['r'],row['i']
        if end!=l or not Z.times[i]<=l<r<=Z.times[i+1]:raise ArithmeticError('field clock')
        end=r
        vv,pp,qq=old.field(Z,i,l,r);vv=an(vv,3);pp=an(pp,2);qq=an(qq,1)
        jr=an(jerk(Z,i,l,r),0)[0]
        # Total fields differ from the balanced reference only by the R536
        # finite physical polynomials on this entire fixed interior.
        bv=[2.85e-12,3.54e-11,3.07e-9,.000141]
        V,P,Q=[ [fee(t,bv[k]*21**j) for j,t in enumerate(c)] for k,c in enumerate([vv,pp,qq])]
        v=Jet(V[0],P[0],V[1]); p=Jet(P[0],Q[0],P[1]); a=Jet(V[1],P[1],V[2])
        aa=Jet(V[2],P[2],V[3]);pa=Jet(P[1],Q[1],P[2]);qv=Jet(Q[0],fee(jr,bv[3]),Q[1])
        w0,u0,k0,kt=[bp(row[x]) for x in ('w','u','q','qp')]
        w=Jet(w0,w0*u0);u=Jet(u0,k0);k=Jet(k0,kt);z=k.sqrt();w2=w*w
        W=2*v-(p*p+a*a)/w2;W.v=old.clip(W.v,.63,4.42428)
        C=1-(aa+u*p)/w2;C.v=old.clip(C.v,.387,7.54)
        M=(pa-u*a)/w2;X=(qv-u*p)/w2-1
        F=k*W/w2-X*C-M*M;F.v=old.clip(F.v,-.000000021,.000000021)
        F.x=old.clip(F.x,-.00006,.00006)
        Qd=w*C/W.sqrt(); speed=z/Qd; c0=M/C
        g=-u+2*p*(k-w2*F/W)/(w2*C)
        d=2*z*(a-c0*p)/(w*W.sqrt())
        h=-u*X/C-p*F/(W*C)
        c=[c0-speed,c0,c0+speed];sig=[-1,0,1]
        hmax=mag(h.v);ht=mag(h.x/Qd.v)
        ca=kt/(4*k0)
        block=np.zeros((3,3));base=np.zeros((3,3));ll=np.zeros((3,3));rr=np.zeros((3,3));rrtheta=np.zeros((3,3))
        # Report the nonradial primitive and its material derivatives.
        # The separate signed curvature observer supplies all radial variation.
        for i in range(3):
            for j in range(3):
                if i==j:
                    if i==1:block[i,j]=mag(h.v+ca+.5*g.v)
                    continue
                n0,n1=sig[i],sig[j]
                if n1==0:b=(2*z-3*w2*F/(W*z))/(2*ell*C)
                elif n0==0:b=ell*z
                else:b=(-g-n0*d)*.5
                s=b/((n0-n1)*z) if n0!=0 else Jet(ell/(-n1))
                block[i,j]=mag(b.v-ca) if n0*n1<0 else mag(b.v)
                base[i,j]=mag(s.v)
                ll[i,j]=mag(s.d(c[i].v)+h.v*s.v)
                rr[i,j]=mag(s.d(c[j].v)+h.v*s.v)
                rrtheta[i,j]=mag(s.v*(z.v*abs(n0-n1)))
        vals=lambda a:a.tolist()
        # Signed symmetric part of B in the exact common Q density.
        matr=[[None]*3 for _ in range(3)]
        for i,n0 in enumerate(sig):
            for j,n1 in enumerate(sig):
                if n0==n1:bb=(ca+.5*g.v+h.v) if n0==0 else B(0.)
                elif n1==0:bb=(2*z.v-3*w0*w0*F.v/(W.v*z.v))/(2*ell*C.v)
                elif n0==0:bb=ell*z.v
                else:bb=-ca+(-g.v-n0*d.v)*.5
                matr[i][j]=bb
        rates=[]
        for i in range(3):
            rate=matr[i][i]-.5*h.v
            for j in range(3):
                if j==i:continue
                ksym=(matr[i][j]+matr[j][i])*.5
                rate=rate+B(abs(ksym.c),ksym.r)
            rates.append(upper(rate))
        out.append(dict(l=l,r=r,b=vals(block),s=vals(base),dl=vals(ll),dr=vals(rr),sp=vals(rrtheta),h=hmax,hAngle=ht,rate=max(0.,*rates)))
    if end!=6.21:raise ArithmeticError('incomplete interior')
    return out
if __name__=='__main__':
    z=Path(sys.argv[1]); rows=json.loads(Path(sys.argv[2]).read_text())
    data=observe(old.Scalar(z/'meta.json',z/'jets.bin'),rows,int(sys.argv[4]) if len(sys.argv)>4 else 256)
    Path(sys.argv[3]).write_text(json.dumps(data,separators=(',',':')))
    print('Three-speed angular cells complete',len(rows))
