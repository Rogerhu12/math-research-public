"""Finite literal equations for spin and both horizontal periods, with a compensated tilted circle.

All quadrature, its Jacobian, and the independent radial right hand side refer to
one fixed odd angular lattice. Every radius retains its branch/fallback status.
"""
from functools import lru_cache
import numpy as np


@lru_cache(maxsize=12)
def lattice(n):
    if n<9 or n%2!=1:
        raise ValueError('Use a complete odd angular lattice.')
    phi=np.arange(n)*(2*np.pi/n)
    # Antiderivative of every Fourier interpolant with value zero at phi=0.
    # Its linear mean term is included in the nonlinear closure trial.
    l=np.arange(1,(n+1)//2)[:,None]
    c=np.cos(l*phi);s=np.sin(l*phi)
    primitive=(s.T/l.ravel())@c-((c-1).T/l.ravel())@s
    primitive=2*primitive/n+phi[:,None]/n
    basis=np.array([np.ones(n),np.cos(phi),np.sin(phi)])
    return primitive,basis


def measure(w,tau,ar,b,bp,y,guard=True):
    """ar is literal (u_r - w*c + tau*cos phi)/m. b,bp are angular perturbations.

    Inputs w,tau each have shape (nr,1).  y are three additive normalized
    radial slopes.  Output has three real components, even for complex-step jets.
    """
    n=ar.shape[1];P,L=lattice(n)
    m=np.sqrt(1+w*w);c=np.sqrt(1-tau*tau)
    cs=L[1];sn=L[2]
    q0=(w*c-tau*cs)/m;v0=tau*sn;p0=tau*cs
    s0=(c+w*tau*cs)/m
    t0=np.sqrt(1-v0*v0)
    a=ar+y@L
    v=v0+b;p=p0+bp;q=q0+a
    sq=s0*s0-2*(q0*a+v0*b)-a*a-b*b
    t2=1-v*v
    if guard and (np.any(sq.real<=0) or np.any(t2.real<=0) or np.any(s0.real<=0)):
        raise FloatingPointError('Latitude projection has left its positive chart.')
    ss=np.sqrt(sq);t=np.sqrt(t2)
    # n/s - n0/s0 evaluated as a divided difference, before taking the zero mode.
    n0=1/m+q0*p0/(t0*t0)
    dn=(a*p0+q*bp)/t2+q0*p0*(2*v0*b+b*b)/(t2*t0*t0)
    ds=sq*0+(2*(q0*a+v0*b)+a*a+b*b)/(ss+s0)
    dg=dn/ss+n0*ds/(ss*s0)
    phase=dg@P.T
    st=np.sin(phase);cm=-2*np.sin(phase/2)**2;ct=1+cm
    ct0=-c*sn/t0;st0=cs/t0
    dt=-(2*v0*b+b*b)/(t+t0)
    u=dt+t*cm;vphase=t*st
    zx=ct0*u-st0*vphase;zy=st0*u+ct0*vphase
    res=np.stack((dg.mean(axis=1),zx.mean(axis=1),zy.mean(axis=1)),axis=1)
    deriv=(w*s0/m+a/m+bp)/(sq*ss)
    real_t=t*(ct0*ct-st0*st);imag_t=t*(st0*ct+ct0*st)
    jac=np.empty((len(w),3,3),dtype=res.dtype)
    for i in range(3):
        g=deriv*L[i]
        gamma=g@P.T
        jac[:,0,i]=g.mean(axis=1)
        jac[:,1,i]=(-imag_t*gamma).mean(axis=1)
        jac[:,2,i]=(real_t*gamma).mean(axis=1)
    return res,jac,np.min(sq.real,axis=1),np.min(deriv.real,axis=1)


def select(w,tau,ar,b,bp,opts):
    w=w[:,None];tau=tau[:,None];n=len(w)
    y=np.zeros((n,3));reasons=np.full(n,'original_slope_fallback',dtype='<U43')
    _,L=lattice(ar.shape[1]);m=np.sqrt(1+w*w);c=np.sqrt(1-tau*tau)
    positive=np.all((c+w*tau*L[1])/m>0,axis=1)
    reasons[~positive]='tilted_reference_projection_unavailable'
    feasible=(w[:,0]>0)&positive
    feasible&=np.all(np.isfinite(ar+b+bp),axis=1)
    if np.any(feasible):
        ix=np.flatnonzero(feasible)
        _,_,ss,d=measure(w[ix],tau[ix],ar[ix],b[ix],bp[ix],y[ix],False)
        feasible[ix]=(ss>0)&np.isfinite(d)
    chosen=np.zeros(n,bool);iters=np.zeros(n,int);peak=np.full(n,np.inf)
    for _ in range(opts['latitude_iterations']):
        ix=np.flatnonzero(feasible&~chosen)
        if len(ix)==0:break
        val,M,ss,inc=measure(w[ix],tau[ix],ar[ix],b[ix],bp[ix],y[ix])
        p=np.max(abs(val),axis=1);peak[ix]=p
        sc=np.linalg.svd(M,compute_uv=False)
        good=(inc>0)&(sc[:,-1]>opts['latitude_relative_singular']*sc[:,0])&(sc[:,-1]>0)
        # The physical period defect vanishes on a w^2 scale near the two rims.
        scale=w[ix,0]**2+np.max(abs(ar[ix])+abs(b[ix])+abs(bp[ix])+abs(y[ix]).max(axis=1)[:,None],axis=1)**2
        converged=good&(p<=opts['latitude_tolerance']*np.maximum(scale,1e-290))
        chosen[ix[converged]]=True;reasons[ix[converged]]='selected'
        feasible[ix[~good]]=False;reasons[ix[~good]]='branch_or_full_rank_unavailable'
        sel=good&~converged
        if not np.any(sel):continue
        ids=ix[sel];dx=np.linalg.solve(M[sel],-val[sel,:,None])[:,:,0]
        todo=np.ones(len(ids),bool)
        for k in range(opts['latitude_trial_halvings']+1):
            if not todo.any():break
            js=np.flatnonzero(todo);pos=ids[js]
            temp=y[pos]+dx[js]*2.**(-k)
            with np.errstate(invalid='ignore',divide='ignore',over='ignore'):
                v,_,s2,di=measure(w[pos],tau[pos],ar[pos],b[pos],bp[pos],temp,False)
            accept=(s2>0)&(di>0)&(np.max(abs(v),axis=1)<p[sel][js])
            y[pos[accept]]=temp[accept];iters[pos[accept]]+=1;todo[js[accept]]=False
        feasible[ids[todo]]=False;reasons[ids[todo]]='no_admissible_decreasing_trial'
    return y,chosen,reasons,iters,peak


def complete(w,wp,tau,taurp,ar,arp,b,bp,br,bpr,r,opts):
    """Return additive first/second low radial traces at all actually selected latitudes."""
    y,yes,why,steps,res=select(w,tau,ar,b,bp,opts)
    dy=np.zeros_like(y);indices=np.flatnonzero(yes);m=np.sqrt(1+w*w);mp=w*wp/m
    if len(indices):
        n=ar.shape[1];_,L=lattice(n);Lp=np.array([0*L[0],-L[2],L[1]]);Lpp=np.array([0*L[0],-L[1],-L[2]])
        # Actual u_phi/r and u_phiphi/r see the corrected first derivatives.
        drb=br+m[:,None]*(y@Lp)/r[:,None]
        drbp=bpr+m[:,None]*(y@Lpp)/r[:,None]
        ix=indices;e=2e-25
        def jet(a,ad):return a[ix]+1j*e*ad[ix]
        fr=measure(jet(w,wp)[:,None],jet(tau,taurp)[:,None],
            jet(ar,arp),jet(b,drb),jet(bp,drbp),y[ix])[0].imag/e
        _,J,_,_=measure(w[ix,None],tau[ix,None],ar[ix],b[ix],bp[ix],y[ix])
        dy[ix]=np.linalg.solve(J,-fr[...,None])[...,0]
    # A failed branch contributes zero correction, retaining every entering trace.
    y[~yes]=0
    return m[:,None]*y,mp[:,None]*y+m[:,None]*dy,yes,why,steps,res
