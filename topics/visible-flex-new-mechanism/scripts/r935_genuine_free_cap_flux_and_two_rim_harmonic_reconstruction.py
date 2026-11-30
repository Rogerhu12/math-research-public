"""Release the genuine capacitary height of the exterior and return only the residual Cartesian field to its new rim."""
import numpy as np
from types import SimpleNamespace

from r885_complete_named_scientific_operands import aid
from r935_cylindrical_radius_and_two_periodic_closure_equations import Cylinder,Table
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import clock
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import Basis
from r935_two_stationary_cap_poses_and_the_complete_marked_spatial_shell import apply
from r935_weighted_harmonic_height_angle_and_actual_boundary_ports import Fields,parent_radii_from_store,radial_certificate


class OpenFields(Fields):
    def physical_layer(self,shift,fade_in,fade_out,profiles,dpose):
        C=self.C;y,p=np.meshgrid(C.y,C.p,indexing='ij');shape=y.shape;y=y.ravel();p=p.ravel()
        rr=[C.r.values(y,p,i) for i in (0,1,2)]
        zz=[self.values(0,y,p,i,0,shift[0]) for i in (0,1,2)]
        th=[self.values(1,y,p,i,0,shift[1]) for i in (0,1,2)]
        e=np.stack((np.cos(th[0]),np.sin(th[0])),axis=1);t=np.stack((-e[:,1],e[:,0]),axis=1)
        P=np.column_stack((C.o+rr[0][:,None]*e,zz[0]))
        Y=np.column_stack((rr[1][:,None]*e+(rr[0]*th[1])[:,None]*t,zz[1]))
        YY=np.column_stack(((rr[2]-rr[0]*th[1]**2)[:,None]*e+(2*rr[1]*th[1]+rr[0]*th[2])[:,None]*t,zz[2]))
        start=C.y[1];end=C.y[-2]
        if not start<fade_in<fade_out<end:raise ValueError('inconsistent open blending collars')
        def ramp(x,dx):
            v=np.clip(x,0,1);h=v*(1-v)
            return v**3*(10-15*v+6*v*v),30*h*h*dx,60*h*(1-2*v)*dx**2
        a,ay,ayy=ramp((y-start)/(fade_in-start),1/(fade_in-start))
        b,by,byy=ramp((end-y)/(end-fade_out),-1/(end-fade_out))
        gate=a*b;dy=ay*b+a*by;dyy=ayy*b+2*ay*by+a*byy
        old=C.old.reshape(-1,6,3);g,z=profiles.motions(y,dpose)
        old=apply(old,g,z,1.);d=P-old[:,0];v=Y-old[:,1];dd=YY-old[:,3]
        jets=np.stack((gate[:,None]*d,gate[:,None]*v+dy[:,None]*d,gate[:,None]*dd+2*dy[:,None]*v+dyy[:,None]*d),axis=1)
        # Express the finite desired difference before the incremental rotation.
        fake=np.zeros_like(old);fake[:,[0,1,3]]=jets
        jets=apply(fake,-g,np.zeros_like(g),1.)[:,[0,1,3]]
        # One endpoint-shared Cartesian function. The Dirichlet constants have acted on the raw trial
        # band; the collar restores the new physically shifted exterior.
        arr=jets.reshape(*shape,3,3).transpose(0,2,1,3)
        return Table.from_grid(C.y,arr),dict(ungated_spatial_boundary_debt=[float(np.max(abs(d.reshape(*shape,3)[i]))) for i in (0,-1)],
               unchanged_open_correction_on_the_moved_body=[float(start),float(end)],
               physical_end_deltas=[float(dpose[:profiles.n].sum()),float(dpose[profiles.n:].sum())],
               ungated_end_radial_first_and_second_debt=[[float(np.max(abs(x.reshape(*shape,3)[i]))) for x in (v,dd)] for i in (0,-1)],maximum_sample_displacement=float(np.max(np.linalg.norm(jets[:,0],axis=1))))


class RouteBasis:
    """Independent vector coordinates for the full tables, together with clamped ordinary spline functions."""
    def __init__(self,breaks,n,tables):
        self.bulk=Basis(breaks,n);self.tables=tables
        self.raw=SimpleNamespace(size=self.bulk.raw.size+len(tables));self.count=3*self.raw.size
        self.name=['freely moved harmonic return and Cartesian basis',self.bulk.name,
                   [[aid(t.y),aid(t.c.real),aid(t.c.imag)] for t in tables]]
    def jet(self,y,p,q):
        y,p=np.broadcast_arrays(y,p);out=self.bulk.jet(y,p,q[:self.bulk.raw.size])
        for row,table in zip(q[self.bulk.raw.size:],self.tables,strict=True):
            I=(y>table.y[0])&(y<table.y[-1])
            if np.any(row) and np.any(I):
                out[I]+=np.stack([table.values(y[I],p[I],i,j) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=-2)*row
        return out


def build_radius(S,params):
    p=np.arange(params['angles'])*(2*np.pi/params['angles'])
    if params['axis']=='world':
        t=S.orbit(np.zeros_like(p),p,0.)['six']
        # Exactly the angle expression used by Cylinder when it computes the initial centroid.
        offset=-np.mean(t[:,0,:2],axis=0)
    else:offset=np.asarray(params.get('offset',[0.,0.]))
    C=Cylinder(S,params['panels'],params['angles'],params['end'],offset.tolist(),0)
    raw,_,_=parent_radii_from_store(S,C,offset.tolist())
    s,m,my=clock(C.y);L=s[-1]
    f=s/L
    d=raw[-1,0]-raw[0,0]
    values=np.stack([raw[0,0][None,:]+f[:,None]*d,m[:,None]/L*d,my[:,None]/L*d],axis=1)
    blend=params['two_rims']
    constant=np.zeros_like(values);constant[:,0]=raw[0,0]
    C.r=Table.from_grid(C.y,constant+blend*(values-constant))
    return C


def free_routes(S,params,profiles,limits,C=None,fact=None,A=None):
    if C is None:C=build_radius(S,params)
    if fact is None:fact=radial_certificate(C.r,params['depth'])
    if A is None:A=OpenFields(C,params['cells'],params['modes'],params['quadrature_order'],params['quadrature_angles'],0)
    global_axis=bool(np.all(C.o==0.))
    # Height translations are independent of the origin. A constant angular end change is a common-axis yaw only on the world axis.
    free=A.opt.copy();free[1]=free[1] if global_axis else 0.
    left,right=C.old[0,:,0],C.old[-1,:,0]
    def end_geometry(a,z):
        c=float(np.cos(a));s=float(np.sin(a));R=np.array([[c,-s],[s,c]])
        delta=right[:,:2]@R.T-left[:,:2];dz=right[:,2]-left[:,2];length=float(clock(C.y[-1])[0])
        rem=length**2*(1+1.e-6)-np.sum(delta*delta,axis=1)
        far=int(np.argmin(rem));rb=np.sqrt(np.maximum(rem,0.))
        lo=float(np.max(-rb-dz));hi=float(np.min(rb-dz))
        ok=float(rem.min())>=0 and hi>=lo
        chord=np.linalg.norm(np.column_stack((delta,dz+z)),axis=1);k=int(np.argmax(chord))
        return dict(exact_metric_meridian_length=length,required_interval_from_sampled_same_longitudes=[lo,hi],
                    has_real_intersection=bool(ok),observed_delta_radical=float(rem[far]),sampled_chord_peak=float(chord[k]),
                    peak_raw_angle=float(C.p[k]),scope='actual endpoint curves for this radius experiment; a changing inner trace has its own bounds')
    hd=end_geometry(free[1],free[0]);options=[('free variational constants',free.copy())]
    if hd['has_real_intersection']:
        z=np.clip(free[0],*hd['required_interval_from_sampled_same_longitudes'])
        if abs(z-free[0])>1.e-8:options.append(('height closest to the flux root inside the same-label chord range',np.array([z,free[1]])))
    zeros=np.zeros(2);limited=np.clip(free,[-.15,-.32],[.15,.32])
    _,fixed=A.defects(zeros);_,restricted=A.defects(limited)
    comparison=dict(fixed_rims=fixed,formerly_limited_constants=restricted)
    out=[]
    for name,value in options:
        shift=value.copy()
        shift[0]=np.clip(shift[0],limits[0]-S.lift_end,limits[1]-S.lift_end)
        d=np.zeros(profiles.count);slot=params['pose_slot'];d[slot]=shift[1];d[slot+profiles.n]=shift[0]
        if profiles.pairs[slot,1]>=C.y[-2]:raise ValueError('the upper cap has not reached its full constant before the right collar')
        tab,edge=A.physical_layer(shift,params['fade_in'],params['fade_out'],profiles,d)
        _,obs=A.defects(shift)
        out.append((tab,d,dict(kind=name,axis=C.o.tolist(),world_axis=bool(global_axis),unclipped_capacity_root=A.opt.tolist(),
            physical_shift=shift.tolist(),root_chords=hd,selected_chords=end_geometry(shift[1],shift[0]),active_ports=edge,
            harmonic=obs,same_fresh_radius_reference=comparison,full_positive_radius=fact,sampled_quadrature_positive=True)))
    return out
