"""C2 connection to the actual two-sided R433 equatorial position, retaining its full band.

The donor is a finite position Hermite/Fourier polynomial. On its final
interval the zero Fourier coefficient of Z_vv is defined by the exact rational
400/391 seam formula. Numeric evaluation rounds that exact jet to binary64.
The moving marked collars and the remainder of the inner wall come from the
specified original complete physical parent at the same material coordinate.
"""
import argparse
from fractions import Fraction
from pathlib import Path
import importlib.util
import numpy as np
from scipy.interpolate import BPoly


def load(name):
    sp=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    return m


N=load('3f95_strong_waist_normal_directed_exterior')
C,R,S,W=N.C,N.R,N.S,N.W


class Donor:
    def __init__(self,path):
        self.archive=C.sha(path)
        with np.load(path,allow_pickle=False) as f:
            self.v=f['v'].copy();self.co=f['coef'].copy()
            if (self.co.shape!=(97,3,166,3) or self.v[0]!=.56 or self.v[-1]!=1. or
                str(f['target'])!='R395-original-angular-mean-and-original-inner-marks'):
                raise ValueError('unexpected construction or domain of the equatorial donor')
        ep=self.co[-1]
        if (np.any(ep[0,:,2]) or np.any(ep[1,:,:2]) or np.any(ep[1,1:,2])
                or np.any(ep[2,1:,2]) or ep[1,0,2].imag or ep[2,0,2].imag):
            raise ValueError('incompatible equator of the outer front')
        self.fixed=Fraction(float(ep[1,0,2].real))*Fraction(400,391)
        self.delta=self.fixed-Fraction(float(ep[2,0,2].real))
        ep[2,0,2]=float(self.fixed)
        # SciPy BPoly.from_derivatives presently constructs real polynomials
        # for real input; keep both literal real and imaginary parts explicitly.
        self.poly=[BPoly.from_derivatives(self.v,np.real(self.co)),
                   BPoly.from_derivatives(self.v,np.imag(self.co))]
        self.k=np.arange(self.co.shape[2])
        self.weight=np.where(self.k==0,1.,2.)
        self.v0=float(self.v[0])

    def native(self,v,u,h,upper,lead=0.,phase=0.,width=.12):
        v=np.asarray(v);u=np.asarray(u)
        if np.any(v>1+1e-13):raise ValueError('outside outer donor')
        live=v>=self.v0
        t=(v-self.v0)/width
        th=np.tanh(t);d=width*th;dp=1-th**2;dpp=-2*th*dp/width
        rows=[np.empty((len(v),len(self.k),3),dtype=complex) for i in range(3)]
        for j in range(3):
            if np.any(live):
                rows[j][live]=self.poly[0](v[live],j)+1j*self.poly[1](v[live],j)
        if np.any(~live):
            d,dp,dpp=[a[~live,None,None] for a in (d,dp,dpp)]
            p,vel,acc=self.co[0]
            rows[0][~live]=p+d*vel+.5*d**2*acc
            rows[1][~live]=dp*(vel+d*acc)
            rows[2][~live]=dp**2*acc+dpp*(vel+d*acc)
        phi=u-h-phase
        wave=np.exp(1j*phi[:,None]*self.k)*self.weight
        z=np.stack([np.einsum('rkc,uk->ruc',rows[a],wave*(1j*self.k)**b,optimize=True).real
                    for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
        if upper:z[...,2]*=-1
        z=z@R.rotation(h+phase).T
        z[0,:,:,2]+=lead
        return z


def scalar_jets(v,lo,hi):
    t=np.clip((v-lo)/(hi-lo),0.,1.)
    f=t**3*(10-15*t+6*t*t)
    d=30*t*t*(1-t)**2/(hi-lo)
    dd=60*t*(1-t)*(1-2*t)/(hi-lo)**2
    return f,d,dd


def radial_product(z,f,d,dd):
    f,d,dd=[a[:,None,None] for a in (f,d,dd)]
    a=f[None]*z
    a[1]+=d*z[0]
    a[3]+=2*d*z[1]+dd*z[0]
    a[4]+=d*z[2]
    return a


class Family:
    def __init__(self,parent,front,lo=.03,width=.12,phase=0.,shift=0.):
        self.base=parent;self.original=parent.original;self.m=parent.m;self.rb=parent.rb
        self.flat,self.rf,self.width,self.bs=self.m.flat,self.m.rf,self.m.width,self.m.bs
        self.donor=Donor(front);self.lo=float(lo);self.normal_width=float(width)
        self.phase=float(phase);self.shift=float(shift)
        if not 0<=self.lo<self.donor.v0 or self.normal_width<=0:raise ValueError('invalid C2 transition')
        self.identity=dict(parent=parent.identity,physical_parent=parent.physical,g=self.original.metric_id,
            equatorial_archive=self.donor.archive,equator_zvv=str(self.donor.fixed),source=C.sha(__file__),
            shoulder_blend=self.lo.hex(),trace_width=self.normal_width.hex(),registration=self.phase.hex(),
            translated_z=self.shift.hex(),domain='both v>=.56 equal R433 position')
        self.physical=S.identity(self.identity)
    def six(self,j,x,u,h=0.):
        x,u=np.asarray(x),np.asarray(u)
        if j not in (0,5):return self.base.six(j,x,u,h)
        up=j==0;sgn=-1. if up else 1.
        v=1-x if up else x
        live=v>=self.donor.v0
        transit=(v>self.lo)&~live
        z=self.base.six(j,x,u,h).copy()
        if np.any(live):
            zd=self.donor.native(v[live],u,h,up,self.shift,self.phase,self.normal_width)
            zd[[1,4]]*=sgn
            z[:,live]=zd
        if np.any(transit):
            vv=v[transit]
            dz=self.donor.native(vv,u,h,up,self.shift,self.phase,self.normal_width)
            th=np.tanh((vv-self.donor.v0)/self.normal_width)
            d=self.normal_width*th;dp=1-th**2;dpp=-2*th*dp/self.normal_width
            sample=self.donor.v0+d
            x0=1-sample if up else sample
            ref=self.base.six(j,x0,u,h)
            ref=S.apply_radial(ref,sgn*dp,sgn*dpp)
            corr=radial_product(dz-ref,*scalar_jets(vv,self.lo,self.donor.v0))
            corr[[1,4]]*=sgn
            z[:,transit]+=corr
        return z


def main():
    p=argparse.ArgumentParser()
    p.add_argument('exterior',type=Path);p.add_argument('front',type=Path)
    p.add_argument('--lo',type=float,default=0.);p.add_argument('--width',type=float,default=.12)
    p.add_argument('--phase',type=float,default=0.);p.add_argument('--shift',type=float,default=0.)
    p.add_argument('--phases',type=int,default=7)
    o=p.parse_args();f=Family(R.Parent(o.exterior),o.front,o.lo,o.width,o.phase,o.shift)
    import json
    print(json.dumps(dict(stage='real-R433-waist-return',physical=f.physical,identity=f.identity,
         material=W.material(*W.witnesses(f)),seams=C.H.H.checks(f))),flush=True)
    C.complete(f,65,101,o.phases)
if __name__=='__main__':main()
