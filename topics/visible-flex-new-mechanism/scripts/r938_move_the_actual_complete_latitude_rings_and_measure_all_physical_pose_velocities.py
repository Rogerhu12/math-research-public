"""Move complete physical latitude curves by one smooth family of rigid poses."""
import argparse
import hashlib
import json
import time
import traceback
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BSpline, BPoly
from scipy.optimize import least_squares

import r938_change_the_two_actual_mirror_meridians_and_test_the_physical_equal_length_capacity as base


def dot(x,y):
    return np.sum(x*y,axis=-1)


def skew(x):
    a,b,c=np.moveaxis(x,-1,0);z=np.zeros_like(a)
    return np.stack((z,-c,b,c,z,-a,-b,a,z),-1).reshape(a.shape+(3,3))


def act(M,x):
    return np.einsum('...ij,...j->...i',M,x)


def rotation(q,r):
    w,x=q[...,0],q[...,1:];v,y=r[...,0],r[...,1:]
    return ((w*v-dot(x,y))[...,None,None]*np.eye(3)+x[...,None]*y[...,None,:]
       +y[...,None]*x[...,None,:]+w[...,None,None]*skew(y)+v[...,None,None]*skew(x))


def qrate(q,om):
    return .5*np.concatenate(([-np.dot(q[1:],om)],q[0]*om+np.cross(q[1:],om)))


def normalized(raw,dr,ddr):
    h=np.linalg.norm(raw,axis=-1);q=raw/h[...,None];dh=dot(q,dr)
    dq=(dr-q*dh[...,None])/h[...,None]
    ddh=(dot(dr,dr)+dot(raw,ddr)-dh**2)/h
    ddq=(ddr-q*ddh[...,None]-2*dq*dh[...,None])/h[...,None]
    return q,dq,ddq


class Functions:
    def __init__(self,T,opt):
        self.T,self.lo,self.hi=T,opt['left'],opt['right_fraction']*T
        n=opt['radial_modes']
        self.knots=np.r_[np.full(3,self.lo),np.linspace(self.lo,self.hi,n+4),np.full(3,self.hi)]
        self.spline=BSpline(self.knots,np.eye(n+6)[:,3:-3],3,extrapolate=False)
        self.k=2*np.arange(1,opt['angular_modes']+1)

    def basis(self,s,d=0):
        s=np.asarray(s)
        return self.spline(np.clip(s,self.lo,self.hi),nu=d)*((s>=self.lo)&(s<=self.hi))[...,None]

    def smooth(self,s,targets,penalty):
        basis=self.basis(s);weights=np.sqrt(np.gradient(s))[:,None]
        reg=np.diff(np.eye(basis.shape[1]),n=2,axis=0)
        return np.linalg.lstsq(np.vstack((weights*basis,penalty*reg)),
          np.vstack((weights*targets,np.zeros((len(reg),targets.shape[1])))),rcond=1.e-11)[0]

    def clock(self,C,s,u):
        K=self.k;sin=np.sin(u[...,None]*K);cos=np.cos(u[...,None]*K)
        a,b,c=[self.basis(s,i)@C for i in range(3)]
        return np.stack((dot(a,sin/K),dot(b,sin/K),dot(a,cos),
                         dot(c,sin/K),dot(b,cos),-dot(a,K*sin)))

    def clock_lower(self,C):
        u=np.arange(4096)*np.pi/4096
        return float(min(1.,np.min(1+C@np.cos(self.k[:,None]*u)
                        -(abs(C)@self.k)[:,None]*np.pi/8192)))


def angular_weights(u):
    # The data are stored as positive degree-one lifts in original column order.
    gap=np.diff(np.r_[u,u[0]+2*np.pi])
    if gap.min()<=0:raise ValueError('Nonpositive lifted angular spacing')
    return .5*(gap+np.roll(gap,1))/(2*np.pi)


def fit_clock_scale(fun,archive,opt):
    s,u,W,ref=archive
    targets=[];hh=[]
    for i,x in enumerate(s):
        weights=angular_weights(u[i]);speed=np.linalg.norm(W[2,i],axis=-1)
        hbar=weights@speed;p=np.sqrt(ref[1,i,0])
        design=np.cos(u[i,:,None]*fun.k)*np.sqrt(weights)[:,None]
        C=np.linalg.lstsq(design,np.sqrt(weights)*(speed/hbar-1),rcond=1.e-12)[0]
        targets.append(C);hh.append(np.log(p/hbar))
    C=fun.smooth(s,np.asarray(targets),opt['chart_smoothing'])
    lower=fun.clock_lower(C)
    if lower<.22:C*=.78/(1-lower)
    scale=fun.smooth(s,np.array(hh)[:,None],opt['chart_smoothing'])[:,0]
    return C,scale,dict(preliminary_lower=lower,frozen_chart_derivative_lower=fun.clock_lower(C),
         measured_log_perimeter_scale_range=[float(min(hh)),float(max(hh))])


def quaternion_pose(fun,rate,amplitude):
    # Freeze an explicit quintic position/quaternion spline, then normalize it.
    def velocities(s,d=0):
        return amplitude*fun.basis(s,d)@rate
    def first(s,y):
        u=velocities(s);q=y[:4];q=q/np.linalg.norm(q)
        return np.r_[qrate(q,u[3:6]),rotation(q,q)@u[:3],u[6]]
    def two(s,y):
        q=y[:4]/np.linalg.norm(y[:4]);u,du=velocities(s),velocities(s,1)
        dq=qrate(q,u[3:6])
        return np.r_[qrate(dq,u[3:6])+qrate(q,du[3:6]),
                   rotation(q,q)@(du[:3]+np.cross(u[3:6],u[:3])),du[6]]
    stations=np.unique(np.r_[0.,fun.T,fun.knots,np.linspace(fun.lo,fun.hi,97)])
    selected=stations[(stations>=fun.lo)&(stations<=fun.hi)]
    init=np.r_[1.,np.zeros(7)]
    iv=solve_ivp(first,(fun.lo,fun.hi),init,t_eval=selected,method='DOP853',
                 rtol=2.e-11,atol=2.e-13,max_step=(fun.hi-fun.lo)/80)
    if not iv.success:raise ValueError(iv.message)
    tab=[]
    for x in stations:
        if x<=fun.lo:y=init
        elif x>=fun.hi:y=iv.y[:,-1]
        else:y=iv.y[:,np.searchsorted(selected,x)]
        tab.append([y,first(x,y),two(x,y)])
    spline=BPoly.from_derivatives(stations,tab)
    anchor=spline.c[0,:,:4]
    lower=float(np.min(np.sum(spline.c[:,:,:4]*anchor[None],axis=-1)/
                           np.linalg.norm(anchor,axis=-1)[None]))
    if lower<=.5:raise ValueError('Frozen quaternion polynomial may vanish')
    return spline,lower


def preliminary(fun,s,u,W,C,scale,degree):
    J=fun.clock(C,s,u);j=1+J[2]
    if j.min()<=0:raise ValueError('Frozen chart lost rank')
    h,hs,hss=[degree*fun.basis(s,i)@scale for i in range(3)]
    lam=np.exp(h);factor=np.stack((lam,lam*hs,0*lam,lam*(hss+hs**2),0*lam,0*lam))
    return base.prev.product(factor[...,None],W),J


def registered(fun,s,u,W,C,scale,degree,pose):
    raw,J=preliminary(fun,s,u,W,C,scale,degree)
    pp,dp,ddp=[pose(s,nu=i) for i in range(3)]
    q,dq,ddq=normalized(pp[...,:4],dp[...,:4],ddp[...,:4])
    R=rotation(q,q);R1=2*rotation(q,dq);R2=2*(rotation(q,ddq)+rotation(dq,dq))
    x,t,v,tt,tv,vv=raw
    X=act(R,x)+pp[...,4:7];T=act(R,t)+act(R1,x)+dp[...,4:7];U=act(R,v)
    TT=act(R,tt)+2*act(R1,t)+act(R2,x)+ddp[...,4:7];TU=act(R,tv)+act(R1,v);UU=act(R,vv)
    j=1+J[2];b=-(J[1]-dp[...,7])/j;d=1/j
    b2=-(J[3]-ddp[...,7]+2*J[4]*b+J[5]*b**2)/j
    bd=-(J[4]+J[5]*b)*d/j;d2=-J[5]*d**2/j
    times=lambda c,x:c[...,None]*x
    Y=np.stack((X,T+times(b,U),times(d,U),TT+2*times(b,TU)+times(b*b,UU)+times(b2,U),
            times(d,TU)+times(b*d,UU)+times(bd,U),times(d*d,UU)+times(d2,U)))
    return Y,u+J[0]-pp[...,7]


def projections(fun,archive,C,scale,degree,opt):
    s,u,W,ref=archive;rows=[];targets=[];all_columns=[];all_res=[];all_sing=[]
    for i,t in enumerate(s):
        shape=np.full(u[i].shape,t);Y,J=preliminary(fun,shape,u[i],W[:,i],C,scale,degree)
        theta=u[i]+J[0];wt=angular_weights(theta);sq=np.sqrt(wt)
        h=np.linalg.norm(Y[2],axis=-1);e=Y[2]/h[:,None];v=Y[1]-Y[2]*(J[1]/(1+J[2]))[:,None]
        uu=Y[2]/(1+J[2])[:,None];speed=np.linalg.norm(uu,axis=-1)
        a,p=np.sqrt(ref[:,i,0])
        T=np.zeros((len(v),3,7));T[:,:,:3]=np.eye(3);T[:,:,3:6]=-skew(Y[0]);T[:,:,6]=uu
        coef=np.einsum('ni,nij->nj',e,T)
        fac=speed/(a*p);A=(sq*fac)[:,None]*coef;rhs=-(sq*fac)*dot(e,v)
        left,sv,right=np.linalg.svd(A,full_matrices=False);cap={}
        for key,cut in [('numerical_rank',1e-11),('machine_rank',np.finfo(float).eps*max(A.shape))]:
            active=sv>cut*sv[0]
            sol=right[active].T@((left[:,active].T@rhs)/sv[active])
            cap[key]=[int(sum(active)),float(np.linalg.norm(A@sol-rhs)),float(np.linalg.norm(sol))]
        # A dual witness for bounded rates remains valid even when a discarded column is small.
        unfit=rhs-A@np.linalg.lstsq(A,rhs,rcond=1e-11)[0];hres=np.linalg.norm(unfit)
        witness=unfit/max(hres,1e-250);limit=np.asarray(opt['velocity_limits'])
        dual=max(0.,abs(witness@rhs)-abs(witness@A)@limit)
        B=T-e[:,:,None]*coef[:,None,:];vperp=v-e*dot(e,v)[:,None]
        def calc(z,jac=False):
            n=vperp+np.einsum('nij,j->ni',B,z)
            if jac:return np.vstack((A,2*sq[:,None]*np.einsum('ni,nij->nj',n,B)/(a*a),
                                      opt['velocity_regularization']*np.diag(1/limit)))
            return np.r_[A@z-rhs,sq*(dot(n,n)/a**2-1),opt['velocity_regularization']*z/limit]
        seeds=[np.zeros(7)]
        for axis in (3,4):
            seed=np.zeros(7);seed[axis]=.35*limit[axis];seeds.append(seed)
        fits=[least_squares(calc,seed,jac=lambda x:calc(x,True),bounds=(-limit,limit),
                            max_nfev=opt['ring_steps']) for seed in seeds]
        z=min(fits,key=lambda fit:fit.cost).x
        actual=v+np.einsum('nij,j->ni',T,z);sf=dot(actual,e);sn=dot(actual,actual)-sf**2
        targets.append(z);all_sing.append(sv);all_columns.append(A);all_res.append(rhs)
        rows.append((float(t),cap['numerical_rank'],cap['machine_rank'],float(dual),
            float(max(abs(fac*sf))),float(max(abs(sn/a**2-1))),float(max(abs(speed**2/p**2-1)))))
    coeff=fun.smooth(s,np.array(targets),opt['velocity_smoothing'])
    ratio=max(1.,float(np.max(abs(coeff)/np.array(opt['velocity_limits']))));coeff/=ratio
    summary=dict(n_rings=len(s),ranks=sorted(set(q[1][0] for q in rows)),
         peak_bounded_mixed_dual=max(q[3] for q in rows),
         at_bounded_mixed_dual=max(rows,key=lambda q:q[3])[0],
         peak_mixed_after_independent_fit=max(q[4] for q in rows),
         peak_transverse_after_independent_fit=max(q[5] for q in rows),
         max_angular_after_smooth_normalization=max(q[6] for q in rows),radial_velocity_shrink=ratio)
    free=[q for q in rows if fun.lo<q[0]<fun.hi]
    summary['free_ring_peak_bounded_dual']=max(q[3] for q in free)
    summary['free_ring_peak_machine_rank_residual']=max(q[2][1] for q in free)
    summary['rank_truncation_warning']='Unrestricted numerical residuals depend on the singular value threshold. The bounded witness uses all actual seven columns.'
    return coeff,summary,dict(rings=s,station_table=np.array([[q[0],*q[1],*q[2],*q[3:]] for q in rows]),
        singular_values=np.array(all_sing),mixed_matrices=np.array(all_columns),
        mixed_rhs=np.array(all_res),independent_bounded_rates=np.array(targets))

def geometry(W,ref):
    X,T,U,tt,tu,uu=W
    E,F,G=dot(T,T),dot(T,U),dot(U,U)
    cr=np.cross(U,T);area=np.linalg.norm(cr,axis=-1)
    if area.min()<=0:raise ValueError('Nonregular sampled position')
    N=cr/area[...,None];r=np.linalg.norm(X,axis=-1);support=dot(X,N)
    aa,bb,cc=dot(N,tt),dot(N,tu),dot(N,uu)
    det=area**2;mean=(G*aa-2*F*bb+E*cc)/(2*det)
    curv=abs(mean)+np.sqrt(np.maximum(0,mean**2-(aa*cc-bb**2)/det))
    A=E/ref[0]-1;B=F/np.sqrt(ref[0]*ref[1]);C=G/ref[1]-1
    rel=.5*abs(A+C)+np.hypot(.5*(A-C),B)
    return np.stack((E,F,G)),rel,curv,support,r


def phase_pairs(M,theta):
    worst=1.;where=None;count=0
    j,k=np.triu_indices(theta.shape[1],k=1)
    for i in range(len(theta)):
        delta=abs((theta[i,j]-theta[i,k]+np.pi)%(2*np.pi)-np.pi)
        selected=delta<=np.pi/2+1e-13
        a,b=j[selected],k[selected];count+=len(a)
        E,F,G=M[:,i];det=E*G-F**2
        tr=(E[a]*G[b]+E[b]*G[a]-2*F[a]*F[b])/det[a];di=det[b]/det[a]
        high=.5*(tr+np.sqrt(np.maximum(0.,tr**2-4*di)))
        ratio=np.maximum(high,high/di);index=int(np.argmax(ratio))
        if ratio[index]>worst:
            worst=float(ratio[index]);where=[i,int(a[index]),int(b[index])]
    return dict(necessary_lower=(worst-1)/(worst+1),ratio=worst,worst=where,
                actual_angular_separation_cap=float(np.pi/2),unordered_pairs=int(count))


def compact(W,ref,s,theta,swept,original):
    M,e,k,h,r=geometry(W,ref)
    at=lambda v: [float(s.flat[v.argmax()]),float(theta.flat[v.argmax()])]
    row=dict(max_fixed_metric=float(e.max()),rms_fixed_metric=float(np.sqrt(np.mean(e**2))),
          max_curvature=float(k.max()),min_support=float(h.min()),max_origin_radius=float(r.max()),
          relative_peak=at(e),curvature_peak=at(k),max_angular_error=float(abs(M[2]/ref[1]-1).max()),
          max_mixed=float(abs(M[1]/np.sqrt(ref[0]*ref[1])).max()),
          swept_sixjet_max=float(abs(W[:,swept]-original[:,swept]).max()) if swept.any() else None)
    return row,(M,e,k,h,r)


def complete_ring(g):
    s=g['s'];v=s.mean(axis=1)
    if np.max(abs(s-v[:,None]))>2.e-11 or np.any(np.diff(v)<=0):
        raise ValueError('Not a complete sequence of new material latitude circles')
    return v,g['clock'],g['Y'],g['ref']


def pool(rows):
    k=max(x['max_curvature'] for x in rows);r=max(x['max_origin_radius'] for x in rows)
    h=min(x['min_support'] for x in rows)
    return dict(maximum_sample_curvature=k,maximum_sample_radius=r,minimum_sample_support=h,
          curvature_budget=.2*r*k-1,support_margin=h-.2*r,
          maximum_sample_fixed_metric=max(x['max_fixed_metric'] for x in rows))


def main():
    ap=argparse.ArgumentParser()
    for key in ('config','out','capacity-config','capacity-return','capacity-field','capacity-working',
          'base-config','fifteen-config','donor-config','prior-frozen','prior-field',
          'old-field','coarse','fine','failed','shoulder','disk','state'):
        ap.add_argument('--'+key,type=Path,required=True)
    o=ap.parse_args();cfg=json.loads(o.config.read_bytes());opt=cfg['design'];out=o.out
    out.mkdir(exist_ok=True,parents=True)
    rep=dict(status='entered',old_shape_or_clock_fits=0,old_Green_or_forced_solves=0,old_donor_ODEs=0,
       source='The eighteenth position and the archived nineteenth geometry-first coefficient direction.')
    start=time.perf_counter_ns()
    def save():
        rep['science_ns']=time.perf_counter_ns()-start
        t=out/'summary.tmp';t.write_text(json.dumps(rep,allow_nan=False)+'\n');t.replace(out/'summary.json')
    def record(name,**data):
        return base.old.record(out/name,**data)
    save()
    try:
        for key,sha in cfg['inputs'].items():
            if base.old.digest(getattr(o,key))!=sha:raise ValueError('Wrong real field '+key)
        past=json.loads(o.capacity_return.read_bytes())
        assert past['status']=='complete' and past['frozen_selections']['geometry_first']=='unchanged'
        assert past['new_fields']['unchanged']['field']['sha256']==cfg['inputs']['capacity_field']
        working=next(item for item in past['nonlinear'] if item['name']=='geometry-first')
        assert working['file']['sha256']==cfg['inputs']['capacity_working']
        prevcfg=json.loads(o.capacity_config.read_bytes())
        dc=json.loads(o.donor_config.read_bytes());bc=json.loads(o.base_config.read_bytes())
        options=json.loads(o.fifteen_config.read_bytes())['candidates'][3]
        with np.load(o.state,allow_pickle=False) as f:
            state={k:f[k] for k in ('r_nodes','green_regular_nodes','phase_periodic_nodes','controls')}
        donor=base.donor;D=donor.base.Donors(o,dc);mat=donor.g.Complete(D,state['controls'],dc)
        waist=donor.OriginalWaist(96)
        with np.load(o.prior_frozen,allow_pickle=False) as f:
            z,T,window,clock0=f['controls'],float(f['meridian']),f['window'],f['inherited_clock']
        with np.load(o.coarse,allow_pickle=False) as f:clock=f['controls']
        with np.load(o.failed,allow_pickle=False) as f:failed=f['controls']
        with np.load(o.capacity_working,allow_pickle=False) as f:c=f['coefficients']
        S=base.parent.WaistSpace(T,bc,clock,failed,mat,state,waist,options);S.window=window
        if not np.array_equal(S.clock0,clock0) or abs(mat.total-T)>1.e-13:raise ValueError('Different parent chart')
        model=base.PhysicalFamily(S,z,prevcfg['design']);fun=Functions(T,opt)
        rep['frozen_direction']=record('archived-geometry-first-direction.npz',controls=c,original=z)
        data=[]
        names=('coarse','fine','old_field','prior_field','capacity_field')
        for key in names:
            with np.load(getattr(o,key),allow_pickle=False) as f:
                W=f['position_jets_in_original_labels' if key in ('coarse','fine') else 'original_position_jets']
                t,u=f['original_t'],f['original_u']
                verify=f['new_physical_jets'] if key=='capacity_field' else (f['physical_jets'] if key=='prior_field' else None)
                data.append((W,t if t.ndim==2 else t[:,None],u[None,:],verify))
        def decode(amount):
            result=[]
            for W,t,u,check in data:
                _,g=model.material(W,t,u,amount*c)
                if amount==0 and check is not None and np.max(abs(g['Y']-check))>8.e-11:
                    raise ValueError('Filed physical field changed')
                swept=np.broadcast_to((t<options['t0'])&(abs(u%np.pi-np.pi/2)<options['hard_half_angle']),g['s'].shape)
                result.append((g,swept))
            return result
        lengths=base.Lengths(model,prevcfg['design']['independent_order'])
        rep['retained_five_grid_blends']=[]
        chosen=0.;best=1.e30
        for amount in opt['direction_amounts']:
            assets=decode(amount)
            rows=[compact(g['Y'],g['ref'],g['s'],g['clock'],sw,g['Y'])[0] for g,sw in assets]
            score=pool(rows);physical=base.report_lengths(lengths,amount*c)
            rep['retained_five_grid_blends'].append(dict(amount=amount,geometry=score,length=physical,layouts=rows))
            if (score['curvature_budget']<=0 and score['support_margin']>=0 and
                physical['tolerance']<best):
                chosen,best=amount,physical['tolerance']
            save()
        rep['selected_safe_axis_blend']=chosen;rep['families']={}
        for amount in dict.fromkeys([0.,chosen]):
            tag='eighteen' if amount==0 else 'positive-blend'
            assets=decode(amount);work=complete_ring(assets[-2][0])
            C,scale,chart=fit_clock_scale(fun,work,opt)
            rate,summary,independent=projections(fun,work,C,scale,1.,opt)
            famil=dict(physical_amount=amount,angular_fit=chart,work_mixed_capacity=summary,
                 forced_projection=record(tag+'-full-rigid-mixed-capacity.npz',**independent),
                 states={})
            rep['families'][tag]=famil;save()
            # The held per-ring optimum is only an independent capacity diagnostic.
            held=complete_ring(assets[-1][0])
            _,heldcap,heldrows=projections(fun,held,C,scale,1.,opt)
            famil['held_mixed_capacity']=heldcap
            famil['held_projection']=record(tag+'-held-capacity.npz',**heldrows)
            for name,clock_fraction,lambda_fraction,motion in opt['maps']:
                P,ql=quaternion_pose(fun,rate,motion);rows=[];heldarrays=None
                file=record(tag+'-'+name+'-definition.npz',radial_knots=fun.knots,
                     angular_frequencies=fun.k,clock_coefficients=clock_fraction*C,
                     log_scale_coefficients=lambda_fraction*scale,
                     pose_breaks=P.x,raw_quaternion_translation_phase_bernstein=P.c,
                     archived_nineteenth_controls=amount*c,eighteenth_controls=z,
                     meridian=T)
                for (g,sw),key in zip(assets,names):
                    W,alpha=registered(fun,g['s'],g['clock'],g['Y'],clock_fraction*C,
                                     scale,lambda_fraction,P)
                    row,arrays=compact(W,g['ref'],g['s'],alpha,sw,g['Y'])
                    row['layout']=key;row['max_physical_position_change']=float(np.linalg.norm(W[0]-g['Y'][0],axis=-1).max())
                    row['max_residual_circular_angle_change']=float(np.max(abs((alpha-g['clock']+np.pi)%(2*np.pi)-np.pi)))
                    rows.append(row)
                    if key=='capacity_field':
                        heldarrays=(W,alpha,arrays)
                W,alpha,arrays=heldarrays
                pp=phase_pairs(arrays[0],alpha)
                # The two top/bottom caps outside the active interval are related to the old
                # position by the fixed terminal rigid motion; the lower half is the central image.
                end=P(fun.T);q=end[:4]/np.linalg.norm(end[:4])
                entry=dict(frozen_definition=file,five_grid_geometry=pool(rows),layouts=rows,
                    fresh_full_circle_pairs=pp,true_chart_lower=fun.clock_lower(clock_fraction*C),
                    quaternion_polynomial_lower=ql,pole_body_rotation=rotation(q,q).tolist(),
                    pole_translation=end[4:7].tolist(),pole_angular_phase=float(end[7]),
                    condition='All measured geometry is finite. The complete ring velocity test does not certify a normal tube.')
                famil['states'][name]=entry
                if name in opt['save_fields']:
                    entry['field']=record(tag+'-'+name+'-new-physical-field.npz',
                        material_s=assets[-1][0]['s'],registered_longitude=alpha,physical_jets=W,
                        metric=arrays[0],relative_error=arrays[1],curvature=arrays[2],
                        support=arrays[3],radius=arrays[4],frozen_reference=assets[-1][0]['ref'])
                save()
        rep['status']='complete';save();print('FULL_RING_POSE_RETURN',json.dumps(rep),flush=True)
    except Exception as exc:
        rep.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
