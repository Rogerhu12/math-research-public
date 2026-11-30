"""Move both spatially stationary cap poses between candidate shells and read the true marked surface at every tested time."""
import argparse
import json
from fractions import Fraction
from math import isqrt
from pathlib import Path

import numpy as np

from r885_complete_named_scientific_operands import raw,sha,put,aid
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import Material
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_solve_the_cross_shoulder_splines_and_opposite_image import grid,merit,row_summary,solve_step,KINDS
from r935_read_the_complete_marked_waist_before_integrated_height_steps import receive
from r935_two_stationary_cap_poses_and_the_complete_marked_spatial_shell import Profiles,Pose,Mesh
from r935_actual_weak_rows_and_all_yaw_contacts_for_both_candidate_cap_placements import evaluate
from r935_metric_screw_rates_with_two_free_endpoint_integrals import Metric
from r935_follow_the_actual_marked_extrema_and_ball_partners import measured
from r935_common_material_witness_and_both_rolling_ball_center_sets import extent


GROUPS=KINDS+('laplace','tangent','weak','inner_diameter','witness')
FAIL=(ValueError,ArithmeticError,np.linalg.LinAlgError)


def compact(v):
    q=row_summary(v);best=q.pop('pi_separation')
    return dict(q,components=v['components'],locations=v['locations'],grip_over_D=v['grip_over_D'],
          grip_span=v['grip_span'],angular_gram_same_labels=v['angular_gram_same_labels'],stationary_six=v['stationary_cap_six_error'],
          all_yaw_squared_margin=v['all_yaw_contacts']['smallest_cross_squared_ball_clearance'],
          best_phase_separation=best,best_phase=v['peak']['macro'][1]['comparison_phase'],
          pi_separation=next(x.get('distance',0.) for x in v['complete_rotating_phase_comparison']['all_observed'] if x['beta']==np.pi))


def signed(Z,g,measure,step,per):
    v,rows=measure;locs=v['all_yaw_contacts']['both_ordered_normal_signs'];contact=rows[-per*4:]
    if len(contact)!=4*per or any(t!='ball' for t,_,_ in contact):raise ArithmeticError('incomplete cap optimizer branches')
    out=[]
    for seed in (3.,11.):
        ii=np.arange(1,len(Z.q)+1);d=np.cos(ii*np.sqrt(3.)+seed)+np.sin(ii*seed);d/=np.linalg.norm(d)
        terminal_rate=float(d[Z.basis.n:].sum())
        allowance=min(Z.lift_end-Z.limits[0],Z.limits[1]-Z.lift_end)
        if allowance<2.*step*abs(terminal_rate):
            # Keep the symmetric check in the true feasible tangent of an active placement wall.
            d[Z.basis.n:]-=terminal_rate/Z.basis.n;d/=np.linalg.norm(d)
            residual=float(d[Z.basis.n:].sum());d[-1]-=residual
        def feasible_trials():
            q=[Z.q+sg*step*d for sg in (1.,-1.)]
            for v in q:
                end=v[Z.basis.n:].sum()
                if end<Z.limits[0] or end>Z.limits[1]:
                    inside=np.clip(end,Z.limits[0],Z.limits[1])
                    v[-1]+=inside-end
                    v[-1]=np.nextafter(v[-1],np.inf if inside==Z.limits[0] else -np.inf)
            return [Pose(Z.parent,Z.basis,v,Z.limits) for v in q]
        sides=feasible_trials()
        errs=[];zero=Mesh(Z,g,0.);current,boundary,_=extent(zero,False)
        for phase in (0.,.94):
            C=zero if phase==0 else Mesh(Z,g,phase);a,b=(Mesh(e,g,phase) for e in sides)
            mark=(2*C.nr-1)*C.np;idx=np.unique(np.r_[np.linspace(0,len(C.Y)-1,75,dtype=int),mark,len(C.Y)-1,C.upper[::max(1,len(C.upper)//40)]])
            J=np.einsum('nkij,k->nij',C.columns(idx),d)
            fd=(a.Y[idx]-b.Y[idx])/(2*step)
            errs.append((abs(J-fd)/np.maximum(1,np.maximum(abs(fd),abs(J)))).max(axis=(0,2)).tolist())
            if phase==0.:clouds=(a,b)
        contact_errors=[];distinct_diameters=[extent(Q,False)[0] for Q in clouds]
        for k,h in enumerate(locs):
            i=h['moving_raw']['vertex'];j=h['static']['vertex'];vals=[]
            ang=h['beta'];rot=np.array([[np.cos(ang),np.sin(ang),0.],[-np.sin(ang),np.cos(ang),0.],[0.,0.,1.]])
            for C in clouds:
                tau=.1*np.linalg.norm(C.Y[boundary[0],0]-C.Y[boundary[1],0])
                a=C.Y[i,0].copy();b=C.Y[j,0].copy()
                if h['moving_has_normal']:a+=h['sign']*tau*C.normal[i]
                else:b+=h['sign']*tau*C.normal[j]
                dx=rot@a-b;vals.append(1-dx@dx/tau**2)
            fd=(vals[0]-vals[1])/(2*step);analytic=contact[k*per][2]@d
            contact_errors.append(float(abs(fd-analytic)/max(1,abs(fd),abs(analytic))))
        out.append(dict(seed=seed,all_six=errs,continuous_time_contacts=contact_errors,active_D=current,
                        actual_signed_diameters=distinct_diameters,peak=max(max(max(x) for x in errs),max(contact_errors))))
    return out


def loss(Z,values,hist,weights):
    result=[]
    for v in values:
        peaks=dict(v['peak'])
        for k in ('metric','curvature','ball'):
            val=max(r['followed'][k]['row'] for r in hist)
            if val>peaks[k][0]:peaks[k]=(val,None)
        tau=.1*v['D'];cross=-v['all_yaw_contacts']['smallest_cross_squared_ball_clearance']/tau**2
        if cross>peaks['ball'][0]:peaks['ball']=(cross,None)
        result.append(merit(dict(peak=peaks),weights,GROUPS))
    return result


def exact_rate_model(Z,gs,vals):
    XX=[];MM=[];YY=[]
    for g,v in zip(gs,vals,strict=True):
        angles=np.unique(np.mod(np.concatenate([g.p+b for b in v['phases']]),2*np.pi))
        y,p=np.meshgrid(g.y,angles,indexing='ij')
        Y=Z.orbit(y,p,0.)['six'];M=Z.base.reference(g.y)['M']
        XX.append(Y.reshape(-1,6,3));MM.append(np.broadcast_to(M[:,None],y.shape+(2,2)).reshape(-1,2,2))
        YY.append(y.ravel())
    return Metric(np.concatenate(XX),Z.basis,np.concatenate(MM),np.concatenate(YY))


def run(c,files,out):
    out.mkdir(parents=True,exist_ok=True);book=PublicRun(c['seconds'],c['cache_mb']);F=Material(book,c['panels'])
    original,budget,prior=receive(F,c,*files);B=Profiles(c['radial_windows']);limits=c['admissible_lift']
    S=Pose(original,B,np.zeros(B.count),limits)
    # Round the common floor down to a dyadic and require a positive hard chord throughout this admitted spatial interval.
    def uniform_floor():
        z=min(Fraction(47,40),Fraction.from_float(47/40))+Fraction.from_float(limits[0]);r=Fraction(3,4)
        if z<=r/4:raise ValueError('cap-height interval crosses monotonicity threshold of the hard-pair root')
        n=1<<60
        def lower_sqrt(x):
            return Fraction(isqrt((x.numerator*n*n)//x.denominator),n)
        bound=(-20*z+lower_sqrt(6400*z*z+6000*r*r))/300
        unconditional=lower_sqrt((2*r)**2+4*z*z)/10
        value=max(bound,unconditional,z/5);approx=float(value)
        if Fraction.from_float(approx)>value:approx=float(np.nextafter(approx,-np.inf))
        return approx,dict(smallest_Z=str(z),radial_coordinate=str(r),unconditional_tenth_chord=str(unconditional),
                           necessary_inward_center_floor=str(bound),source='two opposite actual flat-strip points and their inward balls')
    common,cap_budget=book.unit('conditional and unconditional diameter budgets from the two newly placed flat wings',
                        [F.tag(),limits],uniform_floor)
    screen=dict(c['extra_rows'],active_per_group=c['active_per_group'],common_radius_floor=common,
               diameter_upper=float(Fraction(budget['ten_over_rootK_upper'])))
    hist=[prior['held']['peak'],prior['source']['original_observations']['peak'],
          prior['source']['previous']['physical'],prior['source']['previous']['source']['previous_independent_peaks']]
    hist=list({sha(raw(x)):x for x in hist}.values())
    state=dict(material=F.tag(),upstream=prior['scene'],parent_waist_steps=prior['waist_accepts'],otherwise_same_physical_inputs=True,
              accepted=[],trials=[],levels=[],held=[],whole_qualification=False,continuous_isometry_or_geometry_certificate=False,
              allowed_cap_axial_move=limits,common_radius_floor=common,cap_diameter_budget=cap_budget)
    def save():
        state.update(q=S.q.tolist(),cap_angle=S.angle_end,cap_height_shift=S.lift_end,scene=sha(raw(S.tag())),
                     costs=dict(book.work),calls=dict(book.calls));put(out/'summary.json',state)
    def observe(Y,g,ph,jac=False,full=False):
        return book.unit('new stationary caps on one true closed retimed shell and its complete ordered physical partners',
                 [Y.tag(),g.id,list(ph),screen,jac,full],lambda:evaluate(Y,g,ph,dict(screen,physical_each_phase=full),jac))
    def histories(Y,jac=False):
        data=[book.unit('original actual body partner material positions after moving the stationary caps',
              [Y.tag(),h,jac],lambda:measured(Y,h,jac,mesh_type=Mesh)) for h in hist]
        return [v for v,r in data],[v for _,r in data for v in r]
    def check():
        gg=grid(F,c['holdout'],'independent two freely positioned stationary gripping disks');ph=np.pi*np.array(c['holdout_phases'])
        v,_=observe(S,gg,ph,full=True);h,_=histories(S);state['held'].append(dict(scene=sha(raw(S.tag())),actual=v,original_partner_labels=h))
        print('TRUE_TWO_CAP_INDEPENDENT_CLOSED_SHELL',len(state['accepted']),S.lift_end,S.angle_end,compact(v),flush=True);save();return gg
    limit=book.limit;book.limit-=c['terminal_reserve']
    try:
        check()
        for level,rule in enumerate(c['pose_levels']):
            gs=[grid(F,g,'cap poses '+str(level)) for g in rule['grids']];ph=np.pi*np.asarray(rule['phases'])
            for it in range(rule['rounds']):
                data=[observe(S,g,ph,True) for g in gs];vals=[v for v,r in data]
                h,hj=histories(S,True);rows=[k for v,r in data for k in r]+hj;baseline=loss(S,vals,h,c['merit'])
                corroboration=book.unit('two signed full shell checks including the fixed caps and their normal derivatives',
                     [S.tag(),gs[0].id,c['signed_step'],c['active_per_group']],lambda:signed(S,gs[0],data[0],c['signed_step'],c['active_per_group']))
                e=max(v['peak'] for v in corroboration);rec=dict(level=level,it=it,center=[compact(v) for v in vals],
                     signed=corroboration,model=[]);state['levels'].append(rec);save()
                if e>c['signed_tolerance']:rec['unverified_direction']=e;break
                m=book.unit('finite free endpoint rate model on both original grids and all actual observed phase angles',
                         [S.tag(),[g.id for g in gs],[v['phases'] for v in vals]],lambda:exact_rate_model(S,gs,vals))
                z=np.zeros(B.count);_,report=m.residual(z);models=[]
                if not level and not it:
                    for lift,angle in rule['explicit_end_poses']:
                        d=z.copy();d[B.n]=lift;d[0]=angle;models.append(('explicit complete cap placement',d))
                scalar_ratings={}
                for i in range(B.n):
                    for k in (i,B.n+i):
                        direction=np.zeros(B.count);direction[k]=1.
                        span=([-rule['one_rate_trust'],rule['one_rate_trust']] if k<B.n else
                              [max(-rule['one_rate_trust'],limits[0]-S.lift_end),min(rule['one_rate_trust'],limits[1]-S.lift_end)])
                        d,report1=book.unit('actual one-variable finite screw metric over both quadratic lower branches',
                            [S.tag(),level,it,k,span],lambda:m.best_along(direction,span))
                        rec['model'].append(dict(single_rate=k,report=report1))
                        if np.any(d):
                            name='single complete stationary-end profile '+str(k);models.append((name,d));scalar_ratings[name]=report1['actual_replayed_metric']
                single=[(t,d) for t,d in models if t.startswith('single complete')]
                if len(single)>rule['single_shapes']:
                    single.sort(key=lambda model:scalar_ratings[model[0]])
                    models=[(t,d) for t,d in models if not t.startswith('single complete')]+single[:rule['single_shapes']]
                upper={k:max([0.]+[v for kk,v,j in rows if kk==k]) for k in GROUPS}
                guard=[(j,upper[k]-v) for k,v,j in rows if k!='metric']
                for w in rule['objectives']:
                    d,old=book.unit('all accumulated signed physical and tensor rows with two free terminal pose integrals',
                          [S.tag(),level,it,w],lambda:solve_step(rows,B.count,w,rule['trust'],c['regularize'],GROUPS))
                    if d is not None:models.append(('coupled whole shell pose',d))
                    rec['model'].append(old)
                floor=report['angular_floor']
                for fraction in rule['eta_fractions']:
                    eta=floor+fraction*(report['eta']-floor)
                    if eta<=floor:continue
                    d,v=book.unit('finite commuting speed cones with the integral equal to the new terminal pose',
                        [S.tag(),level,it,eta,rule['trust']],lambda:m.cone_step(eta,S.lift_end,limits,rule['trust'],guard,
                                                                               rule['cut_iterations'],rule['active_cuts']))
                    rec['model'].append(v)
                    if d is not None:models.append(('true finite Gram speed cone',d))
                best=None
                for kind,d in models:
                    if np.max(abs(d))<1e-13:continue
                    for t in rule['fractions']:
                        try:
                            Y=Pose(original,B,S.q+t*d,limits);values=[observe(Y,g,ph)[0] for g in gs];part,_=histories(Y)
                            scores=loss(Y,values,part,c['merit'])
                            valid=all(v['seam']<c['seam_limit'] and v['stationary_cap_six_error']<c['seam_limit'] and
                                      v['grip_over_D']>=.2 and not v['duplicates'] and all(t==2 for t in v['topology']) for v in values)
                            ok=valid and all(k<s-c['minimum_decrease'] for k,s in zip(scores,baseline,strict=True))
                            v=dict(level=level,it=it,kind=kind,scale=t,axial=Y.lift_end,yaw=Y.angle_end,eligible=bool(ok),
                                   actual=[compact(x) for x in values],same_material_G_debit=max(v['angular_gram_same_labels'] for v in values))
                            if ok and (best is None or max(scores)<best[0]):best=max(scores),Y,v
                            print('TWO_FREE_STATIONARY_CAP_POSES',level,it,kind,t,Y.lift_end,Y.angle_end,ok,v['actual'],flush=True)
                        except FAIL as exc:v=dict(level=level,it=it,kind=kind,scale=t,error=repr(exc))
                        state['trials'].append(v);save()
                if best is None:break
                _,S,v=best;state['accepted'].append(dict(q=S.q.tolist(),trial=v,scene=sha(raw(S.tag()))));save();check()
        state['status']='complete finite joint poses of the two stationary caps'
    except Budget as exc:state.update(status='science budget',pending=str(exc))
    except Exception as exc:state.update(status='scientific exception',error=repr(exc));raise
    finally:
        book.limit=limit
        try:
            g=check()
            def snapshot(Z,y,p,b,order):
                C=Mesh(Z,g,b);return dict(complete_six=C.Y,triangles=C.faces)
            state['meshes']=write_meshes(S,g,[0.,np.pi/2,np.pi],out,snapshot)
        except (Budget,*FAIL) as exc:state['terminal_error']=repr(exc)
        save();print('TWO_STATIONARY_CAP_POSES_FINAL',state.get('status'),len(state['accepted']),len(state['trials']),
                     sum(book.calls.values()),sum(book.work.values()),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','source','moments','spatial','waist','output'):p.add_argument('--'+k,type=Path,required=True)
    v=p.parse_args();run(json.loads(v.config.read_bytes()),[v.source,v.moments,v.spatial,v.waist],v.output)
