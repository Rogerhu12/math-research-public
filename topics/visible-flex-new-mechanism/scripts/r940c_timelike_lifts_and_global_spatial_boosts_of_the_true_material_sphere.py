"""Finite smooth ambient boosts on one physical material sphere, at every material time."""
import numpy as np
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def lift(y, centre, ell):
    x=y[:,0]-centre
    R=np.sqrt(ell*ell+np.sum(x*x,axis=1))
    u=x/R[:,None]
    jets=np.empty((len(y),6))
    jets[:,0]=R
    jets[:,1:]=np.einsum('ni,nji->nj',u,y[:,1:])
    for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
        jets[:,k]+=(np.einsum('ni,ni->n',y[:,i],y[:,j])-jets[:,i]*jets[:,j])/R
    return jets


def transform(y,b,centre,ell,offset):
    if not np.any(b):return y
    a=np.sqrt(1.+b@b)
    # Subtract a spatially constant time-dependent translation, which fixes the shift
    # of the selected reference point to first order. The inverse and metric law persist.
    h=lift(y,centre,ell);v=y@b/(1.+a);v[:,0]-=centre@b/(1.+a)
    h[:,0]-=offset
    return y+(h+v)[:,:,None]*b


def wave(angle):
    return np.array([1.,np.sin(angle),.5*(1.-np.cos(angle))])


class Body:
    @measured('C21_material_shoulder_reconstruction_and_global_smooth_boost_fields')
    def __init__(self,old,co,centres,ell,origin):
        self.old=old;self.parent=old.parts(co)
        self.centres=np.array(centres);self.ell=np.array(ell)
        self.offset=np.sqrt(self.ell**2+np.sum((self.centres-origin)**2,axis=1))
        self.n=old.n;self.angles=old.angles;self.moving=old.moving;self.orientation=old.orientation
        self.names=old.names;self.material=old.material;self.metric=old.metric
        self.count=9*len(ell);self.stack=[];self.cache={}
    def shift(self,idx,j):return self.old.shift(idx,j)
    def target(self,idx,j,new):return self.old.target(idx,j,new)
    def parts(self,co):return co.reshape(-1,3,3)
    def apply(self,y,beta,layer):
        rates=layer@wave(beta)
        for b,c,l,r in zip(rates,self.centres,self.ell,self.offset,strict=True):
            y=transform(y,b,c,l,r)
        return y
    def current(self,idx,j):
        if j not in self.cache:
            ix=np.arange(self.n);z=self.old.value(self.parent,ix,j,False)
            for layer in self.stack:z=self.apply(z,2*np.pi*j/self.angles,layer)
            self.cache[j]=z
        return self.cache[j][idx]
    def value(self,parts,idx,j,new):
        return self.apply(self.current(idx,j),2*np.pi*j/self.angles,parts)
    def append(self,q):
        self.stack.append(self.parts(q.copy()));self.cache.clear()
    def columns(self,idx,j):
        z=self.current(idx,j);f=wave(2*np.pi*j/self.angles)
        S=np.stack([lift(z,c,l) for c,l in zip(self.centres,self.ell,strict=True)],axis=-1)
        S[:,0]-=self.offset
        return np.einsum('nbm,ij,k->nbimjk',S,np.eye(3),f).reshape(len(idx),6,3,self.count)


@measured('C21_select_multiple_physical_centres_from_the_true_parent_curvature_and_diameter_points')
def centres_from_parent(old,co,labels,oldpairs):
    from r940c_corotating_material_neighborhoods_and_opposed_spatial_phase_rates import site
    ids=[site(old.names,old.material,k) for k in labels+oldpairs]
    z=old.value(old.parts(co),np.array(ids),0,False);xyz=z[:,0]
    origin=.5*(xyz[-1]+xyz[-2]);centres=[origin];ell=[1.3]
    for i,key in enumerate(labels):
        p=xyz[i]
        if any(np.linalg.norm(p-c)<.14 for c in centres):continue
        centres.append(p);ell.append(.18 if key[0]=='upper' else .65)
    for i in (-2,-1):
        if all(np.linalg.norm(xyz[i]-c)>.20 for c in centres):
            centres.append(xyz[i]);ell.append(.8)
    for axis in np.eye(3):
        centres.extend([origin+1.8*axis,origin-1.8*axis])
        ell.extend([.7,.7])
    return np.array(centres),np.array(ell),origin
