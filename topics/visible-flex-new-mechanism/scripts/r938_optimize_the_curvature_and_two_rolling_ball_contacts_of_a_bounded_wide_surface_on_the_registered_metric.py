"""Differentiate the metric, physical curvature and both ordered contacts of a bounded wide surface."""
import numpy as np
from scipy.optimize import linprog
from r938_register_the_wide_world_by_the_two_opposed_normal_fans_and_a_positive_physical_arclength_clock import pull
from r938_transport_both_wide_material_coordinates_and_the_world_tangents_on_the_frozen_two_fan_metric import scalar_pull
from r938_differentiate_the_actual_reflected_wide_diameter_inside_the_curvature_and_both_rolling_ball_budgets import Budget
from r938_exchange_the_true_focal_width_against_curvature_and_two_moving_ball_contacts_of_the_wide_surface import trust_rows
import r938_exchange_physical_curvature_short_registered_paths_and_two_moving_balls_on_the_mirror_length_manifold as fit
from scipy.interpolate import make_interp_spline

class Native:
    def __init__(self,space,x,phi):
        self.space=space;self.x=x;self.phi=phi
        raw,_=space.world.evaluate(x,phi);self.xx,self.uu=np.meshgrid(x,phi,indexing='ij')
        a=self.xx.ravel();b=self.uu.ravel();f=raw.reshape(6,-1,3)
        self.data=space.base(f,a,b),space.controls.columns(a,b)
    def read(self,p,diff=False):
        return self.space.apply(self.data,p,diff)

class Material:
    def __init__(self,space,chart,labels,coefficients,ref,t,u,table=None):
        self.shape=space;self.t=t;self.u=u;self.sites=[];self.maps=[]
        self.M=np.exp(make_interp_spline(ref[:,0],np.log(ref[:,1:3]),bc_type='natural')(t))
        L=chart.world.Q.t-chart.world.P.t
        for v in t:
            A,B,_=labels.map(coefficients,np.full_like(u,v),u,L,chart.world.P.t)
            x,phi,_=chart.map(A[0],B[0]);a=scalar_pull(x,A,B);b=scalar_pull(phi,A,B)
            self.maps.append((a,b));self.sites.append(space.prepare(a[0],b[0],table))
    def read(self,p,diff=False,archive=False):
        vs=[];jac=[];fields=[];shear=[];amin=np.inf
        for site,(a,b),m in zip(self.sites,self.maps,self.M):
            q=self.shape.apply(site,p,diff)
            f,col=q if diff else (q,None);F=pull(f,a,b)
            D=F[1:3]/np.sqrt(m)[:,None,None];I=np.einsum('ani,bni->nab',D,D);z,R=np.linalg.eigh(I)
            vs.append(z-1);shear.append(I[:,0,1]);amin=min(amin,float(min(a[1]*b[2]-a[2]*b[1])))
            if diff:
                d=[(col[:,1]*a[j,:,None]+col[:,2]*b[j,:,None])/np.sqrt(m[j-1]) for j in (1,2)]
                ray=R[:,0,:,None]*D[0,:,None,:]+R[:,1,:,None]*D[1,:,None,:]
                dv=R[None,:,0,:,None]*d[0][:,:,None,:]+R[None,:,1,:,None]*d[1][:,:,None,:]
                jac.append(2*np.einsum('nij,knij->nik',ray,dv))
            if archive:fields.append(F)
        v=np.stack(vs);m=np.unravel_index(abs(v).argmax(),v.shape)
        out=dict(maximum=float(abs(v).max()),rms=float(np.sqrt(np.mean(v*v))),shear=float(np.max(abs(np.array(shear)))),
                 two_extrema=[float(1+v.min()),float(1+v.max())],peak=[float(self.t[m[0]]),float(self.u[m[1]])],chart_jacobian=amin)
        return out,v,np.stack(jac) if diff else None,np.stack(fields).transpose(1,0,2,3) if archive else None

def geometry(site,p,fixed,r,diff,opt):
    pair=site.read(p,diff)
    f,c=pair if diff else (pair,None)
    budget=Budget(f,c,fixed,0)
    balls,br=budget.balls(r,None,opt['bounded_contact_rows'])
    pks=abs(budget.k).max(axis=1);i=int(pks.argmax());peak=float(pks[i])
    info=dict(**budget.identity(),curvature=peak,curvature_times_design_radius=r*peak,balls=balls,
              peak=[float(site.xx.ravel()[i]),float(site.uu.ravel()[i])],
              origin_radius=float(np.linalg.norm(f[0],axis=1).max()))
    if not diff:return info,None
    k,dk,_=fit.W.curvature_rows(f,c);cr=[]
    for j in (0,1):
        for sg in (-1,1):
            val=sg*r*k[:,j];ind=np.argsort(-val)[:opt['bounded_curvature_rows']]
            cr.extend((val[i],sg*r*dk[:,j,i]) for i in ind)
    cr.append((r*opt['fixed_shoulder_peak'],np.zeros(len(c))))
    return info,(f,c,cr,[(1+opt['dynamic_ball_weight']*y,opt['dynamic_ball_weight']*g) for y,g in br])

def score(geo,reg,path,r,weights,opt):
    return float(weights@np.r_[max(geo['curvature'],opt['fixed_shoulder_peak'])*r,
                1+opt['dynamic_ball_weight']*max(b['penetration'] for b in geo['balls'])/r,reg['maximum']+.15*reg['rms'],opt['bounded_distance_weight']*path['spread']])

def propose(p,sp,v,J,path,dpath,weights,step,opt):
    f,c,cr,br=sp;n=len(c);A=[];rhs=[]
    def add(y,g,j):
        z=np.zeros((len(y),n+4));z[:,:n]=g;z[:,n+j]=-1
        A.append(z);rhs.append(-np.asarray(y))
    for j,rs in enumerate((cr,br)):
        if rs:y,g=zip(*rs);add(y,np.stack(g),j)
    w=v.ravel();D=J.reshape(len(w),n);add(w,D,2);add(-w,-D,2)
    scale=opt['bounded_distance_weight'];add([scale*path['spread']],scale*dpath[None,:],3)
    limits=opt['bounded_trust'];T=trust_rows(f,c,limits,opt['trust_sites']);T=np.pad(T,((0,0),(0,4)))
    A.extend((T,-T));rhs.extend((np.ones(len(T)),np.ones(len(T))))
    b=np.minimum(step,.96-p);a=np.maximum(-step,-.96-p)
    lp=linprog(np.r_[np.zeros(n),weights],A_ub=np.vstack(A),b_ub=np.concatenate(rhs),bounds=list(zip(a,b))+[(0,None),(1,None),(0,None),(0,None)],method='highs')
    if not lp.success:raise ArithmeticError(lp.message)
    d=lp.x[:n];jet,sc=fit.trust(f,np.tensordot(d,c,axes=1),limits)
    return d*sc,dict(epigraph=lp.x[n:].tolist(),six_jet=jet,scale=float(sc),shape_controls=n,
                     rows=[len(cr),len(br),2*len(v.ravel()),1,2*len(T)])
