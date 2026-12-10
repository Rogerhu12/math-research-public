"""A complete positive radial continuation at the genuine chiral parabolic boundary."""
import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np
from flint import arb,ctx
from scipy.integrate import quad,solve_ivp
from scipy.optimize import brentq
from scipy.special import expit

ctx.prec=192
Q=lambda a,b:arb(a)/b
U=lambda x:math.nextafter(float(arb(x).upper()),math.inf)
D=lambda x:math.nextafter(float(arb(x).lower()),-math.inf)
def full(a,b):return arb((a+b)/2,((b-a)/2).upper())
def flat(x):
    if x<=0:return 0.
    if x>=1:return 1.
    return expit(1/(1-x)-1/x)

def flat_arb(x):
    if x<=0:return arb(0)
    if x>=1:return arb(1)
    return 1/(1+(1/x-1/(1-x)).exp())

def certificate(k_num=13,k_den=5,correlated=False):
    # All admitted true J, p, and the cylinder height have the previous bounds.
    pi=arb.pi();pmax=Q(135,1000);h=Q(3,100);k=Q(k_num,k_den);rc=1/k
    j0=full(arb(1),Q(1019,1000));p=full(arb(0),pmax)
    if correlated:
        # d >= .996*.7*(1-exp(-125l)); J>=1. For l>.04 use the pointwise
        # minimum at .04 and integrate twice; use the exact first integral for p.
        ell=Q(141,500);a0=Q(996,1000)**2*Q(49,100)
        p_lower=a0*(ell-2*(1-(-125*ell).exp())/125+(1-(-250*ell).exp())/250)
        j_lower=1+a0*(1-(-5*arb(1)).exp())**2*(ell-Q(1,25))**2/2
        assert p_lower>Q(13,100) and j_lower>Q(1013,1000)
        p=full(Q(13,100),pmax);j0=full(Q(1013,1000),Q(1019,1000))
    l=Q(141,500)+Q(1,625000);z0=full(Q(1,40)+l*(1-pmax*pmax).sqrt(),Q(1,40)+l)
    t0=p.acos();ts=full(arb(0),k*h)
    # theta'=positive and <=2.6. The unmodified continuation has K<=.494*.03
    # and J<=1.025; its meridional curvature is below .016 before the cutoff.
    t=full(t0.lower(),(t0+ts).upper())
    t1=t
    if correlated:
        t1=full((t0+k*h/2).lower(),(t0+k*h/2+Q(16,1000)*h/2).upper())
        t=full(t0.lower(),t1.upper())
    j1=j0+h*t.cos();z1=z0+h*t.sin();a=Q(139,50);b=Q(72,25)
    Cx=(a.sin()-t1.sin());Cy=t1.cos()-a.cos();Gx=arb(0);Gy=arb(0)
    for i in range(256):
        x=full(Q(i,256),Q(i+1,256));theta=a+(b-a)*x
        s=full(flat_arb(Q(i,256)),flat_arb(Q(i+1,256)))
        dt=(b-a)/256
        Cx+=(1-s)*theta.cos()*dt;Cy+=(1-s)*theta.sin()*dt
        Gx+=s*theta.cos()*dt;Gy+=s*theta.sin()*dt
    Gx-=b.sin();Gy+=1+b.cos()
    rp=-(j1+rc*Cx)/Gx
    assert rp>rc
    top=z1+rc*Cy+rp*Gy
    jmax=j0.upper()+h*pmax+rc*(1-t1.sin().lower())
    diam=2*(jmax*jmax+top.upper()**2).sqrt()
    # Inner support on the waist, negative portion, starter, and three positive sectors.
    seed=j0.lower()*(1-pmax*pmax).sqrt()-z0.upper()*pmax
    starter=j1.lower()*t.sin().lower()-z1.upper()*pmax
    endA=Q(19,10);endB=Q(12,5)
    ja=j1.lower()+rc*(endA.sin()-1);za=z1.upper()+rc*(pmax-endA.cos())
    support1=ja*t.sin().lower().min(endA.sin())-pmax*za
    jb=j1.lower()+rc*(endB.sin()-1);support2=jb*endB.sin()
    zb=z1.lower()+rc*(t1.cos().lower()-endB.cos())
    support3=-zb*endB.cos()
    support=arb(1).min(seed).min(starter).min(support1).min(support2).min(support3)
    rho=Q(71,250)
    if correlated:
        rad2=(j1.upper()**2+z1.upper()**2).max(j0.upper()**2+z0.upper()**2)
        # First sector may include inlet-angle uncertainty. It only enlarges the hull.
        for i in range(512):
            v=full(Q(i,512),Q(i+1,512))
            az=t1.lower()+(a-t1.lower())*v
            jj=j1+rc*(az.sin()-t1.sin());zz=z1+rc*(t1.cos()-az.cos())
            rad2=rad2.max((jj*jj+zz*zz).upper())
        jj=j1+rc*(a.sin()-t1.sin());zz=z1+rc*(t1.cos()-a.cos())
        for i in range(256):
            v=full(Q(i,256),Q(i+1,256));az=a+(b-a)*v
            s=full(flat_arb(Q(i,256)),flat_arb(Q(i+1,256)));R=rc+(rp-rc)*s
            jstep=R*az.cos()*(b-a)/256;zstep=R*az.sin()*(b-a)/256
            rad2=rad2.max((jj.upper()**2+(zz+zstep).upper()**2).upper())
            jj+=jstep;zz+=zstep
        for i in range(512):
            v=full(Q(i,512),Q(i+1,512));az=b+(pi-b)*v
            jj=rp*az.sin();zz=top-rp*(1+az.cos())
            rad2=rad2.max((jj*jj+zz*zz).upper())
        diam=2*rad2.sqrt()
    length=h+rc*((a+b)/2-t1)+rp*(pi-(a+b)/2)
    assert diam<Q(284,100) and support>rho and rho*k<1
    return dict(length=[D(length),U(length)],D=U(diam),r=.284,ordinary_support=D(support),meridional_kmax=U(k),
                pole_radius=[D(rp),U(rp)],top=[D(top),U(top)],maxJ=U(jmax),
                inlet_J=[D(j0),U(j0)],inlet_p=[D(p),U(p)],sectors=[D(x) for x in (seed,starter,support1,support2,support3)])


def solve(fun,end,y):
    return solve_ivp(fun,(0.,end),y,method="DOP853",atol=3e-15,rtol=3e-14,dense_output=True).sol


class Reference:
    def __init__(self,kmer=2.6):
        self.L=.282;self.width=1/625000.;self.A=2.78;self.B=2.88;self.h=.03;self.rc=1/kmer
        d=lambda ell:.7*(-np.expm1(-125*ell))
        def radial(y,K):return np.array([y[1],-K*y[0],np.sqrt(1-y[1]**2)])
        sc=solve(lambda l,y:radial(y,-d(l)**2),self.L,[1.,0.,.025])
        def taper(s):
            v=flat(2*(s-.25))
            return -d(self.L+self.width*s)**2*((1-v)+self.width*v*(1-s))
        core=solve(lambda s,y:self.width*radial(y,taper(s)),1.,sc(self.L))
        self.inlet=core(1.);J,p,Z=self.inlet
        self.native=solve(lambda l,y:[y[1],-(d(self.L+self.width+l)**2*l)*y[0]],self.h,[J,p])
        def launch_k(l):
            v=flat((l-.006)/.018);j,pp=self.native(l)
            return (1-v)*d(self.L+self.width+l)**2*l*j/np.sqrt(1-pp*pp)+kmer*v
        self.k0=launch_k
        self.first=solve(lambda l,y:[launch_k(l),np.cos(y[0]),np.sin(y[0]),-1/y[1]],self.h,[np.arccos(p),J,Z,0.])
        t,j,z,ll=self.first(self.h);self.t=t
        def mix(q):return flat((q-self.A)/(self.B-self.A))
        cx=np.sin(self.A)-np.sin(t)+quad(lambda a:(1-mix(a))*np.cos(a),self.A,self.B,epsabs=1e-14)[0]
        gx=-np.sin(self.B)+quad(lambda a:mix(a)*np.cos(a),self.A,self.B,epsabs=1e-14)[0]
        self.rp=-(j+self.rc*cx)/gx;self.R=lambda a:self.rc+(self.rp-self.rc)*mix(a)
        def cont(s,y):
            a=t+s;R=self.R(a)
            return [R*np.cos(a),R*np.sin(a),-R/y[0],R]
        self.rot=solve(cont,self.B-t,[j,z,ll,self.h])
        self.rb,self.zb,logb,self.Lb=self.rot(self.B-t)
        self.u1=np.exp(ll);self.ub=np.exp(logb);self.scale=self.ub*np.tan(self.B/2)
        self.top=self.zb+self.rp*(1+np.cos(self.B))
        self.length=self.Lb+self.rp*(np.pi-self.B)
        assert abs(self.rb-self.rp*np.sin(self.B))<1e-11

    def values(self,rho):
        vals=[]
        for r in np.array(rho).ravel():
            if r<=self.ub:
                t=r/self.scale;cos=(t*t-1)/(t*t+1);sin=2*t/(1+t*t)
                J=self.rp*sin;Z=self.zb+self.rp*(np.cos(self.B)-cos);k=1/self.rp
                conform=2*self.rp/(self.scale*(1+t*t))
            elif r<=self.u1:
                q=brentq(lambda q:self.rot(q)[2]-np.log(r),0,self.B-self.t,xtol=8e-16)
                J,Z,_,_=self.rot(q);a=self.t+q;cos=np.cos(a);sin=np.sin(a);k=1/self.R(a);conform=J/r
            else:
                q=0. if r==1 else brentq(lambda q:self.first(q)[3]-np.log(r),0,self.h,xtol=8e-16)
                a,J,Z,_=self.first(q);cos=np.cos(a);sin=np.sin(a);k=self.k0(q);conform=J/r
            ka=sin/J if r else 1/self.rp
            h=J*sin-Z*cos;lam=-(1+cos)/r if r else 0.
            vals.append([J,Z,cos,sin,k,ka,conform,lam,h,.5*(J*J+Z*Z),-J*cos-Z*sin])
        return np.asarray(vals).T


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    f=next(Path(sys.argv[2]).rglob("actual-chiral-parabolic-port-for-the-positive-disk.npz"))
    sha=hashlib.sha256(f.read_bytes()).hexdigest();port=np.load(f);v=Reference();proof=certificate()
    err=max(abs(v.inlet[:2]-port["terminal_radial"]));assert err<2e-12
    rho=np.linspace(0,1,513);a=v.values(rho)
    report=dict(proof=proof,port_member=sha,inlet=v.inlet.tolist(),same_metric_join_error=float(err),
                actual_pole_radius=float(v.rp),meridian_length=float(v.length),actual_top=float(v.top),
                dirichlet_range=[float(q) for q in (port["squared_distance_dirichlet"].min(),port["squared_distance_dirichlet"].max())],
                neumann_range=[float(q) for q in (port["squared_distance_neumann"].min(),port["squared_distance_neumann"].max())])
    np.savez_compressed(out/"closed-positive-radial-reference-and-true-chiral-port-data.npz",
                        rho=rho,reference=a,u=port["u"],boundary_value=port["squared_distance_dirichlet"],
                        boundary_inward=port["squared_distance_neumann"],parent=sha)
    print(json.dumps(report),flush=True)
    (out/"continuous-closed-reference-and-complete-port.json").write_text(json.dumps(report,indent=2))


if __name__=="__main__":main()
