"""Broad exact mode-two meridians and unrestricted local rotation axes.
Each word fixes the underlying physical input, then tests all finite phases.
The coframe is pointwise isometric. Its developed XYZ, right rim and full
metric are checked on a separate radial/angular grid.
"""
import hashlib
import json
import os
from pathlib import Path

import numpy as np
from numpy.polynomial import Chebyshev
from scipy.integrate import cumulative_simpson, quad
from scipy.interpolate import CubicSpline
from scipy.linalg import lstsq
from scipy.special import hyp1f1

PI=np.pi
MOD=2
ELL=MOD**2
def unit_vectors(q):
    er=np.stack((np.cos(q),np.sin(q),np.zeros_like(q)),axis=-1)
    et=np.stack((-np.sin(q),np.cos(q),np.zeros_like(q)),axis=-1)
    ez=np.zeros_like(er);ez[...,2]=1.
    return er,et,ez

def angular_derivative(x):
    n=x.shape[1]
    k=np.fft.fftfreq(n,1/n).reshape((1,n)+(1,)*(x.ndim-2))
    return np.fft.ifft(np.fft.fft(x,axis=1)*(1j*k),axis=1).real

class Profile:
    def __init__(self,u,tilt,eps,relief):
        self.u=u;self.L=1-u;self.c=tilt;self.eps=eps
        self.offset=-u*u/(4*self.L)
        def moment(j,x):
            return x**(j+1)*hyp1f1(j+1,j+2,-tilt*x)/(j+1)
        self.moment=moment
        lo=moment(1,1.)-moment(2,1.)
        hi=moment(2,1.)-2*moment(3,1.)+moment(4,1.)
        self.k=((u*u+np.exp(-tilt))/(4*self.L**2)-lo)/hi
        if self.k<=-4:raise ValueError("Interior J sign changes")
        def regular_log(x):
            r=u+self.L*x
            F,Fp,Fpp,J=self.fields(x)
            return -self.L*Fpp/J-2/x+2/(1-x)
        # Chebyshev roots avoid dividing by the removable endpoint singularities.
        Lg=Chebyshev.interpolate(regular_log,92,domain=[0,1])
        prim=Lg.integ()
        def raw(x):
            return (x*(1-x))**2*np.exp(prim(x)-prim(.5))
        self.normal=self.L*quad(raw,0,1,epsabs=1e-12,epsrel=2e-12)[0]
        self.ad=Chebyshev.interpolate(lambda x:raw(x)/self.normal,128,domain=[0,1])
        self.a0=self.ad.integ()*self.L
        xs=np.linspace(0,1,2049)
        self.scale=relief/np.max(abs(self.fields(xs)[0]))
        self.reconstruction=float(np.max(abs(self.ad(xs)-raw(xs)/self.normal)))
        xx=xs[1:-1];F,Fp,Fpp,J=self.fields(xx)
        self.first_res=float(np.max(abs(self.ad(xx)*Fpp+self.ad.deriv()(xx)/self.L*J))*self.scale)
    def fields(self,x):
        r=self.u+self.L*x;m=self.moment
        h=x*(1-x);hp=1-2*x
        A=m(1,x)-m(2,x)+self.k*(m(2,x)-2*m(3,x)+m(4,x))
        F=r**4*(self.offset+self.L*A)
        p=np.exp(-self.c*x)*h*(1+self.k*h)
        dp=np.exp(-self.c*x)*(hp*(1+2*self.k*h)-self.c*h*(1+self.k*h))/self.L
        J=r**4*p
        Jp=4*r**3*p+r**4*dp
        Fp=J+4*F/r
        Fpp=Jp+4*(Fp-F/r)/r
        return F,Fp,Fpp,J
    def jets(self,x,q):
        xx,qq=np.meshgrid(x,q,indexing="ij")
        r=self.u+self.L*xx
        F,Fp,Fpp,_=self.fields(xx)
        F*=self.scale;Fp*=self.scale
        er,et,ez=unit_vectors(qq)
        s=np.sin(2*qq);c=np.cos(2*qq)
        a=self.a0(xx)-self.a0(0);ap=self.ad(xx)
        ap=np.where((xx==0)|(xx==1),0.,ap)
        omega=-ap[...,None]*et+(ap*Fp*s/2)[...,None]*ez
        X=r[...,None]*er+(F*c)[...,None]*ez
        Xr=er+(Fp*c)[...,None]*ez
        Xq=r[...,None]*et-(2*F*s)[...,None]*ez
        Vh=ap*(4*F-r*Fp)/3
        Y=Vh[...,None]*(-c[...,None]*er+(s/2)[...,None]*et)+a[...,None]*ez
        return X,Y,omega,Xr,Xq,er,et,ez

def rot(v,x):
    w=np.cross(v,x)
    return x+2*(w+np.cross(v,w))/(1+np.sum(v*v,axis=-1,keepdims=True))

class Trial:
    def __init__(self,profile,nr,nq,degree,harmonic):
        self.r=np.linspace(profile.u,1,nr);x=(self.r-profile.u)/profile.L
        self.q=2*PI*np.arange(nq)/nq
        X,Y,w,Xr,Xq,er,et,ez=profile.jets(x,self.q)
        self.plus=X+profile.eps*Y;self.minus=X-profile.eps*Y
        self.w=profile.eps*w;self.e=profile.eps
        self.Ar=Xr+np.cross(self.w,Xr);self.Aq=Xq+np.cross(self.w,Xq)
        self.g0=self.gram(self.Ar,self.Aq)
        self.norm=np.maximum(np.linalg.norm(self.Aq,axis=-1),.05)
        cols=[]
        for j in range(degree):
            rad=(x*(1-x))**2*16*Chebyshev.basis(j)(2*x-1)
            for k in range(harmonic+1):
                c=np.cos(2*k*self.q);s=np.sin(2*k*self.q)
                for a,f in ((et,c),(er,s),(ez,s)):
                    if not k and a is not et:continue
                    cols.append(a*rad[:,None,None]*f[None,:,None])
        self.B=np.array(cols);self.p=len(cols)
    def gram(self,A,B):
        return np.stack((np.sum(A*A,axis=-1),np.sum(A*B,axis=-1),np.sum(B*B,axis=-1)),axis=-1)
    def integrate(self,A):
        return cumulative_simpson(A,x=self.r,axis=0,initial=0.)
    def curl(self,t,c,with_j=False,report=False):
        v=-t*self.w+np.einsum('i,irqk->rqk',c,self.B)
        R=rot(v,self.Ar);T=rot(v,self.Aq)
        P=self.plus[:1]+self.integrate(R)
        Q=angular_derivative(P)
        end=self.plus[-1].copy();end[:,2]-=2*t*self.e
        d=(Q-T)/self.norm[...,None]
        side=P[-1]-end
        # The unweighted right rim is mandatory. Balancing changes only the search.
        residual=np.r_[d.ravel()/np.sqrt(d.size),2*side.ravel()/np.sqrt(side.size)]
        if report:
            G=self.gram(R,Q);g=self.g0
            errs=(abs(G[...,0]-g[...,0])/g[...,0],abs(G[...,1]-g[...,1])/np.sqrt(g[...,0]*g[...,2]),abs(G[...,2]-g[...,2])/g[...,2])
            N=np.cross(R,Q);area=np.linalg.norm(N,axis=-1)
            N/=np.maximum(area,1e-12)[...,None]
            def sec(d):return np.sum(d*N,axis=-1)
            ar=sec(CubicSpline(self.r,R,axis=0)(self.r,1))
            aq=sec(angular_derivative(R));bq=sec(angular_derivative(Q))
            det=np.maximum(area**2,1e-22);tr=(G[...,2]*ar-2*G[...,1]*aq+G[...,0]*bq)/det
            kg=(ar*bq-aq**2)/det
            C=float(np.max((abs(tr)+np.sqrt(np.maximum(0.,tr*tr-4*kg)))/2))
            return dict(G=[float(np.max(q)) for q in errs],curvature=C,
                   rim=float(np.max(np.linalg.norm(side,axis=-1))),coframe=float(np.max(abs(d))),
                   jac_xy_min=float(np.min(np.cross(R,Q)[...,2]/self.r[:,None])),
                   area_min=float(area.min()),height_extent=[float(P[...,2].min()),float(P[...,2].max())],
                   endpoint_position=float(np.max(np.linalg.norm(P-(self.plus if t==0 else self.minus),axis=-1))) if t in (0,1) else None)
        if not with_j:return residual
        den=1+np.sum(v*v,axis=-1)
        def DR(V,A):
            va=np.cross(v,A)
            w=np.cross(V,A)
            numerator=va+np.cross(v,va)
            vd=np.sum(v*V,axis=-1)
            return 2*(w+np.cross(V,va)+np.cross(v,w))/den[...,None]-4*numerator*vd[...,None]/den[...,None]**2
        matrices=[]
        # Each column derivative retains all three rotation components and the
        # true integrated right pose. No finite-differenced geometry is fitted.
        for direction in self.B:
            dR=DR(direction,self.Ar);dT=DR(direction,self.Aq)
            dP=self.integrate(dR);dq=(angular_derivative(dP)-dT)/self.norm[...,None]
            matrices.append(np.r_[dq.ravel()/np.sqrt(d.size),2*dP[-1].ravel()/np.sqrt(side.size)])
        return residual,np.array(matrices).T

def run(p,config):
    nr,nq,j,k,tries=config
    tr=Trial(p,nr,nq,j,k);held=Trial(p,2*nr+1,2*nq,j,k)
    rows=[];c=np.zeros(tr.p)
    for i in range(9):
        t=i/8
        if i in (0,8):c=np.zeros(tr.p)
        elif i==1:c=np.zeros(tr.p)
        accepted=0
        if i not in (0,8):
            for it in range(tries):
                y,J=tr.curl(t,c,True)
                scale=np.maximum(np.linalg.norm(J,axis=0),1e-10)
                delta=lstsq(J/scale,-y,cond=2e-9,lapack_driver='gelsd')[0]/scale
                # Limit trial distance only, allowing subsequent full-size steps.
                length=max(1.,np.linalg.norm(delta)/3.)
                delta/=length
                for step in (1.,.5,.25,.125,.0625,.03125,.015625):
                    z=tr.curl(t,c+step*delta)
                    if z@z<y@y*(1-2e-12):
                        c+=step*delta;accepted+=1;break
                else:break
        row=dict(t=t,accepted=accepted,coefficients=c.tolist(),check=held.curl(t,c,report=True))
        if i in (0,8):
            row['known_endpoint_guard']=bool(row['check']['endpoint_position']<.002 and max(row['check']['G'])<.007)
            if not row['known_endpoint_guard']:print('ENDPOINT_CALIBRATION_FAILURE',t,row['check'],flush=True)
        rows.append(row)
    print("FRAME",config,"G/C/rim",[(r["t"],max(r["check"]["G"]),r["check"]["curvature"],r["check"]["rim"]) for r in rows],flush=True)
    return dict(configuration=config,rows=rows)

def main():
    # All radii use outer radius one, and all physical displacements are fixed.
    name=os.environ['SCIENCE_INPUT']
    options={'wide-flat':(.29,0.,.475,.035),'wide-balanced':(.29,4.,.475,.075),
             'wide-inward':(.34,8.,.49,.075),'wide-tilted':(.25,10.,.475,.105)}
    u,c,e,rel=options[name]
    out=dict(input=name,u=u,outer=1.,tilt=c,eps=e,graph_relief=rel,source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    try:p=Profile(u,c,e,rel)
    except ValueError as exc:
        out['domain_failure']=str(exc)
    else:
        out.update(k=p.k,scale=p.scale,numerical_first_res=p.first_res,normalized_slope_reconstruction=p.reconstruction,rows=[])
        print("PROFILE",name,u,c,e,rel,p.k,p.scale,p.first_res,p.reconstruction,flush=True)
        for config in [(33,24,4,2,9),(49,36,7,4,11)]:
            out['rows'].append(run(p,config))
    Path('full-return.json').write_text(json.dumps(out,separators=(',',':'),allow_nan=False)+'\n')
if __name__=='__main__':main()
