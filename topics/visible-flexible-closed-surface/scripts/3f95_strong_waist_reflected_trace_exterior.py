"""Extend only the reflected shoulder boundary displacement onto the existing outer wall.

The inner wings, their joined equator and their latitude translations are the
actual parent. The four shoulder disks are carried by the same rigid motions.
Outside the protected shoulders, only the reflected physical boundary data are
added to the original exterior. All jets are derivatives of that one position.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np


def load(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name+'.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


I = load('3f95_strong_waist_inner_ring_translations')
A, Q, R, C, S, W = I.A, I.Q, I.R, I.C, I.S, I.W

# All anchors remain in the proven physical shoulder [1.02,1.053].
PROFILES = ((.009,.105,.042,.035,.30),
            (.009,.06,.025,.015,.19),
            (.009,.14,.05,.065,.43),
            (.009,.19,.07,.06,.57),
            (.009,.045,.02,.012,.15),
            (.009,.073,.028,.015,.22))


class Family:
    def __init__(self, rings, profile):
        self.rings = rings
        self.signed = rings.base
        self.old = self.signed.base
        self.m, self.original, self.rb = rings.m, rings.original, rings.rb
        self.flat, self.rf, self.width, self.bs = self.m.flat, self.m.rf, self.m.width, self.m.bs
        self.profile = tuple(profile)
        self.identity = dict(parent=rings.identity, physical_parent=rings.physical,
                             profile=[f.hex() for f in self.profile],
                             source=C.sha(__file__), metric=self.original.metric_id)
        self.physical = S.identity(self.identity)

    def reflected_trace(self, rr, u, h, upper):
        aa, lin, quad, hold, width = self.profile
        delta = rr - self.rb
        a = S.capped(delta, aa)
        ell = S.ratio(S.capped(delta,lin), a, delta<=aa/2)
        q = S.ratio(S.capped(delta,quad), a, delta<=aa/2)
        q = S.times(q,q)
        one = np.zeros_like(q)
        one[0] = 1
        weights = (one+1.5*ell+.5*q, -2*ell-q, .5*(ell+q))
        gate = A.smoothstep(delta-hold, width)
        result = np.zeros((6,len(rr),len(u),3))
        for i,weight in enumerate(weights):
            anchor = self.rb - i*a[0]
            if np.min(anchor)<1.02 or np.max(anchor)>self.rb+2e-15:
                raise ValueError('extrapolation anchor outside true shoulder')
            collar = R.motion(float(h)).shoulder(anchor,u,upper)
            diff = np.zeros_like(collar)
            diff[...,2] = -2*collar[...,2]
            diff[0,...,2] += 2*(self.signed.H if upper else -self.signed.H)
            diff = S.apply_radial(diff,-i*a[1],-i*a[2])
            result += S.multiply(diff,S.times(gate,weight))
        return result

    def ring_displacement(self,h):
        rings = self.rings
        t = np.clip(h/(np.pi/3),0,1)*(len(rings.co)-1)
        i = min(int(t),len(rings.co)-2)
        a = t-i
        a = a**3*(10-15*a+6*a*a)
        co = ((1-a)*rings.body[i]+a*rings.body[i+1])@R.rotation(h).T
        return (rings.prim(rings.length)-rings.prim(0.))@co

    def six(self,j,x,u,h=0.):
        x, u, h = np.asarray(x), np.asarray(u), float(h)
        if j in (2,3):
            return self.rings.six(j,x,u,h)
        r,_,_,_,rx,_,_,_,rxx,*_ = self.original.old._data(j,x)
        protected = r<=self.rb+3e-15 if j in (1,4) else np.zeros(x.shape,dtype=bool)
        if np.all(protected):
            return self.rings.six(j,x,u,h)
        z = self.old.six(j,x,u,h).copy()
        opening = R.opening_jet(self.old.base,self.rings.arc,j,x)
        translation = -.5*self.ring_displacement(h)
        translation[2] -= 2*self.signed.pose(h)[2]
        for k,d in ((0,0),(1,1),(3,2)):
            z[k] += opening[d,:,None,None]*translation
        if np.any(protected):
            z[:,protected] = self.rings.six(j,x[protected],u,h)
        active = (~protected) & (r>=self.rb) & (r<self.rb+sum(self.profile[-2:]))
        if np.any(active):
            corr = self.reflected_trace(r[active],u,h,j<3)
            corr=S.apply_radial(corr,rx[active],rxx[active])
            if j in (0,5):
                # Both corresponding faces use only the common old position near
                # their equator.  A wide radial extension otherwise assigns the
                # top trace on one face and the bottom trace on the other.
                v=1-x[active] if j==0 else x[active]
                equator_gate=A.smoothstep(v-.58,.34)
                if j==0:
                    equator_gate[1]*=-1
                corr=S.multiply(corr,equator_gate)
            z[:,active] += corr
        return z


def load_family(exterior, opening, donor, ring, profile=0, outer=None):
    signed = A.load_family(exterior,opening,donor,.82,True)
    base = Family(I.Family(signed,ring),PROFILES[int(profile)])
    return base if outer is None else Q.Band(base,outer,'outer')


def observe(fam, grids, phases, charts):
    u = 2*np.pi*(np.arange(grids[1])+.371)/grids[1]
    t = np.arange(grids[0])
    # The inner side is split into its true Cauchy and central returned portions.
    high = np.zeros((3,2))
    for h in np.linspace(0,np.pi/3,phases):
        for j in charts:
            x = np.unique(np.r_[0.,(t+.391)/grids[0],1.,.045,.955,.82,.18])
            p,v,u0,a,b,d = fam.six(j,x,u,h)
            g = fam.original.geometry(j,x,u)[0]
            tangents = np.stack((v,u0),axis=-2)
            metric = tangents@tangents.swapaxes(-1,-2)
            normal = np.cross(v,u0)
            normal /= np.linalg.norm(normal,axis=-1)[...,None]
            second = np.stack([np.sum(normal*j0,axis=-1) for j0 in (a,b,b,d)],axis=-1).reshape(metric.shape)
            inv = np.linalg.inv(np.linalg.cholesky(g))
            gram = np.max(abs(np.linalg.eigvalsh(inv@metric@inv.swapaxes(-1,-2)-np.eye(2))),axis=-1)
            inv = np.linalg.inv(np.linalg.cholesky(metric))
            k = np.max(abs(np.linalg.eigvalsh(inv@second@inv.swapaxes(-1,-2))),axis=-1)
            if j in (2,3):
                vx = x if j==2 else 1-x
                regions = [(0,vx<=.82),(1,vx>.82)]
            else:
                regions = [(2,np.ones(len(x),dtype=bool))]
            for region,mask in regions:
                if np.any(mask):
                    high[region]=np.maximum(high[region],[gram[mask].max(),k[mask].max()])
    return high.tolist()


if __name__=='__main__':
    p = argparse.ArgumentParser()
    for k in ('exterior','opening','donor','ring','out'):
        p.add_argument(k,type=Path)
    p.add_argument('--steps',type=int,default=10)
    opt = p.parse_args()
    signed = A.load_family(opt.exterior,opt.opening,opt.donor,.82,True)
    rings = I.Family(signed,opt.ring)
    print(json.dumps(dict(stage='reflected-inner-off-node',physical=rings.physical,
                          groups=observe(rings,(77,153),19,[2,3]))),flush=True)
    scored=[]
    for i,profile in enumerate(PROFILES):
        f = Family(rings,profile)
        gram,k = observe(f,(43,97),9,[0,1,4,5])[2]
        seams = C.H.H.checks(f)
        if seams['arclength_first_and_all_seconds']>2e-8 or seams['adjacent_position']>1e-9:
            print(json.dumps(dict(stage='discarded-nonclosed-extension',profile=i,seams=seams)),flush=True)
            continue
        print(json.dumps(dict(stage='actual-reflected-trace-exterior',physical=f.physical,
                              profile=i,gram=gram,K=k,seams=seams)),flush=True)
        scored.append((gram+max(0,k-2.71),i))
    if not scored:
        raise ArithmeticError('no extension matched all six physical seams')
    selected = min(scored)[1]
    f = Family(rings,PROFILES[selected])
    C.complete(f,71,149,17)
    Q.solve(f,opt.out,32,13,7,opt.steps,'outer')
    child = Q.Band(f,opt.out,'outer')
    C.complete(child,83,167,19)
    print(json.dumps(dict(stage='physical-trace-exterior-terminal',profile=selected,
                          physical=child.physical,identity=child.identity,archive=C.sha(opt.out),
                          material=W.material(*W.witnesses(child)))),flush=True)
