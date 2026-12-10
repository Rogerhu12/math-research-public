"""Fit a single physical disk. Common metric functions are computed from its
full latitude, before imposing either remaining pointwise equation. An arbitrary
constant boundary longitude glues to the actual planar rotational cuff.
"""
import json,math
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from directed_cylindrical_hard_geometry import WORDS
from actual_spherical_cylinder import dmat,dq,norm,dot,unit

def antider(v):
    m=v.shape[1];freq=1j*np.fft.fftfreq(m,1/m)
    filt=np.zeros(m,complex);active=freq!=0;active[m//2]=False
    filt[active]=1/freq[active]
    z=np.fft.ifft(np.fft.fft(v,axis=1)*filt[None,:],axis=1).real
    return z-z[:,0:1]

class Surface:
    def __init__(self,raw,n,m,k,deg):
        self.raw=raw;self.k=k;self.deg=deg
        A,R,b,bl,dl,psi,H,dx,tilt,_=raw
        self.tau=(3.82,3.72,3.68)[WORDS.index(raw)]/10
        self.zc=(.5,.5,.535)[WORDS.index(raw)]
        self.D=dmat(n,1);self.D2=dmat(n,2)
        self.u=u=np.linspace(0.,1.,n)
        q=2*np.pi*np.arange(m)/m;self.q=q
        self.er=np.array([np.cos(q),np.sin(q),np.zeros(m)]).T
        self.et=np.array([-np.sin(q),np.cos(q),np.zeros(m)]).T
        self.ez=np.broadcast_to([0,0,1.],(m,3))
        self.rc=R;self.zr=b*(1+.05*np.pi/2)
        self.r0=np.array([[np.cos(tilt),0,np.sin(tilt)],[0,1,0],[-np.sin(tilt),0,np.cos(tilt)]])
        self.fifth=u**3*(10-15*u+6*u*u)
        d=np.clip((1-u)/.16,0,1);t=np.minimum(d,1)
        self.gate=t**12*(1+12*(1-t)+78*(1-t)**2)
        osc=np.zeros_like(t);sel=(t>0)&(t<1)
        osc[sel]=t[sel]**8*(1-t[sel])**4*np.sin(2*np.pi/t[sel])
        self.osc=osc
        self.poly=64*(u*(1-u))[:,None]**3*self.gate[:,None]*np.polynomial.legendre.legvander(2*u-1,deg-1)
        us=np.linspace(0,1,n)[:,None,None]
        self.form=[]
        for a,frame in enumerate((self.er,self.et,self.ez)):
            for j in range(int(a==1),k+1):
                f=np.sin(j*q) if a==1 else np.cos(j*q)
                self.form.append(f[:,None]*frame)
        self.form=np.array(self.form)
        self.nvar=len(self.form)*deg+2

    def at(self,c):
        A,R,b,bl,dl,psi,H,dx,tilt,_=self.raw
        t=self.u;v=(1-t)
        # Clamped analytic prolongations, including all true inner azimuthal Fourier tails.
        y=1+c[0]*(t/(1+3*t**2))
        x=y[:,None]*self.er[None,:,0];yy=y[:,None]*self.er[None,:,1]
        inner=np.stack([np.sin(A*x)/A,yy,(np.cos(A*x)-1)/A],axis=-1)@self.r0.T+[dx,0,H]
        outer=(R-c[1]*(v/(1+3*v*v))+.012*self.osc)[:,None,None]*self.er[None,:,:]+[0,0,self.zr]
        outer[:,:,2]+=.024*self.osc[:,None]
        X=outer+(1-self.fifth)[:,None,None]*self.gate[:,None,None]*(inner-outer)
        return X+np.einsum('nd,dj,jmc->nmc',self.poly,c[2:].reshape(self.deg,-1),self.form,optimize=True)

    def calc(self,c,detail=False):
        X=self.at(c);D=self.D;ds=lambda a:np.einsum('ij,jqa->iqa',D,a)
        Xu=ds(X);Xv=dq(X);Xuv=ds(Xv);Xvv=dq(X,2);Xuu=np.einsum('ij,jqa->iqa',self.D2,X)
        speed=np.maximum(norm(Xv),1e-12);T=Xv/speed[...,None]
        r=speed.mean(axis=1,keepdims=True);A_v=speed/r
        A_u=self.D@antider(A_v-1)
        P=Xu-(A_u*r)[...,None]*T
        m=dot(P,T);mbar=np.mean(m*A_v,axis=1,keepdims=True)
        actual=P-mbar[...,None]*T
        E=dot(actual,actual);E0=(E*A_v).mean(axis=1,keepdims=True)
        f=(m-mbar)/np.sqrt(np.maximum(.01,E0));eg=E/np.maximum(.01,E0)-1
        nor=np.cross(Xu,Xv);area=norm(nor);N=nor/np.maximum(area[...,None],1.e-8)
        G=dot(Xv,Xv);F=dot(Xu,Xv);Eu=dot(Xu,Xu);a=dot(N,Xuu);b=dot(N,Xuv);d=dot(N,Xvv)
        det=np.maximum(area**2,1e-7);H=(G*a+Eu*d-2*F*b)/(2*det);K=(a*d-b*b)/det
        C=abs(H)+np.sqrt(np.maximum(0,H*H-K));rad=norm(X-[0,0,self.zc])
        if detail:
            theta=np.column_stack((np.zeros(len(X)),np.cumsum((A_v[:,1:]+A_v[:,:-1])*(np.pi/len(self.q)),axis=1)))
            gamma_u=(-mbar/r)[:,0];gamma=np.r_[0.,np.cumsum((gamma_u[1:]+gamma_u[:-1])/2*np.diff(self.u))]
            # Independent angular inverse and radial derivative check on reordered XYZ.
            from scipy.interpolate import CubicSpline,PchipInterpolator
            snap=[]
            for i in range(len(X)):
                inv=PchipInterpolator(np.r_[theta[i],2*np.pi],np.r_[self.q,2*np.pi])
                v=inv(np.mod(self.q+gamma[i],2*np.pi))
                curve=CubicSpline(np.r_[self.q,2*np.pi],np.concatenate([X[i],X[i,:1]]),axis=0,bc_type='periodic')
                snap.append(curve(v))
            Y=np.array(snap);Yu=ds(Y);Yq=dq(Y)
            checks=[dot(Yu,Yu)/np.maximum(.01,E0)-1,dot(Yu,Yq)/(np.sqrt(np.maximum(.01,E0))*r),dot(Yq,Yq)/(r*r)-1]
            return dict(directG=[float(np.max(abs(y))) for y in checks],exactClockF=float(np.max(abs(f))),
                        exactClockE=float(np.max(abs(eg))),realC=float(C.max()),radius=float(rad.max()),
                        minArea=float(area.min()),rmin=float(r.min()),gammaFinal=float(gamma[-1]),
                        seamGammaDerivative=[float(gamma_u[0]),float(gamma_u[-1])])
        return np.concatenate([eg.ravel(),1.4*f.ravel(),.11*np.log1p(np.maximum(0,C-1/self.tau)).ravel(),
               1.3*np.maximum(0,rad-5*self.tau).ravel(),2*np.maximum(0,.18-area).ravel(),.02*c[2:]])

def main():
    z=[]
    for i,o in enumerate(WORDS):
        for n,m,k,d,steps in [(23,32,3,3,20),(29,40,4,4,26)]:
            a=Surface(o,n,m,k,d);b=Surface(o,97,128,k,d);c=np.zeros(a.nvar);c[:2]=[2.1,1.7]
            lo=np.full(a.nvar,-1.4);hi=-lo;lo[:2]=.4;hi[:2]=4.
            # Real bending, independent of time. The phase maps and g use this one body.
            ans=least_squares(a.calc,c,bounds=(lo,hi),max_nfev=steps,xtol=1e-11,ftol=1e-11,gtol=1e-11)
            ret=dict(word=i,controls=a.nvar,grid=[n,m],iterBudget=steps,nfev=ans.nfev,status=ans.status,
                initial=b.calc(c,True),coarse=a.calc(ans.x,True),fine=b.calc(ans.x,True))
            print('ARC_RETURN '+json.dumps(ret),flush=True);z.append(dict(ret,c=ans.x.tolist()))
            Path('actual_clock_curves.json').write_text(json.dumps(z))
if __name__=='__main__':main()
