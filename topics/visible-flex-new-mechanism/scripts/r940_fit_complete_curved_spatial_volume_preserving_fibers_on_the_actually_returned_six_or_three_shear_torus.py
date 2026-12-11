"""Carry the actually retained straight layers, then fit three volume-preserving curved spatial shears."""
import sys
import numpy as np
from flint import arb
import continue_the_attained_triplet_of_volume_preserving_world_shears as earlier
import curved_volume_shear_optimization_host as host
import curved_shear_jets_and_true_physical_responses as curved
from the_attained_successive_shear_torus_before_curved_spatial_fibers import ID,ZIP,PRIOR,PRIOR_ZIP

OUT='three_curved_spatial_volume_preserving_shears_on_the_returned_closed_quarter_torus.json'
PAR='dyadic_fields_on_three_curved_volume_preserving_spatial_fibers_of_the_torus.npz'

class Returned:
    def __init__(self,d,mix,gain,frame,frs,old_source):
        self.first=earlier.Returned(d,mix,gain,frame,frs,old_source)
        self.mix=mix;rec=d.read(earlier.OUT);k=rec['selected']
        if not rec['finished'] or rec['parent']!=PRIOR:raise ValueError('wrong actual second straight-shear parent')
        self.chosen=self.first.chosen;self.sides=self.first.sides;self.knots=self.first.knots
        self.more=None
        if k is not None:
            with np.load(d.previous/earlier.PAR,allow_pickle=False) as z:
                if int(z['world'])!=PRIOR or str(z['target'].item())!=d.view['reference_sha'] or int(z['parent_gain'])!=gain:
                    raise ValueError('wrong accepted six-layer physical controls')
                self.more=z['weights'].copy();self.K=z['knots'].copy();self.den=int(z['denominator'])
                self.frs=[(a,int(k0)) for a,k0 in zip(z['axes'],z['axis_denominators'])];self.axes=[a/q for a,q in self.frs]
            self.sides=np.array(rec['trials'][k]['sides']);self.knots=np.unique(np.r_[self.knots,self.K]);self.chosen=int(k)

    def tangents(self,t,X,T):
        x,v=self.first.tangents(t,X,T)
        if self.more is None:return x,v
        return earlier.host.three.move(x,v,self.axes,self.mix(t,self.more,self.K)/self.den)

    def jets(self,t,F):
        F=self.first.jets(t,F)
        return F if self.more is None else earlier.host.three.jets(F,self.axes,self.mix(t,self.more,self.K)/self.den)

    def endpoints(self,cap,marks,ends):
        cap,marks,ends=self.first.endpoints(cap,marks,ends)
        if self.more is None:return cap,marks,ends
        def apply(x,k):
            for fr,c in zip(self.frs,self.more[k]):x=earlier.host.win.directed_point(x,c,self.den,fr)
            return x
        osc=sum((arb(max(0,int(c.max()))-min(0,int(c.min())))/self.den for c in self.more[0]),arb(0))
        return (cap+osc).upper(),[[apply(x,k) for x in marks[k]] for k in (0,-1)],[apply(x,-1) for x in ends]

def select_frames(X,T):
    use=np.unique(np.r_[np.linspace(0,len(X)-1,min(49,len(X)),dtype=int),len(X)-1])
    px=[];pt=[];pv=[]
    for j in use:
        eig,v=np.linalg.eigh(T[j]@T[j].swapaxes(1,2))
        for sign,k in ((-1,0),(1,1)):
            ii=np.argsort(sign*(eig[:,k]-1))[-5:]
            px.extend(X[j][ii]);pt.extend(T[j][ii]);pv.extend(v[ii,:,k])
    x=np.asarray(px);T=np.asarray(pt);v=np.asarray(pv);u=np.einsum('ni,nia->na',v,T)
    frames=[];scores=[];seen=set()
    for frame in host.physical.old.FRAMES:
        for A,q in curved.frames(frame):
            e=A/q;key=tuple(e.ravel())
            if key in seen:continue
            seen.add(key);_,dx=curved.tangent_columns(x,T,e)
            y=2*np.einsum('pa,pi,pika->pk',u,v,dx)
            frames.append((A,q));scores.append(np.linalg.norm(y,axis=1)**2/np.maximum(1e-12,(u*u).sum(axis=1)**2))
    ids=[];old=np.zeros(len(x))
    for _ in range(3):
        avail=[i for i,(a,d) in enumerate(frames) if all(abs(a[0]/d @ (frames[j][0][0]/frames[j][1]))<.99 for j in ids)]
        z=max(avail,key=lambda i:np.quantile(np.sqrt(old+scores[i]),.08)+.10*np.sqrt(old+scores[i]).mean())
        ids.append(z);old+=scores[z]
    return [frames[i] for i in ids]

if __name__=='__main__':
    host.three=curved;host.OUT,host.PAR=OUT,PAR
    host.one.ID,host.one.ZIP=ID,ZIP
    host.one.main(joint=lambda d:host.solve(d,sys.modules[__name__]),only_inputs=True)
