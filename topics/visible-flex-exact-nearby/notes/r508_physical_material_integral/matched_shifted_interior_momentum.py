"""Uniform physical momentum-to-height propagation, with a lift at the actual impulse time."""
import json
import math
from pathlib import Path

import numpy as np


# Values from the R590 physical Perron comparison, strong omega=4, weak mu=1.
GAINS=((6.088852,6.646967),(1.923982,2.180195))
RADIUS=.0037
ROOT=(4.671418214845624,6.230920331077978)
MID=5.45176731631273
LAST=24
GUARD=1.e-9
DEFLECT=2.e-10


def upper(x):
    return x*(1+GUARD)+1.e-13


def lower(x):
    return max(0.,x*(1-GUARD)-1.e-14)


class Half:
    def __init__(self,side,metric,tube,variation,clipped):
        self.side=side
        self.mu=(20.,2.19)[side]
        self.span=abs(MID-ROOT[side])+DEFLECT
        self.left=np.array([row['l'] for row in metric])
        self.right=np.array([row['r'] for row in metric])
        self.wlo=np.array([row['w'][0]*(1-1.e-8) for row in metric])
        self.whi=np.array([row['w'][1]*(1+1.e-8) for row in metric])
        self.T=tube;self.V=variation
        self.klo=np.zeros(len(metric)); self.have=np.zeros(len(metric),dtype=bool)
        for row in clipped['rows']:
            i=row['index'];self.klo[i]=lower(float(row['minusK'][0]));self.have[i]=True
        if np.any(self.left[1:]-self.right[:-1]>1e-12):
            raise ValueError('material metric gap')
        if any(hi<=lo for lo,hi in zip(self.left,self.right)):raise ValueError('clock order')
        self.cache={}
        self.kcache={}
    def select(self,lo,hi):
        a,b=sorted((ROOT[self.side]+(1-2*self.side)*lo,ROOT[self.side]+(1-2*self.side)*hi))
        return (self.left<=b+DEFLECT)&(self.right>=a-DEFLECT)
    def local(self,l,r):
        key=(l,r)
        if key not in self.cache:
            which=self.select(l,r)
            if not which.any():raise ValueError('no signed coefficient cells')
            qhi=upper(max(self.T[which,4]));iq=upper(max(self.V[which,7]))
            wmin=lower(min(self.wlo[which]));wmax=upper(max(self.whi[which]))
            Wmin=max(.627,lower(min(self.T[which,6])))
            self.cache[key]=(qhi,iq,wmin,wmax,Wmin,upper(max(self.V[which,8])),upper(max(self.V[which,10])))
        return self.cache[key]
    def curvature(self,lo,hi):
        key=(lo,hi)
        if key in self.kcache:return self.kcache[key]
        # Actual root shifts are <4e-12. The genuinely aligned germ extends
        # through .00015, overlapping the clipped table beginning at .00014.
        price=self.mu*lo if lo<=.000145 else 1e8
        if hi>=.000145:
            use=self.select(max(lo,.000145),hi)
            if not np.all(self.have[use]):raise ValueError('unpriced clipped interval')
            if np.any(use):price=min(price,np.min(self.klo[use]))
        self.kcache[key]=lower(price)
        return self.kcache[key]
    def launch(self,lo,hi,ell,tail=False):
        qs,is0,*_=self.local(lo,hi)
        _,ii,w0,w1,W0,hh,c=self.local(lo,hi+ell)
        # The proof of the Perron gains bounds the total signed material
        # log-density rate on every subinterval by .256 in either orientation.
        expH=min(1.292,1/(1-ell*hh)) if ell*hh<.25 else 1.292
        jac=upper(qs*ii*expH)
        a=upper(w1*4.426*is0*expH)
        dl=lower(1/(w1*4.426*qs*expH));du=upper(is0*expH/(w0*W0))
        wax=upper(2*w1*(1.515*1.142+.515*7.526)/W0)
        ax=upper(a*(jac*wax+qs*is0/RADIUS+ell*jac*hh/RADIUS))
        kd=self.mu*ell if tail else self.curvature(lo+ell,hi+ell)
        if kd<=0:return None
        # On a tail lo=0, hi+ell<.000145; kappa>=mu*t at every shorter switch.
        if tail and (lo!=0. or hi+ell>=.000145):raise ValueError('wrong tail launch')
        dphys=lower(1/(w1*w1*7.526*math.sqrt(4.426)))
        return (ell*math.sqrt(du)*ax+2*ell*math.sqrt(a)+math.sqrt(a/kd),
                6*ell*math.sqrt(du)*a,ell*math.sqrt(a),1/(3*math.sqrt(dl*kd)),
                (1+ell*c/math.sqrt(dphys))/math.sqrt(kd))
    def table(self):
        d=[0.,.00007,.00014,.00025,.00050,.001,.002,.004,.008,.015,.025,.04,.065,.1,.15,.22,.31,.42,.53,.64,.71,self.span]
        starts=sorted(set(x for x in d if x<=self.span))
        lens=[.000001,.000002,.000004,.000008,.000016,.000032,.000064,.00012,.00024,
              .00048,.00096,.0018,.0035,.006,.009,.014,.021,.030,.045,.065,.09,.13,.18,.25]
        # Rows are mean, nonzero dyads 0..LAST-1, and tail-start LAST.
        S=np.zeros(LAST+2);W=S.copy()
        for lo,hi in zip(starts,starts[1:]):
            q,i,w0,w1,W0,h,c=self.local(lo,hi)
            kmin=self.curvature(lo,hi)
            a=upper(4.426**1.5/max(.385,lower(min(self.T[self.select(lo,hi),5]))))
            di=upper(w1*w1*7.526*math.sqrt(4.426))
            if kmin>0:
                baseS=math.sqrt(a/kmin);baseW=math.sqrt(di/kmin)/3;baseM=1/math.sqrt(kmin)
            else:baseS=baseW=baseM=1.e100
            arr=[]
            for e in lens:
                if hi+e+2*DEFLECT<self.span:arr.append((e,self.launch(lo,hi,e)))
            for k in range(-1,LAST+1):
                n=0 if k<0 else 2**k
                strong=baseS;weak=baseM if k<0 else baseW/n
                for e,reg in arr:
                    if k==LAST:
                        if lo or hi+e>=.000145:continue
                        reg=self.launch(lo,hi,e,True)
                    if reg is None:continue
                    a0,a1,b0,b1,bm=reg
                    strong=min(strong,a0+a1*n)
                    weak=min(weak,b0+(bm if k<0 else b1/n))
                if max(strong,weak)>1.e20:raise ValueError('uncovered launch band')
                S[k+1]=max(S[k+1],upper(strong))
                W[k+1]=max(W[k+1],upper(weak))
        g1,g0=GAINS[self.side]
        return S*g1,W*g0


def pair(left,right,k):
    s,w=left;t,v=right;edge=LAST+1;begin=(0 if k is None else k+1)
    if begin>=edge:raise ValueError('tail cut too large')
    # Hilbert--Schmidt of the scalar between-band majorant, not of a block
    # acting inside a physical band. All intermediate angular orders remain.
    squared=sum(min(s[i]*v[j],w[i]*t[j])**2 for i in range(begin,edge) for j in range(begin,edge))
    tail1=1/(1-2**(-4/3))
    squared+=tail1*((v[edge]**2)*sum(s[begin:edge]**2)+(w[edge]**2)*sum(t[begin:edge]**2))
    squared+=s[edge]*w[edge]*t[edge]*v[edge]/(1-2**(-1/3))**2
    return upper(.3951*math.sqrt(squared))


def run():
    metric=json.loads(Path('metric.json').read_text())
    t=np.load('tube-0.03.npy');v=np.load('variation-0.03.npy')
    clip=json.loads(Path('clipped-curvature.json').read_text())
    if not (t.shape==(2952,7) and v.shape==(2952,13)):raise ValueError('wrong physical tube')
    parts=[Half(i,metric,t,v,clip).table() for i in range(2)]
    return {('all' if q is None else str(2**q)):[pair(parts[i],parts[j],q) for i,j in ((0,0),(0,1),(1,1))]
            for q in (None,0,3,8,10,14,19)}


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True))
