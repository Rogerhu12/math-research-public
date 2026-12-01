"""Sample the exact-integral C2 shoulder defined by endpoint and optional midpoint velocities.

The unchanged endpoint two-jets determine the analytic core lift and terminal
cap join. A fixed global quintic adds the integration endpoint difference.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import PPoly

from phase_metric import basis, sample, restore, digest


def midpoint_velocity(tensor, flow, packet, angles):
    with np.load(packet/"physical.npz") as z:
        sol=PPoly.construct_fast(z["coeff"],z["s"],extrapolate=False,axis=1)
    x=tensor.rep.x
    mid=(x[:-1]+x[1:])/2
    B,B1,B2=flow.basis(angles)
    data=np.empty((tensor.n,len(mid)))
    assert angles>2*tensor.odd[-1]
    for first in range(0,len(mid),8):
        sl=slice(first,first+8)
        s=mid[sl]
        y=sol(s)
        fr=flow.frame(s, flow.base(s)+flow.q*y, B1,B2)
        g=fr["geo"]
        xs=g["s1"]+flow.q*flow.values(sol(s,1),B)
        xs[:,:,2]+=fr["V"][:,:,2].mean(axis=1)[:,None]
        spectrum=np.fft.rfft(xs,axis=1)/angles
        data[:tensor.nodd,sl]=2*spectrum[:,tensor.odd,0].real.T
        data[tensor.nodd:tensor.iz,sl]=-2*spectrum[:,tensor.odd,1].imag.T
        data[tensor.iz,sl]=spectrum[:,0,2].real
        data[tensor.iz+1:,sl]=2*spectrum[:,tensor.even,2].real.T
    return data


class IntegratedVelocity:
    def __init__(self, original, mid=None):
        self.x = original.x
        self.jets = original.jets
        self.widths = np.diff(self.x.astype(np.longdouble))
        d = self.jets[1].astype(np.longdouble)
        q = self.jets[2].astype(np.longdouble)
        h = self.widths
        self.poly = np.array([d[:,:-1], h*q[:,:-1],
                              3*(d[:,1:]-d[:,:-1])-h*(2*q[:,:-1]+q[:,1:]),
                              2*(d[:,:-1]-d[:,1:])+h*(q[:,:-1]+q[:,1:]),
                              np.zeros_like(d[:,:-1])])
        step = h*(d[:,:-1]+d[:,1:])/2 + h*h*(q[:,:-1]-q[:,1:])/12
        if mid is not None:
            v=(d[:,:-1]+d[:,1:])/2+h*(q[:,:-1]-q[:,1:])/8
            diff=mid.astype(np.longdouble)-v
            self.poly[2]+=16*diff
            self.poly[3]-=32*diff
            self.poly[4]+=16*diff
            step+=h*8*diff/15
        self.position = np.empty(d.shape, dtype=np.longdouble)
        self.position[:,0] = self.jets[0,:,0]
        self.position[:,1:] = self.position[:,:1] + np.cumsum(step,axis=1)
        self.end_error = self.jets[0,:,-1].astype(np.longdouble)-self.position[:,-1]

    def __call__(self, s, nu=0):
        s = np.atleast_1d(s).astype(np.longdouble)
        i = np.clip(np.searchsorted(self.x,s,side="right")-1,0,len(self.x)-2)
        h = self.widths[i]
        t = (s-self.x[i])/h
        L = np.longdouble(self.x[-1])-self.x[0]
        z = (s-self.x[0])/L
        p0, p1, p2, p3, p4 = (self.poly[j][:,i] for j in range(5))
        if nu==0:
            value = self.position[:,i]+h*t*(p0+t*(p1/2+t*(p2/3+t*(p3/4+t*p4/5))))
            weight = z**3*(10+z*(-15+6*z))
        elif nu==1:
            value = p0+t*(p1+t*(p2+t*(p3+t*p4)))
            weight = 30*z**2*(1-z)**2/L
        elif nu==2:
            value = (p1+t*(2*p2+t*(3*p3+4*t*p4)))/h
            weight = 60*z*(1-z)*(1-2*z)/L**2
        else:
            raise ValueError("Only two derivatives needed")
        return np.asarray(value+self.end_error[:,None]*weight,dtype=float)


def main():
    p=argparse.ArgumentParser()
    for k in ("source","packet","tensor","out"):
        p.add_argument("--"+k,required=True,type=Path)
    p.add_argument("--angles",type=int,default=1024)
    p.add_argument("--subspans",type=int,default=5)
    p.add_argument("--native-midpoints",type=int,help="Angular quadrature for native Cartesian midpoint velocities")
    p.add_argument("--field",type=Path,help="Save the exact finite midpoint constants and parent tensor identity.")
    args=p.parse_args()
    m,t,flow=restore(args.source,args.packet,args.tensor)
    x=t.rep.x
    s=np.r_[(x[:-1,None]+np.diff(x)[:,None]*np.arange(args.subspans)/args.subspans).ravel(),x[-1]]
    psi=2*np.pi*np.arange(args.angles)/args.angles
    B=basis(t,psi,True)
    original=t.rep
    mid=midpoint_velocity(t,flow,args.packet,args.native_midpoints) if args.native_midpoints else None
    if args.field:
        with args.field.open("xb") as dest:
            np.savez_compressed(dest,parent_tensor=digest(args.tensor),source=m["raw_sha256"],
                                native_midpoint_angular=args.native_midpoints or 0,
                                midpoint=np.empty((0,0)) if mid is None else mid)
    t.rep=IntegratedVelocity(original,mid)
    del original
    results=[sample(t,flow,s[j:j+8],psi,B) for j in range(0,len(s),8)]
    end=t.rep.end_error
    out=dict(raw=m["raw_sha256"],tensor=digest(args.tensor),nodes=len(x),samples=len(s),
             angles=args.angles,peak=max(results,key=lambda r:r["max_op"]),
             max_terminal_correction=float(abs(end).max()),sum_terminal_correction=float(abs(end).sum()),
             endpoint_twojet_check=all(np.max(abs(t.rep(x[[0,-1]],j)-t.rep.jets[j][:,[0,-1]]))<2e-15 for j in (0,1,2)),
             native_midpoint_angular=args.native_midpoints,
             scope="Sampled alternative representation. The polynomial integral is defined over exact input constants; local evaluations use long double.")
    if args.field:
        out["field_sha256"]=digest(args.field)
    args.out.write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(out),flush=True)


if __name__=="__main__":
    main()
