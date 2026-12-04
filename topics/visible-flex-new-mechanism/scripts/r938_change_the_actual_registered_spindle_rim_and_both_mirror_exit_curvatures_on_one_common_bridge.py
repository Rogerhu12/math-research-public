"""Move an actual receiving latitude of the same ruled disk together with the complete eight-end bridge."""
from types import SimpleNamespace
import numpy as np
import r938_move_the_actual_curvature_transition_knots_of_both_spindle_mirrors_and_their_common_radius as mesh
import r938_vary_the_receiving_latitude_on_the_same_complete_ruled_spindle_in_its_original_material_labels as ruled

class Coordinates(mesh.Coordinates):
    def __init__(self,raw,ref,opt,rims,cut):
        super().__init__(raw,ref,opt,rims)
        self.cut=cut
        self.Pstart=float(self.p1)
        if abs(self.Pstart-cut.reference)>2e-13:raise ValueError('The parent was not registered on this receiving latitude')
        self.Pcol=self.Lcol
        self.Lcol+=1;self.Hcol+=1;self.n+=1
        q=np.clip((self.grid0-opt['cut_endpoint_taper_start'])/(1-opt['cut_endpoint_taper_start']),0.,1.)
        # Define the multiplier perturbation on coarse nodes. The exact archive format uses
        # their affine midpoints, even on a mesh with moving physical transition times.
        co=q**3*(10-15*q+6*q*q)
        self.weight=np.empty(len(self.g.sp));self.weight[::2]=co
        self.weight[1::2]=(co[1:]+co[:-1])/2
        self.bend=np.asarray(self.g.b,dtype=float)[:,-1]
        self.cut_cache={}
        self.shape_numerator=-self.a[-1]*self.car[::-1,-1]
        start=self.cut.boundary_trace(self.Pstart);self.ell_start=np.array(start['ell'])
        if np.any(abs(self.ell_start)<.01):raise ValueError('Degenerate circumferential shape at the inherited receiving rim')
        self.old_end_shape_error=self.shape_numerator/(self.Pstart*self.bend)-self.ell_start
        if np.any(self.bend*self.ell_start*self.shape_numerator<=0):raise ValueError('The original mirror and the two receiver normals disagree in orientation')
        self.rate_shape=np.stack([mesh.joint.nodal_product(self.fr[i],np.stack((self.weight[:-1],self.weight[1:]),axis=1)) for i in (0,1)],axis=1)
        self.chart_key=None;self.chart_state=None
        self.registration_base=np.max(abs(cut.rim(self.Pstart,rims[2])[1:]-np.asarray(rims[1])[1:]))
        if self.registration_base>4e-10:raise ValueError('The archived receiving field differs at the starting cut')

    def cut_data(self,P):
        P=float(P)
        if P not in self.cut_cache:
            t=self.cut.boundary_trace(P)
            p_ell=P*t['ell']
            if np.any(p_ell*self.ell_start<=0):raise ValueError('The receiving end left its chosen normal-curvature branch')
            # Keep the endpoint value of -(c_other a)/(P b_i) equal to the new true
            # circumferential curvature, including its actual registered scaling.
            target=self.shape_numerator/p_ell
            t['db']=target-self.bend
            t['d_db']=-target*(t['ell']+P*t['dell'])/p_ell
            if len(self.cut_cache)>48:self.cut_cache.clear()
            self.cut_cache[P]=t
        return self.cut_cache[P]

    def cut_radius(self,y):return self.Pstart+y[self.Pcol]

    def coordinates(self,y):
        a,b,L,H,rho=super().coordinates(y)
        db=self.cut_data(self.cut_radius(y))['db']
        return a,b+db[:,None]*self.weight,L,H,rho

    def state(self,y,jac=False):
        key=(y.tobytes(),jac)
        if key==self.chart_key:return self.chart_state
        # Parent evaluates the rate from its saved original b-basis. The extra physical
        # shape term below therefore appears exactly once, both in theta and in its Jacobian.
        base=super().state(y,jac);v=dict(base)
        t=self.cut_data(self.cut_radius(y));amplitude=t['db'];slope=t['d_db']
        rate=self.rate_shape*amplitude[None,:,None]
        v['theta']=base['theta']+np.stack([mesh.integrate(rate[:,i],0.,v['width']) for i in (0,1)],axis=1)
        if jac:
            inc=[]
            for i in (0,1):
                dq=np.zeros((*rate[:,i].shape,self.n))
                dq[:,:,self.Pcol]=self.rate_shape[:,i,:]*slope[i]
                inc.append(mesh.integrate_jac(rate[:,i],dq,v['width'],v['dwidth'],np.zeros(self.n)))
            v['dtheta']=base['dtheta']+np.stack(inc,axis=1)
        self.chart_key=key;self.chart_state=v
        return v

    def hard_rows(self,y):
        out=super().hard_rows(y);P=self.cut_radius(y)
        lo,hi=self.opt['receiving_cut_range']
        out['actual_receiving_cut']=np.array([lo-P,P-hi])
        return out

    def receiving_rim(self,y):
        P=self.cut_radius(y);H=self.H0+y[self.Hcol]
        t=np.array(self.cut.rim(P,self.ends[2]),copy=True)
        t[0,:,2]+=H-self.cut.H
        return t

class Grid(mesh.Grid):
    def ends(self,y,jac):
        m=self.model;P=m.cut_radius(y);z=m.cut_data(P)
        T=z['arrival_tangent'];X=z['position']
        H=m.H0+y[m.Hcol];axis=np.array([0,1]);x=axis
        if np.min(T[:,2])<=0:raise ValueError('An outward tangent left the registered angular lift')
        target=np.stack((np.arctan2(T[x,axis],T[:,2]),X[x,axis],X[:,2]+H-m.cut.H),axis=1).ravel()
        pos,J=self.world(y,jac)
        err=np.r_[pos[-1]-target,self.profiles(y)[-1,:2]-[P,m.v1]]
        if not jac:return err
        g=np.vstack((J[-1],self.profiles(y,True)[-1,:2]));g[:6,m.Hcol]-=self.target_z
        Tp=z['dtangent'];Xp=z['dposition']
        angles=(T[:,2]*Tp[x,axis]-T[x,axis]*Tp[:,2])/(T[:,2]**2+T[x,axis]**2)
        g[:6,m.Pcol]-=np.stack((angles,Xp[x,axis],Xp[:,2]),axis=1).ravel()
        g[6,m.Pcol]-=1.
        return err,g

    def hard_rims(self,y,p):
        m=self.model;left,_,u=m.ends;P=m.cut_radius(y)
        # Parent adds the current H control to the right rim. Supply the complete new
        # 512-label trace at the original model H0, not a pair of new mirror endpoints.
        right=np.array(m.cut.rim(P,u),copy=True);right[0,:,2]+=m.H0-m.cut.H
        view=SimpleNamespace(state=m.state,coordinates=m.coordinates,car=m.car,ends=(left,right,u),
            R_solve=m.R_solve,p0=m.p0,p1=P,v0=m.v0,v1=m.v1,Hcol=m.Hcol)
        grid=SimpleNamespace(model=view,cell=self.cell,u=self.u,stride=self.stride)
        return mesh.Grid.hard_rims(grid,y,p)
