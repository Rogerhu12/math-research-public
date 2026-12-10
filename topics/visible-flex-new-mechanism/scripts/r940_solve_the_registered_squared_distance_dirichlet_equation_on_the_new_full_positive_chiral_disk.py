"""Solve the whole polar positive disk scalar equation with its measured chiral Dirichlet data."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from numpy.polynomial import Chebyshev
from scipy.linalg import lstsq
import r940_close_the_actual_chiral_parabolic_radial_metric_with_a_positive_rotational_disk_and_certify_its_reference_tube as ref


def polar_term(m,sine,r,u,P,dp,ddp,cosm,sinm):
    # r**m P(r**2) provides Cartesian regularity, including the single pole.
    R=r**m*P
    R1=(m*r**max(0,m-1)*P if m else 0.)+2*r**(m+1)*dp
    R2=(m*(m-1)*r**max(0,m-2)*P if m>=2 else 0.)+(4*m+2)*r**m*dp+4*r**(m+2)*ddp
    Y=sinm if sine else cosm;Z=m*cosm if sine else -m*sinm
    return np.stack([R[:,None]*Y,R1[:,None]*Y,R[:,None]*Z,R2[:,None]*Y,R1[:,None]*Z,-m*m*R[:,None]*Y])


class Disk:
    def __init__(self,reference,data,grid,nr,nm,offset=.0):
        n,k=grid;i=np.arange(n)
        # Include the rim in both grids, leave the regular center to the Cartesian basis.
        self.r=(1-np.cos(np.pi*(i+.5)/(n-.5)))/2
        self.r[-1]=1.
        self.u=(np.arange(k)+offset)*2*np.pi/k
        r=self.r;u=self.u
        v=reference.values(r)
        J,Z,p,sin,km,ka,C,ld,h,base,bg=v
        self.base=base
        self.bg=bg[:,None];self.h=h[:,None];self.K=(km*ka)[:,None]
        self.A0=(h*km)[:,None];self.C0=(h*ka)[:,None]
        self.values=reference.values(r)
        def convert(v):
            V,dr,du,drr,dru,duu=v;A=C[:,None];rr=r[:,None];ll=ld[:,None]
            return np.stack((V,dr/A,du/(rr*A),(drr-ll*dr)/(A*A),
                (dru-(1/rr+ll)*du)/(rr*A*A),(duu/(rr*rr)+(1/rr+ll)*dr)/(A*A)))
        def make(m,sg,P,d,dd):
            return polar_term(m,sg,r,u,P,d,dd,np.cos(m*u),np.sin(m*u))
        val=np.asarray(data["boundary_value"])-reference.values([1.])[9,0]
        spec=np.fft.rfft(val)/len(val)
        der=np.fft.rfft(np.asarray(data["boundary_inward"]))/len(val)
        def eval_fourier(c):
            return c[0].real+sum((1 if m==len(c)-1 else 2)*np.real(c[m]*np.exp(1j*m*u)) for m in range(1,len(c)))
        self.neumann=eval_fourier(der)
        self.boundary_modes=len(spec)
        zero=np.zeros(len(r));one=np.ones(len(r))
        B=make(0,0,one,zero,zero)*spec[0].real
        for m,c in enumerate(spec[1:],1):
            factor=1 if m==len(spec)-1 else 2
            if abs(c)>0:
                B+=factor*(c.real*make(m,0,one,zero,zero)-c.imag*make(m,1,one,zero,zero))
        self.B=convert(B)
        arr=[]
        # All modal corrections vanish on the rim. The measured trace is used throughout.
        t=2*r*r-1
        for m in range(0,nm+1,2):
            for sg in range(2 if m else 1):
                for j in range(nr):
                    c=Chebyshev.basis(j);P=(1-r*r)*c(t)
                    d=-c(t)+2*(1-r*r)*c.deriv()(t)
                    dd=-4*c.deriv()(t)+4*(1-r*r)*c.deriv(2)(t)
                    arr.append(convert(make(m,sg,P,d,dd)))
        self.C=np.moveaxis(np.asarray(arr),0,-1)
        self.keys=[(m,sg,j) for m in range(0,nm+1,2) for sg in range(2 if m else 1) for j in range(nr)]
        self.weight=1/(1+self.K)

    def price(self,tau,x,jac=False):
        v=tau*self.B+np.einsum('arup,p->aru',self.C,x,optimize=True)
        V,R,U,H,M,N=v
        A=self.A0-H;B=-M;C=self.C0-N
        rad=self.bg+R;H2=self.h*self.h+2*V-2*self.bg*R-R*R-U*U
        f=A*C-B*B-self.K*H2
        if jac:
            G=self.C
            j=(-C[:,:,None]*G[3]+2*B[:,:,None]*G[4]-A[:,:,None]*G[5]
                -2*self.K[:,:,None]*(G[0]-rad[:,:,None]*G[1]-U[:,:,None]*G[2]))
            return (self.weight*f).ravel(),(self.weight[:,:,None]*j).reshape(-1,len(x))
        # f_inward is minus the conformal outward radial derivative.
        true=-rad[-1]
        goal=(1-tau)*(-self.bg[-1,0])+tau*self.neumann
        pn=true-goal
        return dict(rms=float(np.sqrt(np.mean((self.weight*f)**2))),max=float(abs(f).max()),
                    H2=float(H2.min()),angular_A=float(C.min()),min_A=float((.5*(A+C-np.hypot(A-C,2*B))).min()),
                    neumann_max=float(abs(pn).max()),neumann_rms=float(np.sqrt(np.mean(pn**2))),
                    neumann_modes=(abs(np.fft.rfft(pn)/len(pn))[:11]).tolist(),
                    worst=list(map(int,np.unravel_index(abs(f).argmax(),f.shape))))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    f=next(Path(sys.argv[2]).rglob("closed-positive-radial-reference-and-true-chiral-port-data.npz"))
    data=np.load(f);reference=ref.Reference();out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    tr=Disk(reference,data,cfg["work"],*cfg["basis"],offset=.317)
    va=Disk(reference,data,cfg["independent"],*cfg["basis"],offset=.713)
    x=np.zeros(len(tr.keys));stage=[];hist=[];best=None
    for tau in cfg["loads"]:
        accepted=0
        for iteration in range(cfg["iterations"]):
            v,J=tr.price(tau,x,True);b=tr.price(tau,x)
            sc=np.maximum(1e-9,np.sqrt(np.mean(J*J,axis=0)))
            z=lstsq(J/sc[None,:],-v,cond=2e-10,lapack_driver="gelsy")[0]/sc
            if np.max(abs(z))<1e-13:break
            for k in range(10):
                alpha=.5**k;y=x+alpha*z;candidate=tr.price(tau,y)
                if candidate["rms"]<(1-1e-6*alpha)*b["rms"] and candidate["H2"]>.00001 and candidate["angular_A"]>.00001:
                    x=y;accepted+=1;break
            else:break
        rr=tr.price(tau,x);vv=va.price(tau,x)
        row=dict(load=tau,accepted=accepted,work=rr,independent=vv)
        stage.append(row);hist.append(x.copy())
        print(json.dumps(row),flush=True)
        if tau==1:best=x.copy()
    np.savez_compressed(out/"scalar-dirichlet-positive-disk-and-measured-neumann-defect.npz",
                        keys=np.array(tr.keys),coeff=np.array(hist),loads=np.array(cfg["loads"]),parent=str(data["parent"]))
    rep=dict(reference=hashlib.sha256(f.read_bytes()).hexdigest(),seed_port=str(data["parent"]),
             stages=stage,total_accepted=sum(s["accepted"] for s in stage))
    (out/"scalar-residual-positive-support-and-registered-neumann-report.json").write_text(json.dumps(rep,indent=2))


if __name__=="__main__":main()
