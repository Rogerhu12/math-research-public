"""Select an independent positive radial length on a saved complete image, with new tilted hard-rim tests."""
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from r938_test_new_tilted_geodesics_of_the_saved_full_shoulder_and_complete_smaller_core import (
    SavedPolarClock, ClockRead, Core, norm, plain, verify, orthogonal_frame, endpoint_projection, TAU)

class LapseClock(SavedPolarClock):
    def __init__(self,row,state,cfg):
        super().__init__(row)
        if not np.array_equal(state['base_abc'],np.array([self.a,self.b,self.cut])):
            raise ValueError('Saved original profile changed')
        if not np.array_equal(state['base_co'],self.co):raise ValueError('Saved endpoint correction changed')
        qt=state['clock_knots'];self.qs=BSpline(qt,np.eye(len(qt)-4),3)
        self.qcontrol=state['clock_control'].copy()
        if len(self.qcontrol)!=self.qs.c.shape[1]-6:raise ValueError('Wrong saved clock size')
        ht=np.r_[[self.cut]*4,self.cut+(1-self.cut)*np.asarray(cfg['lapse_interior_knots']),[1.]*4]
        self.hs=BSpline(ht,np.eye(len(ht)-4),3);self.n=self.hs.c.shape[1]-6
        self.control=np.zeros(self.n);self.bound=cfg['lapse_squared_coefficient_bound']
        if not 0<self.bound<1:raise ValueError('Invalid positive speed box')
        self.knots=np.unique(np.sqrt(np.r_[qt,ht]))
    def basis(self,x,j=0,which='h'):
        x=np.asarray(x);sp=self.hs if which=='h' else self.qs
        z=sp(np.clip(x,self.cut,1.),nu=j)[...,3:-3]
        return np.where(((x>self.cut)&(x<1.))[...,None],z,0.)
    def jet(self,x):
        return tuple(v+self.basis(x,j,'q')@self.qcontrol for j,v in enumerate(super().jet(x)))
    def hjet(self,x):
        return (1+self.basis(x)@self.control,self.basis(x,1)@self.control,self.basis(x,2)@self.control)
    def lapse(self,r):
        h=self.hjet(np.asarray(r)**2)[0]
        if np.any(h<=0):raise ValueError('Nonpositive squared radial length')
        return np.sqrt(h)
    def geometry(self,r):
        r=np.asarray(r);x=r*r;q,d,dd=self.jet(x);h,hx,_=self.hjet(x)
        v=1-2*x*d/q;K=4*(q*(d+x*dd)-x*d*d)
        return r/q,v/np.sqrt(h),(K+q*q*v*hx/h)/h
    def intrinsic(self,B):
        r=np.unique(np.clip(np.r_[np.linspace(0,1,2049),self.knots,
            self.knots-1e-7,self.knots+1e-7],0.,1.))
        K=self.geometry(r)[2];i=int(np.argmax(abs(K)))
        return dict(maximum_sampled_absolute_K=float(abs(K[i])),radius=float(r[i]),
            B=B,passes=bool(abs(K[i])<B*B),
            positive_h_lower=float(1-np.max(abs(self.control),initial=0.)),
            zero_two_jets_at_both_ends=True)

class LapseRay(ClockRead):
    def data(self,c):
        mu=np.sqrt(1-(c/self.p)**2);d=self.g.lapse(self.r)
        return (float(np.sum(self.w*d*c*self.q/(self.r*self.r*mu))),
                float(np.sum(self.w*d/(self.q*mu))))

def arrays(path):
    with np.load(path,allow_pickle=False) as f:return {k:f[k].copy() for k in f.files}

def radial_intervals(G,eps):
    E,F,A=G[...,0,0],G[...,0,1],G[...,1,1]
    down=A-(1-eps);up=1+eps-A
    if np.min(down)<=0 or np.min(up)<=0:return None
    lower=np.max((E+F*F/up)/(1+eps),axis=1)
    upper=np.min((E-F*F/down)/(1-eps),axis=1)
    return lower,upper

def gram_read(g,held):
    result=[]
    for d in held:
        h=g.hjet(d['r']**2)[0];M=d['gram'].copy()
        M[...,0,0]/=h[:,None]
        M[...,0,1]/=np.sqrt(h)[:,None];M[...,1,0]=M[...,0,1]
        error=np.max(abs(np.linalg.eigvalsh(M)-1),axis=-1)
        i,j=np.unravel_index(np.argmax(error),error.shape)
        result.append(dict(error=float(error[i,j]),r=float(d['r'][i]),u=float(d['u'][j]),
            angular_error_floor=float(np.max(abs(d['gram'][...,1,1]-1)))))
    return dict(maximum=max(d['error'] for d in result),independent=result)

def fit_lapse(g,held,cfg):
    before=gram_read(g,held)['maximum']
    lower=max(float(np.max(abs(d['gram'][...,1,1]-1))) for d in held)+1e-11
    upper=before+1e-10;proposal=g.control.copy();programs=[]
    if upper>=1:return proposal,dict(before=before,unsupported_error_at_least_one=True)
    mats=[g.basis(d['r']**2) for d in held]
    A=np.vstack(mats)
    for j in range(cfg['lapse_bisections']):
        eps=(lower+upper)/2;bounds=[radial_intervals(d['gram'],eps) for d in held]
        if any(v is None for v in bounds):
            lower=eps;programs.append(dict(error=eps,feasible=False,angular_side_failed=True));continue
        lo=np.concatenate([v[0] for v in bounds]);hi=np.concatenate([v[1] for v in bounds])
        lp=linprog(np.zeros(g.n),A_ub=np.r_[A,-A],b_ub=np.r_[hi-1,1-lo],
            bounds=[(-g.bound,g.bound)]*g.n,method='highs')
        programs.append(dict(error=eps,feasible=bool(lp.success),status=lp.message))
        if lp.success:upper=eps;proposal=lp.x.copy()
        else:lower=eps
    return proposal,dict(before=before,finite_best_bracket=[lower,upper],programs=programs,
        scope='For each finite radial row the two 2x2 Loewner inequalities are eliminated into one exact interval for h=lambda squared. Their intersection over every saved angular label is imposed by a shared clamped spline. This changes only the target, not the world image.')

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());rim,prior,current,out=map(Path,sys.argv[2:6])
    out.mkdir(exist_ok=True);started=time.perf_counter_ns()
    doc=dict(status='entered',new_targets=[],old_pose_tests=0,old_shape_steps=0,old_shape_trials=0,
        old_shoulder_developments=0,old_original_clock_diagonals=0)
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-started
        f=out/'summary.tmp';f.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');f.replace(out/'summary.json')
    save()
    try:
        for folder,key in ((rim,'shoulder_rim'),(prior,'paid_core_summary'),(current,'current_state')):
            verify(folder/cfg[key]['name'],cfg[key])
        for row in cfg['held_files']:verify(current/row['name'],row)
        parent=json.loads((prior/cfg['paid_core_summary']['name']).read_bytes())
        row=parent['new_metric_windows'][cfg['take_profile']]
        seeds=[x for x in parent['new_world_seeds'] if x['pose']['profile']==cfg['take_profile'] and x['actual']['valid']]
        seed=min(seeds,key=lambda x:x['actual']['score']);pose=seed['pose']
        state=arrays(current/cfg['current_state']['name']);g=LapseClock(row,state,cfg)
        held=[arrays(current/x['name']) for x in cfg['held_files']]
        donor=arrays(rim/cfg['shoulder_rim']['name']);u=donor['material_u'];left=donor['full_shoulder_nine']
        if left.shape!=(3,3,512,3) or len(u)!=512:raise ValueError('Wrong registered hard shoulder')
        r0=np.sqrt(g.cut);p0=float(g.geometry(np.array([1.]))[0][0]);p1=float(g.geometry(np.array([r0]))[0][0])
        T0,e0,pr0=orthogonal_frame(left[1,0],left[0,1]/p0)
        core=Core(g,pose['H'],pose['h'],pose['psi'],pose['twist']);ports={}
        for off in cfg['offsets']:
            Z=core.physical(np.array([r0]),np.mod(u+TAU*off/512,TAU))[:,0]
            T,e,pr=orthogonal_frame(Z[1],Z[2]/p1);ports[off]=(Z[0]-left[0,0],T,e,pr)
        ray=LapseRay(g,cfg['clock_quadrature'])
        def target(control,label):
            g.control=np.asarray(control,dtype=float).copy()
            met=gram_read(g,held);intr=g.intrinsic(1/cfg['design_tube_radius'])
            rec=dict(label=label,control=g.control.copy(),gram=met,intrinsic=intr,diagonals=[])
            for off in cfg['offsets']:
                cr=ray.solve(TAU*off/512);item=dict(offset=off,clock=cr);rec['diagonals'].append(item)
                if not cr['available']:continue
                c,L=cr['c'],cr['length'];D,Ts1,e1,pr1=ports[off]
                A=np.sqrt(1-(c/p0)**2)*T0+(c/p0)*e0
                B=np.sqrt(1-(c/p1)**2)*Ts1+(c/p1)*e1
                item['budget']=endpoint_projection(D,A,B,L,1/cfg['design_tube_radius'],u,cfg['support_iterations'])
            gaps=[v['budget']['winner']['excess'] for v in rec['diagonals'] if 'budget' in v]
            rec['maximum_finite_diagonal_excess']=max(gaps,default=1e9)
            rec['all_requested_through_rays']=len(gaps)==len(cfg['offsets'])
            rec['finite_admission']=bool(intr['passes'] and rec['all_requested_through_rays']
                and rec['maximum_finite_diagonal_excess']<cfg['diagonal_tolerance'])
            rec['meridian_length']=ray.data(0.)[1]
            doc['new_targets'].append(rec);save();return rec
        initial=target(np.zeros(g.n),'first_diagonals_on_the_new_saved_q')
        best=initial if initial['finite_admission'] else None
        proposal,doc['new_radial_interval_fit']=fit_lapse(g,held,cfg)
        seen={tuple(np.zeros(g.n))}
        controls=[(float(a)*proposal,'interval-proposal@'+str(a)) for a in cfg['lapse_fractions']]
        controls.extend([(np.full(g.n,float(a)),'positive-length@'+str(a)) for a in cfg['positive_h_additions']])
        for z,label in controls:
            if tuple(z) in seen:continue
            seen.add(tuple(z));rec=target(z,label)
            if rec['finite_admission'] and (best is None or rec['gram']['maximum']<best['gram']['maximum']):
                best=rec
        doc.update(selected_target=best,incoming_world_unchanged=True,original_boundary_projection=pr0,
            fixed_core_pose=pose,new_h_unknowns=g.n,
            old_shape_curvature_and_balls_scope='The current complete X and all physical normals, curvatures and ordered balls are unchanged. Existing world measurements are inherited as those of that identical image; no pure target change is a physical improvement.')
        if best is not None:
            g.control=np.asarray(best['control']);path=out/'selected-independent-radial-length-and-full-position.npz'
            np.savez_compressed(path,**state,lapse_knots=g.hs.t,lapse_control=g.control)
            with path.open('rb') as f:
                import hashlib
                doc['selected_state']=dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())
            # A distinct quadrature order checks only the selected target. No old original-q path is repeated.
            check=LapseRay(g,cfg['held_clock_quadrature'])
            doc['selected_independent_clocks']=[dict(offset=k,clock=check.solve(TAU*k/512)) for k in cfg['offsets']]
            doc['status']='new_radial_length_selected_on_the_same_complete_image'
        else:doc['status']='no_new_radial_length_passed_the_tested_finite_end_budgets'
        doc['scope']='Search of genuinely different rotational metrics. The finite 2x2 inequalities, K probe and new directional geodesic comparisons are preliminary tests; no continuous global tube, complete isometry or all-geodesic feasibility follows. The selected target must be held fixed in any later refinement. A later spatial program changes the retained X explicitly.'
    finally:
        save()
        print('SMALL_CORE_LAPSE_RESULT',json.dumps(plain({k:v for k,v in doc.items() if k!='new_targets'}),allow_nan=False),flush=True)
        for row in doc['new_targets']:
            print('SMALL_CORE_LAPSE_TARGET',json.dumps(plain(row),allow_nan=False),flush=True)

if __name__=='__main__':main()
