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
    coeff=k
    powers=(3,5,7,9,11)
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
    axis_K=(rp*zpp-zp*rpp)*zp/(r*(rp**2+zp**2)**2)
    wrong=float(np.max(np.where(axis_K<0,gauss,-np.inf)))
    return D,float(weighted[ib]),float(np.max(curv)),float(actual),float(betas[ib]),max(0.,wrong)



from scipy.optimize import minimize
from scipy.special import comb
from numpy.polynomial import Polynomial
from functools import lru_cache
from scipy.stats import qmc


@lru_cache(2500)
def coeff(par):
    p=Polynomial([0.])
    t=Polynomial([0.,1.]);u=1-t
    for i,h in enumerate((*par,1.)):p+=h*comb(4,i)*t**i*u**(4-i)
    return tuple(p.coef)


def from_old(c,d):
    return [1+c*(1-i/4)+d*(4-i)*(3-i)/12 for i in range(4)]


class Scan:
    def __init__(self,tag):
        self.tag=tag;self.cache={};self.rows=[]
    def calc(self,x,verify=False):
        b=tuple(map(float,x[:4]));B,scale,e=map(float,x[4:])
        if min(b)<.025 or max(b)>4.8 or not(.4<B<3.0 and .21<scale<.7 and .28<e<.33332):
            return dict(score=-1.)
        K=coeff(b)
        tt=np.linspace(0,1,80)
        der=sum(v*(3+2*j)*tt**(2*j) for j,v in enumerate(K))
        if der.min()<(-.35 if self.tag==2 else .007):
            return dict(score=-1.)
        key=(b,B)
        xs=np.unique(np.r_[np.linspace(0,4.5,401 if verify else 100),
                         np.linspace(4.5,15/B,171 if verify else 44)])
        try:
            if key not in self.cache:
                if len(self.cache)>20:self.cache.clear()
                self.cache[key]=Profile(K,B)
            L=B*scale;y=self.cache[key].fields(xs,L)
            D,p,C,m,beta,wrong=geometry(y,np.linspace(0,np.pi/2,121 if verify else 29),e)
        except (ValueError,FloatingPointError):
            return dict(score=-1.)
        score=min(m/D-.2,p/D-.1,1/(D*C)-.1)-.04*min(1,wrong*D*D)
        row=dict(bern=b,B=B,scale=scale,L=L,e=e,D=float(D),p=p,C=C,mark=m,beta=beta,
                 mat=float(m/D),curv=float(1/(C*D)),sup=float(p/D),wrong=wrong,score=float(score))
        if not verify:self.rows.append(row)
        return row


def main():
    tag=int(os.environ["SCIENCE_INPUT"]);sc=Scan(tag)
    seeds=[np.array([*from_old(-.70024,.53268),.985107,.369149,.33304]),
           np.array([*from_old(1.08855,.5391),1.702828,.3541,.33304])]
    simplex=qmc.LatinHypercube(7,seed=7431+tag).random(56)
    centers=seeds[:]
    for i,s in enumerate(simplex):
        v=centers[i%2].copy()
        v[:4]*=np.exp((s[:4]-.5)*1.2)
        v[4]*=np.exp((s[4]-.5)*.5)
        v[5]*=np.exp((s[5]-.5)*.3);v[6]=.327+.006*s[6]
        sc.calc(v)
    for v in seeds:sc.calc(v)
    for row in sorted(sc.rows,key=lambda d:-d["score"]):
        v=np.array([*row["bern"],row["B"],row["scale"],row["e"]])
        if all(np.linalg.norm(w[:4]-v[:4])>.22 for w in seeds):seeds.append(v)
        if len(seeds)>=5:break
    for v in seeds:
        # The boundary value of e is a physically different zero-K onset.
        # Keep every trial below it and vary the six independent shape data.
        x=v[:-1];e=v[-1]
        delta=np.array([.12,.13,.11,.14,.055,.022])
        simplex=np.vstack((x,np.tile(x,(6,1))+np.diag(delta)))
        def objective(s):
            return -sc.calc(np.r_[s,e])["score"]
        minimize(objective,x,method="Nelder-Mead",options=dict(maxfev=520,
                 xatol=.0004,fatol=1.e-5,initial_simplex=simplex))
    best=sorted(sc.rows,key=lambda d:-d["score"])[:18]
    exact=[]
    for v in best:
        inp=[*v["bern"],v["B"],v["scale"],v["e"]]
        exact.append(sc.calc(inp,True))
    win=max(exact,key=lambda d:d["score"])
    print("SHAPED_COMPATIBLE_D4",tag,len(sc.rows),win,flush=True)
    Path("shaped.json").write_text(json.dumps(dict(all=sc.rows,held=exact),allow_nan=False)+"\n")


if __name__=="__main__":main()
