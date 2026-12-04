"""Use continuous contracted rim supports on the actual new core, then parameterize their one world by height."""
import json,sys,time
from pathlib import Path
from types import SimpleNamespace
from math import factorial
import numpy as np
from scipy.interpolate import BPoly
import r938_scalar_support_jets_and_periodic_curve_tools as J
from r938_continuous_rim_support_and_actual_height_coordinates_for_a_complete_small_core_world import Circle,Model,LevelChart
from r938_build_complete_cartesian_annuli_on_the_new_supported_core_with_exact_saved_open_collars import (
    Ports,core_nine,norm,dot,plain,info,metric_report,balls)
TAU=2*np.pi

class RegisteredRim:
    def __init__(self,X,N,u,r):
        a=np.unwrap(np.arctan2(N[:,1],N[:,0]));a-=TAU*np.round(np.mean(a-u)/TAU)
        if min(np.diff(np.r_[a,a[0]+TAU]))<=0:raise ArithmeticError('The actual hard Gauss longitude folds')
        h=norm(N[:,:2]);y=N[:,2]/h;C=X-r*N;er=N[:,:2]/h[:,None]
        b=dot(er,C[:,:2])+y*C[:,2]
        self.data=J.interp(a,np.column_stack((y,b,C[:,2])))
        self.angle=J.interp(u,a-u)
    def values(self,a):
        return [J.Jet({(0,j):self.data(a,nu=j)[:,k]/factorial(j) for j in range(4)}) for k in range(3)]
    def lift(self,u):return u+self.angle(u)

class MaterialWorld:
    def __init__(self,model,L,kind):
        self.model=model;self.L=L;self.world=LevelChart(model) if kind=='height' else model;self.kind=kind
    def physical(self,s,u):
        s,u=np.asarray(s),np.asarray(u);x=s/self.L
        values=[]
        for R in self.model.rims:
            values.append(np.array([R.lift(u),1+R.angle(u,nu=1),R.angle(u,nu=2)]))
        aa,bb=values;w=x*x*(3-2*x);wx=6*x*(1-x);wxx=6-12*x
        phi=(1-w[:,None])*aa[0]+w[:,None]*bb[0]
        px=wx[:,None]*(bb[0]-aa[0]);pxx=wxx[:,None]*(bb[0]-aa[0])
        pu=(1-w[:,None])*aa[1]+w[:,None]*bb[1];pxu=wx[:,None]*(bb[1]-aa[1])
        puu=(1-w[:,None])*aa[2]+w[:,None]*bb[2]
        xx=np.broadcast_to(x[:,None],phi.shape)
        Q,C,W=self.world.geometry(xx.ravel(),phi.ravel())
        W=W.reshape((6,len(s),len(u),3));X,A,B,D,E,F=W
        vx=px[...,None];vu=pu[...,None]
        out=np.array([X,(A+B*vx)/self.L,B*vu,
            (D+2*E*vx+F*vx**2+B*pxx[...,None])/self.L**2,
            (E*vu+F*vx*vu+B*pxu[...,None])/self.L,
            F*vu**2+B*puu[...,None]])
        return out,Q.reshape((len(s),len(u),2,2)),C.reshape((len(s),len(u),3))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_shoulder_developments=0,
        old_world_optimizations=0,old_softmax_worlds=0,candidates=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        p=out/'summary.tmp';p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        for folder,key in [('native','paid_native_state'),('core','paid_core'),('core','paid_left_cloud')]:
            if info(tmp/folder/cfg[key]['name'])!=cfg[key]:raise ValueError('Changed physical source '+key)
        with np.load(tmp/'core'/cfg['paid_left_cloud']['name'],allow_pickle=False) as a:
            XL=a['X'].copy();NL=a['N'].copy();uL=a['u'].copy();theta=a['theta'].copy()
        with np.load(tmp/'core'/cfg['paid_core']['name'],allow_pickle=False) as a:
            par={k:float(a[k]) for k in ('S','h','H','alpha','a','b','cut','P','t')}
            CW=a['six_physical_jets'].copy()
        uR=TAU*np.arange(cfg['right_curve_angles'])/cfg['right_curve_angles'];RW=core_nine(par,0.,uR)
        XR=RW[0,0];NR=np.cross(RW[0,1],RW[1,0]);NR/=norm(NR)[:,None]
        r=cfg['support_radius'];rims=[RegisteredRim(XL,NL,uL,r),RegisteredRim(XR,NR,uR,r)]
        curves=[Circle(theta,XL-r*NL,cfg['coarse_circle_angles']),Circle(uR,XR-r*NR,cfg['coarse_circle_angles'])]
        base=SimpleNamespace(r=r,rims=rims);L=cfg['physical_length']
        ports=Ports(tmp/'native'/cfg['paid_native_state']['name'],par,L,cfg['flat_distance'])
        p0=ports.left.p0+ports.left.v*cfg['flat_distance']
        pref=BPoly.from_derivatives([0.,L],[[p0,ports.left.v,0.],[par['P'],-par['t'],-par['P']/par['S']**2]])
        iu=TAU*(np.arange(cfg['independent_boundary_angles'])+.537)/cfg['independent_boundary_angles']
        hard=[ports.nine(side,iu) for side in range(2)]
        for opt in cfg['new_supports']:
            model=Model(base,curves,opt);world=MaterialWorld(model,L,'height')
            rec=dict(options=opt,layouts=[],hard_boundaries=[],
                branch_scope='The two largest sampled local support peaks seed local implicit branches. Recorded active-branch concavity, stationarity and separation are finite diagnostics, not a continuous proof excluding every additional branch.')
            for nr,nu,shift in cfg['new_layouts']:
                s=L*(np.arange(nr)+.423)/nr;u=TAU*(np.arange(nu)+shift)/nu
                W,Q,C=world.physical(s,u);rep,N=metric_report(W,pref(s))
                radius=np.linalg.eigvalsh(Q)+r
                rec['layouts'].append(dict(**rep,radial_points=nr,angles=nu,
                    minimum_support_radius=float(radius.min()),maximum_center_radius=float(norm(C).max()),
                    support_curvature_range=[float(1/radius.max()),float(1/radius.min())],
                    height_inverse_error=world.world.error))
                save()
            for side in range(2):
                W,Q,C=world.physical(np.array([side*L]),iu);T=hard[side]
                NN=np.cross(W[2,0],W[1,0]);NN/=norm(NN)[:,None]
                TN=np.cross(T[0,1],T[1,0]);TN/=norm(TN)[:,None]
                rec['hard_boundaries'].append(dict(side=side,
                    position_error=float(norm(W[0,0]-T[0,0]).max()),
                    normal_error=float(norm(NN-TN).max()),
                    angular_tangent_error=float(norm(W[2,0]-T[0,1]).max()),
                    radial_tangent_error=float(norm(W[1,0]-T[1,0]).max()),
                    angular_second_error=float(norm(W[5,0]-T[0,2]).max()),
                    scope='The continuous finite center curves and their active support branches define these positions. Original full radial jets and open collars are not restored.'))
            s=L*(np.arange(cfg['ball_radial'])+.367)/cfg['ball_radial']
            u=TAU*(np.arange(cfg['ball_angles'])+.691)/cfg['ball_angles']
            W,Q,C=world.physical(s,u);N=np.cross(W[2],W[1]);N/=norm(N)[...,None]
            X=W[0].reshape(-1,3);N=N.reshape(-1,3);R=np.array([1.,1.,-1.])
            rec['own_reflected_balls']=balls(np.vstack((X,X*R)),np.vstack((N,N*R)),cfg['test_tube_radius'],cfg['ball_batch'])
            rec['minimum_both_offset_height']=float(np.min(X[:,2]-cfg['test_tube_radius']*abs(N[:,2])))
            CX=CW[0].reshape(-1,3);CN=np.cross(CW[2],CW[1]);CN/=norm(CN)[...,None];CN=CN.reshape(-1,3)
            ci=np.arange(0,len(CX),cfg['core_ball_stride']);li=np.arange(0,len(XL),cfg['left_ball_stride'])
            Y=np.vstack((X,CX[ci],XL[li],[0.,0.,par['H']]))
            V=np.vstack((N,CN[ci],NL[li],[0.,0.,1.]))
            rec['mixed_true_core_and_rim_balls']=balls(np.vstack((Y,Y*R)),np.vstack((V,V*R)),cfg['test_tube_radius'],cfg['ball_batch'])
            rec['active_branches']=model.stats
            f=out/('continuous-rim-support-height-world-'+str(len(doc['candidates']))+'.npz')
            np.savez_compressed(f,left_theta=theta,left_u=uL,left_X=XL,left_N=NL,
                right_u=uR,right_X=XR,right_N=NR,radius=r,physical_length=L,
                cross_width=opt['cross_width'],same_width=opt['same_width'],
                coarse_circle_angles=cfg['coarse_circle_angles'])
            rec['definition']=info(f);doc['candidates'].append(rec);save()
        doc['status']='complete_continuous_rim_support_worlds_in_actual_height'
        doc['scope']='One continuous spline-center support world per option, with compact smooth maxima and an implicit physical height chart. All spatial derivatives refer to that same position. Numerical original-rim errors and unresolved radial jets are explicit. No common-metric carrier, continuous branch certificate, or true smooth-donor transfer is claimed.'
    finally:
        save();print('CONTINUOUS_SMALL_RIM_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
