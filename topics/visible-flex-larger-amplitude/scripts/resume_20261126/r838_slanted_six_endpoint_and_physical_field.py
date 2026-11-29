#!/usr/bin/env python3
"""Physical cap shooting on four fixed slanted material rays, smooth sphere and whole-image readbacks."""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
from r742_tilted_disk_two_jets import J
from r838_moving_clock_and_material_axis import marks,length,B,T,S,smooth,unit
from r838_actual_prebent_cap_cauchy_collars import Collar
from r838_whole_signed_radial_darboux import Grid
from r808_balanced_two_caps_and_whole_graph import material
from r808_four_quarters_cauchy_full_metric import native,grids
from r813_signed_gauss_weingarten_transfer import mv,exp
from r813_c2_sewn_sphere_from_stress import Surface,weights
from r810_preloaded_central_and_full_sewing import initial_jets
import r813_signed_band_metric_and_material_frames as geo

class Ray:
    def __init__(self,t,side,sg):
        self.sg=sg;self.t=t;self.s0=marks(t.o)[side];self.i=np.argmin(abs(t.s-self.s0))
        self.j=np.arange(t.mid,-1,-1) if sg<0 else np.arange(t.mid,len(t.w))
        w=t.w[self.j];u=abs(w)-B;z=np.maximum(0,u-(T-.0005));v=np.minimum(z,.0004)
        q,wt=material.rule(t.o);s=np.full_like(w,self.s0);x,I=material.section(J(s,s=1.),t.o)[0];dt=material.end(t.o)[1]
        target=x.v+(dt-.0005)*I.v+I.v*v*((1-smooth(v[:,None]*(1+q)/.0008))@wt)/2
        ds=np.zeros_like(s);sel=u>=T-.0005-1e-13
        for _ in range(5):
            X,A=material.section(J(s,s=1.),t.o)[0];D=dt-T+u
            s[sel]-=((X.v+D*A.v-target)/(X.s+D*A.s))[sel]
        X,A=material.section(J(s,s=1.),t.o)[0];ds[sel]=((I.v*(1-smooth(z/.0004))-A.v)/(X.s+D*A.s))[sel]
        self.s=s;self.w=w;self.ds=ds;self.r=geo.full_jets(s,w,t.o,True);self.a,self.b,self.c,self.U=geo.frame(self.r)
        self.I=geo.second(self.r);self.speed=length(self.r[:,1]*ds[:,None]+sg*self.r[:,2])
        self.ia=np.clip(np.searchsorted(t.s,s,side='right')-1,0,len(t.s)-2)
        self.fr=(s-t.s[self.ia])/(t.s[self.ia+1]-t.s[self.ia]);self.ds_center=np.flatnonzero(abs(abs(w)-B)<1e-12)[0]
    def trace(self,z,center,rot,g):
        t=self.t;delta=z['II']-t.I
        dc=(1-self.fr[:,None])*delta[self.ia,self.j]+self.fr[:,None]*delta[self.ia+1,self.j]
        l,m,n=dc.T;zero=np.zeros_like(l);vs=mv(self.U,np.stack((self.a*m,-self.a*l,zero),axis=-1))
        vw=mv(self.U,np.stack((self.b*m+self.c*n,-self.b*l-self.c*m,zero),axis=-1))
        v=vs*self.ds[:,None]+self.sg*vw
        R=rot[self.i].copy();extra=center[self.i]-self.r[0,0];start=None
        for k,du in enumerate(abs(np.diff(self.w))):
            q=.5*du*(v[k]+v[k+1]);half=R@exp(q/2);extra=extra+(half-np.eye(3))@(self.r[k+1,0]-self.r[k,0]);R=R@exp(q)
            if k+1==self.ds_center:start=(self.r[k+1,0]+extra,R@self.U[k+1])
        f=self.r[-1];n=R@self.U[-1,:,2];ss=geo.coordinate(dc[-1],self.a[-1],self.b[-1],self.c[-1])
        actual=np.concatenate(((f[0]+extra)[None],(R@f[1:3].T).T,(R@f[3:].T).T+ss[:,None]*n))
        if getattr(self,'last_guide',None) is not g:
            self.last_goal=geo.full_jets(self.s[-1:],self.w[-1:],t.o,True,g)[0];self.last_guide=g
        goal=self.last_goal
        frame=geo.frame(actual)[3];frame0=geo.frame(goal)[3];rel=frame@frame0.T
        c,N0=start;N1=geo.frame(goal)[3][:,2];ch=goal[0]-c;distance=length(ch);vch=unit(ch)
        angles=np.arcsin(np.clip(abs(np.array([N0[:,2]@vch,N1@vch])),0,1))
        h=np.linspace(0.,1.,129);L=np.trapezoid(self.speed[self.ds_center:],abs(self.w[self.ds_center:]))
        r=.1799;cones=np.maximum.reduce((np.zeros_like(h),angles[0]-L*h/r,angles[1]-L*(1-h)/r))
        deficit=distance-L*np.trapezoid(np.cos(cones),h)
        return {'position':length(actual[0]-goal[0]),'rotation_frobenius':np.linalg.norm(rel-np.eye(3)),
            'signed_six_spatial_jet_vectors':actual-goal,'terminal_vertical_tangent_error':length(unit(self.ds[-1]*actual[1]+self.sg*actual[2])-unit(self.ds[-1]*goal[1]+self.sg*goal[2])),
            'shoulder_length':L,'cap_chord':distance,'geodesic_endpoint_normal_angles':angles,
            'endpoint_turn_lower_deficit':deficit,'material_endpoint_s':self.s[-1],'actual_gram_speed_range':[np.min(self.speed),np.max(self.speed)]}

class Closed(Surface):
    def __init__(self,g,t,z,G):
        self.g=g;self.t=t
        # The .006 actual lips are already supplied by the corresponding physical cylinders.
        # Sew at their inner boundaries, thereby charging the entire raw endpoint difference at both.
        jj=np.flatnonzero(abs(t.w)<=geo.R+1e-13);w=t.w[jj];d=z['raw'][:,jj][:,:,[0,2,5]]-G[:,jj][:,:,[0,2,5]]
        edge=np.concatenate((d[:,0],d[:,-1]),axis=1);h=w[-1]-w[0];u=(w-w[0])/h
        corr=np.stack([np.einsum('wf,sfk->swk',weights(u,h,k),edge) for k in (0,1,2)],axis=2)
        self.correction=np.max(length(corr),axis=(0,1));v=d-corr;v[:,[0,-1]]=0.
        class Knots:pass
        self.t=Knots();self.t.s=t.s;self.t.P=t.P;self.t.w=w
        self.c=CubicSpline(np.r_[t.s,t.P],np.concatenate((v,v[:1]),axis=0),bc_type='periodic').c
    def field(self,ch,s,u):
        if self.g.phase==0:return initial_jets(ch,s,u,self.g.order,True)
        return super().field(ch,s,u)

def image_measures(fn,lev,o,phase):
    # Full-image discrete Hausdorff both ways, fixed material displacement and fixed toe/forehead grip.
    P=[];Q=[];grip=0.;nGrip=0
    for ch,s,u in grids(lev,o,True,True):
        for i in range(0,len(s),256):
            a=s[i:i+256];b=u[i:i+256];f=fn(ch,a,b)[:,0];r=initial_jets(ch,a,b,o,True)[:,0]
            P.append(f);Q.append(r);use=r[:,0]>=1.50
            if np.any(use):grip=max(grip,float(np.max(length(f[use]-r[use]))));nGrip+=int(np.sum(use))
    p=np.concatenate(P);q=np.concatenate(Q)
    fwd=cKDTree(q).query(p)[0];back=cKDTree(p).query(q)[0]
    return {'phase':phase,'point_count':len(p),'phase_to_initial_discrete_Hausdorff':float(np.max(fwd)),
        'initial_to_phase_discrete_Hausdorff':float(np.max(back)),'max_material_displacement':float(np.max(length(p-q))),
        'right_fixed_material_sample_count':nGrip,'max_right_fixed_material_displacement':grip,
        'actual_initial_span_xyz':np.ptp(q,axis=0),'actual_phase_span_xyz':np.ptp(p,axis=0)}

def cap_data(t,g):
    return [Collar(g,h,sg,t.na,t.nv) for h in (0,1) for sg in (-1,1)]
