"""R858 fixed three-arc world with a scalar density word and actual four-window physics."""
import numpy as np
import density_lip_controls as original_grid
import fixed_trace_lip_world as base
import fixed_trace_lip_shape as shape
import four_window_lip_positive_density as windows


def size(spec):
    sizes=list(shape.size(spec))
    # A constant radial coefficient is physical in the linear-window chart.
    # Keep every original nonconstant Chebyshev mode.
    sizes[1]+=1
    return tuple(sizes)


def lift(z,spec):
    out=np.zeros(size(spec))
    _,r,a,t,_=z.shape
    out[:,:r,:a,:t]=z
    return out


class WindowBeam(base.Beam):
    def words(self,z):
        if self.rb.shape[-1]+1==z.shape[0]:
            self.rb=np.concatenate((np.ones_like(self.rb[...,:1]),self.rb),axis=-1)
        return super().words(z)


class World(base.World):
    def __init__(self,sp,family,design,z,level=1.):
        super().__init__(sp,family,design,z,level=level)
        self.reset_window_measurement()

    def reset_window_measurement(self):
        self.window_minima={}
        self.window_maxima={}
        self.window_matrices={}

    @staticmethod
    def quadrature(sp,level):
        original,_=original_grid.quadrature(sp,level)
        subdivisions=int(np.ceil(sp["window_angle_subdivisions"]*level))
        return windows.quadrature(original,subdivisions)

    def build_density(self,T,W,speed,weights,goal,theta,reserve,s):
        return windows.Density(s,weights,goal,theta,W,self.sp["window_positive_margin_delta"])

    def observe_density(self,d):
        g=d.geometry
        key=(len(g.s),g.theta)
        if key not in self.window_matrices:
            self.window_matrices[key]={
                "nodes":len(g.s),"yaw":g.theta,"scaled_physical_window_matrix":g.V.tolist(),
                "unscaled_physical_window_matrix":(g.V/g.axis[:,None]).tolist(),
                "scaled_infinity_condition":g.scaled_condition,
                "scaled_broad_background_matrix":g.broad_V.tolist(),
                "scaled_broad_background_infinity_condition":g.broad_scaled_condition,
                "physical_infinity_condition":g.physical_condition,
                "maximum_sampled_minus_continuous_matrix_entry":g.matrix_error,
                "exact_reserved_length_and_vector":(g.reserved_moments/g.axis).tolist(),
                "sampled_reserved_length_and_vector":(g.reserved_trapezoid_moments/g.axis).tolist()}
        minima={"measured_minimum_initial_barycentric_mass":float(np.min(d.alpha)),
                "measured_minimum_final_window_mass":d.minimum_actual_mass,
                "measured_minimum_broad_background_mass":d.minimum_broad_background_mass,
                "measured_minimum_background_scale":float(np.min(d.gamma)),
                "measured_minimum_density_minus_exact_reserve":d.minimum_density_excess,
                "scaled_window_matrix_minimum_singular_value":d.minimum_singular,
                "physical_window_matrix_minimum_singular_value":d.physical_minimum_singular}
        for k,v in minima.items():
            self.window_minima[k]=min(self.window_minima.get(k,v),v)
        maxima={"measured_maximum_actual_window_mass_norm":float(np.max(np.linalg.norm(d.coefficients,axis=0))),
                "measured_maximum_physical_endpoint_residual":d.error}
        for tag,arr in (("hybrid",d.four_residuals),("all_trapezoid",d.trapezoid_four_residuals)):
            for label,value in zip(("length","local_frame_x","local_frame_y","local_frame_z"),arr):
                maxima[tag+"_maximum_abs_"+label+"_residual"]=float(value)
        for k,v in maxima.items():
            self.window_maxima[k]=max(self.window_maxima.get(k,v),v)

    def window_report(self):
        return {"strict_physical_transverse_radius":windows.RESERVED_RADIUS,
                "sampled_window_geometry":list(self.window_matrices.values()),
                **self.window_minima,**self.window_maxima}


    def grid(self,side,local,qs,alpha):
        e=(1,-1)[side];t=local if side==0 else 1-local
        v,vt,vtt=shape.clock(t)
        h=self.step;dv=self.vstep
        v0=np.maximum(0.,v-dv);v1=np.minimum(shape.L,v+dv)
        vs=np.r_[v,v0,v1];a=len(v)
        qq=np.concatenate([qs+j*h for j in (-2,-1,0,1,2)]);n=len(qs)
        p=WindowBeam(self,side,qq,alpha,vs,self.radial_q)
        self.max_root=max(self.max_root,p.error);self.min_root_singular=min(self.min_root_singular,p.minimum_singular)
        f=p.pos[:a].reshape(a,5,n,3);u=p.tangent[:a].reshape(a,5,n,3)
        c=2;f0=f[:,c];v0t=u[:,c];fx=e*vt[:,None,None]*v0t
        fpp=(-f[:,4]+16*f[:,3]-30*f[:,2]+16*f[:,1]-f[:,0])/(12*h*h)
        fp=(f[:,0]-8*f[:,1]+8*f[:,3]-f[:,4])/(12*h)
        fxp=e*vt[:,None,None]*(u[:,0]-8*u[:,1]+8*u[:,3]-u[:,4])/(12*h)
        ss=(p.tangent[2*a:,c*n:(c+1)*n]-p.tangent[a:2*a,c*n:(c+1)*n])/(v1-v0)[:,None,None]
        ss[(v<1e-14)|(v>shape.L-1e-14)]=0.
        fxx=vtt[:,None,None]*v0t+vt[:,None,None]**2*ss
        return np.stack((f0,fx,fp,fxx,fxp,fpp),axis=2)


class Tile(base.Tile):
    def __init__(self,world,side,q,v,alpha,Ds):
        self.b=WindowBeam(world,side,q,alpha,v,world.radial_q);self.side=side
        self.D,self.E,self.V=Ds;self.t=self.b.t
        p=world.donor.values(q,alpha);self.dp=base.tc.rotation(p[7],self.t,True);self.dd=base.tc.rotation(p[8],self.t,True)
        self.tq=p[1][None,:,None];self.tqq=p[2][None,:,None];self.guide=self.make(self.b.local,self.b.U,True)
