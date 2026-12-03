"""Resume the accepted wide bridge with the refined fixed disk and its actual external meridians."""
import argparse
import json
from fractions import Fraction
from pathlib import Path
import time
import traceback

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import least_squares, lsq_linear
from scipy.sparse import csr_matrix, eye, vstack

import r938_fit_a_complete_wide_sphere_with_the_full_positive_disk_clamped_at_its_physical_rim as hard
import r938_continue_the_same_shallow_Smyth_disk_by_radial_series_and_high_order_registered_transport as refined
old=hard.previous


class Coordinates:
    def __init__(self,cfg,disk,extent):
        self.disk=disk;self.pace=1.;self.rim=hard.END-disk.rim-extent
        self.cut=cfg['cut'];self.L=disk.L;self.bound=cfg['cartesian_bound']
        self.centers=cfg['angular_lobes'];self.freq=2*np.arange(1,cfg['clock_modes']+1)
        self.clock_limit=cfg['clock_bound']
        # The early original curvature gates, original metric peaks, and the
        # shortened transition all have independent physical radial basis functions.
        breaks=np.r_[cfg['fixed_breaks'],cfg['late_begin']+
               (self.rim-cfg['late_begin'])*np.asarray(cfg['late_break_fractions'])]
        self.knots=np.r_[[self.cut]*4,breaks,[self.rim]*4]
        if np.min(np.diff(self.knots))<0:raise ValueError('Unordered new radial controls')
        n=len(self.knots)-4;self.nr=n-6
        self.B=BSpline(self.knots,np.eye(n)[:,3:-3],3,extrapolate=False)
        _,sizes=hard.azimuth(np.asarray([0.]),self.centers)
        self.nm=sum(sizes);self.space=self.nr*self.nm;self.nc=self.nr*len(self.freq);self.n=self.space+self.nc
        self.bound_all=np.r_[np.full(self.space,self.bound),np.full(self.nc,self.clock_limit)]
        self.eta=float(np.linalg.norm(np.asarray(sizes)*self.bound))
        if self.eta>=.82 or len(self.freq)*self.clock_limit>=.7:raise ValueError('Uncontrolled chart denominator')

    def radial(self,t):
        return hard.Bridge.radial(self,t)


class Free(hard.Position):
    def __init__(self,b,raw,ids,angles,start):
        super().__init__(b,raw,ids,angles,0,start)
        w=self.u[:,None]*b.freq
        self.trig=[np.sin(w)/b.freq,np.cos(w),-b.freq*np.sin(w)]

    def clock(self,parameters):
        coef=parameters[self.b.space:].reshape(self.b.nr,-1);v=self.radial@coef
        sh,co,dd=self.trig
        return [self.u[None,:]+v[0]@sh.T,v[1]@sh.T,1+v[0]@co.T,
                v[2]@sh.T,v[1]@co.T,v[0]@dd.T]

    def read(self,parameters,keep=False):
        cart=parameters[:self.b.space]
        X,Xt,Xu,Xtt,Xtu,Xuu=super().jets(cart)
        theta,at,au,att,atu,auu=self.clock(parameters)
        if au.min()<=0:raise ValueError('Nonpositive angular material Jacobian')
        v=-at/au
        U=Xu/au[...,None];T=Xt+v[...,None]*Xu
        TT=Xtt+2*v[...,None]*Xtu+v[...,None]**2*Xuu-(att+2*v*atu+v*v*auu)[...,None]*U
        TU=(Xtu+v[...,None]*Xuu-(atu+v*auu)[...,None]*U)/au[...,None]
        UU=(Xuu-auu[...,None]*U)/au[...,None]**2
        y=hard.tensors([X,T,U,TT,TU,UU],self.p,keep)
        y['theta']=theta
        return y

    def clock_calibration(self):
        # For the target angle, a=|X_u|/mean|X_u| makes g_aa constant in u.
        # Requiring theta_t=a F/G also removes its cross term at fixed theta.
        # The two requested derivatives need not be compatible. Least squares on
        # one smooth parameter array, not a different per-layout relabelling,
        # supplies the explicitly tested material trial.
        X,T,U,TT,TU,UU=super().jets(np.zeros(self.b.space))
        vel=np.linalg.norm(U,axis=-1);F=old.dot(T,U);G=vel**2
        a=vel/vel.mean(1,keepdims=True)
        goal0=a-1.;goal1=a*F/G
        d0=(self.radial[0][:,None,:,None]*self.trig[1][None,:,None,:]).reshape(goal0.size,-1)
        d1=(self.radial[1][:,None,:,None]*self.trig[0][None,:,None,:]).reshape(goal1.size,-1)
        d1scale=.18
        sc=1./np.sqrt(goal0.size)
        return csr_matrix(np.row_stack([sc*d0,sc*d1scale*d1])),np.r_[sc*goal0.ravel(),sc*d1scale*goal1.ravel()]


def joined(models,c,cfg,out=None):
    rows={};parts=[];b=models[0].b;pole_k=b.disk.polar_curvatures
    k=(max(float(np.max(abs(pole_k))),cfg['protected']['protected_sample_k']),['pole/prefix'])
    flow=(.23*(b.disk.height-hard.R),['pole']);D=(max(2*b.disk.height,2.),['pole/prefix'])
    CM=(cfg['protected']['protected_common'],['prefix']);PH=(cfg['protected']['protected_phase'],['prefix'])
    area=np.inf;chartmin=1.;kernel=(0.,[]);saved={}
    for i,m in enumerate(models):
        y=m.read(c,keep=out is not None);tags=y.get('theta',np.broadcast_to(m.u,y['k'].shape))
        item=dict(layout=[len(m.t),len(m.u)])
        if isinstance(m,RealCollar):
            item.update(raw_hard_sample_max_radius=m.raw_sample_radius,
                        actual_hard_sample_clipped=m.actual_sampled_clip_count)
        for name,fn in [('k',np.argmax),('flow',np.argmin),('Dminus',np.argmax)]:
            a,j=np.unravel_index(fn(y[name]),y[name].shape)
            v=float(y[name][a,j]);where=[i,float(m.t[a]),float(m.u[j]),float(tags[a,j])]
            item[name]=[v,where]
            if name=='k' and v>k[0]:k=(v,where)
            if name=='flow' and v<flow[0]:flow=(v,where)
            if name=='Dminus' and v>D[0]:D=(v,where)
        area=min(area,float(y['area'].min()))
        for j,t in enumerate(m.t):
            rows.setdefault(float(t),[]).append((y['e'][j],y['f'][j]*m.p[j],y['g'][j]*m.p[j]**2,tags[j]))
        if isinstance(m,Free):
            chartmin=min(chartmin,float(m.clock(c)[2].min()))
        if out is not None:
            X,T,U,TT,TU,UU=y['jets']
            normal=np.cross(U,T)/y['area'][...,None]
            # This norm is the exact pointwise best curvature after changing only
            # X_tt normally, with X, its first jet and X_tu, X_uu fixed.
            e=old.dot(T,T);f=old.dot(T,U);g=old.dot(U,U)
            Btu=old.dot(normal,TU);Buu=old.dot(normal,UU)
            col=np.sqrt((g*Btu**2-2*f*Btu*Buu+e*Buu**2)/(g*y['area']**2))
            item['actual_prior_peak_station_shapes']=[]
            for t0 in cfg['old_peak_stations']:
                for ir in np.flatnonzero(abs(m.t-t0)<1e-11):
                    item['actual_prior_peak_station_shapes'].append(dict(t=m.t[ir],max_k=y['k'][ir].max(),
                          best_after_only_normal_Xtt=col[ir].max(),min_flow=y['flow'][ir].min()))
            q,j=np.unravel_index(col.argmax(),col.shape)
            if col[q,j]>kernel[0]:kernel=(float(col[q,j]),[i,float(m.t[q]),float(tags[q,j])])
            item['file']=old.record(out/('refined-cap-position-'+str(i)+'.npz'),t=m.t,source_u=m.u,
                    material_theta=tags,p=m.p,**dict(zip(hard.FIELDS,y['jets'],strict=True)),
                    best_curvature_by_only_normal_Xtt=col,pole=[0.,0.,b.disk.height],
                    pole_cartesian_stretches=[1.,1.],pole_shape=pole_k)
        parts.append(item)
    clocks=[];peaks=[]
    for t,group in sorted(rows.items()):
        e,f,g,u=[np.concatenate(a) for a in zip(*group,strict=True)]
        scale=float(np.sqrt(g.mean()));f=f/scale;g=g/scale**2
        err,a,v=old.common_ring(e,f,g);phase,j,l=old.ordered(e,f,g)
        if err>CM[0]:CM=(err,[t])
        if phase>PH[0]:PH=(phase,[t,float(u[j]),float(u[l])])
        clocks.append([t,a,v*scale**2])
        if out is not None and any(abs(t-w)<1e-11 for w in cfg['old_peak_stations']):
            peaks.append(dict(t=t,common=err,phase=phase,phase_angles=[u[j],u[l]]))
    if out is not None:
        saved=dict(clocks=old.record(out/'common-clock.npz',rows=clocks),best_curvature_by_only_normal_Xtt=kernel,
                   actual_prior_peak_station_metrics=peaks)
    return dict(common=CM[0],common_at=CM[1],phase=PH[0],phase_at=PH[1],k=k[0],k_at=k[1],
       focal=hard.R*k[0]-1,free_flow=flow[0],flow_at=flow[1],D_sample_lower=D[0],D_at=D[1],
       min_area=area,min_angular_jacobian=chartmin,layouts=parts,**saved)


class RealCollar:
    def __init__(self,b):
        self.b=b;disk=b.disk;self.rotation=0
        # Include the whole disk, the complete hard external collar and all old
        # knots in it. Any free bridge beyond this end is measured by the other layouts.
        stop=hard.END-b.rim
        q=disk.arc[disk.arc<stop-1e-12];q=np.unique(np.r_[q,stop])
        s=np.unique(np.r_[q,(q[1:]+q[:-1])/2])[1:]
        self.t=hard.END-s;self.u=2*np.pi*np.arange(512)/512;self.p=s
        yy,self.raw_sample_radius,self.actual_sampled_clip_count=disk.evaluate(self.t,self.u,hard.END)
        self.fixed=hard.tensors(yy,s,True)
    def read(self,c,keep=False):return self.fixed


def independent(d1,d2,oldDisk):
    # Common original physical coordinates, independent of the output knot grids.
    out=[]
    for tag,s in [('original-disk',np.linspace(0,d2.rim,123)),
                  ('new-natural-collar',d2.rim+np.linspace(0,.21,81))]:
        u=2*np.pi*(np.arange(256)+.237)/256
        surveys=[d.evaluate(hard.END-s,u,hard.END,clip=False)[0] for d in (d1,d2)]
        diff=lambda a,b:[float(np.linalg.norm(i-j,axis=-1).max()) for i,j in zip(a,b,strict=True)]
        row=dict(tag=tag,same_original_coordinate_six_difference=diff(*surveys))
        keep=s>1e-9
        y=hard.tensors([j[keep] for j in surveys[1]],s[keep],False)
        row['common']=max(old.common_ring(a,f,g)[0] for a,f,g in zip(y['e'],y['f'],y['g'],strict=True))
        row['phase']=max(old.ordered(a,f,g)[0] for a,f,g in zip(y['e'],y['f'],y['g'],strict=True))
        row['kmax']=y['k'].max();row['flow_min']=y['flow'].min()
        row['raw_radius']=float(np.linalg.norm(surveys[1][0],axis=-1).max())
        if tag=='original-disk':
            prior=oldDisk.eval(hard.END-s,u,hard.END,1.)
            row['new_minus_old_finite_six']=diff(surveys[1],prior)
        out.append(row)
    return out


def run(args,cfg,doc,save):
    check=lambda ref:old.checked(args.input,ref)
    parent=cfg['parent'];pr=json.loads(check(parent['summary']).read_bytes())
    with np.load(check(parent['state']),allow_pickle=False) as zz:
        if (pr['winner']!=parent['state'] or not np.any(zz['controls']!=0)
            or int(zz['rotation'])!=0 or not np.isclose(float(zz['blend_start']),1.105)):
            raise ValueError('Actual three accepted bridge steps not restored')
    raw=[]
    for ref in parent['maps']:
        with np.load(check(ref),allow_pickle=False) as z:
            r={k:z[k] for k in z.files}
            r['source_u']=r['u'];r['material_theta']=np.broadcast_to(r['u'],(len(r['t']),len(r['u'])))
            raw.append(r)
    pin=cfg['disk'];path=check(pin);L=float(Fraction(cfg['D_upper_exact'])/2)
    if Fraction.from_float(L)!=Fraction(cfg['D_upper_exact'])/2:raise ValueError('Different exact origin ball')
    disks=[]
    from r938_restore_the_positive_nonrotational_polar_disk_as_one_bounded_Cartesian_donor import ShallowDisk
    prior=ShallowDisk(path,pin['sha256'],cfg['P'],cfg['height'])
    for j,level in enumerate(cfg['levels']):
        d=refined.RefinedDisk(path,pin['sha256'],cfg['P'],cfg['height'],L,*level,clip_start=cfg['clip_start'])
        disks.append(d)
        jj=int(np.argmin(abs(d.arc-d.rim)))
        if abs(d.arc[jj]-d.rim)>3e-14:raise ValueError('Missing physical rim in refined expansion')
        # On the unchanged pole-to-original-rim portion get a genuine rational
        # continuous origin bound for the physical Hermite Fourier map before clipping.
        oldarc,oldco=d.arc,d.co;oldbound=d.boundary
        cumulative=Fraction(0);hard_bounds=[];first=0
        try:
            for extent,_ in sorted(cfg['physical_hard_extents_and_blend_widths']):
                stop=d.rim+extent
                # The complete last polynomial span encloses the requested cut.
                last=int(np.searchsorted(oldarc,stop,side='left'))
                if last>=len(oldarc):raise ValueError('Hard collar exceeds the available refined meridian')
                if last>first:
                    d.arc=oldarc[first:last+1];d.co=oldco[first:last+1];d.boundary=d.co[-1]
                    portion=Fraction(d.origin_bound()['positive_disk_bound'])
                    cumulative=max(cumulative,portion)
                hard_bounds.append(dict(extent=extent,covered_through_arc=float(oldarc[last]),
                      upper_radius=str(cumulative),clip_threshold=d.clip_start,
                      proves_entire_hard_disk_unclipped=cumulative<=Fraction.from_float(d.clip_start)))
                first=last
        finally:d.arc,d.co,d.boundary=oldarc,oldco,oldbound
        bound=hard_bounds[0]['upper_radius']
        if Fraction(bound)>Fraction.from_float(d.clip_start):raise ValueError('Refined original donor might be clipped')
        doc['refinements'].append(dict(input=level,series=d.reconstruction,frame=d.frame_checks,
              true_GW=d.native_audit(),rigorous_finite_disk_radius_bound=bound,
              hard_extent_rational_bounds=hard_bounds,
              state=old.record(args.out/f'refined-registered-disk-{j}.npz',arc=d.arc,q=d.q,w=d.w,series=d.series,
                  coefficients=d.co,rim=d.rim,c=d.c,W=d.w0,P=d.P,height=d.height,polar=d.polar_curvatures,
                  ext_linear=d.extension_linear,ext_width=d.extension_width,clip_start=d.clip_start,clip_limit=L)))
        save()
    disk=disks[-1]
    doc['independent']=independent(*disks,prior);save()
    def make(b,start,full):
        ans=[]
        for j,r in enumerate(raw):
            if full:ids=ang=slice(None)
            elif j==0:
                ids=np.unique(np.r_[np.arange(0,len(r['t']),cfg['train_stride']),
                                   np.argsort(abs(r['t']-b.rim))[:3]])
                ang=slice(None,None,2)
            elif j==2:
                ids=np.arange(cfg['train_offset'],len(r['t']),cfg['train_fine_stride']);ang=slice(None,None,6)
            elif j==3:ids=slice(None);ang=slice(None,None,8)
            else:continue
            ans.append(Free(b,r,ids,ang,start))
        return ans
    chosen=None;best=None;coef=None
    for interval in cfg['physical_hard_extents_and_blend_widths']:
        extent,width=interval;b=Coordinates(cfg,disk,extent);start=b.rim-width
        work=make(b,start,False);held=make(b,start,True);polar=RealCollar(b);held.append(polar)
        zero=np.zeros(b.n)
        designs=[m.clock_calibration() for m in work]
        AA=vstack([x[0] for x in designs]+[.01*eye(b.nc,format='csr')],format='csr')
        bb=np.r_[np.concatenate([x[1] for x in designs]),np.zeros(b.nc)]
        ang=lsq_linear(AA,bb,bounds=(-b.clock_limit,b.clock_limit),tol=1e-9,max_iter=100)
        for tag,v in [('identity-material',zero),('arc-and-shear-material',np.r_[np.zeros(b.space),ang.x])]:
            ident=old.record(args.out/f'collar-{extent}-{tag}.npz',controls=v,knots=b.knots,extent=extent,start=start)
            row=dict(extent=extent,width=width,tag=tag,state=ident,calibration_cost=ang.cost)
            doc['new_classes'].append(row);save()
            try:
                value=joined(held,v,cfg);row['metrics']=value
                if best is None or hard.rank(value)<hard.rank(best):
                    best=value;chosen=interval;coef=v.copy()
            except (ValueError,FloatingPointError,np.linalg.LinAlgError) as exc:row['error']=repr(exc)
            save()
        del held,work,polar
    if best is None:raise ValueError('No regular retained full-collar candidate')
    extent,width=chosen;b=Coordinates(cfg,disk,extent);start=b.rim-width
    work=make(b,start,False);held=[*make(b,start,True),RealCollar(b)]
    doc.update(selected_initial_class=chosen,parameters=b.n,uniform_ball_parameter_bound=b.eta,
               uniform_material_orientation_lower=1.-len(b.freq)*b.clock_limit)
    save()
    for stage,nfev in enumerate(cfg['evaluations']):
        base=coef.copy();target=[hard.residual(m,base) for m in work];weights=[];mats=[]
        for m,v in zip(work,target,strict=True):
            cells=len(m.u);w=np.ones(v.shape);w[:,:-4]/=np.sqrt(cells)
            w*=(1+np.minimum(abs(v),4.))**cfg['exponents'][stage]/np.sqrt(len(m.t))
            weights.append(w)
            active=np.any(abs(m.radial)>0,axis=0)
            cols=np.c_[np.repeat(active,b.nm,axis=1),np.repeat(active,len(b.freq),axis=1)]
            mats.append(csr_matrix(np.repeat(cols,v.shape[1],axis=0)))
        mask=vstack(mats+[eye(b.n,format='csr')],format='csr')
        def fun(z):
            return np.r_[np.concatenate([(hard.residual(m,z)*w).ravel() for m,w in zip(work,weights,strict=True)]),
                         cfg['regularization']*(z-base)]
        opt=least_squares(fun,base,bounds=(-b.bound_all,b.bound_all),jac_sparsity=mask,
                    tr_solver='lsmr',max_nfev=nfev,x_scale=.01,gtol=1e-7,ftol=1e-7,xtol=1e-7)
        plan=old.record(args.out/f'new-collar-plan-{stage}.npz',parent=base,proposal=opt.x,knots=b.knots)
        doc['stages'].append(dict(stage=stage,plan=plan,nfev=opt.nfev,cost=opt.cost,optimality=opt.optimality,
                                  status=opt.status,message=opt.message));save()
        for alpha in (1.,.5,.25):
            z=base+alpha*(opt.x-base)
            state=old.record(args.out/f'new-collar-trial-{stage}-{alpha}.npz',controls=z)
            row=dict(alpha=alpha,stage=stage,state=state);doc['trials'].append(row);save()
            try:
                value=joined(held,z,cfg);row['metrics']=value
                if hard.rank(value)<hard.rank(best)-1e-9:
                    best=value;coef=z.copy();doc['selected_trial']=state
            except (ValueError,np.linalg.LinAlgError,FloatingPointError) as exc:row['error']=repr(exc)
            save()
    doc['state']=old.record(args.out/'new-true-exterior-hard-bridge.npz',controls=coef,extent=extent,
                 blend_width=width,knots=b.knots,label_freq=b.freq,parent_SHA=parent['state']['sha256'],
                 disk_SHA=pin['sha256'],P=disk.P,height=disk.height)
    doc['final']=joined(held,coef,cfg,args.out);doc['status']='complete';save()


def main():
    ap=argparse.ArgumentParser()
    for key in ('input','out','config'):ap.add_argument('--'+key,type=Path,required=True)
    args=ap.parse_args();args.out.mkdir(exist_ok=True,parents=True)
    cfg=json.loads(args.config.read_bytes());tic=time.perf_counter_ns()
    doc=dict(status='entered',refinements=[],new_classes=[],stages=[],trials=[],old_shoots=0,old_bridge_fits=0,
       scope='A fixed analytic pole IVP with W and normalized c interpreted as the stored dyadics at fixed scale. '
             'Agreement with the ideal prescribed slope and tau is measured independently. The original three accepted '
             'bridge changes are imported. New external CMC meridians and two higher-order frame/position refinements '
             'are new science. Common metric/phase, curvature and whole-flow tests are sampled; the diameter bound is continuous.')
    def save():
        doc['contained_ns']=time.perf_counter_ns()-tic
        tmp=args.out/'summary.tmp';tmp.write_text(json.dumps(doc,default=old.serial,allow_nan=False)+'\n')
        tmp.replace(args.out/'summary.json')
    try:run(args,cfg,doc,save)
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
