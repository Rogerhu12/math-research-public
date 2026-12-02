"""Mirror-paired nonlinear contact solve with both interior angular polarizations."""
import argparse
import hashlib
import numpy as np
import two_cuff_joint as joint
from two_cuff_open_field import OpenField,OpenKernel,make_seed
from two_cuff_forms import terms
from two_cuff_moments import quadrature

class PairedOpen(OpenField):
    def __init__(self,j,m,y,u,L,w,b):
        pair=np.unique(np.r_[u,np.mod(-u,np.pi)])
        super().__init__(j,m,y,pair,L,w,b)

def main(args):
    src=np.load(args.even)
    v=make_seed(args.even,args.parent,args.amplitude)
    d=np.load(args.parent);keys=d['keys'];odd=keys[:,3]==1
    j,m=keys[:,:2].max(0);j+=1;L,w,b=[float(d[k]) for k in ('length','width','b')]
    kernel=OpenKernel((j,m),L,w,b,args.rule)
    probeY=(np.arange(41)+.51)/41
    probeU=np.unique(np.r_[(np.arange(43)+.17)*np.pi/43,quadrature(5)[0]])
    reports=[]
    for fac in (0.,1.,-1.):
        x=v.copy();x[odd]*=fac;peaks=np.zeros(4)
        for y in np.array_split(probeY,12):
            mod=PairedOpen(j,m,y,probeU,L,w,b)
            sig=np.where(y<.2,1.,-1.)[:,None]
            r,o=terms(mod,x,False,1.,(1.,1.,1.),joint.radial(mod,x,kernel.H,False),(sig,1.))
            peaks=np.maximum(peaks,[o[1],o[-1],o[0],o[5]])
        reports.append(peaks.tolist())
    print('conjugate seeds: even, plus, minus',reports,'odd norm',np.linalg.norm(v[odd]),flush=True)
    y0=np.array([.131,.494,.708]);u0=np.arange(31)*np.pi/31
    mod=PairedOpen(j,m,y0,u0,L,w,b);mod.jacobian();sig=np.where(y0<.2,1.,-1.)[:,None]
    dx=np.random.default_rng(395).normal(size=len(v));dx/=np.linalg.norm(dx)
    def fun(x,jac):
        return terms(mod,x,jac,1.,(1.,1.,1.),joint.radial(mod,x,kernel.H,jac),(sig,1.))
    _,J,_=fun(v,True);fd=(fun(v+1.e-7*dx,False)[0]-fun(v-1.e-7*dx,False)[0])/(2.e-7)
    print('full Jacobian relative directional error',np.linalg.norm(J@dx-fd)/np.linalg.norm(fd),flush=True)
    # The existing kernel uses model.u via physical fields and never
    # assumes that the supplied observation angles are its full domain.
    joint.FastFifth=PairedOpen;joint.AngularGram=OpenKernel
    joint.run(args)
    end=np.load(args.output)['coeff']
    print('active antiparity norm',np.linalg.norm(end[odd]),'largest',abs(end[odd]).max(),
          'full-step distance',np.linalg.norm(end-v),'odd-step distance',np.linalg.norm((end-v)[odd]),flush=True)

if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('--even',required=True);a.add_argument('--parent',required=True);a.add_argument('--output',required=True)
    a.add_argument('--amplitude',type=float,default=.0005);a.add_argument('--rule',type=int,default=32)
    a.add_argument('--steps',type=int,default=2);a.add_argument('--trust',type=float,default=.0009)
    a.add_argument('--block',type=int,default=1);a.add_argument('--keep',type=int,default=260);a.add_argument('--per-block',type=int,default=3)
    a.add_argument('--gram',type=float,default=.052);a.add_argument('--kcap',type=float,default=2.75)
    main(a.parse_args())
