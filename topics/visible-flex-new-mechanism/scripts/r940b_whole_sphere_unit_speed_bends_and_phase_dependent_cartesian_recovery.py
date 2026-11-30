"""A unit-speed bend of the complete physical B sphere, followed by periodic Cartesian corrections."""
import numpy as np
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import rotation
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def unit(v):
    return v/np.linalg.norm(v)


@measured('R940B_physical_long_axis_and_orthogonal_bending_plane')
def axis_frame(x,pair,azimuth):
    a,b=x[np.asarray(pair)]
    e=unit(b-a)
    basis=np.eye(3)[np.argmin(abs(e))]
    l=unit(basis-e*(basis@e))
    l=np.cos(azimuth)*l+np.sin(azimuth)*np.cross(e,l)
    return (a+b)/2,np.array([e,l,np.cross(e,l)])


def bend(y,o,frame,rate):
    """Position, both tangents, and all three second partials of the same ambient map."""
    if rate==0:return y.copy()
    a=y@frame.T
    s,v,w=((y[:,0]-o)@frame.T).T
    angle=rate*s
    c=np.cos(angle);h=np.sin(angle)
    scale=1-rate*v
    if scale.min()<=0 or np.ptp(angle)>=2*np.pi:
        raise ValueError('ambient cylindrical sector exceeds its injective chart')
    T=np.stack((c,h,np.zeros_like(c)),axis=1)
    N=np.stack((-h,c,np.zeros_like(c)),axis=1)
    out=np.zeros_like(a)
    out[:,0,0]=s*np.sinc(angle/np.pi)-v*h
    out[:,0,1]=s*(angle*.5)*np.sinc(angle/(2*np.pi))**2+v*c
    out[:,0,2]=w
    for j in range(1,6):
        out[:,j]=scale[:,None]*a[:,j,0,None]*T+a[:,j,1,None]*N
        out[:,j,2]+=a[:,j,2]
    for j,k,i in [(1,1,3),(1,2,4),(2,2,5)]:
        out[:,i]+=rate*(scale*a[:,j,0]*a[:,k,0])[:,None]*N
        out[:,i]-=rate*(a[:,j,0]*a[:,k,1]+a[:,k,0]*a[:,j,1])[:,None]*T
    out=out@frame
    out[:,0]+=o
    return out


class Parent:
    @measured('R940B_restore_each_actual_phase_dependent_spatial_field_at_material_labels')
    def __init__(self,grid,old_co,new):
        self.g=grid
        self.parts=grid.parts(old_co)
        self.new=new
        self.y={}
        self.indices=np.arange(grid.n)

    @measured('R940B_physical_parent_phase_at_labeled_points')
    def local(self,j):
        if j not in self.y:
            self.y[j]=self.g.value(self.parts,self.indices,j,self.new)
        return self.y[j]


class Bent:
    """The parent phase in world space is bent first. All later corrections vanish at phase zero."""
    def __init__(self,parent,setup,rate,azimuth,phase):
        self.pr=parent;g=parent.g
        self.n=g.n;self.angles=g.angles;self.fields=g.fields
        self.moving=g.moving;self.names=g.names;self.material=g.material;self.orientation=g.orientation
        self.shift=g.shift;self.target=g.target;self.world=g.world;self.parts=g.parts
        self.o,self.frame=setup(azimuth)
        self.rate=rate;self.phase=phase;self.cache={}

    def ops(self,ix,j,new):
        return self.pr.g.ops(ix,j,True)

    def local(self,j):
        if j not in self.cache:
            ix=self.pr.indices
            a=2*np.pi*j/self.angles
            k=self.rate*((1-np.cos(a))/2 if self.phase=='half' else np.sin(a))
            begin=self.pr.local(j)
            if k==0:
                self.cache[j]=begin
            else:
                y=bend(self.world(begin,ix,j),self.o,self.frame,k)
                y[self.moving]=y[self.moving]@rotation(a)
                self.cache[j]=y
        return self.cache[j]

    def value(self,parts,ix,j,new):
        body=self.local(j)[ix]
        if j%self.angles==0:return body.copy()
        d=self.pr.g;c=self.shift(ix,j);origin=np.where(self.moving[ix],ix,c)
        a=2*np.pi*j/self.angles
        return body+parts[0][c]-parts[0][ix]+np.sin(a)*parts[1][origin]+(1-np.cos(a))*parts[2][origin]

    def actual(self,co,ix,j,new):
        op,_=self.ops(ix,j,new)
        return self.local(j)[ix]+np.stack([a@co for a in op],axis=1)


@measured('R940B_unit_speed_bend_physical_six_and_both_analytic_position_derivative_orders')
def signed_bend(w):
    # Test the composition with the actual physical parent in two material directions
    # by differentiating the ambient map along its quadratic Taylor jets.
    j=w.angles//4;ids=np.linspace(0,w.n-1,45,dtype=int)
    y=w.world(w.pr.local(j)[ids],ids,j)
    a=2*np.pi*j/w.angles
    k=w.rate*((1-np.cos(a))/2 if w.phase=='half' else np.sin(a))
    b=bend(y,w.o,w.frame,k)
    records=[]
    for v in ((1.,0.),(.7,-.6),(0.,1.)):
        T=v[0]*y[:,1]+v[1]*y[:,2]
        H=v[0]**2*y[:,3]+2*v[0]*v[1]*y[:,4]+v[1]**2*y[:,5]
        E=v[0]*b[:,1]+v[1]*b[:,2]
        F=v[0]**2*b[:,3]+2*v[0]*v[1]*b[:,4]+v[1]**2*b[:,5]
        errors=[]
        for h in (4e-4,2e-4,1e-4):
            z=np.zeros_like(y);z[:,0]=y[:,0]+h*T+h*h*H/2
            hi=bend(z,w.o,w.frame,k)[:,0]
            z[:,0]=y[:,0]-h*T+h*h*H/2;lo=bend(z,w.o,w.frame,k)[:,0]
            errors.append([h,float(np.max(abs((hi-lo)/(2*h)-E)/np.maximum(1,abs(E)))),
                           float(np.max(abs((hi+lo-2*b[:,0])/h**2-F)/np.maximum(1,abs(F))))])
        records.append(errors)
    return records
