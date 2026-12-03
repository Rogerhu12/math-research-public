"""Transfer a whole weak body to an off-waist five-label sphere and activate its saddle-height freedom."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy import sparse
from bbc97128_free_five_sphere import Sphere, Raw, audit
from bbc97128_weak_cylindrical import CurvedRaw
from bbc97128_world_metric import Bridge
from bbc97128_sparse_free import optimize

class TransverseBridge(Bridge):
    def build(self,x,jac=False):
        data=super().build(x,jac)
        if self.ball_weight<=0:return data
        m=self.nu
        rows=data.reshape((-1,m,len(x)) if jac else (-1,m))
        i=2+int(self.arc_fair>0)+2*int(self.cw>0)
        # This non-equatorial model has only the y- and z-plane reflection pairs.
        rest=np.concatenate((rows[:i],rows[i+1:]),axis=0)
        return rest.reshape((-1,len(x)) if jac else -1)

class Active(Sphere):
    def __init__(self,*args,side,height,weight,**kwargs):
        self.side,self.height,self.hw=side,height,weight
        super().__init__(*args,**kwargs)
    def ring(self,t,settings):
        b,ids=super().ring(t,settings)
        f=TransverseBridge();f.__dict__.update(vars(b));return f,ids
    def hgap(self,x):return self.height-self.side*(self.anchor[0]@x+self.offset[0])
    def residual(self,x):return np.r_[super().residual(x),self.hw*max(0.,self.hgap(x))]
    def normal(self,x):
        H,g=super().normal(x);r=self.hgap(x)
        if r>0:
            a=-self.side*self.hw*self.anchor[0];H=H+sparse.csc_matrix(np.outer(a,a));g=g+a*(self.hw*r)
        return H,g
    def write(self,x,file):
        super().write(x,file);p=Path(file);d=json.loads(p.read_text());d['saddle_activation_sign']=self.side
        p.write_text(json.dumps(d,separators=(',',':'))+'\n')

def choose(weak):
    L=2*weak.l+weak.rho;grid=np.linspace(.035,.90,143);chosen=None
    X=weak.at(grid,[0.,np.pi/2]);px=weak.p
    for j,t in enumerate(grid):
        a,b=abs(X[2,j,0]),abs(X[1,j,1])
        for side in (-1,1):
            p=px+side*(X[0,j,0]+X[0,j,1])/2;h=side*(X[0,j,0]-X[0,j,1])/2
            tt=(1+side*t)*weak.l/L
            if p<.65 or min(a,b)<.36 or tt*L<=weak.endcap.width:continue
            score=(abs(h),min(p,1.),abs(a-b))
            if chosen is None or score>chosen[0]:
                chosen=(score,float(tt),1 if h>=0 else -1,dict(h=float(h),p=float(p),a=float(a),b=float(b)))
    if chosen is None:raise ValueError('no off-waist admissible material ring')
    return chosen[1:]

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('mode',choices=['transfer','solve','audit'])
    p.add_argument('source');p.add_argument('out',nargs='?');p.add_argument('--k',type=int,default=18);p.add_argument('--j',type=int,default=40)
    p.add_argument('--height',type=float,default=.12);p.add_argument('--amp',type=float,default=.50)
    p.add_argument('--steps',type=int,default=55);p.add_argument('--peak',type=float,default=.008)
    p.add_argument('--weight',type=float,default=180.);p.add_argument('--height-weight',type=float,default=105.)
    p.add_argument('--support-weight',type=float,default=.7);p.add_argument('--radius-weight',type=float,default=.6)
    p.add_argument('--per',type=int,default=6);p.add_argument('--nu',type=int,default=152);p.add_argument('--pairs',action='store_true');d=p.parse_args()
    if d.mode=='audit':print(json.dumps(audit(Raw(d.source),d.per,d.nu,d.pairs)));return
    if d.out is None:raise ValueError('missing output')
    opts=dict(stream=True,peak=d.peak,gauge=0.,arc_fair=0.,cw=.68,kr=3.84,rw=d.radius_weight,rb=1.29,
              support_weight=d.support_weight,support=.250,ball_weight=8.,mirror_ball=.255,collar_points=21)
    if d.mode=='transfer':
        weak=CurvedRaw(d.source);cap=weak.endcap;L=2*weak.l+weak.rho;tw,side,ring=choose(weak)
        print(json.dumps(dict(initial_actual_latitude=tw,orientation=side,original_ring=ring)),flush=True)
    else:
        old=Raw(d.source);cap,L,tw=old.cap,old.l,old.tw;side=int(old.d['saddle_activation_sign'])
    b=Active(d.k,d.j,L,tw,cap,d.amp,4*d.k,3,opts,d.weight,side=side,height=d.height,weight=d.height_weight)
    if d.mode=='transfer':b.write(b.from_weak(weak),d.out)
    else:optimize(b,b.initial(old),d.steps,d.out)
    print(json.dumps(audit(Raw(d.out),d.per,d.nu,d.pairs)),flush=True)
if __name__=='__main__':main()
