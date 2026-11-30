"""Compact, spatially clamped two-variable Cartesian fields at paid near-contact and curvature sites."""
import numpy as np
from r935_free_rotational_profile_on_an_annulus_between_two_actual_planar_ports import Rotor as OriginalRotor


def bump(x,scale):
    wall=np.maximum(0.,1-x*x);on=wall>0.
    return wall**3,-6*x*wall**2/scale,(24*x*x*wall-6*wall**2)*on/scale**2


class ExtendedRotor(OriginalRotor):
    def __init__(self,body,sites):
        super().__init__(body);self.old_count=self.count;self.sites=sites
        self.count+=3*len(sites)
    def field(self,kind,x,p,q,columns=False):
        if len(q)==self.old_count:
            original=self.count;self.count=self.old_count
            try:return super().field(kind,x,p,q,columns)
            finally:self.count=original
        x,p=np.broadcast_arrays(x,p);x=x.ravel();p=p.ravel()
        original=self.field(kind,x,p,q[:self.old_count],columns)
        if columns:
            Y,J=original
            A=np.zeros((*Y.shape,len(q)));A[:,:,:,:self.old_count]=J
        else:Y=original
        if kind=='bridge':
            blocks=[]
            for y,phi,wy,wp in self.sites:
                z=np.remainder(p-phi+np.pi,2*np.pi)-np.pi
                a,b,c=bump((x-y)/wy,wy);d,e,f=bump(z/wp,wp)
                blocks.append(np.stack((a*d,b*d,a*e,c*d,b*e,a*f),axis=1))
            if blocks:
                Z=np.stack(blocks,axis=2)
                Y+=Z@q[self.old_count:].reshape(-1,3)
                if columns:
                    for j in range(3):A[:,:,j,self.old_count+j::3]=Z
        return (Y,A) if columns else Y


def sites(obs,body):
    cut=body['open_fraction'];loc=[]
    if obs['k_at'][0]=='bridge':loc.append(obs['k_at'][1:])
    for v in obs['ball_pair'][:2]:
        if v[0]=='bridge':loc.append(v[1:])
    u,p,_,_,beta=obs['metric_peak'];loc.append([u,p-beta])
    loc.extend(([.18,j*np.pi/2] for j in range(4)))
    loc.extend(([.5,j*np.pi/2+.27] for j in range(4)))
    loc.extend(([.82,j*np.pi/2] for j in range(4)))
    out=[]
    for u,p in loc:
        if not cut<u<1-cut:continue
        w=min(.19,.96*(u-cut),.96*(1-cut-u))
        for wy,wp in [(w,1.24),(w*.47,.82)]:
            if wy>1e-4:
                key=(float(u),float(p%(2*np.pi)),float(wy),float(wp))
                if key not in out:out.append(key)
    return out
