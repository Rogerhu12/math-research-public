"""Physical latitude length normalization for a literal fitted Cartesian waist.

The continuous map uses exact full-period integrals. A finite angle FFT evaluates
the speed and its primitives below. All six point jets use the native position
at the inverse angle. No finite differences enter a computed position jet.
"""
import argparse
import functools
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np


def module(name):
    path=Path(__file__).with_name(name+'.py')
    spec=importlib.util.spec_from_file_location(name,path)
    result=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


W=module('3f95_short_waist_complete_metric_jets')
R=module('3f95_strong_waist_complete_rolled_shoulder')
END=np.pi/3
TWOPI=2*np.pi


def dot(a,b):
    return np.einsum('...k,...k->...',a,b)


def norm(v):
    return np.linalg.norm(v,axis=-1)


def integral_coefficients(values):
    """Oscillatory primitive, including its value at the material origin."""
    n=len(values)
    c=np.fft.rfft(values)/n
    k=np.arange(1,len(c))
    primitive=2*c[1:]/(1j*k)
    if n%2==0:
        primitive[-1]*=.5
    return c[0].real,primitive


class Family:
    def __init__(self,native,reference,nodes=256):
        self.original=W.Waist(native,reference)
        self.m=self.original.m
        self.h,self.flat,self.rf,self.width,self.bs=self.m.h,self.m.flat,self.m.rf,self.m.width,self.m.bs
        if nodes<=2*max(len(t[0].ks) for t in (self.original.field,self.original.reference))+4:
            raise ValueError('quadrature has fewer nodes than the original position spectrum needs')
        self.nodes=nodes
        self.frequencies=np.arange(1,1+nodes//2)
        self.grid=TWOPI*np.arange(nodes)/nodes
        self.identity=dict(native=self.original.field_id,metric=self.original.metric_id,
                           native_archive=hashlib.sha256(native.read_bytes()).hexdigest(),
                           reference_archive=hashlib.sha256(reference.read_bytes()).hexdigest(),
                           construction='physical-XYZ-full-latitude-normalization-and-material-arclength',
                           source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())

    def active(self,j,x):
        return j in (0,5) or (j==1 and self.rf-self.flat*x>self.m.ri) or (j==4 and 1+self.flat*x>self.m.ri)

    @functools.lru_cache(maxsize=512)
    def row(self,j,x):
        raw=self.original._jets(j,[x],self.grid,0.,self.original.field,False)[0]
        ref=self.original._jets(j,[x],self.grid,0.,self.original.reference,False)[0]
        p,v,u,a,b,d=np.moveaxis(raw,-2,0)
        _,_,ur,ar,br,dr=np.moveaxis(ref,-2,0)
        speed=norm(u)
        T=u/speed[:,None]
        ws=dot(T,b)
        bperp=b-ws[:,None]*T
        dperp=d-dot(T,d)[:,None]*T
        second=(dot(bperp,bperp)-dot(a,dperp))/speed
        means,primitives=zip(*(integral_coefficients(z) for z in (speed,ws,second)))
        # The boundary term T.A drops from the full angular mean.
        z0=dot(T[0],a[0])
        g=dot(ur,ur).mean()
        gx=2*dot(ur,br).mean()
        gxx=2*(dot(br,br)-dot(ar,dr)).mean()
        target=np.sqrt(g)
        tx=gx/(2*target)
        txx=gxx/(2*target)-tx*tx/target
        length,lx,lxx=means
        sig=target/length
        ds=(tx-sig*lx)/length
        dds=(txx-sig*lxx-2*ds*lx)/length
        return np.array(means),np.stack(primitives),z0,(sig,ds,dds),np.stack([p.mean(0),v.mean(0),a.mean(0)])

    def one(self,j,x,az):
        mu,prim,z0,sv,center=self.row(j,float(x))
        q=az.copy()
        # Integral at q minus its value at zero; retain q as an unwrapped longitude.
        def evaluate(q):
            ex=np.exp(1j*np.outer(q,self.frequencies))
            value=mu[:,None]*q+np.real(prim@(ex-1).T)
            w=mu[0]+np.real((1j*self.frequencies*prim[0])@ex.T)
            return value,w
        for _ in range(5):
            lg,ww=evaluate(q)
            dif=(lg[0]-mu[0]*az)/ww
            q-=dif
            if np.max(np.abs(dif))<3e-15:break
        lg,_=evaluate(q)
        p,v,u,a,b,d=np.moveaxis(self.original._jets(j,[x],q,0.,self.original.field,False)[0],-2,0)
        w=norm(u)
        T=u/w[:,None]
        wx,wq=dot(T,b),dot(T,d)
        fxx=lg[2]+dot(T,a)-z0
        qx=(az*mu[1]-lg[1])/w
        qu=mu[0]/w
        qxx=(az*mu[2]-fxx-2*wx*qx-wq*qx**2)/w
        qxu=(mu[1]-(wx+wq*qx)*qu)/w
        quu=-wq*qu**2/w
        sx,su,sxx,sxu,suu=(z[:,None] for z in (qx,qu,qxx,qxu,quu))
        sig,ds,dds=sv
        cc,cv,ca=center
        vr=v+u*sx
        vu=u*su
        return np.array([cc+sig*(p-cc),cv+ds*(p-cc)+sig*(vr-cv),sig*vu,
                         ca+dds*(p-cc)+2*ds*(vr-cv)+sig*(a+2*b*sx+d*sx**2+u*sxx-ca),
                         ds*vu+sig*((b+d*sx)*su+u*sxu),sig*(d*su**2+u*suu)])

    def six(self,j,x,u,h=0.):
        x=np.atleast_1d(np.asarray(x,float))
        u=np.atleast_1d(np.asarray(u,float))
        output=np.moveaxis(self.original.jets(j,x,u,h),-2,0)
        co,si=np.cos(h),np.sin(h)
        rot=np.array([[co,si,0.],[-si,co,0.],[0.,0.,1.]])
        for i,t in enumerate(x):
            if self.active(j,t):
                output[:,i]=self.one(j,t,u-h)@rot
        return output


def score(f,n,nu,nt):
    x=np.unique(np.r_[np.linspace(0.,1.,n),(np.arange(n)+.311)/n])
    u=TWOPI*(np.arange(nu)+.219)/nu
    accounts=[]
    for j in range(6):
        g=f.original.geometry(j,x,u)[0]
        L=np.linalg.cholesky(g)
        best=np.zeros(5)
        where=[None]*5
        for t in np.linspace(0,END,nt):
            _,v,w,a,b,d=f.six(j,x,u,t)
            av,bv,dv=dot(v,v),dot(v,w),dot(w,w)
            ax=v/L[...,0,0,None]
            bx=(w-ax*L[...,1,0,None])/L[...,1,1,None]
            ee,ff,gg=dot(ax,ax)-1,dot(ax,bx),dot(bx,bx)-1
            spec=(abs(ee+gg)+np.hypot(ee-gg,2*ff))/2
            normal=np.cross(v,w)
            area=norm(normal)
            normal/=area[...,None]
            l,m,n2=dot(a,normal),dot(b,normal),dot(d,normal)
            mean=(l*dv-2*m*bv+n2*av)/(2*area**2)
            k=abs(mean)+np.sqrt(np.maximum(0,mean*mean-(l*n2-m*m)/area**2))
            for i,z in enumerate([spec,k,abs(ee),abs(ff),abs(gg)]):
                if z.max()>=best[i]:
                    best[i]=float(z.max())
                    ii,kk=np.unravel_index(z.argmax(),z.shape)
                    where[i]=[float(x[ii]),float(u[kk]),float(t)]
        accounts.append(dict(chart=j,maxima=best.tolist(),where=where))
    return accounts


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('native',type=Path);parser.add_argument('reference',type=Path)
    parser.add_argument('--nodes',type=int,default=256)
    parser.add_argument('--grid',type=int,nargs=3,default=(31,97,5))
    o=parser.parse_args()
    p=Family(o.native,o.reference,o.nodes)
    report=R.checks(p)
    if report['analytic_six_fd']>1e-6 or max(report['adjacent_position'],report['arclength_first_and_all_seconds'])>3e-10:
        raise ArithmeticError(('C2 joining or physical differentiation failed',report))
    print(json.dumps(dict(stage='fitted-parallel-length-true-jets',identity=p.identity,quadrature=o.nodes,checks=report)),flush=True)
    rows=score(p,*o.grid)
    print(json.dumps(dict(stage='fitted-parallel-length-actual-six-chart-gram',charts=rows,whitened='spectral,K,E,F,G',grid=o.grid,continuous_upper=False)),flush=True)


if __name__=='__main__':main()
