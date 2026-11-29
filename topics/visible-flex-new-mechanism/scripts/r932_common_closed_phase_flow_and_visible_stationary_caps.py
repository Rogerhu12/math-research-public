"""One common phase flow, both true marked halves, and direct two-sided contact measurements."""
import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist
from r859_material_two_jets_with_variations import lift,variable
from r912_displaced_circular_meridian_and_folded_sheet import A,C,R,RIM,HARD,TOP,T,END
from r925_complete_time_flow_and_actual_metric_at_fixed_labels import Velocity,rhs,push,scores
from r925_complete_marked_shell_and_both_ordered_phase_balls import REFLECT,ordered_ball_min
from r926_stationary_nonaxisymmetric_cap_and_both_normal_partners import cartesian,disk_mesh
from r932_released_two_hard_ports_and_whole_geometry import parameters,waist,mixed_support,bend,six_arrays,registered_fields


class FixedVelocity:
    def __init__(self,reader,q,obs,intensity):
        self.inner=Velocity(reader,q,obs)
        self.factor=float(intensity)
        if not 0<=self.factor<=1:raise ValueError('invalid velocity homotopy')
    def evaluate(self,x):
        y,j,h=self.inner.evaluate(x)
        y[:,1]-=1
        y*=self.factor;y[:,1]+=1
        return y,self.factor*j,self.factor*h


def step4(v,y,h):
    a=rhs(v,y);b=rhs(v,y+a*h/2);c=rhs(v,y+b*h/2);d=rhs(v,y+c*h)
    return y+(h/6)*(a+2*b+2*c+d)


def advance(v,y,start,stop,target_steps,rtol):
    active=y.copy();time=start;dt=(stop-start)/target_steps
    accepted=0;rejected=0
    while time<stop:
        h=min(dt,stop-time)
        try:
            one=step4(v,active,h)
            half=step4(v,active,h/2);two=step4(v,half,h/2)
            if not np.isfinite(two).all() or not np.isfinite(one).all():raise ArithmeticError('nonfinite orbit')
            scale=1+np.maximum(abs(one),abs(two))
            err=float(np.max(abs(two-one)/scale))/15
            if np.any(np.linalg.det(two[:,2:6].reshape(-1,2,2))<=0):raise ArithmeticError('singular finite flow')
        except (ValueError,ArithmeticError,np.linalg.LinAlgError):err=np.inf
        if err<=rtol:
            active=two
            time=stop if h==stop-time else time+h
            accepted+=1
            dt=min((stop-start)/target_steps,h*(2. if err<rtol/32 else 1.))
        else:
            rejected+=1;dt=h/2
            if dt<(stop-start)/(target_steps*4096) or rejected>300:
                raise ArithmeticError('unable to resolve the transported two-jet at the registered tolerance')
    return active,dict(accepted=accepted,rejected=rejected)


def free_six(labels,q,t,p):
    t,p=np.broadcast_arrays(t,p);result=np.empty(t.shape+(6,3))
    for patch,on in [('bridge',t<T),('return',t>=T)]:
        if np.any(on):
            result[on]=registered_fields(patch,t[on],p[on],labels,q,np.zeros_like(q))[0]
    return result


def rotate(Y,beta):
    shape=Y.shape;data=Y.reshape(-1,6,3);n=len(data)
    return push(data,np.broadcast_to(np.eye(2),(n,2,2)),np.zeros((n,2,2,2)),beta).reshape(shape)


def wings(angles,n,beta,params):
    eta,bp,bm=parameters(params,np.zeros(3));p=angles+beta
    z,pp=np.meshgrid(np.linspace(0.,.26,n+1)[:-1],p,indexing='ij')
    th=waist(pp,eta);sn,cs=th.sincos();v,vp=mixed_support(th)
    h=A+R+C*cs+eta*v;ht=-C*sn+eta*vp
    G=six_arrays([h*cs-ht*sn,h*sn+ht*cs,variable(z,(1,0,0))],z.shape)
    rho=np.unique(np.r_[np.linspace(HARD,RIM,n+2)[1:-1],.31,.53])[::-1]
    rr,pp=np.meshgrid(rho,p,indexing='ij')
    rad=-variable(-rr,(1,0,0));sn,cs=variable(pp,(0,1,0)).sincos()
    wing=six_arrays(bend(rad*cs,rad*sn,lift(TOP),bp,bm),rr.shape)
    return rotate(G,beta),rotate(wing,beta)


def diameter(points):
    shell=points[ConvexHull(points).vertices]
    return max(float(cdist(shell[i:i+256],shell).max()) for i in range(0,len(shell),256))


def boxdist(source,a):
    l=a.min(axis=-2);h=a.max(axis=-2)
    return float(np.min(np.linalg.norm(np.maximum(np.maximum(l-source,source-h),0.),axis=-1)))


def full_read(reader,q,obs,phases,steps,flow,rtol):
    p=obs['angles'][:-1];n=max(4,reader.order+3)
    nodes=sorted({u for patch,u in obs['coordinates'] if patch in ('bridge','return')})
    tt,pp=np.meshgrid(nodes,p,indexing='ij');t=tt.ravel();phi=pp.ravel()
    I=np.broadcast_to(np.eye(2),(t.size,2,2));H=np.zeros((t.size,2,2,2))
    state=np.column_stack([t,phi,I.reshape(-1,4),H.reshape(-1,8)])
    orig=free_six(reader.labels,q,t,phi)
    caps=[]
    for sign in (1,-1):
        cloud,faces=disk_mesh(p,sign,max(12,len(p)))
        data=cartesian(cloud[:,0],cloud[:,1],sign)
        caps.append((data,faces))
    g0,d0=wings(p,n,0.,q[:3]);source=g0[0,0,0]
    d=.07*float(np.sum(np.abs(q[3:])))
    initial=0.;phases=list(map(float,phases));rows=[];pldiam=0.;witness=None
    if not phases or phases[0]!=0. or phases[-1]!=np.pi or phases!=sorted(set(phases)):
        raise ValueError('whole requested closed phase interval is missing')
    for beta in phases:
        stats=dict(accepted=0,rejected=0)
        if flow.factor==0:
            state[:,1]=phi+beta
        elif beta>initial:
            state,stats=advance(flow,state,initial,beta,steps,rtol)
        initial=beta;D=state[:,2:6].reshape(-1,2,2);HH=state[:,6:].reshape(-1,2,2,2)
        u=state[:,0]
        if np.any((u< -1e-12)|(u>END+1e-12)):raise ArithmeticError('sample left its material surface')
        Y=free_six(reader.labels,q,np.clip(u,0.,END),state[:,1])
        transported=push(Y,D,HH,beta);row=scores(transported,orig,D)
        G,W=wings(p,n,beta,q[:3]);U,L=caps
        gc=G.reshape(-1,6,3);wc=W.reshape(-1,6,3)
        cloud=np.concatenate((gc,transported,wc,U[0]['six'],G[1:].reshape(-1,6,3)*REFLECT,
                              transported*REFLECT,wc*REFLECT,L[0]['six']))
        dist=diameter(cloud[:,0]);pldiam=max(pldiam,dist);tau=.03*dist
        pairs,k=ordered_ball_min(cloud,tau)
        gi=np.broadcast_to(np.eye(2),(len(gc),2,2))
        wi=np.broadcast_to(np.eye(2),(len(wc),2,2))
        hard=[scores(gc,g0.reshape(-1,6,3),gi)['eta'],scores(wc,d0.reshape(-1,6,3),wi)['eta']]
        if beta==np.pi:
            rim=U[0]['six'][:len(p),0,:]
            rings=np.concatenate([G[:,:,0,:],transported[:,0,:].reshape(-1,len(p),3),W[:,:,0,:],rim[None]])
            cells=np.stack([rings[:-1],rings[1:],np.roll(rings[:-1],-1,axis=1),np.roll(rings[1:],-1,axis=1)],axis=-2)
            witness=min(boxdist(source,cells),*[boxdist(source,s[0]['six'][s[1],0,:]) for s in caps])
        row.update(beta=beta,complete_world_six=cloud,hard_relative_metric_peaks=hard,
                   ordered_positive_and_negative_balls=pairs,curvature_times_radius=k,
                   sampled_diameter=dist,actual_sampled_ball_radius=tau,integrator=stats,
                   first_material_two_jets=state[:len(p)].copy(),last_material_two_jets=state[-len(p):].copy())
        rows.append(row)
    return dict(phases=rows,full_phase_eta=max(max(row['eta'],*row['hard_relative_metric_peaks']) for row in rows),
        minimum_phase_jacobian=min(row['jac_min'] for row in rows),sampled_periodicity_debit=flow.inner.period_debit,
        minimum_sampled_ball_squared_clearance=min(x['squared_clearance'] for row in rows for x in row['ordered_positive_and_negative_balls']),
        peak_sampled_principal_curvature_times_radius=max(row['curvature_times_radius'] for row in rows),
        finite_pl_diameter_upper=pldiam,antipodal_pl_box_distance_lower=witness,
        continuous_diameter_upper=2.919+2*d,continuous_held_witness_lower=.8944-d,
        base_image_hausdorff_change_upper=d,tested_rolling_radius=max(row['actual_sampled_ball_radius'] for row in rows),
        common_stationary_caps=[dict(faces=faces,geometry=data['six'],relief=data['relief'],marks=data['mark']) for data,faces in caps],
        common_velocity=dict(knots_t=flow.inner.t,knots_p=flow.inner.p,raw_cubic_coefficients=flow.inner.coef,
                             width=flow.inner.width,start=flow.inner.start,intensity=flow.factor),
        all_continuous_qualification=False)
