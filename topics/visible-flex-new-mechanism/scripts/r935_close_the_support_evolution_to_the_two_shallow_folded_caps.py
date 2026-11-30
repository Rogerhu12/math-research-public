"""Transfer a noncircular arclength waist to the exact physical circular return by one spatial map on both sides of the shoulder."""
from fractions import Fraction as Q
import numpy as np
from scipy.interpolate import CubicHermiteSpline

from r859_material_two_jets_with_variations import variable,positive_inverse
from r932_released_two_hard_ports_and_whole_geometry import six_arrays
from r935_actual_broad_shoulder_and_shared_closed_material import WAIST
from r935_actual_complete_flat_wing_and_hard_matched_spatial_profiles import planar_fold,profile_jet,ZTOP
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import A,B,CV
from r935_cylindrical_radius_and_two_periodic_closure_equations import Table,controls
from r935_release_all_arclength_waist_harmonics_on_the_same_metric import section,parameters
from r935_two_stationary_cap_poses_and_the_complete_marked_spatial_shell import apply


def ramp_numpy(y,left,right):
    x=np.clip((y-left)/(right-left),0.,1.);h=x*(1-x)
    return (x**4*(35+x*(-84+x*(70-20*x))),140*h**3/(right-left),
            420*h*h*(1-2*x)/(right-left)**2)


def ramp(x,a,b):
    v=(x-a)/(b-a)
    v=v.where(v.value>=0.,0.).where(v.value<=1.,1.)
    return v**4*(35+v*(-84+v*(70-20*v)))


def radius_floor(F):
    # This concerns the terminal turn of the common frozen material, not any trial's floating point curvature.
    t=F.metric_turn;lowest=None
    for i in range(len(t.u)-1):
        h=Q.from_float(float(t.u[i+1]))-Q.from_float(float(t.u[i]))
        jets=[Q.from_float(float(t.data[k,a,0])) for k in (i,i+1) for a in (0,1,2)]
        slopes=[jets[1]]
        if i==0:
            slopes.extend((Q(18,25),Q.from_float(float(CV))*(Q.from_float(float(B))-Q.from_float(float(A)))))
        for slope in slopes:
            start=list(jets);start[1]=slope
            u=min(controls(start,h));lowest=u if lowest is None else min(lowest,u)
    return str(lowest)


def vertical_speed(F,y):
    D,Dy,Dyy,m,my=F.radial_data(y);d=Dy/m
    z=np.zeros_like(y);zy=z.copy()
    left=y<=A
    b=np.sqrt(1-d[left]**2);dy=(Dyy[left]-d[left]*my[left])/m[left]
    z[left]=m[left]*b;zy[left]=my[left]*b-m[left]*d[left]*dy/b
    active=(y>A)&(y<B);u=(B-y[active])/(B-A)
    z[active]=-F.metric_turn(u,1)[:,1]/(B-A)
    zy[active]=F.metric_turn(u,2)[:,1]/(B-A)**2
    return D,Dy,Dyy,m,my,z,zy


def scaled_physical_fold(xx,yy,zz,w):
    # The saved hard map combines exact rational mode controls before converting them to binary.
    # Correct its linear displacement by the mode-by-mode amplitude difference; this vanishes at both prescribed amplitudes.
    from math import factorial
    from r912_displaced_circular_meridian_and_folded_sheet import FOLD
    from r935_area_on_the_shared_r937_open_wings import PORT_PARAMETERS
    old=planar_fold(xx,yy,zz)
    dx=w*(old[0]-xx);dz=w*(old[2]-zz)
    radius=xx.where(xx.value>=0,-xx);rv=radius.value;dr=radius-rv
    _,bp,bm=PORT_PARAMETERS
    amp=np.where(xx.value>=0.,bp,bm)
    sign=np.where(xx.value>=0.,1.,-1.)
    for j in range(2,11):
        # Up to .53, integrate the prescribed smooth angular ramp. Thereafter the tangent is constant.
        # Only two material derivatives enter the physical table.
        lo,hi,rational=FOLD[1];pc=np.array([float(x) for x in rational[j]])
        axis=np.clip((rv-lo)/(hi-lo),0.,1.);moving=(rv>=lo)&(rv<hi)
        val=np.polynomial.polynomial.polyval(axis,pc)
        first=np.where(moving,np.polynomial.polynomial.polyval(axis,np.polynomial.polynomial.polyder(pc))/(hi-lo),0.)
        second=np.where(moving,np.polynomial.polynomial.polyval(axis,np.polynomial.polynomial.polyder(pc,m=2))/(hi-lo)**2,0.)
        at_end=float(sum(rational[j]))
        val=np.where(rv>=hi,at_end+rv-hi,np.where(rv<lo,0.,val))
        first=np.where(rv>=hi,1.,first)
        prim=val+dr*first+.5*dr*dr*second
        coeff=(-1)**(j//2)*amp**j/factorial(j)
        change=(w**j-w)*coeff*prim
        if j%2:dz=dz-change
        else:dx=dx+sign*change
    return xx+dx,yy,zz+dz


class ThroughShoulder:
    def __init__(self,W,S,c):
        self.S=S;self.W=W;self.c=c;self.actual=S.X;self.original_pose=W.basis.motions(S.y,W.q)
        self.j,ac,bs=parameters(W.modes);fac=1-self.j**2
        self.wa,self.wb=(fac*ac+W.port[1::2])/WAIST,(fac*bs+W.port[2::2])/WAIST
        self.anchor=float(W.port[0]-np.sum(self.wb/self.j))
        orig,stats=section(S.p,W.port,W.modes,gradient=False)
        centers=S.X[0,:,0]-orig[:,0];self.center=centers.mean(axis=0)
        self.spread=float(np.max(abs(centers-self.center)))
        self.hard_stats=stats
        self.floor=W.book.unit('full registered shoulder radial Bernstein controls above the waist for forward circular heat time',
                               [W.base.tag()],lambda:radius_floor(W.base))
        if Q(self.floor)<=Q.from_float(float(WAIST)) or W.base.r1<WAIST:raise ValueError('the frozen shoulder enters negative heat time')

    def stage(self,cfg):
        S,W,c=self.S,self.W,self.c;y,p=S.y,S.p
        D,Dy,Dyy,m,my,z,zy=vertical_speed(W.base,y)
        q1,d1,_=ramp_numpy(y,*cfg['lift_on'])
        q2,d2,_=ramp_numpy(y,*cfg['lift_off'])
        q=q1*(1-q2);qy=d1*(1-q2)-q1*d2
        horiz=CubicHermiteSpline(y,z*q,zy*q+z*qy).antiderivative()
        horizontal_integral=float(horiz(B)-horiz(0.))
        if horizontal_integral<=0:raise ValueError('no forward length available for the transverse center transfer')
        span=float(np.linalg.norm(self.center[:2]));direction=-self.center[:2]/span if span>0 else np.array([1.,0.])
        amplitude=span/horizontal_integral;tilt=cfg['tilt']*amplitude
        if abs(tilt)>=1:raise ValueError('this center and specified tilt exceed unit sine')
        sn=tilt*q;cs=np.sqrt(1-sn*sn);csy=-sn*tilt*qy/cs
        up=CubicHermiteSpline(y,z*cs,zy*cs+z*csy).antiderivative()
        end_height=float(self.center[2]+up(B)-up(0.))
        new_delta=float(np.clip(W.lift_end+end_height-ZTOP,W.limits[0],W.limits[1])-W.lift_end)
        if cfg.get('preserve_cap_height',False):new_delta=0.
        adjust=new_delta+ZTOP-end_height
        # Each center derivative below is from the same finite polynomial primitive as its position.
        def center_jet(f):
            return profile_jet((f(y)-f(0.))[:,None],f(y,1)[:,None],f(y,2)[:,None])
        side=amplitude*center_jet(horiz)
        x=variable(y[:,None],(1,0,0));longitude=variable(np.broadcast_to(p[None,:],(len(y),len(p))),(0,1,0))
        rad=profile_jet(D[:,None],Dy[:,None],Dyy[:,None])
        taper=1-ramp(x,*cfg['taper']);anchor=self.anchor*taper
        t=(rad/WAIST).log()
        coeff=[taper*(-float(i*i)*t).exp() for i in self.j]
        def waves(v,slope):
            f=v*0+1 if slope else v-anchor
            for j,w,a,b in zip(self.j,coeff,self.wa,self.wb,strict=True):
                sn,cs=(float(j)*v).sincos()
                f+=w*(a*cs+b*sn) if slope else w*(a*sn-b*cs)/float(j)
            return f
        def numerical(v):
            out=v-anchor.value
            for j,w,a,b in zip(self.j,coeff,self.wa,self.wb,strict=True):
                out=out+w.value*(a*np.sin(j*v)-b*np.cos(j*v))/j
            return out
        reach_width=float(np.sum(np.hypot(self.wa,self.wb)/self.j))+1.e-12
        base=longitude.value+anchor.value
        theta,inverse=positive_inverse(longitude,base-reach_width,base+reach_width,
              lambda z:waves(z,False),lambda z:waves(z,True),scalar_primitive=numerical)
        h=rad;hp=0*rad
        for j,w,a,b in zip(self.j,coeff,self.wa,self.wb,strict=True):
            sp,cp=(float(j)*theta).sincos();f=rad*w/(1-float(j*j))
            h=h+f*(a*cp+b*sp);hp=hp+f*float(j)*(-a*sp+b*cp)
        st,ct=theta.sincos();xx=h*ct-hp*st;yy=h*st+hp*ct
        toward=direction[0]*xx+direction[1]*yy
        sin=tilt*ramp(x,*cfg['lift_on'])*(1-ramp(x,*cfg['lift_off']))
        cos=(1-sin*sin).sqrt();inplane=side+(cos-1)*toward
        xx=self.center[0]+xx+inplane*direction[0];yy=self.center[1]+yy+inplane*direction[1]
        zz=self.center[2]+center_jet(up)-sin*toward+adjust*ramp(x,*cfg['height_adjust'])
        weight=ramp(x,*cfg['fold'])
        target=six_arrays(scaled_physical_fold(xx,yy,zz,weight),longitude.value.shape)
        angle,lift=self.original_pose
        target=apply(target,angle[:,None,:],lift[:,None,:],1.)
        pose=np.zeros(W.basis.count);pose[W.basis.n+c['pose_slot']]=new_delta
        _,new_lift=W.basis.motions(y,pose)
        # At zero yaw the incremental cap action is a pure vertical translation in the post-pose frame.
        a=target-S.X
        for j,k in ((0,0),(1,1),(3,2)):a[:,:,j,2]-=new_lift[:,k,None]
        end=np.max(abs(a[[0,-1]]),axis=(1,3))
        if end.max()>c['endpoint_tolerance']:raise ValueError('full prescribed support body mismatches a hard endpoint: '+repr(end.tolist()))
        xyz=a[:,:,[0,1,3],:].transpose(0,2,1,3).copy();xyz[[0,-1]]=0.
        tangent=target[:,:,1:3]/np.stack((m,D),axis=1)[:,None,:,None]
        G=tangent@tangent.swapaxes(-1,-2)-np.eye(2)
        T=Table.from_grid(y,xyz)
        return T,pose,dict(method=cfg['label'],actual_mode_parameters=W.port.tolist(),waist_curvature_radius_lower=self.hard_stats['curvature_radius_floor'],
            rational_shoulder_radius_lower=self.floor,center=self.center.tolist(),waist_center_spread=self.spread,
            horizontal_center_integral=horizontal_integral,required_center_distance=span,center_speed_ratio=amplitude,
            center_tilt_ratio=tilt,free_terminal_lift=end_height-ZTOP,actual_incremental_lift=new_delta,
            terminal_height_correction=adjust,actual_complete_seam_six=end.tolist(),angular_inverse=inverse,
            horizontal_whenever_folding=bool(cfg['tilt']==0 or cfg['lift_off'][1]<=cfg['fold'][0]),
            entire_profile_component_max=np.max(abs(G),axis=(0,1)).tolist(),true_table_phase_zero_only=True)
