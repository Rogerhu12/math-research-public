"""Fit actual spatial rings to a single radial metric on one complete shoulder.

Both ends are frozen on open collars. Angular arclength is integrated afresh
from the actual tangent, and the circumference and all three metric entries
are measured on the physical output. Each starting field comes directly from
the original 38 by 36 fit in the immutable Actions artifact.
"""
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.optimize import least_squares
from coaxial_real_shoulder import Actual, dot, jet, mul
from closed_geometry import closed_diagnostic

OUT = Path("ring_native")
OUT.mkdir(exist_ok=True)
AXES = np.eye(3)
ORDER = ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
WORDS = ((1.,3.78,1.6),(1.2,3.89,1.65),(1.35,4.02,1.78),(1.48,4.,1.95))

def inner(A, B):
    return np.einsum("...i,...ip->...p", A, B, optimize=True)

def center(a):
    return a-a.mean(axis=1,keepdims=True)

def primitive(a):
    """Periodic angular primitive of a-mean(a) with value zero at phi=0."""
    coeff=np.fft.rfft(a,axis=1)
    coeff[:,0]=0
    shape=(1,-1)+(1,)*(a.ndim-2)
    coeff[:,1:]/=(1j*np.arange(1,coeff.shape[1])).reshape(shape)
    if a.shape[1]%2==0:
        coeff[:,-1]=0
    z=np.fft.irfft(coeff,n=a.shape[1],axis=1)
    return z-z[:,0:1]

def fields(s,q,radial,angular):
    win=mul(jet(s,.014,.092),jet(1-s,.014,.092)*[1,-1,1])
    x=np.polynomial.Polynomial([0.,1.])
    cols=[[] for _ in ORDER]
    keys=[]
    for j in range(radial):
        p=np.polynomial.Legendre.basis(j).convert(kind=type(x))(2*x-1)*(4*x*(1-x))**2
        amp=mul(np.column_stack([p.deriv(t)(s) for t in range(3)]),win)
        for m in range(angular+1):
            for phase in range(1+(m!=0)):
                base=m*q+phase*np.pi/2
                wave=[np.cos(base),-m*np.sin(base),-m*m*np.cos(base)]
                for axis in range(3):
                    keys.append((j,m,phase,axis))
                    for buf,(ds,dq) in zip(cols,ORDER):
                        buf.append(amp[:,ds,None,None]*wave[dq][None,:,None]*AXES[axis])
    return keys,[np.moveaxis(np.array(v),0,-1).copy() for v in cols]

def invariants(x):
    _,U,V,S,M,Q=x
    v=np.maximum(np.linalg.norm(V,axis=-1),1e-10)
    T=V/v[...,None]
    a=dot(U,T)
    W=U-a[...,None]*T
    vs=dot(T,M)
    rho=v.mean(axis=1,keepdims=True)
    rp=vs.mean(axis=1,keepdims=True)
    A=a-primitive(vs-v*rp/rho)
    E0=dot(W,W)
    kW=dot(Q,W)/v**2
    return v,T,a,W,vs,rho,rp,A,E0,kW

def geometry(x):
    _,U,V,S,M,Q=x
    eu=dot(U,U);fu=dot(U,V);gu=dot(V,V)
    cr=np.cross(U,V)
    ar=np.maximum(np.linalg.norm(cr,axis=-1),1e-11)
    N=cr/ar[...,None]
    i,j,k=(dot(N,d) for d in (S,M,Q))
    mean=(i*gu+k*eu-2*j*fu)/(2*ar**2)
    C=np.abs(mean)+np.sqrt(np.maximum(0.,mean**2-(i*k-j*j)/ar**2))
    return ar,N,C

def metric_audit(x):
    v,T,a,W,vs,rho,rp,A,EW,kW=invariants(x)
    wt=v/rho
    E=EW+A*A
    Es=(wt*E).mean(1,keepdims=True)
    As=(wt*A).mean(1,keepdims=True)
    normal=Es-As*As
    # Complete square for the fixed mean target g at this latitude.
    # Whiten in (d_s - (mean F/G)d_q, rho^-1 d_q) normalized directions.
    RE=(EW+(A-As)**2)/normal-1
    RF=(A-As)/np.sqrt(normal)
    op=.5*(np.abs(RE)+np.hypot(RE,2*RF))
    i=np.unravel_index(int(np.argmax(op)),op.shape)
    return dict(op=float(op[i]),entry=float(max(abs(RE).max(),abs(RF).max())),
                rms=float(np.sqrt(np.mean(RE**2+2*RF**2))),
                minSpeed=float(v.min()),minTransverse=float(np.sqrt(EW.min())),
                fluctuationNormalSquare=float(np.max(abs(center(EW)))),
                fluctuationCurvatureVelocity=float(np.max(abs(center(kW)))),
                worstIndex=[int(z) for z in i],minRadius=float(rho.min()))

class Surface:
    def __init__(self,word,old,n,q,radial,angular,guard):
        self.R,self.D,self.L=word
        start=Actual(self.R,self.D/10,self.L,n,q,6,4)
        self.u,self.q=start.u,start.q
        self.base=[x+B@old for x,B in zip(start.base,start.B)]
        del start
        self.keys,self.B=fields(self.u,self.q,radial,angular)
        self.guard=guard
        self.last=None

    def xyz(self,c):
        return [x+B@c for x,B in zip(self.base,self.B)]

    def evaluate(self,c,jac=False):
        if self.last is not None and np.array_equal(self.last,c):
            return self.J if jac else self.res
        x=self.xyz(c)
        _,U,V,S,M,Q=x
        _,dU,dV,dS,dM,dQ=self.B
        v,T,a,W,vs,rho,rp,A,EW,kW=invariants(x)
        dv=inner(T,dV)
        dT=(dV-T[...,None]*dv[:,:,None,:])/v[:,:,None,None]
        da=inner(T,dU)+inner(U,dT)
        dW=dU-T[:,:,:,None]*da[:,:,None,:]-a[:,:,None,None]*dT
        dEW=2*inner(W,dW)
        dvs=inner(M,dT)+inner(T,dM)
        dr=dv.mean(1,keepdims=True)
        dp=dvs.mean(1,keepdims=True)
        dA=da-primitive(dvs-dv*(rp/rho)[...,None]
                         -v[...,None]*(dp/rho[...,None]-(rp/rho**2)[...,None]*dr))
        dk=(inner(W,dQ)+inner(Q,dW))/v[...,None]**2-2*kW[...,None]*dv/v[...,None]
        # First two equations are exactly the normalized angular Gram defects
        # in arclength coordinates. The third controls their angular derivative.
        vals=[center(EW)/self.L**2,center(A)/self.L,.13*center(kW)*rho/self.L]
        ders=[center(dEW)/self.L**2,center(dA)/self.L,
              .13*(center(dk)*rho[...,None]+center(kW)[...,None]*dr)/self.L]
        ar,N,C=geometry(x)
        for ang in np.pi*np.arange(6)/6:
            u0=np.cos(ang)/self.L
            q0=np.sin(ang)/self.R
            V0=u0*U+q0*V
            S0=u0*u0*S+2*u0*q0*M+q0*q0*Q
            f=dot(S0,N)
            den=np.maximum(dot(V0,V0),1e-10)
            g=abs(f)/den-.98*10/self.D
            active=g>0
            dg=np.zeros_like(dEW)
            if active.any():
                w=S0[active]-f[active,None]*N[active]
                u,t=U[active],V[active]
                dn1=np.cross(t,w)/ar[active,None]
                dn2=np.cross(w,u)/ar[active,None]
                df=(inner(dn1,dU[active])+inner(dn2,dV[active])
                    +inner(N[active],u0*u0*dS[active]+2*u0*q0*dM[active]+q0*q0*dQ[active]))
                dd=2*inner(V0[active],u0*dU[active]+q0*dV[active])
                dg[active]=(np.sign(f[active,None])*df-(abs(f)/den)[active,None]*dd)/den[active,None]
            vals.append(self.guard*np.maximum(g,0.))
            ders.append(self.guard*dg)
        rw=.012*np.array([1+j/2+m/3 for j,m,p,a in self.keys])
        self.res=np.concatenate([z.ravel() for z in vals]+[rw*c])
        self.J=np.concatenate([z.reshape(-1,len(c)) for z in ders]+[np.diag(rw)])
        self.last=c.copy()
        return self.J if jac else self.res

    def audit(self,c,whole=False):
        x=self.xyz(c)
        ar,N,C=geometry(x)
        a=metric_audit(x)
        a.update(C=float(C.max()),area=float(ar.min()),
                 openEdgeSixJet=float(max(np.max(abs(y[[0,-1]]-z[[0,-1]])) for y,z in zip(x,self.base))))
        # Exact cap and flat opening have their original material clock, measured
        # analytically in the theory and sampled here independently.
        v=invariants(x)[0]
        a['openingClockError']=float(np.max(np.abs(primitive(v)[[0,-1]])))
        if whole:
            a.update(closed_diagnostic(self.R,SimpleNamespace(r=self.u,audit_cache_curv=float(C.max())),np.asarray(x)))
        return a

def main():
    rows=json.loads(next(Path('prior').rglob('full_coaxial_real_shoulders.json')).read_text())
    scalar=[]
    for word in WORDS:
        old=next(a for a in rows if a['R']==word[0] and (a['n'],a['Q'],a['L'],a['K'])==(38,36,6,4))
        c0=np.array(old['controls']); assert c0.size==84
        prev={}
        for n,q,l,k,budget,guard in [(27,42,2,3,16,.12),(37,54,3,5,22,.16)]:
            fit=Surface(word,c0,n,q,l,k,guard)
            start=np.array([prev.get(key,0.) for key in fit.keys])
            if not prev:
                # Make genuine physical odd-angle and transverse perturbations;
                # the D2 starting surface alone has no linear odd-mode forcing.
                for j,key in enumerate(fit.keys):
                    rad,harm,phase,axis=key
                    if rad==0 and (harm,phase,axis) in [(1,0,2),(2,1,0),(3,0,1)]:
                        start[j]=.016*(-1)**axis
            # Central derivative check of this new residual, with the original
            # deterministic input and a dense direction covering every column.
            direction=np.cos(.273*np.arange(len(start))+.29)
            direction/=np.linalg.norm(direction)
            step=2e-7
            d=fit.evaluate(start,True)@direction
            num=(fit.evaluate(start+step*direction)-fit.evaluate(start-step*direction))/(2*step)
            error=float(np.linalg.norm(num-d)/max(np.linalg.norm(num),1e-15))
            initial=fit.audit(start)
            ans=least_squares(fit.evaluate,start,jac=lambda c:fit.evaluate(c,True),bounds=(-.58,.58),
                              max_nfev=budget,ftol=2e-10,xtol=2e-10,gtol=2e-10)
            prev=dict(zip(fit.keys,ans.x))
            train=fit.audit(ans.x)
            del fit
            fine=Surface(word,c0,83,96,l,k,guard)
            original=fine.audit(np.zeros(len(start)),True)
            final=fine.audit(ans.x,True)
            report=dict(R=word[0],Dstar=word[1],L=word[2],n=n,q=q,radial=l,angular=k,
                        unknowns=len(start),budget=budget,nfev=ans.nfev,status=ans.status,
                        jacobianDirectionalError=error,trainStart=initial,trainFinal=train,
                        independentOriginal=original,independentFinal=final)
            scalar.append(report)
            np.savez_compressed(OUT/('actual_%s_%s.npz'%(word[0],l)),
                                originalControls=c0,shape=ans.x,
                                rawClockKnots=fine.q,radialSampling=fine.u,
                                inputKeys=np.asarray(fine.keys))
            (OUT/'returns.json').write_text(json.dumps(scalar,indent=2))
            print('ACTUAL_RING_COMPLETE '+json.dumps(report),flush=True)
            del fine
    print('ALL_RING_BUDGETS '+str(len(scalar)),flush=True)
if __name__=='__main__':
    main()
