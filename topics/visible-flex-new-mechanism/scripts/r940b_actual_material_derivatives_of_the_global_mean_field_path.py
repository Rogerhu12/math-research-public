"""Global H-coordinate derivatives on the actual moved material labels with a fixed positive map."""
import numpy as np
from r940b_round_material_boosts_and_latitude_twists_with_actual_displaced_two_jets import Actual,transformed,material
from r940b_whole_sphere_trace_free_material_and_joint_spatial_columns_on_the_returned_mean_paths import axes
from r940b_rigid_free_cartesian_modes_and_quadratic_acceleration_on_the_physical_B11_metric import scalar_columns
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import reference
from r940b_linearize_the_whole_mean_curvature_pose_graph_and_two_jet_position_recovery import recovery
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


class Packed(Actual):
    def __init__(self,a):
        self.w=a.w;self.donor=a.donor;self.space=a.space;self.bands=a.bands;self.bounds=a.bounds;self.inverse_grids=a.inverse_grids;self.cache={}
    def read(self,name,t,p,q):
        k=(name,t.tobytes(),p.tobytes())
        if k not in self.cache:
            d=self.donor;y=reference(self.w,name,t,p)
            h=scalar_columns(y,d['ambient_centres'],d['ambient_widths'],d['coordinate_origin'],float(d['scale']))
            b=self.space.basis(name,t,p);self.cache[k]=[np.hstack((z.toarray(),s)) for z,s in zip(b,h,strict=True)]
        return np.stack([s@q for s in self.cache[k]],axis=1)


@measured('B11_signed_finite_difference_of_full_polar_Poisson_and_closed_position_sensitivity')
def check(g,c,seed,width):
    r,D,detail=recovery(g,c,width,seed)
    w=np.cos(.47+.73*np.arange(len(c)));w/=np.linalg.norm(w)
    direct=np.einsum('mdk,k->md',D,w);record=[]
    for h in (.0004,.0001,.000025):
        plus=g.reconstruct(c+h*w,width,seed,.3)[0];minus=g.reconstruct(c-h*w,width,seed,.3)[0]
        fd=(plus-minus)/(2*h)
        absolute=np.linalg.norm(fd-direct);record.append((h,absolute,absolute/max(1e-10,np.linalg.norm(direct),np.linalg.norm(fd))))
    return r,D,detail|dict(direction=record,verified=bool(min(u[2] for u in record)<4.5e-4))


class State:
    @measured('B11_all_keyframe_Gauss_Codazzi_actual_scalar_control_rates_and_closed_position_columns')
    def __init__(self,g,nodes,prior=None,width=.043):
        self.nodal=nodes;self.G=g;self.width=width;self.c=[];self.cols=[];self.checks=[];self.base=[]
        for j,n in enumerate(nodes):
            c=g.mean.actual_increment(n)
            if prior is not None and j and len(prior)==len(nodes)-1:
                p=np.array(prior[j-1]['mean_coefficients'])
                # Earlier H values are initial guesses. The actual parent six-jet fixes the current fit.
                if p.shape==c.shape:c=(p+c)/2
            self.c.append(c)
            if j==0:
                self.cols.append(np.zeros(nodes.shape[1:]+(len(c),)));self.base.append(np.zeros_like(n));continue
            if j in (len(nodes)//2,len(nodes)-1):
                b,D,v=check(g,c,n,width)
            else:
                b,D,v=recovery(g,c,width,n);v['verified']=None
            self.checks.append(v);self.cols.append(D);self.base.append(b)
        self.c=np.stack(self.c);self.cols=np.stack(self.cols);self.base=np.stack(self.base)
    def time_weights(self,j):
        s=j/(len(self.c)-1)
        return np.array([s*s*(3-2*s),4*s*(1-s)])
    def full_rates(self,d):
        return np.stack([self.time_weights(j)@d.reshape(2,-1) for j in range(len(self.c))])
    @measured('B11_nonlinear_closed_frame_and_all_derivative_position_recovery_retaining_actual_parent')
    def realize(self,d):
        rates=self.full_rates(d);out=[self.nodal[0]]
        for j in range(1,len(rates)):
            q,_=self.G.reconstruct(self.c[j]+rates[j],self.width,self.nodal[j],.3)
            out.append(self.nodal[j]+q-self.base[j])
        return np.stack(out)
    @measured('B11_true_materially_registered_mean_field_position_Jacobian_and_real_curvature_columns')
    def physical_columns(self,actual,a,maps,j,idx):
        g=a.g;ids=a.ids[idx];P=material(g.names[ids],g.material[ids])
        y=transformed(P,axes(),maps[j]);pack=Packed(actual)
        true=a.Y[idx]+np.stack([b[idx]@self.nodal[j] for b in a.B],axis=1) if not np.any(maps[j]) else actual.at(y,self.nodal[j])
        dn=self.cols[j]
        if not np.any(maps[j]):
            Z=np.stack([np.einsum('nm,mdk->ndk',s[idx],dn,optimize=True) for s in a.B],axis=1)
        else:Z=np.stack([pack.at(y,dn[:,:,v]) for v in range(dn.shape[-1])],axis=-1)
        return true,Z
