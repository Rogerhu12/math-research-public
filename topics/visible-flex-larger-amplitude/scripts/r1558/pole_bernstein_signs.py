"""Search exact, regular-pole mode-two midpoint disks for compatible endpoint signs.
The finite samples are candidate screening only. An actual exact endpoint pair
is provided analytically for every positive Bernstein parameter word.
"""
import hashlib,json,math,os
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial as Poly
from scipy.integrate import cumulative_simpson
from scipy.optimize import least_squares

def polyval(c,x):
    return np.polynomial.polynomial.polyval(x,c)
def basis(n):
    u=Poly([0.,1.]);v=Poly([1.,-1.])
    return [math.comb(n,k)*u**k*v**(n-k) for k in range(n+1)]

class Input:
    def __init__(self,degree,nr,nq):
        self.n=degree;self.b=basis(degree)
        self.x=np.linspace(0,1,nr);self.r=np.sqrt(self.x)
        self.q=np.linspace(0,np.pi/2,nq)
        self.co=np.cos(2*self.q)[None,:];self.si=np.sin(2*self.q)[None,:]
        self.dense=np.linspace(0,1,513)
        # Include true material origin and boundary and all angular symmetry extrema.
        self.r2=self.r[:,None]
    def profile(self,z):
        n=self.n;h=Poly([0.])
        bc=np.r_[1.,1+1/n,np.exp(z[:n-1])]
        for b,f in zip(bc,self.b):h=h+b*f
        Q=Poly([1.,-1.])*h
        coeff=Q.coef.copy()
        for k in range(len(coeff)):
            coeff[k]=0 if k==1 else -coeff[k]/(k-1)
        coeff[1]= -sum(coeff)-h(1.)
        P=Poly(coeff)
        x=Poly([0.,1.])
        Fdd=2*P+10*x*P.deriv()+4*x*x*P.deriv(2)
        num=Fdd-2*Q+8*x*h
        pol,rem=divmod(num,4*x*(1-x))
        if abs(rem.coef).max()>5e-7:raise ArithmeticError("endpoint division consistency")
        dd=self.dense
        gp=pol(dd)/h(dd)
        lv=cumulative_simpson(gp,x=dd,initial=0.)
        lv-=np.max(lv)
        raw=(1-dd)**2*np.exp(lv)
        norm=float(cumulative_simpson(raw,x=dd,initial=0.)[-1]/2)
        # Independent final guard handles overflow, physical regularity and charts.
        if not np.isfinite(norm) or norm<1e-12:raise ValueError("unresolved positive profile")
        T=(1-self.x)**2*np.exp(np.interp(self.x,dd,lv))/norm
        ex=np.exp(np.interp(self.x,dd,lv))/norm
        Tx=ex*(-2*(1-self.x)+(1-self.x)**2*pol(self.x)/h(self.x))
        return P,Q,Fdd,T,Tx,bc,gp,norm
    def geometry(self,z,e,summary=False):
        P,Q,Fdd,T,Tx,bc,gp,norm=self.profile(z)
        x=self.x;r=self.r;co=self.co;si=self.si;R=self.r2
        sig=np.exp(z[-1])
        px=P(x);dpx=P.deriv()(x)
        F=x*px;fp=2*r*(px+x*dpx);J=-2*r*Q(x)
        # Objects in the orthonormal horizontal polar frame; all r=0 ratios
        # are represented analytically, avoiding a cutoff at the material pole.
        fx=(sig*fp)[:,None]*co;fy=(-2*sig*r*px)[:,None]*si
        l=(sig*Fdd(x))[:,None]*co
        m=(-2*sig*(px+2*x*dpx))[:,None]*si
        n=(-2*sig*Q(x))[:,None]*co
        apr=r*T;app=T+2*x*Tx
        a=apr[:,None];aa=app[:,None];at=T[:,None]
        wz=a*(sig*fp)[:,None]*si/2
        W2=a*a+wz*wz;G=1+fx*fx+fy*fy
        WN2=(wz+a*fy)**2/G
        L2=(1+e*e*W2)/(1+e*e*WN2)
        t1=np.sqrt(L2/G);t2=e/t1
        Hxx=1+fx*fx;Hxy=fx*fy;Hyy=1+fy*fy
        wx=wz*fx;wy=-a+wz*fy
        gr=(1+e*e*W2)*Hxx-e*e*wx*wx
        gq=(1+e*e*W2)*Hyy-e*e*wy*wy
        gm=(1+e*e*W2)*Hxy-e*e*wx*wy
        detg=gr*gq-gm*gm
        gK=(t1*t1*(l*n-m*m)+t2*t2*aa*at)/detg
        # Rising portions of a produce an opposite-sign positive component
        # exactly when their common Gaussian curvature is positive.
        bad=np.maximum(np.where(aa>0,gK,0.),0.)
        C=np.zeros_like(gK)
        for v in [-1.,1.]:
            xx=t1*l+v*t2*aa;xy=t1*m;yy=t1*n+v*t2*at
            tr=(xx*gq-2*xy*gm+yy*gr)/detg
            C=np.maximum(C,.5*(abs(tr)+np.sqrt(np.maximum(0.,tr*tr-4*gK))))
        # Exact determinant of the horizontal projected endpoint map from
        # cof(I +/- e[W])N, with N=(-grad f,1)/sqrt(G).
        light=e*e*wz*(wz+a*fy)
        spin=e*a*fx
        jac=np.minimum(1+light+spin,1+light-spin)
        rimheight=abs(sig*P(1.))
        if summary:
            iu,iq=np.unravel_index(np.argmax(bad),bad.shape)
            ic,jc=np.unravel_index(np.argmax(C),C.shape)
            return dict(bernstein=bc.tolist(),amplitude=sig,pole_slope=float(T[0]),Kpole=float(gK[0,0]),
                        C=float(C[ic,jc]),C_at=[float(r[ic]),float(self.q[jc])],
                        opposite_K=float(bad[iu,iq]),opposite_at=[float(r[iu]),float(self.q[iq])],
                        raw_rank_min=float(jac.min()),rim_height=float(rimheight),max_abs_f=float(np.max(abs(sig*F))),
                        max_analytic_res=float(np.max(abs(app*J+apr*Fdd(x)))),
                        peak_slope=float(np.max(apr)),quadrature_norm=norm)
        return np.r_[np.maximum(C.reshape(-1)-3.75,0.)/4.,
                     np.sqrt(bad.reshape(-1)+.000001)-.001,
                     np.maximum(.20-jac.reshape(-1),0.)*3.,
                     np.maximum(abs(sig*F)-.35,0.)*2.,
                     np.maximum(0.,rimheight-.12)*4.]
def main():
    name=os.environ['SCIENCE_INPUT']
    cfg={'p5':(5,.54,3),'p7':(7,.54,3),'p7-lower':(7,.48,3)}
    deg,e,seeds=cfg[name]
    tr=Input(deg,65,13);test=Input(deg,321,65)
    rows=[]
    for i in range(seeds):
        fr=np.linspace(0,1,deg+1)[2:]
        if i==0:beta=1+fr
        elif i==1:beta=np.exp(2*np.sin(np.pi*fr)-2*fr)
        else:beta=np.exp(-2*np.sin(np.pi*fr)+1.5*fr)
        seed=np.r_[np.log(beta),math.log([.28,.75,.12][i])]
        count=0
        def loss(z):
            nonlocal count
            count+=1
            with np.errstate(over='ignore',invalid='ignore',divide='ignore'):
                try:
                    v=tr.geometry(z,e)
                    if not np.isfinite(v).all():raise ArithmeticError("nonfinite")
                    return v
                except (ValueError,ArithmeticError,np.linalg.LinAlgError):
                    return np.full(3*len(tr.r)*len(tr.q)+len(tr.r)+1,10000.+np.linalg.norm(z))
        result=least_squares(loss,seed,bounds=(np.r_[np.full(deg-1,-5.),-3.],
                     np.r_[np.full(deg-1,4.),2.]),max_nfev=140,ftol=4e-9,gtol=4e-9,xtol=4e-9)
        try:out=test.geometry(result.x,e,True)
        except (ValueError,ArithmeticError) as exc:out={'invalid':str(exc)}
        row=dict(initial=seed.tolist(),controls=result.x.tolist(),nfev=int(result.nfev),cost=float(result.cost),
                 status=int(result.status),calls=count,held=out)
        rows.append(row);print('SIGN',name,i,json.dumps(row),flush=True)
    Path('full-return.json').write_text(json.dumps(dict(eps=e,name=name,
         source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),rows=rows),indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
