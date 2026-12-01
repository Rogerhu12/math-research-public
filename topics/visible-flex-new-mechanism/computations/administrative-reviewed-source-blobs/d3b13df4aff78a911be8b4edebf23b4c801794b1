"""Vary disjoint pole intervals, full material level curves and their common clock on the original B1 sphere."""
import numpy as np
from r940b_integrable_spatial_positions_from_distinct_material_time_poles import MaterialPoleFields, SharedFields
from r940b_two_independent_material_coordinates_and_noncoaxial_full_surface_frames import prod


class VariableLevels(MaterialPoleFields):
    """Four smooth scalar coordinates on the material sphere. Their ranges remain separated for all finite controls."""
    def __init__(self,base,control):
        self.base=base
        controls=np.asarray(control,dtype=float)
        n=len(base.mid)
        if controls.size!=6*n+1 or np.any(~np.isfinite(controls)):
            raise ValueError('two tangent-axis components, two quadratic components and two interval controls per pole are required')
        self.controls=controls.copy()
        self.at_origin=not np.any(controls)
        theta=controls[:-1].reshape(n,6)
        # The axis chart covers its entire open hemisphere. Rotate both perpendicular
        # directions with the same proper rotation, so the level functions use a single smooth frame.
        axes=[];rows=[]
        for a,old in zip(base.axes,theta,strict=True):
            b=np.eye(3)[int(np.argmin(abs(a)))];b-=a*(a@b);b/=np.linalg.norm(b)
            c=np.cross(a,b)
            director=a+old[0]*b+old[1]*c;director/=np.linalg.norm(director)
            v=np.cross(a,director)
            def rotate(x):
                return x+np.cross(v,x)+np.cross(v,np.cross(v,x))/(1.+a@director)
            coeff=.48*old[2:4]/np.hypot(1.,np.linalg.norm(old[2:4]))
            axes.append(director);rows.append((rotate(b),rotate(c),coeff))
        low=base.mid-base.width;high=base.mid+base.width
        if self.at_origin:
            midpoint=base.mid.copy();width=base.width.copy();rate=base.rate;axes=base.axes
        else:
            gaps=np.r_[low[0],low[1:]-high[:-1]]*np.exp(theta[:,4])
            width=base.width*np.exp(theta[:,5])
            bottoms=np.cumsum(gaps)+np.r_[0.,np.cumsum(2*width[:-1])]
            midpoint=bottoms+width;rate=base.rate*np.exp(controls[-1])
        super().__init__(base.axes,midpoint,width,base.degree,rate)
        self.axes=np.asarray(axes,dtype=float)
        self.frames=rows

    def field(self,S):
        if self.at_origin:return self.base.field(S)
        ans=super().field(S)
        for j,(b,c,co) in enumerate(self.frames):
            u=S@b;v=S@c
            ans[:,:,j]+=self.width[j]*(co[0]*(prod(u,u)-prod(v,v))+2*co[1]*prod(u,v))
        return ans

    def spec(self):
        return dict(base=self.base.spec(),level_controls=self.controls,
                    generated_intervals=np.column_stack((self.mid-self.width,self.mid+self.width)),
                    axes=self.axes,axis_singular_values=np.linalg.svd(self.axes,compute_uv=False),
                    degree=self.degree,rate=self.rate,
                    model='disjoint intervals and independent elliptic material level families')


def changed(model,parameters):
    return SharedFields(model.original,VariableLevels(model.poles,parameters))


def seeds(model):
    n=len(model.poles.mid)
    h=np.zeros((n,6))
    yield 'actual_original_levels',np.zeros(6*n+1)
    # The two configurations change both the axes and the contours of each real level.
    # Their directions are subsequently fitted jointly to the current Cartesian observations.
    for k,phase in enumerate((.21,1.37)):
        angle=phase+np.arange(n)*2.4
        h[:,0]=.54*np.cos(angle);h[:,1]=.56*np.sin(angle)
        h[:,2]=.78*np.cos(2*angle);h[:,3]=.78*np.sin(2*angle)
        h[:,4]=.26*np.cos(angle+1.);h[:,5]=.27*np.sin(angle-.5)
        yield 'whole_material_level_deformation_'+str(k),np.r_[h.ravel(),(-1.)**k*.24]
