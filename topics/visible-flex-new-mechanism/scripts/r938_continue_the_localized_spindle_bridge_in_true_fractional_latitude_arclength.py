"""Search from the measured localized donor, restoring the paid direction and changing the complete latitude chart."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np

import r938_fit_the_single_closed_spindle_bridge_with_whole_ring_tangent_norms_and_ordered_normal_balls as prev
import r938_register_the_localized_spindle_bridge_by_complete_latitude_arclength_without_third_surface_derivatives as charts
import r938_separate_registered_rolling_and_whole_ring_metric_cones_through_the_last_new_trial as cones

fit=prev.fit
seed=prev.seed


def inspect_actual(S,W,height,o,uniform=False):
    r=o['r'];d=cones.inspect(S,W,r) if not uniform else fit.inspection(W,np.full(W.shape[2],1/W.shape[2]),r)
    D=d['g'];A=d['A'][:,None];G=d['G'][:,None];de=abs(D[...,0,0]/A-1);dg=abs(D[...,1,1]/G-1)
    shear=abs(D[...,0,1])/np.sqrt(A*G);er=np.max(abs(d['ev']-1),axis=-1);k=np.max(abs(d['k']),axis=-1)
    cloud=fit.physical_cloud(S,W,height);_,ball=fit.ball_read(cloud,r,o['pair_rows'])
    cap=S.pieces[1].copy();cap[0,...,2]+=height;H=height+S.base_pole
    # For nonuniform v(u), two mirrored physical sampled points give a real lower bound independent of their parameter labels.
    Dmin=max(2*H,prev.true_diam_lower(W),prev.true_diam_lower(S.pieces[0]),prev.true_diam_lower(cap))
    rad=float(np.max(np.linalg.norm(cloud['X'],axis=1)));kp=max(float(np.max(k)),S.donor_k)
    def site(V,low=False):
        i,j=np.unravel_index(np.argmin(V) if low else np.argmax(V),V.shape)
        u=S.u[j] if uniform else S.q[0,i,j]
        return dict(value=float(V[i,j]),material_u=float(u),t=float(S.t[i]*S.L),radial_fraction=float(S.t[i]))
    report=dict(gram=site(er),radial=site(de),mixed=site(shear),angular=site(dg),height=float(H),ball_radius=rad,
        curvature=site(k),total_curve=float(kp),support=site(d['support'],True),minimum_area=site(d['area'],True),
        true_diameter_lower=float(Dmin),necessary_kD=float(Dmin*kp),signed_normal_balls=ball,number_of_points=len(cloud['X']))
    report['debts']=[float(er.max()),max(0.,r*kp-1),*(max(0.,-z['margin']/r) for z in ball),
                     max(0.,rad/o['ball']-1),max(0.,-float(d['support'].min())/r)]
    if not np.isfinite(report['debts']).all():raise ArithmeticError('Nonfinite nonlinear physical assessment')
    return report,d


def better(before,after):
    A=np.max([g['debts'] for g in before],axis=0);B=np.max([g['debts'] for g in after],axis=0)
    if np.any(B>A+2e-8*(1+A)):return None
    if max(w['necessary_kD'] for w in after)>max(w['necessary_kD'] for w in before)+1e-7:return None
    w=(A-B)/(1+A);return float(sum(w)) if max(w)>1e-7 else None


def one_space(wa,cap,donor,shoulder,params,opt,spec,linear):
    return prev.selection_grids(wa,donor.cf,cap,donor,shoulder,params,opt,[spec],'localized',linear)[0]


def read_grid(space,x,opt):
    return inspect_actual(space,space.state(x),x[-1],opt)[0]


def inverse_hold(donor,cap,shoulder,basis,clock,amount,controls,spec,op):
    x,u=prev.gridspec(spec);L=donor.L;v,Q=clock.inverse(L*x,u,amount);rows=[]
    maxseam=0
    for i,xi in enumerate(x):
        flow=fit.forms.Tensor(np.array([xi]),v[i],L,basis['radial'],basis['angular'],basis['bumps'])
        nr=flow.R[0].shape[1];nm=flow.U[0][0].shape[1]
        W,Z=donor.read(np.array([0.,xi,1.]),v[i],'localized')
        w=W[:,1]+controls[-1]*Z[:,1]+flow.state(controls[:-1].reshape(3,nr,nm))[:,0]
        now=charts.compose(w[:,None],Q[:,i:i+1])[:,0]
        if i in (0,len(x)-1):maxseam=max(maxseam,float(np.max(abs(now-w))))
        rows.append(now)
    W=np.stack(rows,axis=1)
    for k in (0,-1):
        if np.max(abs(v[k]-u))>2e-11:raise ArithmeticError('End labels changed')
    if maxseam>1e-8:raise ArithmeticError('End physical jets changed')
    class Surface:pass
    S=Surface();S.base_pole=donor.H;S.pieces=(shoulder,prev.disk_field(cap,u,donor.H,36));S.t=x;S.L=L;S.u=u
    S.donor_k=max(seed.geom.measures(a,op['r'])['curvature_peak'] for a in S.pieces)
    S.donor_k=max(S.donor_k,cap.h/cap.S,1/(cap.h*cap.S))
    report,d=inspect_actual(S,W,controls[-1],op,True)
    report.update(recovered_same_u=float(np.max(abs(Q[0]-u))),preserved_six_seams=maxseam)
    return report,dict(physical_t=L*x,material_u=u,old_position_parameter_v=v,clock_six_at_v=Q,world_six=W,
            true_eigenvalues=d['ev'],true_principal_curvatures=d['k'],spatial_horizontal_support=d['support'],
            mean_A=d['A'],mean_G=d['G'])


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','parent','out'):ap.add_argument('--'+k,required=True,type=Path)
    args=ap.parse_args();c=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns();doc=dict(status='entered',branch_seeds=[],steps=[],independent=[],
        old_LPs_repeated=0,old_steps_repeated=0,shoulder_or_disk_pde=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp'
        p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        files=[]
        for a in c['files']:
            p=args.parent/a['name']
            with p.open('rb') as h:assert p.stat().st_size==a['bytes'] and hashlib.file_digest(h,'sha256').hexdigest()==a['sha256']
            files.append(p)
        with np.load(files[0],allow_pickle=False) as a:
            cf=a['shoulder_primary_coefficients'][-1];shoulder=a['six_at_labels'].transpose(1,0,2,3)
        with np.load(files[1],allow_pickle=False) as a:
            paid=a['controls'].copy();paid_cfg=json.loads(str(a['configuration']))
            if str(a['donor_kind'])!='original' or float(a['base_height'])!=1.22 or float(a['length'])!=1.5:
                raise ValueError('Wrong original returned spatial correction')
        paid_report=json.loads(files[2].read_bytes());localized=[w for w in paid_report['seeds']
            if w['kind']=='localized' and w['H']==1.22 and w['L']==1.5]
        if len(localized)!=1 or c['basis']!=paid_cfg['basis'] or paid_report['accepted_changes']!=1:
            raise ValueError('Expected one previously accepted physical step and the previously screened localized chart')
        doc['paid_localized_seed']=localized[0];doc['old_selected_held']=paid_report['independent'];save()
        d=c['design'];op=c['options'];b=c['basis'];wa=prev.relief.Waist(d,112)
        cap=seed.geom.polar.design.Spindle(d['cap_scale'],d['cap_rim'],d['spindle_h'])
        donor=seed.Donor(wa,cf,cap,1.22,1.5);sh=shoulder[:,:,::op['shoulder_cloud_stride']]
        specs=c['grids'];raw=[one_space(wa,cap,donor,sh,b,op,s,True) for s in specs]
        def makeclock(x):
            q=c['clock'];xx=np.unique(np.r_[np.linspace(0,1,q['stations']),q['extra']])
            uu=np.arange(q['angles'])*2*np.pi/q['angles']
            W,Z=donor.read(xx,uu,'localized');bb=fit.forms.Tensor(xx,uu,donor.L,b['radial'],b['angular'],b['bumps'])
            shape=(3,bb.R[0].shape[1],bb.U[0][0].shape[1])
            W=W+Z*x[-1]+bb.state(x[:-1].reshape(shape))
            return charts.Clock.fit(donor.L*xx,W,donor.L,q['modes'],q['collar'],q['certificate_angles'],q['slope_floor'])
        best=None;merit=np.inf;zero=np.zeros_like(paid)
        # Pure re-registration leaves every Cartesian position and both signed normal-ball margins intact at all original v.
        for transfer in c['transfer_fractions']:
            x=transfer*paid;clock,proof=makeclock(x)
            for fraction in c['clock_fractions']:
                maps=[charts.RegisteredSpace(S,clock,fraction) for S in raw]
                reads=[read_grid(S,x,op) for S in maps]
                z=np.max([y['debts'] for y in reads],axis=0)
                score=float(z[0]+op['seed_curvature_weight']*z[1]+op['seed_pair_weight']*(z[2]+z[3])+3*(z[4]+z[5]))
                item=dict(transfer=transfer,clock_fraction=fraction,angular_positivity=proof,score=score,actual=reads)
                doc['branch_seeds'].append(item);save()
                if score<merit:merit=score;best=(x.copy(),clock,fraction,transfer,reads)
        x,clock,amount,transfer,current=best
        maps=[charts.RegisteredSpace(S,clock,amount) for S in raw]
        doc['selected']=dict(transfer=transfer,clock_fraction=amount,initial_actual=current)
        def fields():
            doc['restorable']=prev.archive(out/'one-localized-registered-bridge.npz',
                controls=x,source='localized',base_height=1.22,L=1.5,clock_physical_knots=clock.t,
                clock_nodal_coefficients_through_two_derivatives=clock.coeffs,
                clock_scale=clock.scale,clock_fraction=amount,transfer=transfer,basis=json.dumps(b,sort_keys=True),
                fixed_shoulder_sha=c['files'][0]['sha256'],config=args.config.read_bytes().decode())
        fields();save()
        for j,objective in enumerate(c['new_objectives']):
            log=dict(objective=objective,actual_trials=[],accepted=0.);doc['steps'].append(log);save()
            dx,rep=cones.direction(maps,x,op,objective);log['exchanges']=rep;save()
            if dx is None:continue
            log['direction']=prev.archive(out/f'new-localized-direction-{j}.npz',current=x,direction=dx);save()
            candidate=None;high=0.
            for f in op['fractions']:
                proposal=x+f*dx
                try:
                    views=[read_grid(S,proposal,op) for S in maps];rank=better(current,views)
                    log['actual_trials'].append(dict(scale=f,actual=views,pareto_gain=rank))
                    if rank is not None and rank>high:candidate=(proposal,views,f);high=rank
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:log['actual_trials'].append(dict(scale=f,error=repr(e)))
                save()
            if candidate is not None:x,current,log['accepted']=candidate;fields();save()
        for j,spec in enumerate(c['held']):
            result,data=inverse_hold(donor,cap,shoulder,b,clock,amount,x,spec,op)
            result['archive']=prev.archive(out/f'localized-independent-original-labels-{j}.npz',**data)
            doc['independent'].append(result);save()
        doc.update(status='complete',last_working_grids=current,
            scope='One finite localized 16k-fitted shoulder outlet, one exact analytic disk, one finite positive arclength chart and one changed physical bridge. All cone and extent checks are measured at the specified material or spatial samples. No full fixed metric was accepted by this program.');save()
    except Exception as err:
        doc.update(status='partial',exception=repr(err),traceback=traceback.format_exc());save();raise
if __name__=='__main__':main()
