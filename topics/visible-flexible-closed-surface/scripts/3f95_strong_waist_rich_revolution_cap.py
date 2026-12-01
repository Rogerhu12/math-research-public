"""Use a surface of revolution on the actual fitted metric's positive-K flat shoulder."""
import argparse
import functools
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

spec=importlib.util.spec_from_file_location('rich_apply',Path(__file__).with_name('3f95_strong_waist_r410_assembled_shoulders.py'))
B=importlib.util.module_from_spec(spec)
spec.loader.exec_module(B)
C,R=B.C,B.R


class Revolution:
    def __init__(self, reference, chart, cap, sign):
        self.metric=C.MeanMetric(reference,chart)
        self.r0=self.metric.r0
        self.cap=cap
        self.sign=sign
        self.weights=self.metric.weights[:,None]
        k=self.metric.modes
        self.k2=np.r_[0,np.arange(1,k+1)**2,np.arange(1,k+1)**2].astype(np.longdouble)[:,None]
        self.gauss=np.polynomial.legendre.leggauss(10)
        self.edges=np.unique(np.r_[np.linspace(self.r0,cap,65),cap])
        self.integral=np.r_[0.,np.cumsum([self.piece(a,b) for a,b in zip(self.edges,self.edges[1:])])]

    def dot(self,a,b):
        return np.sum(self.weights*a*b,dtype=np.longdouble)

    @functools.lru_cache(maxsize=12000)
    def radial(self,r):
        if r==self.r0:
            return (r,1.,0.,0.,0.,0.)
        p,v,a=self.metric.spectrum(r)
        d=-self.k2*p
        dr=-self.k2*v
        g=self.dot(p,self.k2*p)
        gr=2*self.dot(v,self.k2*p)
        grr=2*(self.dot(v,self.k2*v)+self.dot(a,self.k2*p))
        f=np.sqrt(g);fr=gr/(2*f);frr=grr/(2*f)-gr**2/(4*f**3)
        D=self.dot(d,d);Dr=2*self.dot(d,dr)
        beta=self.dot(v,d)/D
        br=(self.dot(a,d)+self.dot(v,dr)-beta*Dr)/D
        q=v-beta*d
        gap=self.dot(p,self.k2*(self.k2-1)*p)
        gapr=2*self.dot(v,self.k2*(self.k2-1)*p)
        disc=self.dot(q,q)-beta**2*D*gap/g
        der=(2*self.dot(q,a-beta*dr)-2*beta*br*D*gap/g-
             beta**2*((Dr*gap+D*gapr)/g-D*gap*gr/g**2))
        if disc<=0:
            raise ValueError(('nonpositive revolution discriminant',float(r),float(disc)))
        z1=self.sign*np.sqrt(disc)
        z2=der/(2*z1)
        return tuple(map(float,(f,fr,frr,z1,z2,disc)))

    def piece(self,l,r):
        if l==r:return 0.
        x,w=self.gauss
        z=np.array([self.radial(float((l+r+(r-l)*a)/2))[3] for a in x])
        return (r-l)/2*(w@z)

    def height(self,r):
        i=min(np.searchsorted(self.edges,r,side='right')-1,len(self.edges)-1)
        return self.integral[i]+self.piece(self.edges[i],r)

    def table(self,r,u):
        f,fr,frr,z1,z2,_=self.radial(float(r))
        z=self.height(float(r))
        cs,sn=np.cos(u),np.sin(u)
        e=np.stack((cs,sn,0*sn),axis=-1)
        a=np.stack((-sn,cs,0*sn),axis=-1)
        up=np.array([0,0,1.])
        return np.array([[f*e+z*up,f*a,-f*e],[fr*e+z1*up,fr*a,-fr*e],
                         [frr*e+z2*up,frr*a,-frr*e]])


class Family:
    def __init__(self,native,reference,cap,outside,signs):
        self.original=C.W.Waist(native,reference)
        self.cap=cap;self.outside=outside
        self.m=self.original.m
        self.h,self.flat,self.rf,self.width,self.bs=self.m.h,self.m.flat,self.m.rf,self.m.width,self.m.bs
        if not 1.02<cap<self.rf<outside:raise ValueError('physical support')
        self.rev={j:Revolution(reference,j,cap,sg) for j,sg in zip((1,4),signs)}
        self.identity=dict(parent=self.original.field_id,reference=self.original.metric_id,
                           native_archive=C.sha(native),reference_archive=C.sha(reference),
                           cap_hex=float(cap).hex(),outside_hex=float(outside).hex(),height_signs=signs,
                           radial_definition='true integral of the positive square root of E-f_r^2, times signed orientation',
                           source=C.sha(__file__),support_source=C.sha(R.__file__))
        self.physical=hashlib.sha256(json.dumps(self.identity,sort_keys=True).encode()).hexdigest()

    @functools.lru_cache(maxsize=128)
    def traces(self,side,r,key):
        u=np.frombuffer(key,dtype='<f8')
        rev=self.rev[side]
        spec=np.asarray(rev.metric.spectrum(r,self.original.field),float)
        ks=self.original.field[0].ks
        old=np.stack([np.einsum('ikc,uk->iuc',spec,C.W.A.J.fs(u,ks,k)) for k in range(3)],axis=1)
        new=rev.table(r,u)
        new[0,0,:,2]+=self.h if side==1 else -self.h
        return new-old

    def six(self,j,x,u,h=0.):
        x=np.atleast_1d(np.asarray(x,float));u=np.atleast_1d(np.asarray(u,float))
        source=self.original.jets(j,x,u,h)
        out=np.moveaxis(source,-2,0).copy()
        side=1 if j<3 else 4
        r,_,_,_,v,_,_,_,a,*_=self.original._data(j,x)
        az=np.ascontiguousarray(u-h,dtype='<f8').tobytes()
        inc=np.zeros_like(out)
        use=(r>=1.02)&(r<=self.cap)
        for i in np.flatnonzero(use):
            tab=self.traces(side,float(r[i]),az)
            inc[:,i]=[tab[b,k] for b,k in R.ORDERS]
        use=(r>self.cap)&(r<self.outside)
        if use.any():
            width=self.outside-self.cap
            tab=self.traces(side,float(self.cap),az)
            w=[R.hermite((r[use]-self.cap)/width,width,k) for k in range(3)]
            for i,(b,k) in enumerate(R.ORDERS):
                inc[i,use]=np.einsum('lt,luc->tuc',w[b],tab[:,k])
        P,V,U,A,M,D=inc
        v=v[:,None,None];a=a[:,None,None]
        co,si=np.cos(h),np.sin(h)
        rot=np.array([[co,si,0.],[-si,co,0.],[0.,0.,1.]])
        for y,dd in zip(out,(P,v*V,U,v*v*A+a*V,v*M,D)):y+=dd@rot
        return out


def main():
    p=argparse.ArgumentParser()
    p.add_argument('parent',type=Path);p.add_argument('reference',type=Path)
    p.add_argument('--caps',type=float,nargs='+',default=[1.063,1.069,1.077])
    p.add_argument('--ends',type=float,nargs='+',default=[1.17,1.25,1.40])
    p.add_argument('--grid',type=int,nargs=3,default=[47,127,5])
    o=p.parse_args()
    for cap in o.caps:
        for end in o.ends:
            for signs in ([1,-1],[-1,1]):
                f=Family(o.parent,o.reference,cap,end,signs)
                observed=B.observe(f,*o.grid)
                print(json.dumps(dict(stage='actual-complete-rotational-fitted-shoulders',
                                     physical=f.physical,**f.identity,**observed)),flush=True)


if __name__=='__main__':main()

