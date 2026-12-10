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
    for i in range(1,k+1):f=f-t**(2*i)/(2*i)
    a=2*k+1
    f1=t**a;f2=a*t**(a-1)*u
    f3=a*((a-1)*t**(a-2)*u*u-2*t**a*u)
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
    return D,float(np.min(support)),float(np.max(curv)),(E,F,G)


def main():
    k=int(os.environ["SCIENCE_INPUT"])
    q=np.linspace(0,np.pi/2,49)
    rows=[]
    for B in (.16,.20,.25,.32,.40,.50,.65,.8):
        geom=Profile(k,B)
        x=np.unique(np.r_[np.linspace(0,6,121),np.linspace(6,15/B,101)])
        for scale in (.34,.46,.58,.70,.82,.95,1.10,1.28,1.50):
            L=B*scale
            y=geom.fields(x,L)
            for e in (.23,.27,.31,.35,.39,.43,.47,.51,.55):
                D,p,C,G=geometry(y,q,e)
                score=min(2*e/D-.2,p/D-.1,1/(D*C)-.1)
                rows.append(dict(k=k,B=B,L=L,e=e,D=D,p=p,C=C,mat=2*e/D,
                                support=p/D,curvature_radius=1/(C*D),score=score))
    best=max(rows,key=lambda row:row["score"])
    geometry_only=max(rows,key=lambda row:min(row["support"],row["curvature_radius"])
                      if row["mat"]>=.2 else -10)
    rank=sorted(rows,key=lambda z:z["score"],reverse=True)[:12]
    audited=[]
    for row in rank:
        B,L,e=row["B"],row["L"],row["e"]
        pp=Profile(k,B)
        v=pp.fields(np.unique(np.r_[np.linspace(0,7,481),np.linspace(7,20/B,301)]),L)
        D,p,C,G=geometry(v,np.linspace(0,np.pi/2,161),e)
        audited.append(dict(**row,fineD=D,finep=p,fineC=C,fineM=2*e/D,
                fineR=min(p/D,1/(D*C)),fine_score=min(2*e/D-.2,p/D-.1,1/(D*C)-.1)))
    final=max(audited,key=lambda z:z["fine_score"])
    print("EXACT_D4_START",k,len(rows),best,geometry_only,final,flush=True)
    Path("d4.json").write_text(json.dumps(dict(k=k,rows=rows,audit=audited,selected=final),
                              allow_nan=False)+"\n")

if __name__=="__main__":main()
