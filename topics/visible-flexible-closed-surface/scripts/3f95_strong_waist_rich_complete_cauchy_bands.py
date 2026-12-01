"""Close four fitted Cauchy bands with true meridian-Hermite displacements on all six waist charts.

The physical family uses the four archived Cartesian Fourier positions and retains the
literal fixed reference metric. The positive fitted arclength in each interior band
is corrected by a quintic zero-two-jet endpoint adjustment to its last archived knot.
Outside, the corrections to the native position and its two arclength derivatives at
the edge are continued by the unique quintic in native meridian arclength having
zero position and first two derivatives at the return edge.
"""
import argparse
import hashlib
import importlib.util
import json
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy.interpolate import BPoly
from numpy.polynomial import Polynomial

spec=importlib.util.spec_from_file_location("join",Path(__file__).with_name("3f95_strong_waist_rich_curved_join_cauchy.py"))
J=importlib.util.module_from_spec(spec)
spec.loader.exec_module(J)
F=J.F
RULES=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
HERMITE=(Polynomial([1,0,0,-10,15,-6]),Polynomial([0,1,0,-6,8,-3]),Polynomial([0,0,.5,-1.5,1.5,-.5]))
STEP=Polynomial([0,0,0,10,-15,6])


class RingBand:
    def __init__(self,waist,archive,chart):
        self.chart=chart
        self.g=J.Branch(waist,chart)
        with np.load(archive,allow_pickle=False) as f:
            if int(f['chart'])!=chart or str(f['metric'])!=waist.metric_id:
                raise ValueError('band on a different chart or reference')
            self.coefficient=f['coefficient']
            self.s=f['arclength']
            self.t=f['t']
            self.reference_sha=str(f['reference_archive'])
            self.settings=(int(f['angular_frequency']),float(f['alpha']),self.coefficient.shape[2])
        self.end=float(self.t[-1])
        self.p=BPoly.from_derivatives(self.s,self.coefficient)
        self.k=np.arange(self.settings[-1])
        self.nodes,self.weights=np.polynomial.legendre.leggauss(8)
        # This table evaluates the defining arclength integral numerically.
        self.edges=np.unique(np.r_[self.t,np.linspace(0,self.end,129)])
        self.cum=np.r_[0.,np.cumsum(self.integrate(self.edges[:-1],self.edges[1:]))]
        self.offset=self.s[-1]-self.cum[-1]
        self.archive_sha=F.sha(archive)

    def integrate(self,left,right):
        middle=(left+right)/2
        radius=(right-left)/2
        t=middle[:,None]+radius[:,None]*self.nodes
        speed=np.concatenate([np.sqrt(self.g.jets(part)[:,0]) for part in np.array_split(t.ravel(),max(1,t.size//96))])
        return radius*(speed.reshape(t.shape)@self.weights)

    @lru_cache(maxsize=40)
    def radial(self,ts):
        t=np.array(ts)
        idx=np.searchsorted(self.edges,t,side='right').clip(1,len(self.edges)-1)-1
        s=self.cum[idx]+self.integrate(self.edges[idx],t)+self.offset*STEP(t/self.end)
        en,et=self.g.jets(t)[:,:2].T
        speed=np.sqrt(en)+self.offset*STEP.deriv(1)(t/self.end)/self.end
        accel=et/(2*np.sqrt(en))+self.offset*STEP.deriv(2)(t/self.end)/self.end**2
        return tuple(self.p(s,nu=i) for i in range(3)),speed,accel

    def jets_t(self,t,u,h,extra=False):
        co,speed,accel=self.radial(tuple(np.array(t,float)))
        exp=np.exp(1j*np.outer(u-h,self.k))
        exp[:,1:]*=2
        c,s=np.cos(h),np.sin(h)
        rot=np.array([[c,s,0],[-s,c,0],[0,0,1]])
        orders=tuple((a,b) for a in range(3) for b in range(3)) if extra else RULES
        result={}
        for a,b in orders:
            c0=co[a]
            if a==1:c0=speed[:,None,None]*c0
            if a==2:c0=speed[:,None,None]**2*c0+accel[:,None,None]*co[1]
            result[a,b]=np.einsum('tkc,uk->tuc',c0,exp*(1j*self.k)**b,optimize=True).real@rot
        return result


class Family:
    def __init__(self,position,reference,folder,modes,inward,outward,inner_return,outer_return):
        self.native=F.W.Waist(position,reference)
        self.arc=self.native.field[0].arc
        self.bands={}
        self.width={j:(inner_return if j in (1,4) else outer_return) for j in (0,1,4,5)}
        self.edge={}
        ref=F.sha(reference)
        for j in (0,1,4,5):
            side='upper' if j<3 else 'lower'
            end=inward if j in (1,4) else outward
            path=folder/f'{side}-chart-{j}-m{modes}-{end:.4f}.npz'
            band=RingBand(self.native,path,j)
            if band.reference_sha!=ref:raise ValueError('reference archive mismatch')
            self.bands[j]=band
            x=(1. if j in (0,4) else 0.)+band.g.dx*band.end
            self.edge[j]=float(self.arc.length(j,np.array([x]))[0])
        for inner,outer in ((1,0),(4,5)):
            left,right=self.bands[inner],self.bands[outer]
            if (left.settings!=right.settings or not np.array_equal(left.coefficient[0]*np.array([1.,-1.,1.])[:,None,None],right.coefficient[0])):
                raise ValueError('different physical arclength Cauchy traces')
        if min(inner_return,outer_return)<=0:raise ValueError('zero return width')
        for j,far in ((0,self.arc.edges[0]),(1,self.arc.edges[3]),(4,self.arc.edges[3]),(5,self.arc.edges[6])):
            if abs(self.edge[j]-far)<=self.width[j]:
                raise ValueError(('return would cross an equator',j,abs(self.edge[j]-far),self.width[j]))
        ids=dict(native=self.native.field_id,reference=self.native.metric_id,archives=[b.archive_sha for b in self.bands.values()],
                 return_widths=[float(inner_return).hex(),float(outer_return).hex()],source=F.sha(Path(__file__)))
        self.identity=hashlib.sha256(json.dumps(ids,sort_keys=True).encode()).hexdigest()
        self.inputs=ids

    def native_derivatives(self,j,x):
        data=self.native._data(j,x)
        r,z=data[4],data[5]
        speed=np.hypot(r,z)
        accel=(r*data[8]+z*data[9])/speed
        return speed,accel

    def end_difference(self,j,u,h):
        band=self.bands[j]
        t=band.end
        x=np.array([(1. if j in (0,4) else 0.)+band.g.dx*t])
        # The common frame co-rotates off the marked native disks. The edge lies at r>1.02.
        # Angular derivatives up to two of each native radial jet are evaluated from the actual
        # finite native Cartesian coefficients by dealiased Fourier interpolation at the edge.
        n=max(48,2*(int(np.max(self.native.field[0].ks))+5)+1)
        ug=2*np.pi*np.arange(n)/n
        native=self.native.jets(j,x,ug,h)[0]
        edge=band.jets_t([t],u,h,True)
        sp,ap=self.native_derivatives(j,x)
        dx=band.g.dx
        speed=float(sp[0]*abs(dx))
        accel=float(ap[0]*dx*abs(dx))
        k=np.arange(n//2+1)
        out=np.exp(1j*np.outer(u,k))
        out[:,1:]*=2
        if n%2==0:out[:,-1]*=.5
        coeff=np.fft.rfft(native[:,[0,1,3],:],axis=0)/n
        data={}
        for b in range(3):
            native_der=np.einsum('uk,kic->iuc',out*(1j*k)**b,coeff,optimize=True).real
            p=edge[0,b][0]-native_der[0]
            v=edge[1,b][0]-dx*native_der[1]
            a=edge[2,b][0]-dx**2*native_der[2]
            data[b]=np.stack((p,v/speed,a/speed**2-v*(accel/speed**3)))
        return data

    def jets(self,j,x,u,h=0.):
        x=np.atleast_1d(np.asarray(x,float))
        u=np.atleast_1d(np.asarray(u,float))
        out=self.native.jets(j,x,u,h)
        band_j={0:0,1:1,2:1,3:4,4:4,5:5}[j]
        band=self.bands[band_j]
        direction=np.sign(band.g.dx)
        q=self.arc.length(j,x)
        eta=direction*(q-self.edge[band_j])
        active=(eta>0)&(eta<self.width[band_j])
        within=(eta<=0) if j==band_j else np.zeros(len(x),bool)
        if within.any():
            t=((x[within]-(1. if j in (0,4) else 0.))/band.g.dx).clip(0,band.end)
            d=band.jets_t(t,u,h)
            out[within]=np.stack([d[a,b]/band.g.dx**a for a,b in RULES],axis=-2)
        if active.any():
            L=self.width[band_j]
            d=self.end_difference(band_j,u,h)
            speed,accel=self.native_derivatives(j,x[active])
            weights=[np.stack([L**(i-a)*p.deriv(a)(eta[active]/L) for i,p in enumerate(HERMITE)],axis=1) for a in range(3)]
            for idx,(a,b) in enumerate(RULES):
                w=weights[a]
                if a==1:w=w*(direction*speed)[:,None]
                if a==2:w=w*speed[:,None]**2+weights[1]*(direction*accel)[:,None]
                out[active,:,idx]+=np.einsum('ri,iuc->ruc',w,d[b],optimize=True)
        return out

    def six(self,j,x,u,h):
        return np.moveaxis(self.jets(j,x,u,h),-2,0)


def observe(family,rad,angles,phases):
    u=2*np.pi*(np.arange(angles)+.187)/angles
    hs=np.linspace(0,np.pi/3,phases)
    result=[]
    for j in range(6):
        x=np.unique(np.r_[0,1,(np.arange(rad)+.318)/rad])
        metric=family.native.geometry(j,x,u)[0]
        peaks=np.zeros(3)
        where=[None,None,None]
        for h in hs:
            P,V,U,A,B,D=family.six(j,x,u,h)
            en,fr,gn=F.dot(V,V),F.dot(V,U),F.dot(U,U)
            det=en*gn-fr**2
            n=np.cross(V,U)/np.sqrt(det)[...,None]
            l,m,q=F.dot(n,A),F.dot(n,B),F.dot(n,D)
            tr=(gn*l+en*q-2*fr*m)/det
            k=(abs(tr)+np.sqrt(np.maximum(tr**2-4*(l*q-m*m)/det,0)))/2
            # Full SPD metric, including the real non-axisymmetric static mark neighborhoods.
            L=np.linalg.cholesky(metric)
            inv=np.linalg.inv(L)
            gram=np.stack([np.stack([en,fr],-1),np.stack([fr,gn],-1)],-2)
            e=inv@gram@np.swapaxes(inv,-2,-1)-np.eye(2)
            residual=(abs(e[...,0,0]+e[...,1,1])+np.hypot(e[...,0,0]-e[...,1,1],2*e[...,0,1]))/2
            for i,val in enumerate((residual,k,np.linalg.norm(P,axis=-1))):
                loc=np.unravel_index(np.argmax(val),val.shape)
                if val[loc]>peaks[i]:
                    peaks[i]=val[loc];where[i]=[float(x[loc[0]]),float(u[loc[1]]),float(h)]
        result.append(dict(chart=j,peak=peaks[0],curvature=peaks[1],norm=peaks[2],where=where))
    return result


def main():
    p=argparse.ArgumentParser()
    p.add_argument('reference',type=Path);p.add_argument('folder',type=Path);p.add_argument('--position',type=Path)
    p.add_argument('--modes',type=int,default=72);p.add_argument('--inward',type=float,default=.06)
    p.add_argument('--outward',type=float,default=.05);p.add_argument('--widths',type=float,nargs='+',default=[.35,.55,.6,.9])
    p.add_argument('--rad',type=int,default=40);p.add_argument('--angles',type=int,default=111);p.add_argument('--phases',type=int,default=5)
    o=p.parse_args()
    if len(o.widths)%2:raise ValueError('widths are inner/outer pairs')
    for wi,wo in zip(o.widths[::2],o.widths[1::2],strict=True):
        family=Family(o.position or o.reference,o.reference,o.folder,o.modes,o.inward,o.outward,wi,wo)
        rows=observe(family,o.rad,o.angles,o.phases)
        print(json.dumps(dict(stage='complete-six-chart-physical-Cauchy-family',family=family.identity,
              inputs=family.inputs,rows=rows)),flush=True)


if __name__=='__main__':
    main()
