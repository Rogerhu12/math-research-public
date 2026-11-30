"""Advance the actual two-wing shell using a common horizontal circumference root and a free spatial height on each wing."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import numpy as np
from r885_complete_named_scientific_operands import raw,sha,put
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import Material,B
from r935_cylindrical_radius_and_two_periodic_closure_equations import Table
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_solve_the_cross_shoulder_splines_and_opposite_image import grid,solve_step
from r935_follow_the_actual_marked_extrema_and_ball_partners import measured
from r935_actual_joint_cap_and_three_coordinate_frame_steps import Directions
from r935_solve_the_two_stationary_grip_poses_and_the_complete_curvature_contacts import compact,loss,GROUPS
from r935_genuine_free_cap_flux_and_two_rim_harmonic_reconstruction import RouteBasis
from r935_independent_spatial_wings_and_complete_ordered_contacts import Pair,Cloud,observe
from r935_solve_for_two_spatially_independent_annuli_and_true_cap_placements import verify
from r935_fit_the_support_evolved_waist_and_measure_the_complete_spatial_return import regions
from r935_restore_the_actual_full_waist_support_evolution_and_its_cartesian_steps import restore
from r935_joint_horizontal_support_and_vertical_height_with_registered_curvature import build

FAIL=(ValueError,ArithmeticError,np.linalg.LinAlgError)


def run(c,files,out):
    out.mkdir(parents=True,exist_ok=True);book=PublicRun(c['seconds'],c['cache_mb']);F=Material(book,c['panels'])
    S,budget,history,parent=restore(F,c,files)
    screen=dict(c['extra_rows'],active_per_group=c['active_per_group'],common_radius_floor=c['uniform_weak_floor'],
                diameter_upper=float(Fraction(budget['ten_over_rootK_upper'])))
    state=dict(initial=sha(raw(S.tag())),material=F.tag(),source=parent,accepted=[],trials=[],models=[],held=[],
               continuous=False,whole_qualification=False)
    def save():
        state.update(scene=sha(raw(S.tag())),poses=[[w.angle_end,w.lift_end] for w in S.sides],
                     calls=dict(book.calls),costs=dict(book.work),reuse=dict(book.reuse));put(out/'summary.json',state)
    def observe_set(Y,gs,ph,j=False,detail=False):
        data=[book.unit('actual two-wing spatial root registered on a full closed physical grid',
             [Y.tag(),g.id,list(ph),screen,j,detail],lambda g=g:observe(Y,g,ph,dict(screen,physical_each_phase=detail),j)) for g in gs]
        old=[book.unit('previous moving and stationary partner on the true spatial root candidate',
             [Y.tag(),v,j],lambda v=v:measured(Y,v,j,mesh_type=Cloud)) for v in history]
        vals=[v for v,_ in data]
        return vals,[row for _,rows in data+old for row in rows],loss(Y,vals,[v for v,_ in old],c['merit'])
    def hold():
        g=grid(F,c['holdout'],'separate material angles after the physical horizontal circumference correction')
        ph=np.pi*np.array(c['holdout_phases']);vals=observe_set(S,[g],ph,False,True)[0][0]
        rr=[book.unit('new registered full-body Gram over the actual angular sweep and radial subdivisions',
                      [w.tag(),g.id,list(ph),c['intervals']],lambda w=w:regions(w,g,ph,c['intervals'])) for w in S.sides]
        state['held'].append(dict(scene=sha(raw(S.tag())),whole=vals,regions=rr));save()
        print('HELD_COMPLETE_FREE_HEIGHT_AND_SUPPORT',len(state['accepted']),compact(vals),rr,flush=True)
        return g
    deadline=book.limit;book.limit-=c['terminal_reserve'];save()
    try:
        for level,L in enumerate(c['levels']):
            gs=[grid(F,g,'true horizontal support and height '+str(level)) for g in L['grids']];ph=np.pi*np.array(L['phases'])
            for it in range(L['rounds']):
                moved=False
                before,_,baseline=observe_set(S,gs,ph);tau=.1*max(v['D'] for v in before)
                print('PARENT_ON_TWO_TRUE_SUPPORT_GRIDS',level,it,baseline,[compact(x) for x in before],flush=True)
                for var in L['variants']:
                    center=S;tabs=[];sides=[];records=[]
                    for ii,W in enumerate(S.sides):
                        errors=[];success=None
                        for chart in var['charts']:
                            cfg=dict(c['fit'],**var['fit'],chart=chart,witness_radii=[v[0] for v in parent['watchpoints']])
                            try:
                                tab,_,meta=book.unit('complete common arc inversion, actual free height and spatial curvature fit',
                                          [W.tag(),F.tag(),cfg,tau],lambda W=W,cfg=cfg:build(W,cfg,tau))
                                success=(tab,meta);break
                            except FAIL as exc:errors.append(dict(chart=chart,reason=repr(exc)))
                        if success is None:
                            records.append(dict(side=ii,available=False,chart_errors=errors))
                            tab=Table.from_grid(np.array([0.,B]),np.zeros((2,3,3,3)))
                        else:
                            tab,meta=success;records.append(dict(side=ii,available=True,chart_errors=errors,fit=meta))
                        ar=RouteBasis(L['breaks'],L['angles'],[tab]);q=np.zeros((ar.raw.size,3));q[-1]=1.
                        tabs.append(tab);sides.append(Directions(W,ar,[q]))
                    rec=dict(level=level,it=it,variant=var['name'],records=records);state['models'].append(rec);save()
                    print('ACTUAL_REGISTERED_SUPPORT_PROPOSAL',var['name'],[(r['side'],r['available'],r.get('chart_errors'),
                         r.get('fit',{}).get('last_comoving_model')) for r in records],flush=True)
                    if not any(r['available'] for r in records):continue
                    Z=Pair(*sides)
                    def attempt(name,d):
                        nonlocal S
                        if not np.any(d):return False
                        clipped=d.copy();off=0;scale=1.
                        for W in sides:
                            width=1+W.basis.count;dz=d[off+width-W.basis.n:off+width].sum()
                            if dz>0:scale=min(scale,(W.limits[1]-W.lift_end)/dz)
                            if dz<0:scale=min(scale,(W.limits[0]-W.lift_end)/dz)
                            off+=width
                        if scale<=0:return False
                        clipped*=scale
                        try:
                            Y=Z.trial(clipped)
                            if sha(raw(Y.tag()))==sha(raw(center.tag())):return False
                            vals,_,scores=observe_set(Y,gs[:1],ph)
                            broad=lambda v:v['duplicates']==0 and v['grip_over_D']>=.2 and v['seam']<c['seam_limit'] and v['stationary_cap_six_error']<c['seam_limit'] and all(k==2 for k in v['topology'])
                            if broad(vals[0]) and scores[0]<baseline[0]-c['minimum_decrease']:
                                other,_,cost=observe_set(Y,gs[1:],ph);vals+=other;scores+=cost
                            ok=len(vals)==len(gs) and all(broad(v) for v in vals) and all(a<b-c['minimum_decrease'] for a,b in zip(scores,baseline))
                            row=dict(name=name,method=var['name'],scores=scores,baseline=baseline,eligible=bool(ok),observed=[compact(v) for v in vals])
                            state['trials'].append(row);save()
                            print('PHYSICAL_SUPPORT_AND_HEIGHT_STEP',name,ok,[(cval['eta'],cval['curvature_ratio'],cval['squared_ball_margin'],
                                  cval['best_phase_separation'],v['D']) for cval,v in zip(row['observed'],vals,strict=True)],scores,flush=True)
                            if not ok:return False
                            ops=[];k=len(state['accepted'])
                            for j,(ww,dw) in enumerate(zip(sides,np.split(clipped,[Z.widths[0]]),strict=True)):
                                name=f'support-height-{k}-{j}.npz';np.savez_compressed(out/name,y=tabs[j].y,c=tabs[j].c)
                                ops.append(dict(previous_cap=center.sides[j].q.tolist(),cap=Y.sides[j].q.tolist(),tables=[name],
                                       knots=L['breaks'],angles=L['angles'],coeff=(ww.fields[0]*dw[0]).tolist()))
                            state['accepted'].append(dict(previous=sha(raw(center.tag())),scene=sha(raw(Y.tag())),trial=row,sides=ops))
                            S=Y;save();return True
                        except FAIL as exc:
                            state['trials'].append(dict(method=name,error=repr(exc)));save();return False
                    for factors in var['replays']:
                        d=np.zeros(Z.basis.count);d[0],d[Z.widths[0]]=factors
                        if attempt('finite whole spatial table '+str(factors),d):moved=True;break
                    if moved:break
                    if var.get('pose_contacts',False):
                        signed=book.unit('actual signed full-body jets for the horizontal-support and cap fields',
                             [Z.tag(),gs[0].id,c['signed_step']],lambda:verify(Z,gs[0],c['signed_step']))
                        rec['signed_physical_pose']=signed;save()
                        if signed['max']<=c['signed_tolerance']:
                            _,rr,_=observe_set(Z,gs,ph,True)
                            unit=np.concatenate([np.r_[1.,np.full(w.basis.count,L['pose_trust'])] for w in sides])
                            rr=[(k,v,u*unit) for k,v,u in rr]
                            dx,status=book.unit('joint support-height, both stationary poses, and actual ordered normal-ball proposal',
                                [Z.tag(),[g.id for g in gs],list(ph),L],lambda:solve_step(rr,len(unit),L['objective'],1.,c['regularize'],GROUPS))
                            rec['lp']=status;save()
                            if dx is not None:
                                for f in var['joint_scales']:
                                    if attempt('joint spatial root and real cap poses '+str(f),f*dx*unit):moved=True;break
                    if moved:break
                if not moved:break
        state['status']='finite candidate schedule completed'
    except Budget as exc:state.update(status='science budget',next_unit=str(exc))
    except Exception as exc:state.update(status='scientific exception',error=repr(exc));raise
    finally:
        book.limit=deadline
        try:
            g=hold()
            def mesh(q,y,p,beta,n):
                m=Cloud(q,g,beta);return dict(complete_six=m.Y,triangles=m.faces)
            state['meshes']=write_meshes(S,g,[0.,np.pi/2,np.pi],out,mesh)
        except (Budget,*FAIL) as exc:state['terminal_error']=repr(exc)
        save();print('ACTUAL_FREE_HEIGHT_AND_REGISTERED_CIRCUMFERENCE_FINAL',state.get('status'),len(state['accepted']),len(state['trials']),
                     sum(book.calls.values()),sum(book.work.values()),state.get('terminal_error'),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--config',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
    p.add_argument('--inputs',nargs='+',type=Path,required=True);a=p.parse_args();run(json.loads(a.config.read_bytes()),a.inputs,a.output)
