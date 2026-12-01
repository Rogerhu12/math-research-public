"""Replace full material patches by convex combinations of actual positions on the same time slice."""
from fractions import Fraction
import numpy as np
from r938_actual_closed_material_loops_of_the_gauss_map_on_the_registered_strong_sphere import chart
from r938_joint_temporal_endpoint_and_interior_curvature_corrections_on_the_four_change_sphere import TimePulses
from r938_joint_positive_triangular_material_charts_and_cartesian_tangents_on_the_compact_strong_endpoint import face_coords
from r938_two_dimensional_registered_material_charts_and_both_tangent_jets_of_the_actual_strong_sphere import constant,compose,prod
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import SCALE


def ray(label):
    axis,side,u,v=label
    raw=[None]*3
    raw[axis]=Fraction(side)
    for j,x in zip((i for i in range(3) if i!=axis),(u,v),strict=True):
        raw[j]=Fraction(x)
    return raw


def canonical(axis,side,uv):
    raw=ray((axis,side,*uv))
    i=max(range(3),key=lambda j:abs(raw[j]))
    return (i,1 if raw[i]>0 else -1,*(float(raw[j]/abs(raw[i])) for j in range(3) if j!=i))


def distances(label,protected):
    axis,side,u,v=label
    js=[j for j in range(3) if j!=axis]
    for marker in protected:
        p=ray(marker);den=side*p[axis]
        if den>0:
            yield max(abs(p[j]/den-Fraction(x)) for j,x in zip(js,(u,v),strict=True))


def patches(centers,protected,width,inner,turn):
    result=[]
    for label in centers:
        axis,side,u,v=label
        safe=min(distances(label,protected),default=Fraction(3))
        size=Fraction(float(width))
        while size>safe and size>Fraction(1,2048):
            size/=2
        if size<=Fraction(1,2048) or size>safe:continue
        h=float(size)
        # In coordinates rotated by multiples of ninety degrees, the triangle with
        # vertices (-2,-1),(2,-1),(0,3) contains the entire square [-1,1]^2.
        A=np.linalg.matrix_power(np.array([[0,-1],[1,0]],dtype=int),turn%4)
        offsets=np.array([[-2,-1],[2,-1],[0,3]])@A.T
        anchors=[canonical(axis,side,(Fraction(u)+size*int(x),Fraction(v)+size*int(y))) for x,y in offsets]
        result.append(dict(label=list(label),width=h,inner=float(inner),turn=int(turn%4),
                           anchor_labels=[list(k) for k in anchors],locked_separation=str(safe)))
    return result


def ramp(x):
    s=np.clip(x[:,0],0.,1.)
    return compose(x,s**3*(10+s*(-15+6*s)),30*s*s*(1-s)**2,60*s*(1-s)*(1-2*s))


def times_scalar(s):
    return s**3*(10+s*(-15+6*s))


def product_columns(w,cols):
    out=w[:,:,None]*cols[:,0,None,:]+w[:,0,None,None]*cols
    out[:,0]=w[:,0,None]*cols[:,0]
    out[:,3]+=2*w[:,1,None]*cols[:,1]
    out[:,4]+=w[:,1,None]*cols[:,2]+w[:,2,None]*cols[:,1]
    out[:,5]+=2*w[:,2,None]*cols[:,2]
    return out


def windows(M,spec):
    axis,side,u,v=spec['label'];r=spec['width'];inner=spec['inner']
    height=side*M[:,:,axis]/SCALE[axis]
    ii=np.flatnonzero(height[:,0]>.05)
    if not len(ii):return None
    uv,_=face_coords(M[ii],axis,side)
    coords=(uv[:,0]-[u,v])/r
    jj=np.flatnonzero(np.max(abs(coords),axis=1)<1)
    if not len(jj):return None
    ids=ii[jj];z=uv[jj].copy()
    z[:,0]-=[u,v];z/=r
    z=z@np.linalg.matrix_power(np.array([[0,-1],[1,0]],dtype=int),spec['turn'])
    one=constant(np.ones(len(ids)));x,y=z[:,:,0],z[:,:,1]
    weight=prod(ramp((one-prod(x,x))/(1-inner**2)),ramp((one-prod(y,y))/(1-inner**2)))
    weight=prod(weight,ramp((height[ids]-.05*one)/.05))
    # Exact in the stated chart. Rounding anchor labels still picks three actual
    # source points. Barycentric positivity never relies on fitting the triangle.
    l2=(y+one)/4;l1=(one-l2)/2+x/4;l0=one-l2-l1
    return ids,weight,np.stack((l0,l1,l2),axis=2)


class ConvexPatchMotion(TimePulses):
    def configure(self,specs,amount):
        self.specs=list(specs);self.amount=float(amount)
        if not 0.<=self.amount<=1.:raise ValueError('patch amount outside the convex range')
        self.patch_tables=[];self._anchor_ref=None;self._anchor_cache={}
        self._window_cache={}
        for spec in self.specs:self.patch_tables.append(self.static(chart(spec['anchor_labels'])))

    def anchors(self,t):
        if self._anchor_ref is not self.q:
            self._anchor_ref=self.q;self._anchor_cache={}
        if t not in self._anchor_cache:
            self._anchor_cache[t]=[super(ConvexPatchMotion,self).field(s,t,grad=True) for s in self.patch_tables]
        return self._anchor_cache[t]

    def parts(self,M):
        k=id(M)
        if k not in self._window_cache:
            if len(self._window_cache)>=128:self._window_cache.clear()
            self._window_cache[k]=(M,[windows(M,spec) for spec in self.specs])
        return self._window_cache[k][1]

    def field(self,setup,t,cached_parent=None,grad=False):
        parent=super().field(setup,t,cached_parent,grad)
        if not getattr(self,'specs',None) or self.amount==0. or t==0.:return parent
        gain=self.amount*times_scalar(t)
        if grad:value,dv,B=parent;B=B.copy()
        else:value=parent
        value=value.copy()
        for patch,anchor in zip(self.parts(setup[0]),self.anchors(t),strict=True):
            if patch is None:continue
            ids,w,bary=patch;w=gain*w
            actual=bary@anchor[0][:,0,:]
            value[ids]+=product_columns(w,actual-value[ids])
            if grad:
                cols=bary@anchor[2][:,0,:]
                B[ids]+=product_columns(w,cols-B[ids])
        return (value,dv,B) if grad else value

    def shape_basis(self,setup,t):
        if not getattr(self,'specs',None) or not self.amount or not t:
            return super().shape_basis(setup,t)
        # The registration and all patch coordinates are material-fixed during
        # each physical solve. The full anchor rows vary with the same controls.
        B=super().shape_basis(setup,t).copy()
        for patch,anchor in zip(self.parts(setup[0]),self.anchors(t),strict=True):
            if patch is None:continue
            ids,w,bary=patch;B[ids]+=product_columns(self.amount*times_scalar(t)*w,bary@anchor[2][:,0,:]-B[ids])
        return B
