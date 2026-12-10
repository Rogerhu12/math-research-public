"""Closed periodic unit-tangent latitudes on a controlled ordinary-pole sphere.
The transverse metric is an identity of the continuum parameterization.
The two remaining rows and finite waist mark are fitted and independently checked.
"""
import json
from pathlib import Path
import numpy as np
from numpy.polynomial.chebyshev import chebvander, chebder, chebval
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.optimize import least_squares


B, L = .4, .32
A = B*B+B/2
supports = ((0.,1.5),(1.1,3.4),(3.,5.))
targets = (.02,.15,.40,.65,.83,.93)


def smoothword(x, a, b):
    u = np.clip((x-a)/(b-a),0,1)
    v = 4*u*(1-u)
    return v**5, 20*v**4*(1-2*u)/(b-a)


class Geometry:
    def __init__(self):
        def rhs(x,y):
            return y[1],(B*B-A/np.cosh(x)**2)*y[0]
        self.solution=solve_ivp(rhs,(0,65),(1.,0.),method="DOP853",
                                rtol=3e-13,atol=5e-15,dense_output=True)
        if not self.solution.success:
            raise RuntimeError(self.solution.message)

    def samples(self,theta):
        c=np.cos(theta)
        x=np.arcsinh(np.tan(theta))/B
        g,d=self.solution.sol(x)
        features=[smoothword(x,*bounds) for bounds in supports]
        chi=np.array([v for v,_ in features]).T
        prime=np.array([v for _,v in features]).T
        return x,1/g,-d/g/(B*c),1/(B*c),chi,prime

    @staticmethod
    def evaluate(base,design):
        x,r0,logrt,xt,chi,prime=base
        r=r0*np.exp(-chi@design)
        rt=r*(logrt-xt*(prime@design))
        zt=L*r*r*xt
        return r,rt,zt


def primitive(field):
    nq=field.shape[-1]
    mult=np.fft.fftfreq(nq)*nq
    divisor=np.ones(nq,dtype=complex)
    divisor[1:]=1/(1j*mult[1:])
    divisor[0]=0
    return np.fft.ifft(np.fft.fft(field,axis=-1)*divisor,axis=-1)


def basis(theta,n,h):
    c,s=np.cos(theta),np.sin(theta)
    y=2*s*s-1
    poly=chebvander(y,n-1)
    dp=np.column_stack([chebval(y,chebder(v)) for v in np.eye(n)])*(4*s*c)[:,None]
    rows=[]
    labels=[]
    for kind in ("W","B","Z"):
        ms=(0,) if kind=="Z" else range(2,2*h+1,2)
        for m in ms:
            if kind=="W":
                weight=c**m
                dweight=-m*s*c**(m-1)
            else:
                p=max(m-1,0)
                weight=s*c**p
                dweight=c**(p+1)-(p*s*s*c**(p-1) if p else 0)
            for i in range(n):
                labels.append((kind,m,i))
                rows.append((weight*poly[:,i],dweight*poly[:,i]+weight*dp[:,i]))
    return labels,np.array(rows)


class Frame:
    def __init__(self,geo,n,h,nt,nq,hold=False,geometry=False):
        if nq%4:
            raise ValueError("axis samples need nq divisible by four")
        # The first row is the actual mirror waist. Remaining rows are independent
        # held or fitting latitude samples. Pole regularity follows from the weights.
        self.theta=np.r_[0.,(np.arange(nt)+(.317 if hold else .5))/nt*np.pi/2]
        self.q=2*np.pi*np.arange(nq)/nq
        self.geo=geo
        self.base=geo.samples(self.theta)
        self.labels,rad=basis(self.theta,n,h)
        self.rad=rad
        self.n,self.h=n,h
        self.nt,self.nq=nt,nq
        self.iw=np.array([k for k,lab in enumerate(self.labels) if lab[0]=="W"])
        self.ib=np.array([k for k,lab in enumerate(self.labels) if lab[0]=="B"])
        self.iz=np.array([k for k,lab in enumerate(self.labels) if lab[0]=="Z"])
        angles=np.array([np.sin(lab[1]*self.q) for lab in self.labels])
        self.tensors=rad[:,:,:,None]*angles[:,None,None,:]
        self.scale_target=2*np.sqrt(nt*nq)
        self.identity=np.exp(1j*self.q)
        self.geometry=geometry

    def first(self):
        x,r,_,_,_,_=self.base
        _,rt,zt=self.geo.evaluate(self.base,np.zeros(3))
        f=np.cosh(x)**(-2*B)
        a=r*f
        at=rt*f-2*r*f*np.tanh(x)/np.cos(self.theta)
        v=-(r*at+3*rt*a)/(4*zt)
        result=np.zeros(len(self.labels))
        for kind,vec in (("W",1.5*f),("B",-2*v/r)):
            ix=[i for i,l in enumerate(self.labels) if l[:2]==(kind,2)]
            result[ix]=np.linalg.lstsq(self.rad[ix,0].T,vec,rcond=5e-14)[0]
        return result/2

    def states(self,b,design):
        r,rt,zt=self.geo.evaluate(self.base,design)
        make=lambda i:np.einsum("k,kutq->utq",b[i],self.tensors[i],optimize=True)
        W,Wt=make(self.iw)
        beta,bt=make(self.ib)
        cz=self.rad[self.iz,0].T@b[self.iz]
        czt=self.rad[self.iz,1].T@b[self.iz]
        M=1j*self.identity*np.exp(1j*W)
        co,si=np.cos(beta),np.sin(beta)
        Th,Tz=M*co,si
        Tht,Tzt=M*(1j*Wt*co-bt*si),co*bt
        Ph,Pz=primitive(Th),primitive(Tz).real
        Rh=rt[:,None]*Ph+r[:,None]*primitive(Tht)
        Rz=zt[:,None]+czt[:,None]+rt[:,None]*Pz+r[:,None]*primitive(Tzt).real
        E0=rt*rt+zt*zt
        E=(abs(Rh)**2+Rz**2)/E0[:,None]-1
        C=(np.real(np.conj(Rh)*Th)+Rz*Tz)/np.sqrt(E0)[:,None]
        G=abs(Th)**2+Tz*Tz-1
        mark=r[0]*(Ph[0,0].real-Ph[0,self.nq//4].imag)
        return locals()

    def residual(self,b,design,mark):
        z=self.states(b,design)
        return np.r_[z["E"][1:].ravel(),z["C"][1:].ravel(),
                     self.scale_target*(z["mark"]-mark)]

    def jac(self,b,design,free=True):
        s=self.states(b,design)
        r,rt=s["r"][:,None],s["rt"][:,None]
        den=s["E0"][:,None]
        co,si,M,Th,Tz,Wt,bt=(s[k] for k in ("co","si","M","Th","Tz","Wt","bt"))
        Rh,Rz=s["Rh"],s["Rz"]
        columns=[]
        for kind,ix in (("W",self.iw),("B",self.ib),("Z",self.iz)):
            for first in range(0,len(ix),10):
                i=ix[first:first+10]
                f,ft=self.tensors[i,0],self.tensors[i,1]
                if kind=="W":
                    dh=1j*Th*f
                    dz=np.zeros_like(f)
                    dht=1j*s["Tht"]*f+1j*Th*ft
                    dzt=dz
                elif kind=="B":
                    dh=-M*si*f
                    dz=co*f
                    dht=-M*((1j*Wt*si+bt*co)*f+si*ft)
                    dzt=co*ft-si*bt*f
                else:
                    dh=np.zeros_like(f,dtype=complex)
                    dz=np.zeros_like(f)
                    dht=dh
                    dzt=dz
                dph=primitive(dh)
                ds=rt*dph+r*primitive(dht)
                dv=rt*primitive(dz).real+r*primitive(dzt).real
                if kind=="Z":
                    dv+=self.rad[i,1,:,None]
                E=2*(np.real(np.conj(Rh)*ds)+Rz*dv)/den
                C=(np.real(np.conj(ds)*Th+np.conj(Rh)*dh)+dv*Tz+Rz*dz)/np.sqrt(den)
                m=(dph[:,0,0].real-dph[:,0,self.nq//4].imag)*r[0,0]
                columns.extend(np.column_stack((E[:,1:].reshape(len(i),-1),
                    C[:,1:].reshape(len(i),-1),self.scale_target*m)))
        J=np.asarray(columns).T
        if free:
            eps=4e-6
            for e in np.eye(3)*eps:
                d=(self.residual(b,design+e,0)-self.residual(b,design-e,0))/(2*eps)
                J=np.column_stack((J,d))
        return J

    def audit(self,b,design):
        s=self.states(b,design)
        z=cumulative_trapezoid(s["zt"],self.theta,initial=0)
        radius=abs(s["r"][:,None]*s["Ph"])
        height=z[:,None]+s["cz"][:,None]+s["r"][:,None]*s["Pz"]
        baseD=2*np.max(np.hypot(s["r"],z))
        D=2*np.max(np.hypot(radius,height))
        return dict(gram=[float(np.max(abs(s[k]))) for k in ("E","C","G")],
                    mark=float(s["mark"]),diam_sample=D,base_diam_sample=baseD,
                    phase_lower_sample_ratio=abs(s["mark"])/D,closure=float(max(
                    abs(s["Th"].mean(axis=1)).max(),abs(s["Tz"].mean(axis=1)).max())))


def run():
    geo=Geometry()
    result=dict(B=B,L=L,supports=supports,targets=targets,stages=[])
    past=None
    for n,h,nt,nq,free in ((4,2,17,48,True),(6,3,25,72,True),(8,4,35,96,False)):
        fit=Frame(geo,n,h,nt,nq)
        hold=Frame(geo,n,h,2*nt+1,2*nq,True)
        first=fit.first()
        states=[]
        b=np.zeros(len(first))
        alpha=np.zeros(3)
        prev=0.
        for j,target in enumerate(targets):
            if past is None:
                b=b+(target-prev)*first
            else:
                row=past[j]
                old=dict(zip(map(tuple,row["labels"]),row["coeff"]))
                b=np.array([old.get(l,0.) for l in fit.labels])
                alpha=np.array(row["alpha"])
            init=np.r_[b,alpha] if free else b
            def unpack(v):
                return (v[:-3],v[-3:]) if free else (v,alpha)
            def fun(v):return fit.residual(*unpack(v),target)
            def jac(v):return fit.jac(*unpack(v),free=free)
            lim=np.r_[np.full(len(b),4.),[.15,.15,.15]] if free else np.full(len(b),4.)
            v0=np.clip(init,-lim+1e-8,lim-1e-8)
            check=dtest=None
            if j==0:
                rng=np.random.default_rng(11083)
                d=rng.normal(size=len(v0));d/=np.linalg.norm(d)
                e=2e-6
                vj=jac(v0)@d
                vf=(fun(v0+e*d)-fun(v0-e*d))/(2*e)
                dtest=float(np.max(abs(vj-vf))/(1+np.max(abs(vj))))
                if dtest>2e-6:
                    raise RuntimeError(("analytic Jacobian",dtest))
            sol=least_squares(fun,v0,jac=jac,bounds=(-lim,lim),x_scale="jac",
                max_nfev=70 if free else 55,xtol=3e-11,ftol=3e-11,gtol=1e-12)
            b,alpha=unpack(sol.x)
            check=hold.audit(b,alpha)
            row=dict(target=target,labels=fit.labels,coeff=b.tolist(),alpha=alpha.tolist(),
                     nfev=sol.nfev,status=sol.status,jac_test=dtest,**check)
            states.append(row)
            print("UNIT_TANGENT",n,h,free,target,alpha.tolist(),check,flush=True)
            Path("tangent.json").write_text(json.dumps({**result,"partial":states},allow_nan=False)+"\n")
            prev=target
        result["stages"].append(states)
        past=states
    Path("tangent.json").write_text(json.dumps(result,allow_nan=False)+"\n")


if __name__=="__main__":
    run()
