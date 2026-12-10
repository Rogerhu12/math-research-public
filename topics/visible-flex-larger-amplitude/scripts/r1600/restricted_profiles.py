"""Exact finite e initial worlds with D4 material metric on a zero-K waist.
All numbers printed for diameter, support, curvature or degree here are
sampled diagnostics. The finite identity of first forms follows algebraically.
"""
from pathlib import Path
import os,json
import numpy as np
from scipy.integrate import solve_ivp


def scalar(x,k,B):
    t=np.tanh(x);u=1-t*t
    logcosh=np.logaddexp(x,-x)-np.log(2.)
    f=logcosh.copy() if np.ndim(logcosh) else logcosh
    # A separate physical mother has f' a convex combination of odd
    # powers; coefficients may have either sign when strict monotonicity holds.
    c,d=k
    coeff=np.array([1+c+d,-c-2*d,d])
    powers=(3,5,7)
    f1=0*t;f2=0*t;f3=0*t
    f=0*t
    for coeff_i,a in zip(coeff,powers):
        base=logcosh
        for j in range(1,(a+1)//2):base=base-t**(2*j)/(2*j)
        f+=coeff_i*base
        f1+=coeff_i*t**a
        f2+=coeff_i*a*t**(a-1)*u
        f3+=coeff_i*a*((a-1)*t**(a-2)*u*u-2*t**a*u)
    v=-2*B*f1;vp=-2*B*f2;vpp=-2*B*f3
    Q=B*f2/2-B*B*f1*f1
    Qp=B*f3/2-2*B*B*f1*f2
    return np.exp(-2*B*f),v,vp,vpp,Q,Qp


class Profile:
    def __init__(self,k,B):
        self.k,self.B=k,B
        def rhs(x,y):
            a=scalar(x,k,B)[4]
            return y[1],-a*y[0],1/y[0]**2
        self.end=24/B
        self.ode=solve_ivp(rhs,(0,self.end),[1,0,0],dense_output=True,method="DOP853",
                           atol=1.2e-13,rtol=2e-12)
        if not self.ode.success:raise ValueError(self.ode.message)
    def fields(self,x,L):
        k,B=self.k,self.B
        g,gp,I=self.ode.sol(x);r=1/g;u=gp/g
        h,v,vp,vpp,Q,Qp=scalar(x,k,B)
        up=-Q-u*u;upp=-Qp-2*u*up
        rp=-u*r;rpp=r*(u*u-up)
        a=r*h;ap=a*(v-u);app=a*((v-u)**2+vp-up)
        s=u-v/4;sp=up-vp/4;spp=upp-vpp/4
        b=h*s/L;bp=h*(v*s+sp)/L;bpp=h*((v*v+vp)*s+2*v*sp+spp)/L
        z=L*I;zp=L*r*r;zpp=-2*u*zp
        return r,rp,rpp,a,ap,app,b,bp,bpp,z,zp,zpp


def geometry(y,q,e):
    r,rp,rpp,a,ap,app,b,bp,bpp,z,zp,zpp=[v[:,None] for v in y]
    C=np.cos(2*q);S=np.sin(2*q)
    w=C-.5j*S
    H=r+e*a*w;H1=rp+e*ap*w;H11=rpp+e*app*w
    H2=1j*r-1.5*e*a*S;H22=-r-3*e*a*C-1.5j*e*a*S
    H12=1j*rp-1.5*e*ap*S
    Z=z+e*b*C;Z1=zp+e*bp*C;Z11=zpp+e*bpp*C
    Z2=-2*e*b*S;Z22=-4*e*b*C;Z12=-2*e*bp*S
    # Predicted outward normal is X_q cross X_x in this orientation.
    Nh=1j*(Z2*H1-Z1*H2)
    Nz=np.imag(np.conj(H2)*H1)
    area=np.sqrt(abs(Nh)**2+Nz*Nz)
    Nh=Nh/area;Nz=Nz/area
    dot=lambda h,z:np.real(np.conj(Nh)*h)+Nz*z
    support=dot(H,Z);D=2*np.max(np.hypot(abs(H),Z))
    E=abs(H1)**2+Z1*Z1;F=np.real(np.conj(H1)*H2)+Z1*Z2;G=abs(H2)**2+Z2*Z2
    l,m,n=dot(H11,Z11),dot(H12,Z12),dot(H22,Z22)
    half=(G*l-2*F*m+E*n)/(2*area**2);gauss=(l*n-m*m)/area**2
    curv=abs(half)+np.sqrt(np.maximum(0,half**2-gauss))
    # A weighted dilation gives a sufficient normal-offset support test on
    # the same world and is evaluated separately from principal curvature.
    xx=np.real(np.conj(Nh)*H);zz=Nz*Z;aa=abs(Nh)**2;bb=Nz*Nz
    betas=np.array([.12,.18,.25,.35,.5,.68,.84,1.,1.25,1.6,2.2,3.2,5.,8.])
    weighted=np.array([np.min((xx+t*zz)/(aa+t*bb)) for t in betas])
    ib=np.argmax(weighted)
    actual=2*e*np.max(np.sqrt(a[:,0]**2+b[:,0]**2))
    return D,float(weighted[ib]),float(np.max(curv)),float(actual),float(betas[ib])


from scipy.optimize import minimize
from scipy.stats import qmc


def admissible(c,d):
    T=np.linspace(0,1,101)
    u=1-T*T
    return np.min(3*(1+c*u+d*u*u)-2*T*T*(c+2*d*u))>.03


class Scan:
    def __init__(self):
        self.cache={};self.rows=[]
    def run(self,par,fine=False):
        c,d,B,scale,e=map(float,par)
        if not(-.95<c<1.49 and -.75<d<1.4 and .35<B<3.6 and .16<scale<1.75 and .18<e<.3331 and admissible(c,d)):
            return dict(score=-1.)
        key=c,d,B
        if key not in self.cache:
            if len(self.cache)>24:self.cache.clear()
            self.cache[key]=Profile((c,d),B)
        x=np.unique(np.r_[np.linspace(0,5,321 if fine else 65),
                np.linspace(5,16/B if B<3 else 8,181 if fine else 35)])
        L=B*scale
        y=self.cache[key].fields(x,L)
        D,p,C,m,beta=geometry(y,np.linspace(0,np.pi/2,121 if fine else 25),e)
        score=min(m/D-.2,p/D-.1,1/(D*C)-.1)
        row=dict(c=c,d=d,B=B,L=L,scale=scale,e=e,D=float(D),weighted_p=p,C=C,
                 reflected_mark=m,beta=beta,mat_ratio=m/D,
                 curvature_ratio=1/(D*C),support_ratio=p/D,score=score)
        if not fine:self.rows.append(row)
        return row


def main():
    tag=int(os.environ["SCIENCE_INPUT"])
    sc=Scan()
    words=qmc.LatinHypercube(3,seed=683221+tag).random(64)
    for a,b,h in words:
        c=-.8+2.13*a
        d=-.5+1.5*b
        B=(.45+1.10*h) if tag==1 else (1.1+2.1*h)
        for scale in (.18,.23,.30,.37,.45,.55,.7,.9):
            for e in (.24,.285,.31,.324,.332):
                sc.run((c,d,B,scale,e))
    seeds=sorted(sc.rows,key=lambda v:-v["score"])
    selected=[]
    for row in seeds:
        if all(abs(row["B"]-v["B"])+abs(row["c"]-v["c"])>.2 for v in selected):
            selected.append(row)
        if len(selected)==5:break
    for row in selected:
        v=[row[i] for i in ("c","d","B","scale","e")]
        def fun(p):return -sc.run(p)["score"]
        minimize(fun,v,method="Nelder-Mead",options=dict(maxfev=270,xatol=.002,fatol=6e-5))
    best=sorted(sc.rows,key=lambda v:-v["score"])[:14]
    audited=[sc.run([row[i] for i in ("c","d","B","scale","e")],True) for row in best]
    final=max(audited,key=lambda v:v["score"])
    out=dict(tag=tag,samples=len(sc.rows),initial=selected,final=final,audit=audited,rows=sc.rows)
    print("COMPATIBLE_FOUR_MARK_D4",tag,len(sc.rows),final,flush=True)
    Path("compatible.json").write_text(json.dumps(out,allow_nan=False)+"\n")


if __name__=="__main__":main()
