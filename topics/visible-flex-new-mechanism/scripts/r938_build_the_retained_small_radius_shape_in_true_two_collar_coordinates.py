"""One actual retained radius shape, paired normal coordinates, and two physical donor collars."""
from types import SimpleNamespace
import numpy as np
import r938_scalar_support_jets_and_periodic_curve_tools as J
import r938_physical_spherical_band_controls_with_exact_intrinsic_first_and_second_derivatives as G
import r938_change_the_actual_spherical_radius_with_a_fixed_world_angular_velocity as R
from r938_continuous_rim_support_and_actual_height_coordinates_for_a_complete_small_core_world import Circle,Model
from r938_build_the_small_core_world_from_continuous_rim_supports_in_actual_spatial_height import RegisteredRim
import r938_true_transverse_rim_coordinates_for_the_saved_small_support as F
from r938_return_the_small_support_to_both_true_open_donors_by_physical_moments import MomentReturn
from r938_paired_original_small_donors_with_complete_angular_frame_derivatives import Hard,NativeRuling

class ActualRadius:
    def __init__(self,model,graphs,co,cfg):
        self.model=model;self.rims=model.rims;self.graphs=graphs;self.co=co;self.cfg=cfg
    def geometry(self,x,u):
        _,_,W=self.model.geometry(x,u);s=R.spherical_geometry(W)
        values,_=G.jet_columns(s['n'],self.graphs,self.cfg);z,_,_=G.physical_partials(s,values)
        columns=np.concatenate((s['k'][:,:,None],z),axis=2)
        return None,None,R.actual_six(s,columns,self.co)

def cut(x,width):
    y=x/width;v,d,dd=F.smooth(y)
    return 1-v,-d/width,-dd/width**2
def primitive(x,width):
    t=np.clip(x/width,0.,1.)
    return width*(t-2.5*t**4+3*t**5-t**6)

class EndMatchedCoordinates:
    def __init__(self,raw,hard,cfg,saved=None):
        self.raw=raw;self.hard=hard;self.width=cfg['positive_clock_width']
        self.report=dict(minimum_coordinate_jacobian=1e30,maximum_boundary_tangent_discrepancy=0.)
        if saved is None:
            u=2*np.pi*np.arange(cfg['clock_angles'])/cfg['clock_angles'];rows=[]
            for side in range(2):
                x=np.full(len(u),side,dtype=float);phi=raw.rims[side].lift(u)
                W=raw.geometry(x,phi)[2];T=hard[side](x,u)[1]
                A=np.stack((W[1],W[2]),axis=1);gram=np.einsum('nki,nli->nkl',A,A)
                rhs=np.einsum('nki,ni->nk',A,T)
                ab=np.linalg.solve(gram,rhs[...,None])[...,0]
                reconstructed=np.einsum('nk,nki->ni',ab,A)
                self.report['maximum_boundary_tangent_discrepancy']=max(self.report['maximum_boundary_tangent_discrepancy'],float(np.max(np.linalg.norm(reconstructed-T,axis=1))))
                rows.append(ab)
            values=np.column_stack((rows[0],rows[1]))
        else:u,values=saved
        self.u,self.values=u,values;self.curve=J.interp(u,values)
        base=(1-.5*self.width*(values[:,0]+values[:,2]))/(1-self.width)
        self.report.update(endpoint_positive_radial_rate_range=[float(values[:,[0,2]].min()),float(values[:,[0,2]].max())],
                           minimum_middle_radial_rate=float(base.min()))
        if min(values[:,[0,2]].min(),base.min())<=0:raise ArithmeticError('The positive endpoint clock has no positive middle rate')
    def coordinates(self,x,u):
        derivatives=[self.curve(u,nu=j) for j in range(3)]
        A0=[q[:,0] for q in derivatives];B0=[q[:,1] for q in derivatives]
        A1=[q[:,2] for q in derivatives];B1=[q[:,3] for q in derivatives]
        w=self.width;c=[((1 if j==0 else 0)-.5*w*(A0[j]+A1[j]))/(1-w) for j in range(3)]
        q0,d0,dd0=cut(x,w);q1,md1,dd1=cut(1-x,w);d1=-md1
        i0=primitive(x,w);i1=w/2-primitive(1-x,w)
        radial=np.stack((c[0]*x+(A0[0]-c[0])*i0+(A1[0]-c[0])*i1,
            c[0]+(A0[0]-c[0])*q0+(A1[0]-c[0])*q1,
            c[1]*x+(A0[1]-c[1])*i0+(A1[1]-c[1])*i1,
            (A0[0]-c[0])*d0+(A1[0]-c[0])*d1,
            c[1]+(A0[1]-c[1])*q0+(A1[1]-c[1])*q1,
            c[2]*x+(A0[2]-c[2])*i0+(A1[2]-c[2])*i1))
        a,b=[np.stack((rim.lift(u),1+rim.angle(u,nu=1),rim.angle(u,nu=2))) for rim in self.raw.rims]
        z=x*x*(3-2*x);dz=6*x*(1-x);ddz=6-12*x
        h0=x*q0;dh0=q0+x*d0;ddh0=2*d0+x*dd0
        h1=(x-1)*q1;dh1=q1+(x-1)*d1;ddh1=2*d1+(x-1)*dd1
        angular=np.stack(((1-z)*a[0]+z*b[0]+B0[0]*h0+B1[0]*h1,
            dz*(b[0]-a[0])+B0[0]*dh0+B1[0]*dh1,
            (1-z)*a[1]+z*b[1]+B0[1]*h0+B1[1]*h1,
            ddz*(b[0]-a[0])+B0[0]*ddh0+B1[0]*ddh1,
            dz*(b[1]-a[1])+B0[1]*dh0+B1[1]*dh1,
            (1-z)*a[2]+z*b[2]+B0[2]*h0+B1[2]*h1))
        jac=radial[1]*angular[2]-radial[2]*angular[1]
        self.report['minimum_coordinate_jacobian']=min(self.report['minimum_coordinate_jacobian'],float(jac.min()))
        if jac.min()<=0:raise ArithmeticError('The end-matched material chart folds')
        return radial,angular
    def geometry(self,x,u):
        a,b=self.coordinates(x,u);W=self.raw.geometry(a[0],b[0])[2]
        return None,None,F.compose(W,a,b)

class World:
    def __init__(self,raw,hard,outer,cfg):
        self.raw,self.hard,self.outer,self.cfg=raw,hard,outer,cfg;self.L=cfg['physical_length']
        self.rims=[F.PhysicalRim(hard[j],raw,j,self.L,cfg['donor_chart_extent'][j]) for j in range(2)]
        self.patches=[MomentReturn(self.rims[j],cfg['physical_core'][j],cfg['physical_return'][j]) for j in range(2)]
    def evaluate(self,x,u):
        x,u=np.broadcast_arrays(np.atleast_1d(x),np.atleast_1d(u))
        W=self.outer.geometry(x,u)[2]
        for side in range(2):
            near=(x if side==0 else 1-x)<=self.cfg['material_cut'][side]
            if near.any():W[:,near]=self.patches[side].registered(x[near],u[near],W[:,near])
        return W
    def physical(self,s,u):
        x=np.asarray(s)/self.L;u=np.asarray(u);xx,uu=np.broadcast_arrays(x[:,None],u[None,:])
        out=[];batch=self.cfg['evaluation_batch']
        for first in range(0,xx.size,batch):
            W=self.evaluate(xx.ravel()[first:first+batch],uu.ravel()[first:first+batch])
            W[1]/=self.L;W[3]/=self.L**2;W[4]/=self.L;out.append(W)
        return np.concatenate(out,axis=1).reshape(6,len(x),len(u),3)

def restore(tmp,cfg,clock=None):
    with np.load(tmp/'world'/cfg['paid_world']['name'],allow_pickle=False) as a:
        z={key:a[key].copy() for key in a.files}
    r=float(z['radius'])
    rims=[RegisteredRim(z['left_X'],z['left_N'],z['left_u'],r),RegisteredRim(z['right_X'],z['right_N'],z['right_u'],r)]
    curves=[Circle(z['left_theta'],z['left_X']-r*z['left_N'],int(z['coarse_circle_angles'])),
            Circle(z['right_u'],z['right_X']-r*z['right_N'],int(z['coarse_circle_angles']))]
    model=Model(SimpleNamespace(r=r,rims=rims),curves,dict(cross_width=float(z['cross_width']),same_width=float(z['same_width'])))
    with np.load(tmp/'shape'/cfg['paid_shape']['name'],allow_pickle=False) as a:co=a['coefficients'].copy()
    graphs,_=G.rim_graphs(tmp/'world'/cfg['paid_world']['name'])
    raw=ActualRadius(model,graphs,co,cfg)
    with np.load(tmp/'native'/cfg['paid_native']['name'],allow_pickle=False) as a:native=NativeRuling.restore(a)
    with np.load(tmp/'core'/cfg['paid_core']['name'],allow_pickle=False) as a:
        par={k:float(a[k]) for k in ('S','h','H','alpha','a','b','cut','P','t')}
        core_W=a['six_physical_jets'].copy()
    hard=[Hard(native,par,cfg['physical_length'],j,cfg['native_flat_distance']) for j in range(2)]
    outer=EndMatchedCoordinates(raw,hard,cfg,saved=clock)
    return World(raw,hard,outer,cfg),dict(native=native,par=par,core_W=core_W,definition=z,shape_coefficients=co)
