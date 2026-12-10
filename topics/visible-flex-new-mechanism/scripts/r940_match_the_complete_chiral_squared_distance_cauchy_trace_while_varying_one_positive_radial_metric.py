"""Couple a regular positive disk and its radial metric with the entire scalar Cauchy jet locked."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import solve
import r940_solve_the_registered_squared_distance_dirichlet_equation_on_the_new_full_positive_chiral_disk as prior
from r940_close_the_actual_chiral_parabolic_radial_metric_with_a_positive_rotational_disk_and_certify_its_reference_tube import Reference
PI=np.pi

def spline(r,interior,degree,omit):
    knots=np.r_[np.zeros(degree+1),interior,np.ones(degree+1)]
    n=len(knots)-degree-1
    S=BSpline(knots,np.eye(n)[:,:n-omit],degree)
    return S(r*r),S(r*r,1),S(r*r,2)

class Disk:
    def __init__(self,ref,port,grid,cfg,offset,shift=0.):
        nr,nu=grid;i=np.arange(nr)
        r=(1-np.cos(PI*(i+.4+shift)/(nr-.6+shift)))/2;r[-1]=1.
        u=(np.arange(nu)+offset)*2*PI/nu;self.r=r
        J,Z,p,s,k,l,c,lp,H,f0,bg=ref.values(r)
        self.c=c[:,None];self.lp=lp[:,None];self.K=(k*l)[:,None]
        self.base=np.zeros((6,nr,nu));self.base[0]=f0[:,None];self.base[1]=(c*bg)[:,None]
        self.base[3]=(c*c*(1-H*k)+lp*c*bg)[:,None]
        six=port["terminal_six"];X,V,VV=six[:,0],six[:,1],six[:,3]
        val=.5*np.sum(X*X,axis=1);fl=np.sum(X*V,axis=1);fll=np.sum(V*V+X*VV,axis=1)
        jet=np.stack((val-self.base[0,-1,0],-c[-1]*fl-self.base[1,-1,0],
                      c[-1]**2*fll-lp[-1]*c[-1]*fl-self.base[3,-1,0]))
        co=np.fft.rfft(jet,axis=1)/len(X);self.loaded=np.zeros_like(self.base)
        def term(m,sg,P,d,dd):
            return prior.polar_term(m,sg,r,u,P,d,dd,np.cos(m*u),np.sin(m*u))
        # x=1-r^2. All three true endpoint derivatives determine a flat-to-order-two correction.
        x=1-r*r;eta=cfg["lifting_rate"];E=np.exp(-eta*x)
        for m,(A,R,RR) in enumerate(co.T):
            power=m/2+eta;B=-R/2+power*A
            C=.5*((RR-R)/4-(power*power-m/2)*A+2*power*B)
            F=A+B*x+C*x*x;Fx=B+2*C*x
            W=E*F;W1=E*(eta*F-Fx);W2=E*(eta*eta*F-2*eta*Fx+2*C)
            fac=1 if m in (0,co.shape[1]-1) else 2
            self.loaded+=fac*term(m,0,W.real,W1.real,W2.real)
            if m:self.loaded-=fac*term(m,1,W.imag,W1.imag,W2.imag)
        P,P1,P2=spline(r,cfg["squared_radius_knots"],3,3)
        fields=[];self.keys=[]
        for m in range(0,cfg["angular_order"]+1,2):
            for sg in range(2 if m else 1):
                for j in range(P.shape[1]):
                    fields.append(term(m,sg,P[:,j],P1[:,j],P2[:,j]))
                    self.keys.append((m,sg,j))
        self.X=np.moveaxis(np.array(fields),0,-1);self.nf=len(fields)
        # Four omitted endpoint rows leave lambda and its first three derivatives unchanged there.
        B,By,Byy=spline(r,cfg["metric_squared_radius_knots"],5,4)
        self.M=B;self.Mr=2*r[:,None]*By;self.Mlap=4*(By+r[:,None]**2*Byy)
        self.nh=B.shape[1];self.weight=1/(1+self.K)
        self.dr=np.diff(np.r_[0.,(r[:-1]+r[1:])/2,1.])

    def eval(self,x,tau,free,jac):
        f=self.base+tau*self.loaded+np.einsum("drup,p->dru",self.X,x[:self.nf],optimize=True)
        m=x[self.nf:];c=self.c*np.exp((self.M@m)[:,None]);lp=self.lp+(self.Mr@m)[:,None];S=c**-2
        K=S*(self.K*self.c**2-(self.Mlap@m)[:,None])
        r=self.r[:,None];F,fr,fu,frr,fru,fuu=f
        A=1-S*(frr-lp*fr);B=-S/r*(fru-(1/r+lp)*fu);C=1-S*(fuu/r**2+(1/r+lp)*fr)
        V2=fr**2+fu**2/r**2;H2=2*F-S*V2;H=np.sqrt(np.maximum(1e-8,H2))
        gap=np.maximum(1e-9,np.hypot(A-C,2*B));lo=(A+C-gap)/2;hi=(A+C+gap)/2
        R=A*C-B*B-K*H2;length=float(self.dr@c[:,0])
        spec=[(-lo,3.),(.0001-H2,3.),(.284*hi-H,2.),(F-2.84**2/8,2.),
              (np.broadcast_to(-K,F.shape),1.),(np.broadcast_to(K-.284**-2,F.shape),.6)]
        err=[(self.weight*R).ravel()];mat=[]
        if jac:
            f0,vr,vu,vrr,vru,vuu=self.X;ex=lambda a:a[:,:,None]
            dA=-ex(S)*(vrr-ex(lp)*vr);dB=-ex(S/r)*(vru-ex(1/r+lp)*vu)
            dC=-ex(S)*(vuu/ex(r*r)+ex(1/r+lp)*vr);dH=2*f0-2*ex(S)*(ex(fr)*vr+ex(fu/r**2)*vu)
            if free:
                L=self.M[:,None,:];N=self.Mr[:,None,:]
                aa=2*ex(1-A)*L+ex(S*fr)*N;bb=-2*ex(B)*L+ex(S*fu/r)*N
                cc=2*ex(1-C)*L-ex(S*fr)*N;hh=2*ex(S*V2)*L
                kk=np.broadcast_to(-2*ex(K)*L-ex(S)*self.Mlap[:,None,:],F.shape+(self.nh,))
                dA=np.concatenate((dA,aa),2);dB=np.concatenate((dB,bb),2);dC=np.concatenate((dC,cc),2)
                dH=np.concatenate((dH,hh),2);dK=np.concatenate((np.zeros_like(f0),kk),2)
                df=np.concatenate((f0,np.zeros_like(hh)),2)
            else:dK=np.zeros_like(f0);df=f0
            dR=ex(C)*dA+ex(A)*dC-2*ex(B)*dB-ex(K)*dH-ex(H2)*dK
            dg=ex((A-C)/gap)*(dA-dC)+ex(4*B/gap)*dB
            dlo=.5*(dA+dC-dg);dhi=.5*(dA+dC+dg)
            deriv=[-dlo,-dH,.284*dhi-ex(.5/H*(H2>1e-8))*dH,df,-dK,dK]
            mat.append((ex(self.weight)*dR).reshape(-1,dR.shape[-1]))
        for j,(v,w) in enumerate(spec):
            ids=v>0
            if np.any(ids):
                err.append(w*v[ids])
                if jac:mat.append(w*deriv[j][ids])
        lr=max(0.,1.515-length)
        if lr:
            err.append(np.array([lr*np.sqrt(F.size)]))
            if jac:
                load=np.zeros(dR.shape[-1])
                if free:load[self.nf:]=-(self.dr*c[:,0])@self.M
                mat.append(load[None,:]*np.sqrt(F.size))
        array=np.concatenate(err)
        neumann=np.max(abs((-fr[-1]/c[-1,0])-(-(self.base[1,-1]+tau*self.loaded[1,-1])/self.c[-1,0])))
        stats=dict(rms=float(np.sqrt(np.mean(R**2))),maximum=float(abs(R).max()),merit=float(array@array/F.size),
                   H2=float(H2.min()),shape_min=float(lo.min()),focal_max=float(np.max(.284*hi/H)),
                   K=[float(K.min()),float(K.max())],fmax=float(F.max()),length=length,neumann=float(neumann))
        return array,np.vstack(mat) if jac else None,stats

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());base=Path(sys.argv[2]);out=Path(sys.argv[3])
    out.mkdir(exist_ok=True,parents=True)
    f=next(base.rglob("actual-chiral-parabolic-port-for-the-positive-disk.npz"))
    a=next(base.rglob("long-positive-chiral-reference-and-registered-parabolic-data.npz"))
    pa=np.load(f);co=np.load(a);assert str(co["parent"])==hashlib.sha256(f.read_bytes()).hexdigest()
    ref=Reference(float(co["meridional_k"]));tr=Disk(ref,pa,cfg["work"],cfg,.271)
    val=Disk(ref,pa,cfg["check"],cfg,.729,.22);x=np.zeros(tr.nf+tr.nh);reports=[];hist=[]
    for tau,free,steps in cfg["stages"]:
        took=0
        for step in range(steps):
            E,A,s=tr.eval(x,tau,free,True)
            scale=np.maximum(np.sqrt(np.sum(A*A,axis=0)),1e-7);C=A/scale;normal=C.T@C
            normal.flat[::len(scale)+1]+=cfg["damping"]
            dx=solve(normal,-C.T@E,assume_a="pos",check_finite=False)/scale
            full=np.zeros_like(x);full[:len(dx)]=dx
            for h in range(15):
                y=x+2.**(-h)*full
                if np.max(abs(y[tr.nf:]))>.35:continue
                _,_,b=tr.eval(y,tau,free,False)
                if b["merit"]<s["merit"]*(1-1e-8*2.**(-h)):
                    x=y;took+=1;break
            else:break
        _,_,s=tr.eval(x,tau,free,False);_,_,q=val.eval(x,tau,free,False)
        z=dict(tau=tau,free_metric=free,accepted=took,work=s,check=q,metric_norm=float(np.max(abs(x[tr.nf:]))))
        print(json.dumps(z),flush=True);reports.append(z);hist.append(x.copy())
    np.savez_compressed(out/"complete-radial-metric-and-clamped-squared-distance-response.npz",
                        all_coefficients=hist,keys=np.array(tr.keys),parent=str(co["parent"]),reference_hash=hashlib.sha256(a.read_bytes()).hexdigest())
    (out/"complete-three-trace-disk-and-radial-correction.json").write_text(json.dumps(reports,indent=2))

if __name__=="__main__":main()
