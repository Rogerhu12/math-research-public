"""Reprice the fixed initial diameter independently of the later cap contacts."""
import hashlib
import json
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from flint import arb
from r940_enclose_all_three_Gram_entries_of_the_literally_closed_frozen_cap_on_every_Fourier_and_Hermite_material_point import (
    I, angular, aweights, ex, low, lookup, material_layout, midpoint, out)

BASE = '6294025bcd79e5f60379490a225512f5602a152249345c412e8a860c510470ae'
GRAM = arb(1204166)/10**13
TAU_SAMPLES = 2048
NEW_DISPLACEMENT_DIAMETER = arb(5412)/10**6

def integrated_chebyshev(x, count):
    """Integrals from -1 to x, including the affine y-coordinate scale separately."""
    T=[arb(1),x]
    for i in range(2,count+1):
        T.append(2*x*T[-1]-T[-2])
    w=[x+1,(x*x-1)/2]
    for i in range(2,count):
        w.append((T[i+1]-(-1)**(i+1))/(2*(i+1))-(T[i-1]-(-1)**(i-1))/(2*(i-1)))
    return w

class Original:
    def __init__(self,path):
        if hashlib.sha256(path.read_bytes()).hexdigest()!=BASE:
            raise ValueError('incorrect frozen position')
        z=np.load(path)
        mass=json.loads((path.parent/'certified-frozen-mass.json').read_text())
        self.P,K,degree,_,_=material_layout(path,z,mass)
        self.me=ex(mass['complete_mass_absolute_error'])
        H=z['H'];Z=z['Z'];self.mc=z['mass']
        c,s=lookup(TAU_SAMPLES);k=z['horizontal_modes']
        self.e=[I(c,3e-16),I(s,3e-16)]
        self.fields=[angular(H,k,c,TAU_SAMPLES),angular(H,k,s,TAU_SAMPLES),
                     angular(Z[:,:,1:],2*np.arange(1,K+1),c,TAU_SAMPLES),
                     (Z[:,:,:1],np.zeros_like(Z[:,:,:1]))]
        self.igain=1/(1-(arb.pi()*degree/TAU_SAMPLES)**2/2)
        self.v=[];self.mass_cap=[];self.H=[arb(1)/40]
        w=integrated_chebyshev(arb(1),self.mc.shape[1])
        for co in self.mc:
            v=[ex(b) for b in co];self.v.append(v)
            self.mass_cap.append(sum(map(abs,v))+self.me)
            self.H.append(self.H[-1]+sum(a*b for a,b in zip(v,w))/self.P)
        self.samples=0
    @lru_cache(maxsize=None)
    def node(self,j,den,num):
        if num==0 and j>0:return self.node(j-1,1,1)
        v=arb(num)/den;y=(j+v)/self.P;s=1-y**4
        mw=integrated_chebyshev(2*v-1,len(self.v[j]))
        h=self.H[j]+sum(a*b for a,b in zip(self.v[j],mw))/self.P
        # True h'=2m, m differs from the literal polynomial by at most me everywhere.
        hc,he=midpoint(h);h=I(hc,out(ex(he)+2*y*self.me))
        yp,ye=midpoint(y);Y=I(yp,ye);S=1-Y*Y*Y*Y
        ws=[midpoint(z) for z in aweights(v,arb(1)/self.P,0)]
        def value(part):
            mid,rad=part
            result=I(0.)
            for off,k,(b,e) in zip((0,1,0,1,0,1),(0,0,1,1,2,2),ws):
                result=result+I(b,e)*I(mid[j+off,k],rad[j+off,k])
            return result
        hx,hy,b,V=map(value,self.fields)
        real=self.e[0]+hx;imag=self.e[1]+hy;zz=h+Y*Y*Y*Y*Y*Y*Y*(V+S*b)
        norm=S*(real*real+imag*imag)+zz*zz
        upper=ex(np.nextafter(np.max(norm.a+norm.r),np.inf))
        lower=ex(np.nextafter(np.min(norm.a-norm.r),-np.inf))
        attained=ex(np.nextafter(np.max(norm.a-norm.r),-np.inf))
        center=(upper+lower)/2
        maxradius=(center+self.igain*(upper-lower)/2).sqrt()
        self.samples+=1
        return (attained.sqrt(),maxradius,s.sqrt(),y)
    def all(self):
        best=arb(0);arg=None;intervals=[]
        for j in range(self.P):
            a=self.node(j,1,0);b=self.node(j,1,1)
            if a[0]>best:best=a[0];arg=(j,0,0)
            if b[0]>best:best=b[0];arg=(j,1,1)
            intervals.append((j,0,0,a,b))
        final=arb(0);leaves=0;depth=0
        while intervals:
            j,l,i,a,b=intervals.pop()
            length=(1+GRAM).sqrt()*(a[2]-b[2]+2*self.mass_cap[j]*(b[3]-a[3]))
            ceiling=max(a[1].upper(),b[1].upper())+length/2
            if ceiling<best+arb(1)/14000 or length<arb(1)/18000 or l>=17:
                final=max(final.upper(),ceiling.upper());leaves+=1;depth=max(depth,l);continue
            c=self.node(j,2**(l+1),2*i+1)
            if c[0]>best:best=c[0];arg=(j,l+1,2*i+1)
            intervals.extend(((j,l+1,2*i,a,c),(j,l+1,2*i+1,c,b)))
        return dict(base_D_lower=low(2*best),base_D_upper=out(2*final),maximum_depth=depth,
                    radial_samples=self.samples,radial_leaves=leaves,sampled_lower_radial_witness=arg)

def main(root,outdir):
    files=[q for q in root.rglob('*.npz') if hashlib.sha256(q.read_bytes()).hexdigest()==BASE]
    if len(files)!=1:raise ValueError(('literal frozen world count',len(files)))
    data=Original(files[0]).all()
    # Horizontal isotropic perimeter normalization and rigid relabelling precede all
    # interior changes. Their cumulative diameter allowances are <.005411.
    lo=max(arb(20114860362)/10**10,arb(9999998)/10**7*ex(data['base_D_lower'])-NEW_DISPLACEMENT_DIAMETER)
    hi=min(arb('2.0834905768933467'),arb(10000001)/10**7*ex(data['base_D_upper'])+NEW_DISPLACEMENT_DIAMETER)
    data.update(physical_initial_lower=low(lo),physical_initial_upper=out(hi),
                near_station_D_boundary=2.0834905768933467/1.02677465,
                outer_station_D_boundary=2.0834905768933467/1.0800900357)
    print('TRUE INITIAL DIAMETER WINDOW',json.dumps(data),flush=True)
    outdir.mkdir(exist_ok=True)
    (outdir/'directed-initial-diameter-and-two-measured-focal-thresholds.json').write_text(json.dumps(data))
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
