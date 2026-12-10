"""Evaluate the saved complete cap at arbitrary paired material coordinates without a spatial interpolant."""
from types import SimpleNamespace
import json
import numpy as np
from scipy.interpolate import BSpline
from r940_fit_each_current_orthonormal_tangent_frame_with_integrable_space_time_fields_on_the_clamped_third_jet_movie import Patch,FinalPair,Chart,raw,blend,transported
from r940_join_the_two_attained_worlds_along_the_true_waist_homotopy_and_correct_the_interior_phases_in_one_fixed_material_metric import Points,ends,lift_waist
from r940_cover_the_entire_registered_material_disk_with_two_independent_physical_spline_fields_against_both_finite_gram_pencils import basis,disk_jets
from r940_install_the_actual_initial_third_waist_jet_on_every_phase_of_the_same_frozen_metric_cap_movie import normalized
from r940_transport_the_macro_waist_at_a_depth_dependent_time_on_the_attained_full_world_with_both_actual_partial_derivatives import cap_slice,time_profile

def unique(root,name):
    path,=root.rglob(name)
    return path

def report(root,name):
    return json.loads(unique(root,name).read_text())

class ScatteredWorld:
    def __init__(self,root):
        self.root=root
        self.world=FinalPair(root,unique(root,'actual-distributed-global-two-cap-fields.npz'))
        self.p=self.world.d.p
        self.chart=Chart()
        self.material=np.load(unique(root,'actual-regular-complete-material-disk-on-the-selected-cap-worlds.npz'))['chart']
        self.parent=Patch(root,self.world,self.material,np.array([0.,.031,.38]),np.array([.14,.75]),[0.,1.])
        self.T=self.parent.M.end
        self.window=tuple(self.parent.window)
        self.centers={}
        def read(name,m):
            z=np.load(unique(root,name))
            c=z['centers']
            if m in self.centers and not np.array_equal(c,self.centers[m]):raise ValueError(('inconsistent space controls',name))
            self.centers[m]=c
            return z
        six_name='selected-fixed-initial-metric-time-bubble.npz'
        self.six_m=int(np.load(unique(root,six_name))['m'])
        self.six=read(six_name,self.six_m)['coeff']
        self.ten=np.zeros((2,len(self.parent.M.previous.P.centers),3))
        if report(root,'actual-two-time-cap-fields.json')['best'] is not None:
            self.ten=read('selected-two-time-frame-guided-cap-fields.npz',4)['coeff']
        self.sixteen=np.zeros_like(self.ten)
        if report(root,'actual-moving-terminal-full-short-movie.json')['best'] is not None:
            self.sixteen=read('terminal-and-interior-fixed-metric-field.npz',4)['coeff']
        f=read('selected-forward-short-waist-interval.npz',4)
        self.forward=f['coeff'];self.dt=float(f['dt']);self.carry=float(f['blend'])
        if abs(self.T-.15-self.dt)>1e-13:raise ValueError('changed saved time interval')
        self.whole=read('selected-whole-time-joint-cap-position.npz',5)['coeff']
        self.local=None;self.local_id=-1
        if list(root.rglob('actual-local-frames-full-cap-movie.json')):
            j=report(root,'actual-local-frames-full-cap-movie.json')['selected']
            if j is not None:
                z=read('selected-local-frames-full-cap-movie.npz',6)
                self.local=BSpline(z['times'],np.concatenate((np.zeros_like(z['coeff'][:1]),z['coeff'])),3)
                self.local_id=int(j)
        self.extended=self.T
        if list(root.rglob('selected-depth-controlled-waist-continuation.npz')):
            z=np.load(unique(root,'selected-depth-controlled-waist-continuation.npz'))
            if int(z['spatial_parent'])!=self.local_id or float(z['old_end'])!=self.T:raise ValueError('independently changed space and time parents cannot be composed')
            self.outer=float(z['outer']);self.blend=float(z['secant_blend']);self.extended=float(z['end'])
            if float(z['inner'])!=self.window[0]:raise ValueError('different transported hard collar')

    def fourth(self,t):
        def interval(z):
            b=4*z*(1-z)
            return b*(self.ten[0]+(2*z-1)*self.ten[1])+z*self.sixteen[0]+b*self.sixteen[1]
        if t<=.15:
            z=t/.15
            return z,4*z*(1-z),interval(z)
        q=(t-.15)/self.dt
        d=self.carry*q*self.dt/.0075
        C=(1+d)*interval(1.)-d*interval(.95)+q*self.forward[0]+4*q*(1-q)*self.forward[1]
        return 1+.05*d,-d*4*.95*(1-.95),C

    def patch(self,y,u):
        return Samples(self,np.asarray(y),np.asarray(u))

class Samples:
    def __init__(self,state,y,u):
        if y.shape!=u.shape or y.ndim!=1 or min(y)<0 or max(y)>=1:raise ValueError('regular paired material sites required')
        self.state=state
        self.sites=M=Points(state.p,y,u)
        M.previous=SimpleNamespace(p=state.p);M.end=state.T
        self.ya=y;self.ua=u
        self.left,self.right=ends(state.world,state.chart,state.material,y,u)
        self.rows={}
        for m,centers in state.centers.items():
            self.rows[m]=basis(M,state.world.d,slice(None),m,centers)
        self.coll=np.flatnonzero(y<=state.window[1])
        self.ref=state.p.waist.jets(u,.15)[:3]

    def old(self,t):
        S=self.state;M=self.sites
        if t==0:return self.left
        a,six_weight,c=S.fourth(t);z=t/S.T
        delta=[(v-a*r)*S.p.scale for v,r in zip(S.p.waist.jets(self.ua,t)[:3],self.ref)]
        X=(1-a)*self.left+a*self.right+lift_waist(S.p,self.ya,M.w,delta)
        X+=self.rows[S.six_m]@(six_weight*S.six)+self.rows[4]@c+self.rows[5]@(z*S.whole[0]+4*z*(1-z)*S.whole[1])
        if len(self.coll):
            hard=transported(M,self.left,z,self.coll)
            X=blend(M,X,hard,self.coll,*S.window,z)
        if S.local is not None:
            y=self.ya;w=M.w;lo=S.window[0];width=.07
            v=np.clip((y-lo)/width,0,1);h=v**3*(10-15*v+6*v*v)
            hp=30*v*v*(1-v)**2/width;hpp=60*v*(1-v)*(1-2*v)/width**2
            dx=raw(w,self.rows[6]@S.local(z))
            extra=dx*h[:,None,None]
            extra[:,1]+=hp[:,None]*dx[:,0]
            extra[:,3]+=2*hp[:,None]*dx[:,1]+hpp[:,None]*dx[:,0]
            extra[:,4]+=hp[:,None]*dx[:,2]
            X+=normalized(w,extra)
        return X

    def at(self,t):
        S=self.state
        if t<=S.T:return self.old(t)
        if t>S.extended+2e-15:raise ValueError('time outside verified stored definition')
        y=self.ya;u=self.ua
        ix=np.flatnonzero(y<S.outer);X=self.old(S.T)
        ref=X.copy()
        def change(t):
            w=[k[ix] for k in self.sites.w]
            data=raw(w,self.left[ix]);y0=y[ix];u0=u[ix]
            def sample(t):
                return cap_slice(S.p,data,u0,time_profile(y0,S.window[0],S.outer,S.T,t))
            return normalized(w,sample(t)-sample(S.T))
        if len(ix):X[ix]+=change(t)
        if S.blend:
            if len(ix):ref[ix]+=change(S.T-.00375)
            X+=S.blend*(t-S.T)/.00375*(ref-self.old(S.T-.00375))
        return X

    def disk(self,X):
        z,p,q,xx,xy,yy=disk_jets(self.sites,self.state.world.d,slice(None))
        J=np.stack((p,q),axis=1)
        inv=np.linalg.inv(J)
        T=inv@X[:,1:3]
        second=X[:,3:]-np.stack((xx,xy,yy),axis=1)@T
        second=np.stack((second[:,[0,1]],second[:,[1,2]]),axis=1)
        H=np.einsum('nai,nijk,nbj->nabk',inv,second,inv,optimize=True)
        return X[:,0],T,H
