"""Solve for the registered scalar radial Hessian and measure the resulting entire physical shell."""
import argparse
import json
from fractions import Fraction
from math import isqrt
from pathlib import Path
import numpy as np

from r885_complete_named_scientific_operands import aid,raw,sha,put
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import Material
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_solve_the_cross_shoulder_splines_and_opposite_image import grid,solve_step
from r935_follow_the_actual_marked_extrema_and_ball_partners import measured
from r935_restore_the_measured_synchronized_cap_and_frames_before_a_new_radius import receive
from r935_two_stationary_cap_poses_and_the_complete_marked_spatial_shell import Profiles,Pose,Mesh
from r935_actual_weak_rows_and_all_yaw_contacts_for_both_candidate_cap_placements import evaluate
from r935_solve_the_two_stationary_grip_poses_and_the_complete_curvature_contacts import compact,loss,GROUPS
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import fit
from r935_actual_joint_cap_and_three_coordinate_frame_steps import Directions,JointMesh,confirm
from r935_genuine_free_cap_flux_and_two_rim_harmonic_reconstruction import RouteBasis
from r935_null_directions_of_a_spatial_radius_and_full_scalar_hessian_recovery import repaired_routes

FAIL=(ValueError,ArithmeticError,np.linalg.LinAlgError)


def run(c,files,out):
    out.mkdir(parents=True,exist_ok=True);book=PublicRun(c['seconds'],c['cache_mb']);F=Material(book,c['panels'])
    S,budget,hist,src=receive(F,c,files);prof=S.basis;limits=S.limits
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
    state=dict(upstream=src,material=F.tag(),initial_scene=sha(raw(S.tag())),accepted=[],trials=[],rounds=[],held=[],
               common_radius_floor=common,cap_budget=cap_budget,continuous=False,whole_qualification=False)
    def save():
        state.update(scene=sha(raw(S.tag())),calls=dict(book.calls),costs=dict(book.work),reuse=dict(book.reuse),
                     cap_q=S.q.tolist(),axial=S.lift_end,yaw=S.angle_end)
        put(out/'summary.json',state)
    def observe(Y,g,ph,jac=False,full=False):
        return book.unit('combined cap and spatial Gauss frame shell with true ordered contacts',
             [Y.tag(),g.id,list(ph),screen,jac,full],lambda:evaluate(Y,g,ph,dict(screen,physical_each_phase=full),jac,mesh_type=JointMesh))
    def histories(Y,jac=False):
        data=[book.unit('actual old material and physical partners after combined cap and Cartesian changes',
             [Y.tag(),h,jac],lambda h=h:measured(Y,h,jac,mesh_type=JointMesh)) for h in hist]
        return [v for v,_ in data],[r for _,lst in data for r in lst]
    def read(Y,gs,ph,jac=False,full=False):
        data=[observe(Y,g,ph,jac,full) for g in gs];h,extra=histories(Y,jac)
        vals=[v for v,_ in data];rows=[r for _,s in data for r in s]+extra
        return vals,rows,loss(Y,vals,h,c['merit'])
    def hold():
        g=grid(F,c['holdout'],'independent free physical flux and both caps')
        v=read(S,[g],np.pi*np.asarray(c['holdout_phases']),False,True)[0][0]
        state['held'].append(dict(scene=sha(raw(S.tag())),whole=v));save()
        print('INDEPENDENT_FULL_SHELL_AFTER_RELEASING_THE_TWO_DIMENSIONAL_RADIUS',len(state['accepted']),S.lift_end,S.angle_end,compact(v),flush=True)
        return g
    def trial(Y,gs,ph,base,label,info):
        v,_,scores=read(Y,gs,ph);valid=all(a['seam']<c['seam_limit'] and a['stationary_cap_six_error']<c['seam_limit'] and
            a['grip_over_D']>=.2 and a['duplicates']==0 and all(k==2 for k in a['topology']) for a in v)
        ok=valid and all(a<b-c['minimum_decrease'] for a,b in zip(scores,base,strict=True))
        rec=dict(method=label,parameters=info,scores=scores,eligible=bool(ok),axial=Y.lift_end,yaw=Y.angle_end,
                 scene=sha(raw(Y.tag())),observed=[compact(a) for a in v]);state['trials'].append(rec);save()
        print('ACTUAL_TWO_JET_RADIUS_AND_PHYSICAL_SHELL_TRIAL',label,info.get('fraction'),ok,Y.lift_end,Y.angle_end,
              [[r['eta'],r['curvature_ratio'],r['squared_ball_margin'],r['best_phase_separation']] for r in rec['observed']],flush=True)
        return rec

    pending=None;end=book.limit;book.limit-=c['terminal_reserve']
    try:
        hold()
        for level,r in enumerate(c['levels']):
            gs=[grid(F,b,'released harmonic '+str(level)) for b in r['grids']];ph=np.pi*np.asarray(r['phases'])
            for it in range(r['rounds']):
                original_center=S;values,_,baseline=read(S,gs,ph)
                rec=dict(level=level,it=it,scene=sha(raw(S.tag())),radii=[]);state['rounds'].append(rec);save()
                tables=[];dp=[];exps=[]
                for cfg in r['radii']:
                    if cfg.get('when_no_radius') and tables:continue
                    try:
                        required_cap=1/(.1*max(v['D'] for v in values))
                        result,rr=book.unit('actual scalar radius Hessian, its integrable Fourier correction and the physical-cap harmonic solve',
                           [S.tag(),cfg,prof.description,limits,required_cap],lambda:repaired_routes(S,cfg,prof,limits,required_cap))
                        rec.setdefault('radius_fits',[]).append(dict(params=cfg,summary=rr))
                        for h in rr.get('samples',[]):
                            if 'reads' in h:
                                print('SCALAR_RADIUS_TWO_JET_AND_GLOBAL_NULL_LINE_PERIODS',h.get('stage'),h.get('fraction'),
                                      [[x['strictly_definite_points'],x['sampled_null_clearance_peak'],
                                        x['max_selected_abs_principal'],x['height_period_range'],x['angle_period_minus_turn_range'],
                                        x['peak_cell_integrals']] for x in h['reads']],flush=True)
                        if not result:print('ACTUAL_HARD_RIM_RADIUS_SOURCE_UNAVAILABLE',cfg['axis'],rr.get('no_regular_two_port_radius'),flush=True)
                        for tb,q,m in result:
                            if 'selected_coframe_projection' in m:
                                v=m['selected_coframe_projection']
                                print('TRUE_NULL_DIRECTION_POTENTIAL_PROJECTION',m['method'],m['physical_shift'],m['projected_free_constants'],
                                      v['sampled_spectral_coframe_error'],v['sampled_corresponding_gram_bound'],
                                      v['sampled_actual_relative_gram'],v['worst_projection_label'],flush=True)
                            ex=m['exact_nodal_test']
                            print('EXACT_RADIUS_QUARTER_TURN_TEST',m['radius_reconstruction'],ex['classification_counts'],
                                  ex['excludes_prescribed_radius_at_exact_metric'],(ex['exact_definite_witness'] or {}).get('knot'),flush=True)
                            rec['radii'].append(dict(params=cfg,diagnostic=m))
                            tables.append(tb);dp.append(q)
                            print('ACTUAL_END_FLUX_HEIGHT_AND_PERIOD',cfg['axis'],cfg['two_rims'],m['kind'],m['physical_shift'],
                                  m['unclipped_capacity_root'],m['selected_chords'],m['harmonic'],
                                  m['full_positive_radius']['positive'],m['active_ports'],flush=True)
                    except FAIL as exc:
                        rec['radii'].append(dict(params=cfg,error=repr(exc)));print('WEIGHTED_RADIUS_PHYSICAL_EXCEPTION',repr(exc),flush=True)
                    save()
                if not tables:continue
                basis=RouteBasis(r['breaks'],r['angles'],tables)
                fields=[]
                for j in range(len(tables)):
                    q=np.zeros((basis.raw.size,3));q[basis.bulk.raw.size+j]=1.;fields.append(q)
                samples=[(g.y,np.unique(np.mod(np.concatenate([g.p+b for b in v['phases']]),2*np.pi))) for g,v in zip(gs,values,strict=True)]
                cap=1/(.1*max(v['D'] for v in values))
                for rho in r['hessian_weights']:
                    corr,stats=book.unit('joint three-dimensional tangent and curvature recovery with the physical height released',
                        [S.tag(),basis.bulk.name,[g.id for g in gs],[v['phases'] for v in values],cap,rho,r],
                        lambda:fit(S,samples,basis.bulk,cap,rho,2,r['damping'],r['spatial_trust'],r['iterations']))
                    q=np.zeros((basis.raw.size,3));q[:basis.bulk.raw.size]=corr;fields.append(q)
                    rec.setdefault('spatial_models',[]).append(stats)
                n=len(fields);Z=Directions(S,basis,fields)
                signed=book.unit('combined finite physical flux and actual cap and Cartesian jets, symmetric checks',
                                [Z.tag(),gs[0].id,c['signed_step']],lambda:confirm(Z,gs[0],c['signed_step']))
                rec['signed']=signed
                if signed['peak']>c['signed_tolerance']:save();continue
                for j,q in enumerate(dp):
                    u=np.zeros(n+prof.count);u[j]=1.;u[n:]=q
                    exps.append(('cap flux and matching harmonic table '+str(j),u))
                    if j==0:
                        v=u.copy();v[:n]=0.;exps.append(('actual cap flux without its interior replacement',v))
                _,rows,_=read(Z,gs,ph,True)
                scale=np.r_[np.full(len(tables),r['harmonic_trust']),np.ones(n-len(tables)),np.full(prof.count,r['pose_trust'])]
                rr=[(kind,v,d*scale) for kind,v,d in rows]
                for weights in r['objectives']:
                    u,info=book.unit('implicit real prices of all two-grid Gram and body rows with freed cap and full spatial fields',
                        [Z.tag(),[g.id for g in gs],list(ph),weights,r],lambda:solve_step(rr,len(scale),weights,1.,c['regularize'],GROUPS))
                    rec.setdefault('lp',[]).append(info)
                    if u is not None:exps.append(('coupled free caps and real spatial field',u*scale))
                def keep(t,Y,x):
                    coeff=np.einsum('i,ijk->jk',x[:n],fields)
                    return dict(scene=t['scene'],trial=t,previous_cap=original_center.q.tolist(),cap_q=Y.q.tolist(),
                        coefficients=coeff.tolist(),basis_breaks=r['breaks'],angles=r['angles'],tables=rec['saved_tables'])
                # Retain the actual tables before any timed trial, including an interrupted eligible search.
                folder=out/('real-flux-'+str(level)+'-'+str(it));folder.mkdir(exist_ok=True)
                rec['saved_tables']=[]
                for j,table in enumerate(tables):
                    f=folder/('route-'+str(j)+'.npz');np.savez_compressed(f,y=table.y,c=table.c);rec['saved_tables'].append(str(f.relative_to(out)))
                rec['spatial_directions']=[v.tolist() for v in fields[len(tables):]];save()
                best=None
                for name,d in exps:
                    dz=float(np.sum(d[n+prof.n:]))
                    wall=min(1.,(limits[1]-S.lift_end)/dz) if dz>0 else (min(1.,(limits[0]-S.lift_end)/dz) if dz<0 else 1.)
                    for f in r['fractions']:
                        a=f*wall
                        if not np.any(d) or a<1e-10:continue
                        x=a*d
                        try:
                            Y=Z.trial(x);t=trial(Y,gs,ph,baseline,name,dict(fraction=a,update=x.tolist()))
                        except FAIL as exc:
                            state['trials'].append(dict(method=name,fraction=a,error=repr(exc)));save();continue
                        if t['eligible'] and (best is None or max(t['scores'])<best):
                            best=max(t['scores']);pending=(Y,keep(t,Y,x))
                if pending is None:break
                S,a=pending;state['accepted'].append(a);pending=None;save();hold()
        state['status']='completed clamped two-dimensional radius and physical cap search'
    except Budget as exc:
        if pending is not None:S,a=pending;state['accepted'].append(a)
        state.update(status='science budget',pending_unit=str(exc))
    except Exception as exc:state.update(status='scientific exception',error=repr(exc));raise
    finally:
        book.limit=end
        try:
            g=hold()
            def snapshot(W,y,p,b,order):
                z=Mesh(W,g,b);return dict(complete_six=z.Y,triangles=z.faces)
            state['meshes']=write_meshes(S,g,[0.,np.pi/2,np.pi],out,snapshot)
        except (Budget,*FAIL) as exc:state['terminal_error']=repr(exc)
        save();print('SHARED_RADIUS_HESSIAN_AND_ACTUAL_CAP_SHELL_FINAL',state.get('status'),len(state['accepted']),len(state['trials']),
                     sum(book.calls.values()),sum(book.work.values()),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','source','moments','spatial','waist','gauss','caps','synchronized','output'):p.add_argument('--'+k,required=True,type=Path)
    x=p.parse_args();run(json.loads(x.config.read_bytes()),[x.source,x.moments,x.spatial,x.waist,x.gauss,x.caps,x.synchronized],x.output)
