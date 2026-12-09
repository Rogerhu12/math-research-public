"""All retained angular products in a finite Darboux BVP on the new compact waist.
beta selects a material during construction. These solves are not an isometric
time path, an all-frequency existence proof, or a directed geometric certificate.
"""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from numpy.polynomial import chebyshev as cheb
from scipy.linalg import solve
from scipy.optimize import root
from r940_compute_the_complete_second_response_of_the_free_cylindrical_waist import Profile, scalar_functions, emit


def radial_basis(y,n):
    x=2*np.asarray(y)-1
    identity=np.eye(n)
    B=cheb.chebvander(x,n-1)
    D=2*cheb.chebvander(x,n-2)@cheb.chebder(identity,axis=0)
    D2=4*cheb.chebvander(x,n-3)@cheb.chebder(identity,m=2,axis=0)
    return B,D,D2


def coefficient_fields(y,V,Vy,Vyy):
    # y has shape (points,), V has shape (modes,points,batches).
    yy=y[None,:,None]
    Z=yy**7*V
    Zs=-(7*yy**3*V+yy**4*Vy)/4
    Zss=(21*V/yy+11*Vy+yy*Vyy)/16
    return Z,Zs,Zss


def nonlinear_bilinear_polar(y,m,Ms,left,right):
    """Ordered polarization. Its diagonal is the complete scaled quadratic RHS.
    All signed angular convolutions and radial powers are retained through 2K.
    """
    Z,Zs,Zss=left; W,Ws,Wss=right
    K=len(Z)-1
    activeA=np.flatnonzero(np.any(Z!=0,axis=(1,2))|np.any(Zs!=0,axis=(1,2))|np.any(Zss!=0,axis=(1,2)))
    activeB=np.flatnonzero(np.any(W!=0,axis=(1,2))|np.any(Ws!=0,axis=(1,2))|np.any(Wss!=0,axis=(1,2)))
    signedA=[int(v) for a in activeA for v in ([0] if a==0 else [-a,a])]
    signedB=[int(v) for b in activeB for v in ([0] if b==0 else [-b,b])]
    s=((1-y)*(1+y)*(1+y*y))[:,None]
    yy=y[:,None]; mm=m[:,None]; ms=Ms[:,None]
    batches=max(Z.shape[-1],W.shape[-1])
    dtype=np.result_type(Z,W,m,Ms)
    ans=np.zeros((2*K+1,len(y),batches),dtype=dtype)
    def add(k,exponent,value):
        if k>=0:
            if exponent<0:
                raise RuntimeError("uncancelled polar power in exact convolution")
            ans[k]+=s**exponent*value
    # Complex-coordinate identities: det Hess_flat=4(u_zbar^2-u_zz*u_barbar).
    # Positive real-cosine outputs are twice the complex Fourier coefficient.
    def zz(k,A,As,Ass):
        a=abs(k); n=2*a
        if k>=1:
            return a-1,n*(n-1)*A+2*n*s*As+s*s*Ass
        return a+1,Ass
    def bb(k,A,As,Ass):
        a=abs(k); n=2*a
        if k<=-1:
            return a-1,n*(n-1)*A+2*n*s*As+s*s*Ass
        return a+1,Ass
    for i in signedA:
        a=abs(i); wi=1. if i==0 else .5
        Zi,Zsi,Zssi=Z[a],Zs[a],Zss[a]
        expi,zzi=zz(i,Zi,Zsi,Zssi)
        zi_bar=(2*a+1)*Zsi+s*Zssi
        for j in signedB:
            k=i+j
            if k<0:
                continue
            b=abs(j); wj=1. if j==0 else .5
            Wj,Wsj,Wssj=W[b],Ws[b],Wss[b]
            expj,bbj=bb(j,Wj,Wsj,Wssj)
            zj_bar=(2*b+1)*Wsj+s*Wssj
            scale=4*wi*wj*(1 if k==0 else 2)
            add(k,a+b-k,scale*zi_bar*zj_bar)
            add(k,expi+expj-k,-scale*zzi*bbj)
    Hm=mm*mm/(yy**6+mm*mm*s)
    Hd=2*Hm*(ms+.75/yy**4)
    Ccurv=Hm+s*Hd
    for a in activeA:
        Za,Zsa=Z[a],Zs[a]
        Ba=a*Za+s*Zsa
        for b in activeB:
            Wb,Wsb,Wssb=W[b],Ws[b],Wss[b]
            high=(Hm*(2*b*Zsa*Wb-2*(4*b+1)*Ba*Wsb-4*s*Ba*Wssb)
                  +Hd*(4*b*b*Ba*Wb-2*a*b*Za*Wb))
            if a*b==0:
                add(a+b,0,2*high)
            else:
                add(a+b,0,high)
                Tb=b*(2*b-1)*Wb+(4*b+1)*s*Wsb+2*s*s*Wssb
                low=-2*Hm*Ba*Tb+4*b*b*Ccurv*Ba*Wb+2*a*b*Ccurv*Za*Wb
                add(abs(a-b),a+b-1-abs(a-b),low)
    return ans*(4*(yy**3/mm+mm*s/yy**3))[None,:,:]


def nonlinear_bilinear_waist(y,m,Ms,left,right):
    """The original five Darboux products, without cancellation at y=0.
    Here s stays bounded away from zero. Exact cosine/sine convolution is safe.
    """
    Z,Zs,Zss=left;W,Ws,Wss=right
    K=len(Z)-1
    activeA=np.flatnonzero(np.any(Z!=0,axis=(1,2))|np.any(Zs!=0,axis=(1,2))|np.any(Zss!=0,axis=(1,2)))
    activeB=np.flatnonzero(np.any(W!=0,axis=(1,2))|np.any(Ws!=0,axis=(1,2))|np.any(Wss!=0,axis=(1,2)))
    signedA=[int(v) for a in activeA for v in ([0] if a==0 else [-a,a])]
    signedB=[int(v) for b in activeB for v in ([0] if b==0 else [-b,b])]
    s=((1-y)*(1+y)*(1+y*y))[:,None]
    yy=y[:,None];mm=m[:,None];ms=Ms[:,None]
    batches=max(Z.shape[-1],W.shape[-1])
    ans=np.zeros((2*K+1,len(y),batches),dtype=np.result_type(Z,W,m,Ms))
    den=yy**6+mm*mm*s
    inverse_E=yy**6/den
    Hm=mm*mm/den
    cr=s*Hm*(1+2*s*(ms+.75/yy**4))
    for a in activeA:
        Za,Zsa,Zssa=Z[a],Zs[a],Zss[a]
        Ba=a*Za+s*Zsa
        Ta=a*(2*a-1)*Za+(4*a+1)*s*Zsa+2*s*s*Zssa
        Ca=(2*a-1)*Za+2*s*Zsa
        for b in activeB:
            Wb,Wsb,Wssb=W[b],Ws[b],Wss[b]
            Bb=b*Wb+s*Wsb
            Tb=b*(2*b-1)*Wb+(4*b+1)*s*Wsb+2*s*s*Wssb
            Cb=(2*b-1)*Wb+2*s*Wsb
            cos_part=-8*b*b*Ta*Wb+4*inverse_E*Ba*Tb+8*b*b*cr*Ba*Wb
            sin_part=-4*a*b*Ca*Cb+4*a*b*cr*Za*Wb
            high=a+b;low=abs(a-b)
            ans[high]+=.5*s**(a+b-1-high)*(cos_part-sin_part)
            ans[low]+=.5*s**(a+b-1-low)*(cos_part+sin_part)
    return ans*(4*(yy**3/(mm*s)+mm/yy**3))[None,:,:]


def nonlinear_bilinear(y,m,Ms,left,right):
    # The chart choice is independent of every unknown. It is also used for the
    # complete polarized Jacobian, so both charts see identical physical fields.
    K=len(left[0])-1
    batches=max(left[0].shape[-1],right[0].shape[-1])
    ans=np.zeros((2*K+1,len(y),batches),dtype=np.result_type(left[0],right[0],m,Ms))
    for mask,function in [(y<.6,nonlinear_bilinear_waist),
                          (y>=.6,nonlinear_bilinear_polar)]:
        if not np.any(mask):
            continue
        l=tuple(v[:,mask,:] for v in left)
        r=tuple(v[:,mask,:] for v in right)
        ans[:,mask,:]=function(y[mask],m[mask],Ms[mask],l,r)
    return ans


class FiniteProblem:
    def __init__(self,profile,K,N,y=None):
        self.profile=profile; self.K=K; self.N=N
        self.y=(1-np.cos(np.pi*(np.arange(N)+.5)/N))/2 if y is None else np.asarray(y)
        self.s=(1-self.y)*(1+self.y)*(1+self.y*self.y)
        self.B,self.D,self.D2=radial_basis(self.y,N)
        base=profile.at(self.y)
        self.base_m=base["m"]; self.base_Ms=base["Ms"]
        self.nunknown=(K+1)*N
        self.calls=0

    def material(self,beta):
        return self.base_m*np.exp(beta*self.s*(1-self.s)),self.base_Ms+beta*(1-2*self.s)

    def values(self,state):
        co=state[:-1].reshape(self.K+1,self.N)
        return co@self.B.T,co@self.D.T,co@self.D2.T

    def linear_coefficients(self,Ms):
        y=self.y[None,:]; s=self.s[None,:]
        k=np.arange(self.K+1)[:,None]
        L2=np.broadcast_to(y*s,(self.K+1,len(self.y)))
        L1=8*s-4*y**4*s*Ms[None,:]-(8*k+4)*y**4
        L0=(-(24*k*k+44*k+28)*y**3-28*y**3*s*Ms[None,:]
            +16*k*(1-2*k)*y**7*Ms[None,:])
        return L0,L1,L2

    def residual(self,state,q,all_channels=False):
        self.calls+=1
        V,Vy,Vyy=self.values(state); m,Ms=self.material(state[-1])
        L0,L1,L2=self.linear_coefficients(Ms)
        fields=coefficient_fields(self.y,V[:,:,None],Vy[:,:,None],Vyy[:,:,None])
        nonlinear=nonlinear_bilinear(self.y,m,Ms,fields,fields)[:,:,0]
        linear=L0*V+L1*Vy+L2*Vyy
        residual=linear-q*nonlinear[:self.K+1]
        if all_channels:
            return residual,-q*nonlinear[self.K+1:]
        return np.r_[residual.ravel(),np.sum(state[self.N:2*self.N])-1]

    def jacobian(self,state,q):
        V,Vy,Vyy=self.values(state); m,Ms=self.material(state[-1])
        L0,L1,L2=self.linear_coefficients(Ms)
        fields=coefficient_fields(self.y,V[:,:,None],Vy[:,:,None],Vyy[:,:,None])
        if len(self.y)!=self.N:
            raise ValueError("Jacobian requested outside the square collocation grid")
        Jcoeff=np.zeros((self.nunknown,self.nunknown))
        for mode in range(self.K+1):
            for begin in range(0,self.N,64):
                end=min(begin+64,self.N); width=end-begin
                basisV=np.zeros((self.K+1,self.N,width))
                basisVy=np.zeros_like(basisV);basisVyy=np.zeros_like(basisV)
                basisV[mode]=self.B[:,begin:end]
                basisVy[mode]=self.D[:,begin:end]
                basisVyy[mode]=self.D2[:,begin:end]
                if q:
                    bf=coefficient_fields(self.y,basisV,basisVy,basisVyy)
                    jn=nonlinear_bilinear(self.y,m,Ms,fields,bf)
                    jn+=nonlinear_bilinear(self.y,m,Ms,bf,fields)
                    block=(-q*jn[:self.K+1]).reshape(self.nunknown,width)
                else:
                    block=np.zeros((self.nunknown,width))
                block[mode*self.N:(mode+1)*self.N]+=(
                     L0[mode,:,None]*self.B[:,begin:end]
                    +L1[mode,:,None]*self.D[:,begin:end]
                    +L2[mode,:,None]*self.D2[:,begin:end])
                Jcoeff[:,mode*self.N+begin:mode*self.N+end]=block
        # beta enters only smooth explicit material coefficients.
        shifted=np.asarray(state,dtype=complex); shifted[-1]+=1e-25j
        Jbeta=np.imag(self.residual(shifted,q))/1e-25
        jac=np.zeros((self.nunknown+1,self.nunknown+1))
        jac[:-1,:-1]=Jcoeff; jac[:,-1]=Jbeta
        jac[-1,self.N:2*self.N]=1
        return jac

    def initial(self):
        co=np.zeros((self.K+1,self.N))
        co[1]=np.linalg.solve(self.B,np.exp(self.profile.pj.sol(self.s)[0]))
        return np.r_[co.ravel(),0.]

    def newton(self,start,q,tol,maxiter):
        state=np.array(start,copy=True)
        history=[]
        for it in range(maxiter):
            residual=self.residual(state,q)
            peak=float(np.max(np.abs(residual))); rms=float(np.linalg.norm(residual)/np.sqrt(len(residual)))
            row={"iteration":it,"peak":peak,"rms":rms,"beta":float(state[-1])}
            history.append(row)
            if peak<tol:
                return state,True,history
            jac=self.jacobian(state,q)
            try:
                step=solve(jac,-residual,assume_a="gen",check_finite=True)
            except Exception as error:
                row["failure"]=str(error)
                return state,False,history
            accepted=False
            for backtrack in range(18):
                alpha=2.**(-backtrack)
                trial=state+alpha*step
                if abs(trial[-1])>60:
                    continue
                value=self.residual(trial,q)
                if np.all(np.isfinite(value)) and np.linalg.norm(value)<np.linalg.norm(residual)*(1-1e-4*alpha):
                    row["accepted_fraction"]=alpha
                    row["trial_peak"]=float(np.max(np.abs(value)))
                    state=trial; accepted=True; break
            if not accepted:
                row["failure"]="no actual Newton backtrack reduced the full equation"
                return state,False,history
        return state,False,history


def real_height_jets(problem,state,ntheta):
    V,Vy,Vyy=problem.values(state)
    y=problem.y; s=problem.s
    k=np.arange(problem.K+1)[:,None]
    power=s[None,:]**k*y[None,:]**7
    log1=7/y[None,:]-4*k*y[None,:]**3/s[None,:]
    log2=(42/y[None,:]**2-68*k*y[None,:]**2/s[None,:]
          +16*k*(k-1)*y[None,:]**6/s[None,:]**2)
    u=power*V
    uy=power*(Vy+log1*V)
    uyy=power*(Vyy+2*log1*Vy+log2*V)
    theta=2*np.pi*np.arange(ntheta)/ntheta
    angular=2*np.arange(problem.K+1)
    cos=np.cos(angular[:,None]*theta[None,:])
    sin=np.sin(angular[:,None]*theta[None,:])
    return {"u":u.T@cos,"uy":uy.T@cos,"uyy":uyy.T@cos,
       "ut":(-angular[:,None]*u).T@sin,
       "utt":(-angular[:,None]**2*u).T@cos,
       "uyt":(-angular[:,None]*uy).T@sin,"theta":theta}


def independently_audit(problem,state,q):
    y=(1-np.cos(np.pi*(np.arange(2*problem.N+13)+.37)/(2*problem.N+13)))/2
    audit=FiniteProblem(problem.profile,problem.K,problem.N,y=y)
    residual,omitted=audit.residual(state,q,all_channels=True)
    jet=real_height_jets(audit,state,max(128,16*(problem.K+1)))
    m,Ms=audit.material(state[-1]); s=audit.s; r=np.sqrt(s)
    ry=-2*y**3/r; ryy=-6*y*y/r-4*y**6/r**3
    hy=2*m; hyy=-8*m*y**3*Ms
    ey=ry*ry+hy*hy; eyp=2*ry*ryy+2*hy*hyy
    uy=jet["uy"]; ut=jet["ut"]
    z_y=hy[:,None]+q*uy; z_yy=hyy[:,None]+q*jet["uyy"]
    z_t=q*ut; z_tt=q*jet["utt"]; z_yt=q*jet["uyt"]
    Pyy=ry[:,None]**2-2*q*hy[:,None]*uy-q*q*uy*uy
    Ptt=s[:,None]-q*q*ut*ut
    Pyt=-z_y*q*ut
    projected_det=Pyy*Ptt-Pyt*Pyt
    ratio=projected_det/(ry[:,None]**2*s[:,None])
    minidx=np.unravel_index(np.argmin(ratio),ratio.shape)
    value={"independent_retained_scaled_peak":float(np.max(np.abs(residual))),
      "independent_retained_scaled_rms":float(np.sqrt(np.mean(residual*residual))),
      "unretained_scaled_peak":float(np.max(np.abs(omitted))) if omitted.size else 0.,
      "unretained_scaled_by_mode":np.max(np.abs(omitted),axis=1).tolist(),
      "minimum_projected_area_squared_over_reference":float(ratio[minidx]),
      "minimum_projection_location":[float(y[minidx[0]]),float(jet["theta"][minidx[1]])],
      "sample_diameter_or_reach_claim":False}
    if np.all(projected_det>0) and np.all(Ptt>0):
        nu=np.sqrt(projected_det/(ey[:,None]*s[:,None]))
        Hyy=z_yy-eyp[:,None]/(2*ey[:,None])*z_y
        Hyt=z_yt-ry[:,None]/r[:,None]*z_t
        Htt=z_tt+(r*ry/ey)[:,None]*z_y
        S11=Hyy/(ey[:,None]*nu)
        S12=Hyt/(np.sqrt(ey*s)[:,None]*nu)
        S22=Htt/(s[:,None]*nu)
        mid=(S11+S22)/2
        rad=np.hypot((S11-S22)/2,S12)
        peak=np.maximum(np.abs(mid+rad),np.abs(mid-rad))
        idx=np.unravel_index(np.argmax(peak),peak.shape)
        value["height_hessian_sample_principal_curvature_max"]=float(peak[idx])
        value["curvature_location_y_theta"]=[float(y[idx[0]]),float(jet["theta"][idx[1]])]
        value["positive_horizontal_metric"]=True
        reference_K=(m*m*(y**6*(1+2*s*Ms)+1.5*s*y*y)/
                      (y**6+m*m*s)**2)
        gauss=S11*S22-S12*S12-reference_K[:,None]
        gi=np.unravel_index(np.argmax(np.abs(gauss)),gauss.shape)
        value["physical_Gauss_absolute_defect_max"]=float(np.abs(gauss[gi]))
        value["physical_Gauss_defect_location"]=[float(y[gi[0]]),float(jet["theta"][gi[1]])]
        value["physical_Gauss_relative_to_1_and_reference_max"]=float(
             np.max(np.abs(gauss)/np.maximum(1,np.abs(reference_K))[:,None]))
    else:
        value["positive_horizontal_metric"]=False
    return value


def independent_differential_identity(problem,state,q):
    # Interior points avoid any conditioning benefit from the factored implementation.
    y=np.linspace(.071,.929,37)
    p=FiniteProblem(problem.profile,problem.K,problem.N,y=y)
    retained,omitted=p.residual(state,q,all_channels=True)
    nt=max(160,16*(2*problem.K+1))
    jet=real_height_jets(p,state,nt)
    m,Ms=p.material(state[-1]); s=p.s; r=np.sqrt(s)
    ry=-2*y**3/r; ryy=-6*y*y/r-4*y**6/r**3
    w=m*r/y**3
    wy=w*(-4*y**3*Ms-2*y**3/s-3/y)
    wr=wy/ry; E=1+w*w; c=w*wr/E
    ur=jet["uy"]/ry[:,None]
    urr=(jet["uyy"]-ryy[:,None]/ry[:,None]*jet["uy"])/ry[:,None]**2
    urt=jet["uyt"]/ry[:,None]
    raw_L=urr+wr[:,None]/w[:,None]*ur+(wr/(r*w))[:,None]*jet["utt"]
    raw_Q=(urr*jet["utt"]+(r/E)[:,None]*ur*urr
         -(urt-jet["ut"]/r[:,None])**2
         -c[:,None]*ur*jet["utt"]+(c/r)[:,None]*jet["ut"]**2)
    raw=ry[:,None]**2*(raw_L-q*(E/(r*w))[:,None]*raw_Q)
    coeff=np.vstack([retained,omitted])
    modes=np.arange(2*problem.K+1)
    weights=y[None,:]**6*s[None,:]**(modes[:,None]-1)
    factored=(coeff*weights).T@np.cos(2*modes[:,None]*jet["theta"][None,:])
    defect=np.max(np.abs(raw-factored))
    return {"raw_unfactored_vs_stable_identity_absolute":float(defect),
            "relative_to_1_and_raw":float(defect/max(1.,np.max(np.abs(raw)))),
            "raw_equation_peak":float(np.max(np.abs(raw)))}


def jacobian_direction_audit(problem,state,q):
    jac=problem.jacobian(state,q)
    indices=np.arange(len(state))
    full=np.sin(indices*.7123)+.3*np.cos(indices*.1927)
    full/=np.linalg.norm(full)
    coef=full.copy();coef[-1]=0
    beta=np.zeros_like(full);beta[-1]=1
    rows=[]
    for label,direction in [("full",full),("coefficients",coef),("metric_beta",beta)]:
        analytic=jac@direction
        shifted=np.asarray(state,dtype=complex)+1e-25j*direction
        cstep=np.imag(problem.residual(shifted,q))/1e-25
        error=analytic-cstep
        point=int(np.argmax(np.abs(error)))
        rows.append({"direction":label,"method":"complex_step","relative_vector_error":
            float(np.linalg.norm(error)/max(1.,np.linalg.norm(analytic))),
            "analytic_norm":float(np.linalg.norm(analytic)),
            "complex_norm":float(np.linalg.norm(cstep)),
            "maximum_difference":float(np.max(np.abs(error))),
            "worst_index":point,"analytic_at_worst":float(analytic[point]),
            "complex_at_worst":float(cstep[point])})
        for eps in [1e-2,1e-4,1e-5,3e-6,1e-6]:
            fd=(problem.residual(state+eps*direction,q)-problem.residual(state-eps*direction,q))/(2*eps)
            error=np.linalg.norm(analytic-fd)/max(1.,np.linalg.norm(analytic))
            rows.append({"direction":label,"method":"centered_difference",
                "centered_step":eps,"relative_vector_error":float(error),
                "finite_difference_norm":float(np.linalg.norm(fd))})
    return rows


def lift_state(state,oldK,oldN,newK,newN):
    co=state[:-1].reshape(oldK+1,oldN)
    updated=np.zeros((newK+1,newN))
    updated[:min(oldK,newK)+1,:min(oldN,newN)]=co[:min(oldK,newK)+1,:min(oldN,newN)]
    return np.r_[updated.ravel(),state[-1]]


def fixed_material_refinement(problem,start,beta,tolerance,maxiter):
    # Here q=1 merely defines U directly; no amplitude normalization is imposed.
    # The chosen metric beta is fixed throughout every Newton step.
    state=np.r_[np.array(start[:-1],copy=True),beta]
    initial_amplitude=float(np.sum(state[problem.N:2*problem.N]))
    history=[]
    for it in range(maxiter):
        value=problem.residual(state,1.)[:-1]
        row={"iteration":it,"peak":float(np.max(np.abs(value))),
             "pole_twofold_height":float(np.sum(state[problem.N:2*problem.N]))}
        history.append(row)
        if row["peak"]<tolerance:
            return state,True,history
        jac=problem.jacobian(state,1.)[:-1,:-1]
        try:
            step=solve(jac,-value,assume_a="gen",check_finite=True)
        except Exception as error:
            row["failure"]=str(error); return state,False,history
        accepted=False
        for j in range(18):
            trial=state.copy(); trial[:-1]+=2.**(-j)*step
            amp=np.sum(trial[problem.N:2*problem.N])
            if amp*initial_amplitude<=0 or abs(amp)<.25*abs(initial_amplitude):
                continue
            test=problem.residual(trial,1.)[:-1]
            if np.all(np.isfinite(test)) and np.linalg.norm(test)<np.linalg.norm(value)*(1-1e-4*2.**(-j)):
                state=trial; row["accepted_fraction"]=2.**(-j); accepted=True;break
        if not accepted:
            row["failure"]="no frozen-material nonzero branch backtrack"
            return state,False,history
    return state,False,history


def exact_kernel_radial_resolution(profile,resolutions,out):
    rows=[]
    for N in resolutions:
        work=FiniteProblem(profile,1,N)
        state=work.initial()
        workres=work.residual(state,0.)
        y=(1-np.cos(np.pi*(np.arange(3*N+17)+.391)/(3*N+17)))/2
        check=FiniteProblem(profile,1,N,y=y)
        V,Vy,Vyy=check.values(state)
        s=check.s
        ps=scalar_functions(s)[2]
        pss=np.imag(scalar_functions(s+1e-25j)[2])/1e-25
        exact=np.exp(profile.pj.sol(s)[0])
        exact_y=-4*y**3*ps*exact
        exact_yy=(-12*y*y*ps+16*y**6*(pss+ps*ps))*exact
        L0,L1,L2=check.linear_coefficients(check.base_Ms)
        exact_equation=L0[1]*exact+L1[1]*exact_y+L2[1]*exact_yy
        row={"N":N,"known_true_beta":0,"work_scaled_linear_defect":float(np.max(np.abs(workres))),
          "independent_scaled_linear_defect":float(np.max(np.abs(check.residual(state,0.)))),
          "known_exact_linear_identity_roundoff":float(np.max(np.abs(exact_equation))),
          "V_error":float(np.max(np.abs(V[1]-exact))),
          "Vy_error":float(np.max(np.abs(Vy[1]-exact_y))),
          "Vyy_error":float(np.max(np.abs(Vyy[1]-exact_yy)))}
        rows.append(row);emit("COMPACT_EXACT_KERNEL_RADIAL_RESOLUTION",row)
    (out/"known-exact-kernel-radial-resolution.json").write_text(json.dumps(rows,indent=2)+"\n")
    return rows


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("configuration");parser.add_argument("output")
    args=parser.parse_args()
    cfg=json.loads(Path(args.configuration).read_text())
    out=Path(args.output);out.mkdir(parents=True,exist_ok=True)
    began=time.monotonic(); profile=Profile()
    radial_resolution=exact_kernel_radial_resolution(profile,cfg["exact_kernel_radial_resolutions"],out)
    records=[]; saved=None; previous=None; failures=[]
    for level,setting in enumerate(cfg["construction_levels"]):
        K,N=setting["K"],setting["N"]
        problem=FiniteProblem(profile,K,N)
        if previous is None:
            state=problem.initial(); startq=0.
        else:
            oldK,oldN,oldstate,startq=previous
            state=lift_state(oldstate,oldK,oldN,K,N)
        probe=state.copy()
        probe[:-1]+=1e-5*np.sin(.371*np.arange(len(probe)-1))
        identity=independent_differential_identity(problem,probe,.073)
        jtest=jacobian_direction_audit(problem,probe,.073)
        emit("FINITE_IMPLEMENTATION_AUDIT",{"K":K,"N":N,"identity":identity,"jacobian":jtest})
        if identity["relative_to_1_and_raw"]>2e-9 or max(row["relative_vector_error"] for row in jtest if row["method"]=="complex_step")>2e-7 or min(row["relative_vector_error"] for row in jtest if row["method"]=="centered_difference" and row["direction"]=="full")>2e-7:
            raise RuntimeError("independent physical differential or Jacobian audit failed")
        targets=sorted(set([startq]+[x for x in cfg["q_values"] if x>startq]))
        level_best=None
        for q in targets:
            solved,ok,history=problem.newton(state,q,cfg["nonlinear_tolerance"],cfg["max_newton_steps"])
            record={"level":level,"K":K,"N":N,"q":q,"solved_retained_equations":ok,
                    "history":history,"beta":float(solved[-1]),
                    "material_selection_only":True}
            if ok:
                record["independent"]=independently_audit(problem,solved,q)
                record["raw_differential_identity"]=independent_differential_identity(problem,solved,q)
                co=solved[:-1].reshape(K+1,N)
                record["radial_coefficient_tail_by_mode"]=np.max(np.abs(co[:,-6:]),axis=1).tolist()
                filename="finite-level-"+str(level)+"-q-"+str(q)+".npz"
                np.savez_compressed(out/filename,state=solved,K=K,N=N,q=q)
                record["state_file"]={"name":filename,"bytes":(out/filename).stat().st_size,
                  "sha256":hashlib.sha256((out/filename).read_bytes()).hexdigest()}
                if record["independent"]["positive_horizontal_metric"]:
                    state=solved
                    if q==0 or record["independent"]["physical_Gauss_absolute_defect_max"]<=cfg["maximum_seed_physical_gauss_defect"]:
                        level_best=(K,N,solved,q)
                    else:
                        record["geometric_stop"]="independent physical Gauss defect requires additional angular or radial resolution"
                else:
                    record["geometric_stop"]="the scalar height no longer has a positive horizontal metric"
            else:
                record["geometric_stop"]="nonlinear actual backtracks did not close this retained BVP"
            records.append(record)
            (out/("finite-result-"+str(level)+"-"+str(q)+".json")).write_text(json.dumps(record,indent=2,allow_nan=False)+"\n")
            emit("FINITE_COMPACT_RESULT",record)
            if not ok or not record.get("independent",{}).get("positive_horizontal_metric",False) or "geometric_stop" in record:
                failures.append({"level":level,"K":K,"N":N,"q":q,"reason":record["geometric_stop"]})
                break
        if level_best is not None:
            previous=level_best;saved=level_best
        if saved is None:
            break
    frozen=[]
    if saved is not None and saved[3]>0:
        oldK,oldN,selected,q=saved
        beta=float(selected[-1])
        direct=selected.copy();direct[:-1]*=q
        direct[-1]=beta
        for setting in cfg["frozen_material_levels"]:
            K,N=setting["K"],setting["N"]
            problem=FiniteProblem(profile,K,N)
            start=lift_state(direct,oldK,oldN,K,N)
            actual,ok,history=fixed_material_refinement(problem,start,beta,
                   cfg["nonlinear_tolerance"],cfg["max_newton_steps"])
            row={"K":K,"N":N,"fixed_beta_binary64":beta,
                "all_metric_parameters_fixed":True,"q_convention":1,
                "selected_nonzero_branch":True,"closed_retained_equations":ok,"history":history}
            row["independent"]=independently_audit(problem,actual,1.)
            row["raw_differential_identity"]=independent_differential_identity(problem,actual,1.)
            filename="frozen-material-K-"+str(K)+"-N-"+str(N)+".npz"
            np.savez_compressed(out/filename,state=actual,K=K,N=N,q=1.,beta=beta)
            row["state_file"]={"name":filename,"bytes":(out/filename).stat().st_size,
                     "sha256":hashlib.sha256((out/filename).read_bytes()).hexdigest()}
            frozen.append(row)
            (out/("frozen-material-K-"+str(K)+"-N-"+str(N)+".json")).write_text(json.dumps(row,indent=2,allow_nan=False)+"\n")
            emit("FINITE_FROZEN_MATERIAL_RESULT",row)
            if not ok or not row["independent"]["positive_horizontal_metric"]:
                break
            oldK,oldN,direct=K,N,actual
    result={"reference_source_blob":cfg["reference_source_blob"],
            "physical_profile_source_blob":cfg["physical_profile_source_blob"],
            "known_exact_kernel_radial_resolution":radial_resolution,
            "construction_records":records,"frozen_material_refinements":frozen,
            "stops":failures,"elapsed_seconds":time.monotonic()-began,
            "scope":"finite nonlinear scalar equation with every retained angular product and independent omitted-mode audits; no Cartesian reconstruction, reach, macroscopic displacement, delta_E, or all-mode existence claim"}
    (out/"finite-compact-summary.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    emit("FINITE_COMPACT_DONE",{"elapsed_seconds":result["elapsed_seconds"],
          "records":len(records),"frozen_refinements":len(frozen),"stops":failures})


if __name__=="__main__":
    main()
