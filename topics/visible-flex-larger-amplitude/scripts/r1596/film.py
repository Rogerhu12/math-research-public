"""Finite mirror movies with a single angularly invariant metric, including all
intermediate latitudes and clocks. The initial-state averaged meridian energy
is the single physical longitudinal row. Its material argument is fixed.
"""
import json, os
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from scipy.integrate import cumulative_trapezoid, trapezoid
from tangent import Frame, Geometry, B, L, A


class AdaptedFrame(Frame):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        x,r,logrt,xt,_,_=self.base
        u=-logrt/xt
        f=np.cosh(x)**(-2*B)
        T=np.tanh(x)
        fp=-2*B*T*f
        u1=B*B-A/np.cosh(x)**2-u*u
        y=4*u+2*B*T
        yp=4*u1+2*B/np.cosh(x)**2
        beta=-f*y/(2*L*r)
        betat=-(f*u*y+fp*y+f*yp)*xt/(2*L*r)
        add=np.array([[1.5*f,1.5*fp*xt],[beta,betat]])
        labels=self.labels+[("W",2,-1),("B",2,-1)]
        order=sorted(range(len(labels)),key=lambda i:("WBZ".index(labels[i][0]),i))
        self.labels=[labels[i] for i in order]
        self.rad=np.concatenate((self.rad,add),axis=0)[order]
        waves=np.array([np.sin(m*self.q) for _,m,_ in self.labels])
        self.tensors=self.rad[:,:,:,None]*waves[:,None,None,:]
        self.iw=np.array([k for k,l in enumerate(self.labels) if l[0]=="W"])
        self.ib=np.array([k for k,l in enumerate(self.labels) if l[0]=="B"])
        self.iz=np.array([k for k,l in enumerate(self.labels) if l[0]=="Z"])


def transfer(row,labels):
    mapping=dict(zip(map(tuple,row["labels"]),row["coeff"]))
    return np.array([mapping.get(l,0.) for l in labels])


class Film:
    def __init__(self,frame,times,mark0,mark1,frozen=None):
        self.f=frame
        self.times=np.asarray(times)
        self.K=len(frame.labels)
        self.lo,self.hi=mark0,mark1
        self.frozen=frozen
        if frozen is not None:
            n,h,labels,seed,alpha=frozen
            match=AdaptedFrame(frame.geo,n,h,frame.nt,frame.nq,
                               hold=bool(frame.theta[1]<np.pi/(4*frame.nt)-1e-12))
            if list(map(tuple,labels))!=match.labels:
                raise ValueError("frozen meridian label identity")
            z=match.states(np.array(seed),np.array(alpha))
            self.meridian=z["E"].mean(axis=1)[1:]
        self.last=None

    def unpack(self,v,t):
        n=self.K
        alpha=v[2*n:] if self.frozen is None else np.array(self.frozen[-1])
        return v[:n]+t*v[n:2*n],alpha

    def direction(self,j,t):
        n=self.K
        J=j[:,:n]
        if self.frozen is None:
            return np.column_stack((J,t*J,j[:,n:]))
        return np.column_stack((J,t*J))

    def apply(self,v,want_jac=False):
        f=self.f
        N=f.nt*f.nq
        vals=[]
        mats=[]
        for t in self.times:
            b,a=self.unpack(v,t)
            mark=self.lo+t*(self.hi-self.lo)
            if want_jac:
                J=self.direction(f.jac(b,a,free=self.frozen is None),t)
                mats.append(J)
            else:
                vals.append(f.residual(b,a,mark))
        if want_jac:
            if self.frozen is None:
                shift=mats[0][:N].reshape(f.nt,f.nq,-1).mean(axis=1)
                for j in mats:
                    j[:N]-=np.broadcast_to(shift[:,None,:],(f.nt,f.nq,len(v))).reshape(N,-1)
            return np.vstack(mats)
        e=self.meridian if self.frozen is not None else vals[0][:N].reshape(f.nt,f.nq).mean(axis=1)
        for z in vals:z[:N]-=np.repeat(e,f.nq)
        return np.concatenate(vals)

    def audit(self,v):
        f=self.f
        if self.frozen is None:
            b,a=self.unpack(v,0.)
            mer=f.states(b,a)["E"].mean(axis=1)
        else:
            n,h,labels,seed,alpha=self.frozen
            exact=AdaptedFrame(f.geo,n,h,f.nt,f.nq,hold=True)
            mer=exact.states(np.array(seed),np.array(alpha))["E"].mean(axis=1)
        rows=[]
        for t in self.times:
            b,a=self.unpack(v,t)
            s=f.states(b,a)
            denom=1+mer
            if np.min(denom)<=1e-5:raise ValueError("nonpositive physical longitudinal metric")
            E=(s["E"]-mer[:,None])/denom[:,None]
            C=s["C"]/np.sqrt(denom)[:,None]
            g=[float(np.max(abs(k))) for k in (E,C,s["G"])]
            z=cumulative_trapezoid(s["zt"],f.theta,initial=0)
            xy=s["r"][:,None]*s["Ph"]
            zz=z[:,None]+s["cz"][:,None]+s["r"][:,None]*s["Pz"]
            D=2*np.max(np.hypot(abs(xy),zz))
            # Twice the oriented top-half volume integral. At both mirror
            # faces the normal and position transform by the same reflection.
            aq=s["r"][:,None]*s["Th"]
            hq=s["r"][:,None]*s["Tz"]
            nz=np.imag(np.conj(s["Rh"])*aq)
            nh=1j*(s["Rz"]*aq-hq*s["Rh"])
            density=(np.real(np.conj(xy)*nh)+zz*nz).mean(axis=1)
            volume=4*np.pi/3*trapezoid(density,f.theta)
            rows.append(dict(t=float(t),gram=g,mark=float(s["mark"]),
                             diameter_sample=float(D),volume_sample=float(volume)))
        return rows


def main():
    parent=json.loads(Path("parent/tangent.json").read_text())
    base=parent["stages"][-1]
    tag=os.environ["SCIENCE_INPUT"]
    # Full fixed macroscopic interval. Its lower endpoint already tests
    # the material phase mark at the intrinsic quarter-turn.
    lo,hi=(.83,.93) if tag=="broad" else (.83,.855)
    geo=Geometry()
    result=dict(interval=[lo,hi],stages=[])
    carry=None
    frozen=None
    for n,h,nt,nq,clocks,freeze in ((5,3,19,48,3,False),(7,4,27,64,4,False),
                                     (8,5,33,80,5,True)):
        frame=AdaptedFrame(geo,n,h,nt,nq)
        hold=AdaptedFrame(geo,n,h,2*nt+1,2*nq,hold=True)
        grid=np.linspace(0,1,clocks)
        check=np.linspace(0,1,13)
        fit=Film(frame,grid,lo,hi,frozen if freeze else None)
        inspect=Film(hold,check,lo,hi,frozen if freeze else None)
        if carry is None:
            b=transfer(base[-2],frame.labels)
            end=transfer(base[-1],frame.labels)
            d=(hi-lo)/.1*(end-b)
            alpha=base[-2]["alpha"]
        else:
            b=transfer(carry,frame.labels)
            d=transfer({**carry,"coeff":carry["delta"]},frame.labels)
            alpha=carry["alpha"]
        initial=np.r_[b,d] if freeze else np.r_[b,d,alpha]
        limit=np.r_[np.full(len(b),4.),np.full(len(d),2.)]
        if not freeze:limit=np.r_[limit,np.full(3,.15)]
        initial=np.clip(initial,-limit+1e-8,limit-1e-8)
        if carry is None:
            direction=np.random.default_rng(59236).normal(size=len(initial))
            direction/=np.linalg.norm(direction)
            dx=3e-6
            analytic=fit.apply(initial,True)@direction
            diff=(fit.apply(initial+dx*direction)-fit.apply(initial-dx*direction))/(2*dx)
            err=float(np.max(abs(analytic-diff))/(1+np.max(abs(analytic))))
            print("PHYSICAL_JAC_TEST",err,flush=True)
            if err>3e-6:raise RuntimeError(("physical derivative",err))
        sol=least_squares(fit.apply,initial,jac=lambda v:fit.apply(v,True),
                          max_nfev=75 if not freeze else 60,bounds=(-limit,limit),
                          x_scale="jac",xtol=3e-10,ftol=1e-10,gtol=2e-12)
        b,a=fit.unpack(sol.x,0.)
        delta=sol.x[len(b):2*len(b)]
        rows=inspect.audit(sol.x)
        carry=dict(labels=frame.labels,coeff=b.tolist(),delta=delta.tolist(),alpha=a.tolist())
        result["stages"].append(dict(n=n,h=h,freeze=freeze,nfev=sol.nfev,
             status=sol.status,clock_rows=rows,**carry))
        print("TRUE_SHARED_FILM",tag,n,h,freeze,sol.nfev,
              np.max([r["gram"] for r in rows],axis=0).tolist(),
              rows[0]["mark"],rows[-1]["mark"],rows[0]["diameter_sample"],
              rows[0]["volume_sample"],rows[-1]["volume_sample"],flush=True)
        Path("film.json").write_text(json.dumps(result,allow_nan=False)+"\n")
        if not freeze:frozen=(n,h,frame.labels,b.tolist(),a.tolist())


if __name__=="__main__":
    main()
