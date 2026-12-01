"""Use the selected congruent C reference directly and move a true image chord.

The exact registered spatial correction with weights (1,0,...,0) cancels
its entire older donor. The same saved poses and fixed material labels define
the two-jets on every new grid. Image-chord readings use a continuous upper
bound for the *initial* diameter and the actual current endpoint positions.
"""
from types import SimpleNamespace
import numpy as np
from scipy.spatial.distance import pdist
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import reference
from r940c_spatial_fields_at_both_ends_of_the_material_displacement_for_the_nineteen_step_surface import source
from r940c_continue_the_actual_strong_force_return_with_timed_cartesian_hermite_corrections import Meridian,site,keys
from r940c_whole_material_green_radius_family_on_the_actual_spatial_return import chart
from r940c_registered_whole_reference_sphere_and_a_smooth_time_path_of_rigid_alignments import marked_positions_and_jets


class AxisReference:
    six = staticmethod(reference)


class ExactWorld:
    def __init__(self, st):
        self.hot=[keys(v) for v in st['material_sites']]
        self.raw=SimpleNamespace(hot=self.hot)
        self.pairs=[(keys(a),keys(b),int(s)) for a,b,s in st['ordered_pairs']]
        self.mer=Meridian()

    def mesh(self, rule):
        n,k,off,_=rule
        _,g,names,material=source(AxisReference(),n,k,off,self.raw.hot)
        d=ExactRule()
        d.angles=k;d.n=len(names);d.names=names;d.material=material;d.metric=g
        d.sphere=chart(self.mer,names,material)
        d.moving=names!='upper-disk'
        d.orientation=np.where(np.isin(names,['upper','lower-flat']),-1.,1.)
        d.reference=marked_positions_and_jets(names,material)
        d.contact=[(site(names,material,a),site(names,material,b),s) for a,b,s in self.pairs]
        return d


class ExactRule:
    def shift(self, ix, j):
        return ix//self.angles*self.angles+(ix%self.angles-j)%self.angles
    def target(self, ix, j, new):
        return self.metric[self.shift(ix,j)]
    def discard_tables(self):
        pass


def reference_value(d, pose, ix, j):
    R,b=pose(2*np.pi*j/d.angles)
    y=d.reference[d.shift(ix,j)]@R.T
    y[:,0]+=b
    return y


def diameter_upper(model,q,with_gradient=False):
    """Reference D<10.8. At t=0 the bend vanishes and only 20 scalar fields can be live."""
    grad=np.zeros((60,3))
    if q is None or model is None or not model.initial_free:
        return (10.8,grad) if with_gradient else 10.8
    c=np.asarray(q).reshape(60,3)[:20].reshape(4,5,3).copy()
    guard=4. if model.protect else 1.
    if not model.protect:
        c[:,0]-=c[:,0].mean(axis=0)
    lengths=np.linalg.norm(c,axis=2);rows=lengths.sum(axis=1)
    i=int(np.argmax(rows));v=10.8+2.*model.D*guard*rows[i]
    if not with_gradient:return float(v)
    a=grad[:20].reshape(4,5,3)
    np.divide(c[i],lengths[i,:,None],out=a[i],where=lengths[i,:,None]>0.)
    if not model.protect:
        a[:,0]-=a[:,0].mean(axis=0)
    return float(v),grad*(2.*model.D*guard)


def separated_pairs(y,count=3):
    n=len(y)
    if n<2:return []
    i,j=np.triu_indices(n,1)
    length=pdist(y)
    keep=[];vectors=[]
    for ix in np.argsort(-length):
        if length[ix]<=0.:break
        u=(y[j[ix]]-y[i[ix]])/length[ix]
        if any(abs(u@v)>.94 for v in vectors):continue
        keep.append((int(i[ix]),int(j[ix]),u));vectors.append(u)
        if len(keep)==count:break
    return keep


class MaterialChord:
    """Half the same-label chord change survives either rigid component and translations."""
    def __init__(self,material,pair):
        X,Y,B0,B1=material
        i,j,self.axis=pair
        self.x=X[j,0]-X[i,0];self.y=Y[j,0]-Y[i,0]
        self.kx=B0[j,0]-B0[i,0];self.ky=B1[j,0]-B1[i,0]
        self.i=i;self.j=j

    def value(self,x):
        c=x.reshape(60,3)
        d=self.y+self.ky@c
        size=float(np.linalg.norm(d))
        unit=d/size if size else np.zeros(3)
        gap=.5*(self.axis@(self.x+self.kx@c)-size)
        grad=.5*(self.kx[:,None]*self.axis-self.ky[:,None]*unit)
        return float(gap),grad.ravel()


class ImageChord:
    def __init__(self,material,model,pair):
        _,Y,_,B=material
        i,j,u=pair
        self.i=i;self.j=j;self.u=u;self.model=model
        self.chord=Y[j,0]-Y[i,0]
        self.k=B[j,0]-B[i,0]

    def support(self,x,D):
        c=x.reshape(60,3)
        U,G=diameter_upper(self.model,c,True)
        low=float(self.u@(self.chord+self.k@c))
        return (U+.002*D-low)/D,((G-self.k[:,None]*self.u)/D).ravel()


def chord_reading(y,model,q):
    if len(y)<2:raise ValueError('a physical image chord needs two material endpoints')
    distances=pdist(y);k=int(np.argmax(distances))
    n=len(y);i=int(np.searchsorted(np.arange(n)*(2*n-np.arange(n)-1)//2,k,side='right')-1)
    j=int(k-i*(2*n-i-1)//2+i+1)
    up=diameter_upper(model,q)
    return dict(first=i,second=j,chord=float(distances[k]),initial_diameter_upper=up,
                floating_Hausdorff_lower=max(0.,float(distances[k]-up)/2.),
                directed_endpoint_roundoff_verified=False)
