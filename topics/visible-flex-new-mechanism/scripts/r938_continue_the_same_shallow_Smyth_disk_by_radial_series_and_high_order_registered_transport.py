"""Refine one returned pole IVP and continue its actual Smyth meridians beyond the rim.

The original shooting parameters are immutable. The degree expansion supplies
the value at any new radial parameter. Frame/position are advanced at higher
order in true meridian distance and all physical checks differentiate one map.
"""
import hashlib
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly

import r938_fit_a_complete_wide_sphere_with_the_full_positive_disk_clamped_at_its_physical_rim as hard
import r938_restore_the_positive_nonrotational_polar_disk_as_one_bounded_Cartesian_donor as archived


def radial_series(W,degree):
    # w(q)=sum a_n(q²/4.5)^n, 4[(q²)w_(q²)]'=−sinh w.
    a=np.zeros(degree+1);sh=a.copy();ch=a.copy()
    a[0]=W;sh[0]=np.sinh(W);ch[0]=np.cosh(W)
    order=np.arange(1,degree+1,dtype=float)
    for n in range(1,degree+1):
        a[n]=-4.5*sh[n-1]/(4*n*n)
        weighted=order[:n]*a[1:n+1]
        sh[n]=weighted@ch[n-1::-1]/n
        ch[n]=weighted@sh[n-1::-1]/n
    return a


def radius_clip(jets,start,limit):
    """C4 radial map. The whole ball is preserved independently of a sampled maximum."""
    X=jets[0];r=np.linalg.norm(X,axis=-1,keepdims=True)
    if r.min()<1e-7:raise ValueError('Polar donor at an unexpected origin')
    a=limit-start;d=np.maximum(0.,r-start);g=(1+(d/a)**4)**(-.25)
    rho=np.where(r>start,start+d*g,r)
    prime=np.where(r>start,g**5,1.)
    second=np.where(r>start,-5*d**3*g**9/a**4,0.)
    l=rho/r;lp=(prime-l)/r;lpp=(second-2*lp)/r
    square=hard.multiply(jets,jets,inner=True)
    rt=square[1]/(2*r);ru=square[2]/(2*r)
    rtt=(square[3]/2-rt**2)/r;rtu=(square[4]/2-rt*ru)/r;ruu=(square[5]/2-ru**2)/r
    lf=[l,lp*rt,lp*ru,lpp*rt*rt+lp*rtt,lpp*rt*ru+lp*rtu,lpp*ru*ru+lp*ruu]
    return hard.multiply(lf,jets),float(r.max()),int(np.sum(r>start))


class RefinedDisk(archived.ShallowDisk):
    def __init__(self,path,sha,P,height,L,n,panels,degree,rtol,*,clip_start):
        path=Path(path)
        if hashlib.sha256(path.read_bytes()).hexdigest()!=sha:raise ValueError('Changed registered disk')
        with np.load(path,allow_pickle=False) as f:
            q_old,w_old,wp_old=f['s'].copy(),f['w'].copy(),f['ws'].copy()
            self.c=float(f['c']);self.w0=float(w_old[0]);self.qrim=float(q_old[-1])
            self.rim=float(P*f['travel'][-1]);self.original_arc=P*f['travel'][f['spatial_ring_indices']]
            self.sign=int(f['angle_sign'])
        if not (.18<self.w0<.20 and .57<self.c<.60 and 1.08<self.qrim<1.11 and self.sign==1):
            raise ValueError('Unexpected frozen pole data')
        self.P=P;self.height=height;self.L=L;self.degree=degree
        self.clip_start=float(clip_start)
        if not (0<self.clip_start<self.L):raise ValueError('Invalid radial contraction threshold')
        self.extension_linear=.21;self.extension_width=.08
        self.extra=self.extension_linear+self.extension_width/2
        self.arc=np.r_[np.linspace(0,self.rim,panels+1),self.rim+np.linspace(0,self.extra,panels//2+1)[1:]]
        series=radial_series(self.w0,degree)
        self.series=series
        def wq(q):
            return np.polynomial.polynomial.polyval(q*q/4.5,series)
        qsol=solve_ivp(lambda a,y:[2*self.c/P*np.exp(-wq(y[0])/2)],(0.,self.arc[-1]),[0.],
                      method='DOP853',rtol=rtol,atol=rtol/30,dense_output=True)
        if not qsol.success:raise ValueError(qsol.message)
        self.q_of_arc=qsol.sol
        self.q=self.q_of_arc(self.arc)[0]
        top=float(self.q.max())
        if top>=2.0:raise ValueError('Radial series evaluation left the specified convergence domain')
        change=np.polynomial.polynomial.polyder(series)
        qr=float(self.q_of_arc(self.rim)[0]);wr=float(wq(qr))
        dwr=2*qr/4.5*float(np.polynomial.polynomial.polyval(qr**2/4.5,change))
        self.reconstruction=dict(q_at_old_rim=qr,w_at_old_rim=wr,
            p_at_old_rim=qr*np.exp(wr/2)*P/(2*self.c),v_in_at_old_rim=-1-qr*dwr/2,
            old_q_at_rim=self.qrim,old_w_max_abs=float(np.max(abs(wq(q_old)-w_old))),
            old_wprime_max_abs=float(np.max(abs((2*q_old/4.5)*np.polynomial.polynomial.polyval(q_old*q_old/4.5,change)-wp_old))),
            qmax=top,degree=degree,numerical_tail_formula=.6*(top**2/4.5)**(degree+1),
            scope='Tail of the exact real recurrence. Floating coefficient/evaluation errors and transport are independently measured.')
        self.harm=np.arange(n//2+1)
        self.u=2*np.pi*np.arange(n)/n;u=self.u
        z=np.zeros_like(u);one=np.ones_like(u)
        e=np.stack((-np.sin(u),np.cos(u),z),axis=-1)
        T=np.stack((-np.cos(u),-np.sin(u),z),axis=-1)
        N=np.stack((z,z,-one),axis=-1)
        X=np.stack((z,z,height*one),axis=-1)
        F0=np.stack((e,T,N,X),axis=1)
        cp=self.c/P;co=np.cos(2*u);si=np.sin(2*u)
        def rhs(a,flat):
            ee,tt,nn,_=np.moveaxis(flat.reshape(n,4,3),1,0)
            aa=cp*np.exp(-wq(self.q_of_arc(a)[0]))
            m=(-aa*si)[:,None];normal=(cp-aa*co)[:,None]
            return np.stack((-m*nn,-normal*nn,m*ee+normal*tt,-tt),axis=1).ravel()
        sol=solve_ivp(rhs,(0.,self.arc[-1]),F0.ravel(),t_eval=self.arc,
                      method='DOP853',rtol=rtol,atol=rtol/40)
        if not sol.success:raise ValueError(sol.message)
        e,T,N,X=np.moveaxis(sol.y.T.reshape(len(self.arc),n,4,3),2,0)
        self.w=wq(self.q);aa=cp*np.exp(-self.w[:,None]);normal=cp-aa*co
        self.frame_checks=dict(nfev=sol.nfev,unit=float(np.max(abs(hard.previous.dot(N,N)-1))),
                               orthogonality=float(np.max(abs(hard.previous.dot(e,T)))))
        self.gw=(e,T,N,X)
        make=np.stack((X,-T,normal[:,:,None]*N),axis=1)
        coeff=np.array([[archived._coeff(v) for v in row] for row in make])
        observed=coeff.copy()
        odd=self.harm%2==1;coeff[:,:,~odd,:2]=0;coeff[:,:,odd,2]=0
        coeff[:,:,:,0]=coeff[:,:,:,0].real;coeff[:,:,:,1]=1j*coeff[:,:,:,1].imag
        coeff[:,:,:,2]=coeff[:,:,:,2].real
        self.symmetry_projection_frobenius=float(np.linalg.norm(observed-coeff))
        coeff[0]=0;coeff[0,0,0,2]=height
        coeff[0,1,1,0]=1.;coeff[0,1,1,1]=-1j
        coeff[0,2,0,2]=-cp;coeff[0,2,2,2]=cp*np.exp(-self.w0)
        self.co=coeff;self.boundary=coeff[-1].copy()
        dh=np.diff(self.arc)[:,None,None]
        poly=np.stack((coeff[:-1,0],coeff[:-1,0]+dh*coeff[:-1,1]/5,
             coeff[:-1,0]+2*dh*coeff[:-1,1]/5+dh**2*coeff[:-1,2]/20,
             coeff[1:,0]-2*dh*coeff[1:,1]/5+dh**2*coeff[1:,2]/20,
             coeff[1:,0]-dh*coeff[1:,1]/5,coeff[1:,0]))
        self.poly=BPoly(poly,self.arc,extrapolate=False)
        self.polar_curvatures=cp*np.array([1.-np.exp(-self.w0),1.+np.exp(-self.w0)])

    def _arc_jets(self,dist):
        d=dist-self.rim;xx=np.clip((d-self.extension_linear)/self.extension_width,0.,1.)
        ext=self.extension_linear+self.extension_width*(xx-xx**3+xx**4/2)
        outside=d>self.extension_linear
        q=np.where(outside,self.rim+ext,dist)
        dq=np.where(outside,1-3*xx**2+2*xx**3,1.)
        ddq=np.where(outside,(-6*xx+6*xx**2)/self.extension_width,0.)
        return np.clip(q,0.,self.arc[-1]),dq,ddq

    def evaluate(self,t,u,pole_time,pace=1.,rotation=0,clip=True):
        t=np.asarray(t);u=np.asarray(u)
        if u.ndim==1:u=np.broadcast_to(u,(len(t),len(u)))
        if t.max()>pole_time+2e-14 or pace<=0 or rotation not in (0,1):raise ValueError('Invalid polar material')
        s,ds,dds=self._arc_jets(pace*(pole_time-t))
        c=self.poly(s);c1=self.poly(s,nu=1);c2=self.poly(s,nu=2)
        vt=(-pace*ds)[:,None,None]
        coeffs=(c,vt*c1,vt**2*c2+(pace**2*dds)[:,None,None]*c1)
        result=[np.empty(u.shape+(3,)) for _ in hard.ORDERS]
        phi=np.pi/2*rotation
        for start in range(0,len(t),8):
            sl=slice(start,min(start+8,len(t)));k=self.harm
            ex=np.exp(1j*(u[sl,:,None]-phi)*k)
            for i,(a,b) in enumerate(hard.ORDERS):
                v=np.einsum('tuk,tkc->tuc',ex*(1j*k)**b,coeffs[a][sl],optimize=True).real
                if rotation:v=v[:,:,[1,0,2]]*np.array([-1.,1.,1.])
                result[i][sl]=v
        if clip:return radius_clip(result,self.clip_start,self.L)
        return result,float(np.linalg.norm(result[0],axis=-1).max()),0

    def eval(self,t,u,pole_time,pace=1.,rotation=0):
        return self.evaluate(t,u,pole_time,pace,rotation)[0]

    def native_audit(self):
        # These are independent archived physical frame formulas, including the
        # two angular derivatives of the *same* clipped Cartesian position.
        s=self.arc[:np.searchsorted(self.arc,self.rim+.21,side='right')]
        n=len(s);e,T,N,X=[v[:n] for v in self.gw]
        q=self.q[:n];w=self.w[:n];der=np.polynomial.polynomial.polyder(self.series)
        wq=2*q/4.5*np.polynomial.polynomial.polyval(q*q/4.5,der)
        p=q*np.exp(w/2)*self.P/(2*self.c);v=-1-q*wq/2
        c=self.c/self.P;a=c*np.exp(-w[:,None])
        m=-a*np.sin(2*self.u);l=c+a*np.cos(2*self.u);normal=c-a*np.cos(2*self.u)
        P=p[:,None,None];V=v[:,None,None]
        expected=[X,T,P*e,normal[...,None]*N,V*e+P*m[...,None]*N,
                  -P*V*T+P*P*l[...,None]*N]
        values,rr,_=self.evaluate(hard.END-s,self.u,hard.END,clip=False)
        return dict(stations=n,angles=len(self.u),raw_origin_max=rr,
             interpolated_minus_independent_GW_six=[float(np.linalg.norm(v-z,axis=-1).max())
                 for v,z in zip(values,expected,strict=True)])
