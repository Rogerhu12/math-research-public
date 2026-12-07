"""Whole-time angular derivative prices from the immutable physical scalar rows."""
import argparse,json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar,ballstack
from r508_material_field import scalar_fields

def dz(v,sine):
    n=np.arange(v.c.shape[-1])
    a=Ball(.43); A=(1+a*a)/(1-a*a)*3;B=3*a/(1-a*a)
    f=v*n*(1 if sine else -1)
    # Input uses the usual cosine or sine amplitudes, without doubling.
    z=Ball(np.zeros(f.c.shape[:-1]+(1,)),np.zeros(f.c.shape[:-1]+(1,)))
    def cat(*arr):
        return Ball(np.concatenate([a.c for a in arr],axis=-1),np.concatenate([a.r for a in arr],axis=-1))
    F=cat(f,z)
    right=cat(z,f);left=cat(f.at((...,slice(1,None))),z,z)
    out=F*A+(left+right)*B
    if not sine:
        out.c[...,0]=0.;out.r[...,0]=0.
    return out

class SpectralField:
    def __init__(self,Z):
        self.Z=Z;self.index=None;self.bubbles=self.all(ballstack([Z.ca,Z.cb]))
    def all(self,d):
        a=dz(d,False);b=dz(a,True);c=dz(b,False);return [d,a,b,c]
    def base(self,i):
        if self.index!=i:
            v,p,_,d=self.Z.data(i);self.rows=self.all(ballstack([v,p]+d));self.index=i
        return self.rows

def norm(x):
    t=x.rng()
    return float(np.nextafter(Ball(t.mag()).sum().mag(),np.inf))
def price(d):
    Z=Scalar(d/'meta.json',d/'jets.bin');AF=SpectralField(Z)
    bounds={k:np.zeros(9) for k in ('inside','outside')}
    ts=(4.67141821484562,6.23092033107799)
    # Inflate the whole pulse support in both root and true profile coordinates.
    lPulse=6.23092033107797-.015625*(.25+4*.21875+.03125)-1e-13
    rPulse=6.23092033107799-.015625*.0625+1e-13
    for i,(left,right) in enumerate(zip(Z.times,Z.times[1:])):
        l=max(ts[0],left);r=min(ts[1],right)
        if l>=r:continue
        cuts=sorted({l,r,*[q for q in (5.05,6.,lPulse,rPulse) if l<q<r]})
        for a,b in zip(cuts,cuts[1:]):
            rgn='before' if b<=5.05 else 'after' if a>=6 else 'inside'
            key='inside' if a>=lPulse and b<=rPulse else 'outside'
            V,P=scalar_fields(AF,i,a,b,rgn)
            # Fourier coefficient l1 bounds on the full real material circle.
            vals=np.array([norm(x) for x in [V[0],V[1],V[2],V[3],P[0],P[1],P[2]]])
            # Compute sharper pure second/third derivatives at a real angular mesh with norming if needed separately.
            wlo=1.56 if key=='inside' else .995
            um=.40 if key=='inside' else 1.01
            den=Ball(wlo)*Ball(wlo)
            ct=(Ball(vals[3])+Ball(um)*Ball(vals[5]))/den
            mt=(Ball(vals[6])+Ball(um)*Ball(vals[2]))/den
            row=np.r_[vals,float(ct.mag()),float(mt.mag())]
            bounds[key]=np.maximum(bounds[key],row)
    return dict(state='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',
      order=['v','v_theta','v_thetatheta','v_thetathetatheta','v_tau','v_tautheta','v_tauthetatheta','B22_theta','B12_theta'],
      correctionWindow=[lPulse,rPulse],interval=ts,bounds={k:list(v) for k,v in bounds.items()})
def wave_prices(path,info):
    names=['h','h_theta','h_thetatheta','P','P_theta']
    cut=268
    r=np.memmap(path,dtype='<f8',mode='r').reshape((-1,1+4*(cut+1)))
    if r[0,0]>r[-1,0]:r=r[::-1]
    lPulse,rPulse=info['correctionWindow']
    t=r[:,0];ranges={'inside':(int(max(0,np.searchsorted(t,lPulse)-1)),int(np.searchsorted(t,rPulse))),
                      'all':(0,len(t)-1)}
    costs={}
    for key,(lo,hi) in ranges.items():
        peak=np.zeros(len(names))
        for l in range(lo,hi,128):
            e=min(l+128,hi);a=Ball(r[l:e,1:].reshape((-1,4,cut+1)));b=Ball(r[l+1:e+1,1:].reshape((-1,4,cut+1)))
            d=Ball(t[l+1:e+1,None])-Ball(t[l:e,None]);rate=[]
            for j in range(2):
                def pick(x,i):return x.at((slice(None),i,slice(None)))
                u=pick(a,j);v=pick(b,j);uv=[u,u+pick(a,j+2)*d/3,v-pick(b,j+2)*d/3,v]
                x=ballstack(uv);y=dz(x,False)
                deriv=[x,y,dz(y,True)] if j==0 else [x,y]
                for X in deriv:
                    C=Ball(X.mag());row=C.at((...,0))*C.at((...,0))
                    row=row+(C.at((...,slice(1,None)))*C.at((...,slice(1,None)))).sum(axis=-1)/2
                    rate.append(float(np.max((row*2.509).sqrt().mag())))
            peak=np.maximum(peak,rate)
        costs[key]=dict(zip(names,peak))
    import hashlib
    with path.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
    return dict(hash=sha,sets=costs)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('receipt',type=Path)
    p.add_argument('--waves',type=Path)
    a=p.parse_args();r=price(a.input)
    if a.waves:r['waves']=[wave_prices(a.waves/('j10-cut268-side'+str(s)+'.bin'),r) for s in (0,1)]
    a.receipt.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r),flush=True)
