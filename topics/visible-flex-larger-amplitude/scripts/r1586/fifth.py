"""Physical polar Fourier recursion through order five on changed saddle profiles."""
import json,os
from pathlib import Path

import numpy as np
from scipy.integrate import simpson
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from cap import ivp,BE,ease

class Profile:
    def __init__(self,u,eta,beta,n):
        self.u=u;self.eta=eta;self.beta=beta
        J0=((np.tanh(u)+np.sqrt(3)*np.tan(np.sqrt(3)*u))/2)**2
        def transfer(J,n):
            bounds=[0.,BE,BE+eta,BE+u,BE+u+eta]
            Y=np.array([1.,0.,1.,0.]);data=[]
            for j,(lo,hi) in enumerate(zip(bounds,bounds[1:])):
                def Q(t):
                    v=(t-lo)/(hi-lo)
                    if j==0:return 0*v
                    if j==1:return ease(v)
                    if j==2:return 1+beta*np.sin(np.pi*v)**2*(2*v-1)
                    return 1-(1+J)*ease(v)
                def derivative(t,y):return [y[1],Q(t)*y[0],y[3],-3*Q(t)*y[2]]
                D=ivp(derivative,(lo,hi),Y);Y=D(hi)
                if n:
                    x=np.linspace(lo,hi,n+1);data.append((x,*D(x),Q(x)))
            return Y,data
        def bc(J):
            (r,rp,a,ap),_=transfer(J,0)
            return ap/a-rp/r+2*np.sqrt(J)
        self.J=brentq(bc,.16*J0,4.5*J0,xtol=4e-13)
        (r,rp,a,ap),self.inner=transfer(self.J,n)
        self.x=-rp/(r*np.sqrt(self.J))
        if not -1<self.x<0:raise ValueError("ellipsoid positive exit")
        self.H=1/(np.sqrt(self.J)*(1-self.x**2))
        self.R=r/np.sqrt(1-self.x**2);self.C=BE+u+eta-self.H*self.x
        self.a=a

class Site:
    def __init__(self,z,r,rp,az,ap,q,aux=None):
        self.z=z;self.r=r;self.rp=rp;self.q=q;self.aux=aux
        self.fields={1:{2:self.jets(2,az,ap,-az/2,-ap/2,(-r*ap-3*rp*az)/4,-rp*ap)}}
    def jets(self,j,a,ap,b,bp,f,fp):
        return np.stack([a,ap,b,bp,f,fp],axis=1)
    def source(self,order,nang,jlist):
        angle=2*np.pi*np.arange(nang)/nang
        def field(components):
            sh=(self.r.size,nang,3)
            z=np.zeros(sh);q=np.zeros(sh);zq=np.zeros(sh)
            for j,v in components.items():
                a,ap,b,bp,f,fp=(v[:,i,None] for i in range(6))
                co=np.cos(j*angle);si=np.sin(j*angle)
                z[:,:,0]+=ap*co;z[:,:,1]+=bp*si;z[:,:,2]+=fp*co
                q[:,:,0]-=(j*a+b)*si;q[:,:,1]+=(a+j*b)*co;q[:,:,2]-=j*f*si
                zq[:,:,0]-=(j*ap+bp)*si;zq[:,:,1]+=(ap+j*bp)*co;zq[:,:,2]-=j*fp*si
            return z,q,zq
        layers=[None]+[field(self.fields[i]) for i in range(1,order)]
        P=np.zeros(layers[1][0].shape[:2]);Q=P.copy();Qz=P.copy();B=P.copy()
        for i in range(1,order):
            z,q,zq=layers[i];Z,F,_=layers[order-i]
            P-=.5*np.sum(z*Z,axis=-1);Q-=.5*np.sum(q*F,axis=-1)
            Qz-=np.sum(zq*F,axis=-1);B-=np.sum(z*F,axis=-1)
        self.sources={}
        for j in jlist:
            co=np.cos(j*angle)*(2 if j else 1);si=2*np.sin(j*angle)
            p,q,qz=(np.mean(t*co,axis=1) for t in (P,Q,Qz))
            e=qz-2*self.rp*q/self.r-j*np.mean(B*si,axis=1)
            self.sources[j]=(p,q,qz,e)
        self.fields[order]={}
    def setfield(self,n,j,a,flow):
        p,q,qp,e=self.sources[j];r=self.r;rp=self.rp
        if not j:
            a=q/r;ap=(qp-rp*a)/r
            b=np.zeros_like(a);f=b;bp=b
        else:
            ap=flow+e/r;b=(q/r-a)/j
            bp=((qp-rp*q/r)/r-ap)/j
            f=(-r*flow-(j*j-1)*rp*a)/(j*j)
        fp=p-rp*ap
        self.fields[n][j]=self.jets(j,a,ap,b,bp,f,fp)

class Axis:
    def __init__(self,m,k,n,cut):
        self.k=k;self.m=m
        self.I=[Site(z/k,r,k*rp,a,k*ap,k*k*q) for z,r,rp,a,ap,q in m.inner]
        xi=np.linspace(np.arctanh(m.x),cut,5*n+1);xx=np.tanh(xi);sn=1/np.cosh(xi)
        H=m.H/k;c=m.C/k;R=m.R
        r=R*sn;z=c+H*xx;dz=H*sn**2
        rp=-R*xx/(H*sn);a=m.a*r/r[0]*np.exp(-2*(xi-xi[0]))
        ap=a*(-xx-2)/dz
        self.O=Site(z,r,rp,a,ap,None,(xi,dz,H,R))
        self.locations=self.I+[self.O]
        t=np.clip(c*H/(R*R-H*H),m.x,1.) if R>H else 1.
        dist=max(np.hypot(R*np.sqrt(1-t*t),c+H*t),c+H,np.hypot(r[0],z[0]))
        curv=max(R/H**2,H/R**2,1/R)
        for i in self.I:
            dist=max(dist,max(np.hypot(i.r,i.z)))
            curv=max(curv,max(abs(i.q*i.r)/(1+i.rp**2)**1.5),max(1/(i.r*np.sqrt(1+i.rp**2))))
        self.D=2*dist;self.C=curv
    def solve(self,order,j,measure):
        for_i=[];old=np.array([0.,0.,1.,0.])
        if not j:
            if not measure:
                for i in self.locations:i.setfield(order,0,None,None)
            return 0.,0.
        for i in self.I:
            p,q,qp,e=i.sources[j]
            g=CubicSpline(i.z,e/i.r)
            h=CubicSpline(i.z,-j*j*p/i.r+e*i.rp/i.r**2)
            pot=CubicSpline(i.z,-(j*j-1)*i.q)
            def rhs(x,Y):return [Y[1]+g(x),pot(x)*Y[0]+h(x),Y[3],pot(x)*Y[2]]
            sol=ivp(rhs,(i.z[0],i.z[-1]),old)(i.z);old=sol[:,-1]
            for_i.append(sol)
        o=self.O;xi,dz,H,R=o.aux;p,q,qp,e=o.sources[j]
        ep=H*e/R**2;g=j*ep-j*j*H*dz*p/R**2
        sx=CubicSpline(xi,g)
        T=ivp(lambda x,y:j*y+sx(x),(xi[-1],xi[0]),[0.])(xi)[0]
        co=j/dz[0]-o.rp[0]/o.r[0]
        value=old[1]+co*old[0]-o.r[0]*T[0]/dz[0]
        denom=old[3]+co*old[2]
        if measure:return float(value),float(denom)
        if j==2:alpha=0.
        else:
            if abs(denom)<1e-7:raise ValueError("complementary resonance")
            alpha=-value/denom
        for i,sol in zip(self.I,for_i):
            i.setfield(order,j,sol[0]+alpha*sol[2],sol[1]+alpha*sol[3])
        start=(old[0]+alpha*old[2])/o.r[0]
        ff=CubicSpline(xi,ep+T)
        y=ivp(lambda x,y:-j*y+ff(x),(xi[0],xi[-1]),[start])(xi)[0]
        o.setfield(order,j,o.r*y,o.rp*y+o.r*(T-j*y)/dz)
        return float(value),float(denom)

def through(m,k,n,cut,last):
    a=Axis(m,k,n,cut);rows={};nang=32
    for order in range(2,last+1):
        js=list(range((order%2)*2,2*order+1,4))
        for i in a.locations:i.source(order,nang,js)
        out={}
        for j in js:
            meas=(order==last and last%2 and j==2)
            v,d=a.solve(order,j,meas)
            out[j]=[v,d]
            if meas:break
        rows[order]=out
    return dict(C=a.C,D=a.D,CD=a.C*a.D,matches=rows)

def main():
    beta=float(os.environ["SCIENCE_INPUT"]);eta=.018
    records=[]
    for u in (.415,.435,.455,.475):
        entry=dict(beta=beta,eta=eta,u=u,levels=[]);records.append(entry)
        for n,cut in ((90,4.5),(170,5.6)):
            try:
                m=Profile(u,eta,beta,n)
                def k3(k):return through(m,k,n,cut,3)["matches"][3][2][0]
                lo,hi=1.35,2.05;vlow,vhigh=k3(lo),k3(hi)
                if vlow*vhigh>=0:
                    row=dict(cubicBracket=[lo,hi,vlow,vhigh],guard="no sign bracket on this input")
                else:
                    k=brentq(k3,lo,hi,xtol=3e-9)
                    z=through(m,k,n,cut,5)
                    row=dict(k=k,cubicBracket=[lo,hi,vlow,vhigh],physical=[m.J,m.H,m.R,m.C,m.x],
                             **z)
                    print("POLAR_FIFTH",beta,u,n,k,z["D"],z["CD"],
                          z["matches"][3][2],z["matches"][5][2][0],flush=True)
            except (ValueError,ZeroDivisionError,np.linalg.LinAlgError) as error:
                row=dict(guard=str(error))
            entry["levels"].append(row)
            print("POLAR_SCALAR_RETURN",beta,u,n,row.get("guard","full"),flush=True)
            Path("fifth.json").write_text(json.dumps(records,allow_nan=False)+"\n")
if __name__=="__main__":main()
