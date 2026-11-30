"""Coupled periodic frame and physical cap-pose steps from the measured 45-change shell."""
import argparse
import json
from fractions import Fraction
from math import isqrt
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

from r885_complete_named_scientific_operands import aid,raw,sha,put
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import Material,clock,LENGTH,A,B
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_solve_the_cross_shoulder_splines_and_opposite_image import grid,solve_step
from r935_follow_the_actual_marked_extrema_and_ball_partners import measured
from r935_restore_the_shared_gauss_fit_and_the_independent_cap_proposal import restore
from r935_two_stationary_cap_poses_and_the_complete_marked_spatial_shell import Profiles,Pose,Mesh
from r935_actual_weak_rows_and_all_yaw_contacts_for_both_candidate_cap_placements import evaluate
from r935_solve_the_two_stationary_grip_poses_and_the_complete_curvature_contacts import compact,loss,GROUPS
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import Basis
from r935_periodic_gauss_weingarten_frames_and_coupled_darboux_recovery import direction
from r935_actual_joint_cap_and_three_coordinate_frame_steps import Directions,JointMesh,confirm


FAIL=(ValueError,ArithmeticError,np.linalg.LinAlgError)


def run(c,files,out):
    out.mkdir(parents=True,exist_ok=True);book=PublicRun(c['seconds'],c['cache_mb']);F=Material(book,c['panels'])
    original,budget,hist,donor,src=restore(F,c,files);prof=Profiles(c['radial_windows']);limits=c['admissible_lift']
    S=Pose(original,prof,np.zeros(prof.count),limits)
    if donor.shape!=S.q.shape:raise ValueError('different cap profile dimensions')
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
        g=grid(F,c['holdout'],'independent synchronized frames and free initial caps')
        v=read(S,[g],np.pi*np.asarray(c['holdout_phases']),False,True)[0][0]
        state['held'].append(dict(scene=sha(raw(S.tag())),whole=v));save()
        print('INDEPENDENT_SYNCHRONIZED_THREE_COORDINATE_SHELL',len(state['accepted']),S.lift_end,S.angle_end,compact(v),flush=True)
        return g
    def trial(Y,gs,ph,base,label,info):
        v,_,scores=read(Y,gs,ph);valid=all(a['seam']<c['seam_limit'] and a['stationary_cap_six_error']<c['seam_limit'] and
            a['grip_over_D']>=.2 and a['duplicates']==0 and all(k==2 for k in a['topology']) for a in v)
        ok=valid and all(a<b-c['minimum_decrease'] for a,b in zip(scores,base,strict=True))
        rec=dict(method=label,parameters=info,scores=scores,eligible=bool(ok),axial=Y.lift_end,yaw=Y.angle_end,
                 scene=sha(raw(Y.tag())),observed=[compact(a) for a in v]);state['trials'].append(rec);save()
        print('SYNCHRONIZED_FIELD_AND_CAP_TRIAL',label,info.get('fraction'),ok,Y.lift_end,Y.angle_end,
              [[r['eta'],r['curvature_ratio'],r['squared_ball_margin'],r['best_phase_separation']] for r in rec['observed']],flush=True)
        return rec
    best_pending=None
    full_time=book.limit;book.limit-=c['terminal_reserve']
    try:
        hold()
        for level,rule in enumerate(c['levels']):
            gs=[grid(F,b,'joint frame '+str(level)) for b in rule['grids']];ph=np.pi*np.asarray(rule['phases'])
            Bxyz=Basis(rule['breaks'],rule['angles'])
            middle=book.unit('retimed central sign-change radius',[F.tag()],lambda:brentq(lambda y:clock(y)[0]-LENGTH/2,0,A))
            fixed=np.unique(np.r_[0.,rule['breaks'],middle,A,B]);extra=np.linspace(0,B,rule['radial_samples'])
            y=np.sort(np.r_[fixed,[z for z in extra if np.min(abs(z-fixed))>1.e-10]])
            p=2*np.pi*(np.arange(rule['angular_samples'])+rule['angular_offset'])/rule['angular_samples']
            if level==0:
                _,_,base=read(S,gs,ph);seeds=[('separate true 47 placement',donor)]
                for z in rule['extra_lifts']:
                    v=np.zeros(prof.count);v[prof.n]=z;seeds.append(('finite broader cap displacement',v))
                best=None
                for name,q in seeds:
                    try:
                        Y=Pose(original,prof,q,limits);t=trial(Y,gs,ph,base,name,dict(q=q.tolist()))
                    except FAIL as exc:
                        state['trials'].append(dict(method=name,q=q.tolist(),error=repr(exc)));save();continue
                    if t['eligible'] and (best is None or max(t['scores'])<best[0]):
                        best=(max(t['scores']),Y,t);best_pending=(Y,dict(scene=t['scene'],trial=t,cap_q=Y.q.tolist(),spatial=None))
                if best is not None:
                    _,S,t=best;state['accepted'].append(best_pending[1]);best_pending=None;save()
            for it in range(rule['rounds']):
                centers,_,base=read(S,gs,ph);cap=1/(.1*max(h['D'] for h in centers));accepted=False
                for rho,weight in rule['model_weights']:
                    rec=dict(level=level,round=it,rho=rho,polar_weight=weight,scene=sha(raw(S.tag())))
                    state['rounds'].append(rec)
                    ds,detail=book.unit('connected Gauss sheets, periodic spatial frames and the full three-axis global recovery',
                        [S.tag(),Bxyz.name,list(y),list(p),cap,rho,weight,rule],
                        lambda:direction(S,Bxyz,y,p,cap,rho,rule['tether'],rule['sweeps'],rule['damping'],
                                         rule['spatial_trust'],rule['iterations'],[middle,A,B],weight))
                    rec['frame_and_polar']=detail;rec['direction_coefficients']=[d.tolist() for d in ds];save()
                    print('MEASURED_SIGN_SHEETS_AND_FRAME_HOLONOMY',detail,flush=True)
                    Z=Directions(S,Bxyz,ds);err=book.unit('actual combined rotated six-jet signed columns including changed caps',
                          [Z.tag(),gs[0].id,c['signed_step']],lambda:confirm(Z,gs[0],c['signed_step']))
                    rec['signed']=err;save()
                    if err['peak']>c['signed_tolerance']:continue
                    _,rows,_=read(Z,gs,ph,True)
                    count=len(ds)+prof.count;scales=np.r_[np.ones(len(ds)),np.full(prof.count,rule['pose_trust'])]
                    scaledrows=[(k,v,j*scales) for k,v,j in rows]
                    models=[]
                    for objective in rule['objectives']:
                        x,metadata=book.unit('complete two-grid and inherited partner mixed physical epigraph',
                           [Z.tag(),[g.id for g in gs],list(ph),objective,rule['pose_trust']],
                           lambda:solve_step(scaledrows,count,objective,1.,c['regularize'],GROUPS))
                        rec.setdefault('lp',[]).append(metadata)
                        if x is not None:models.append(('simultaneous spatial and stationary caps',x*scales))
                    for j in range(len(ds)):
                        d=np.zeros(count);d[j]=1.;models.append(('single synchronized frame recovery '+str(j),d))
                    best=None
                    for name,d in models:
                        delta=float(d[len(ds)+prof.n:].sum())
                        wall=min(1.,(limits[1]-S.lift_end)/delta) if delta>0 else (min(1.,(limits[0]-S.lift_end)/delta) if delta<0 else 1.)
                        for f in rule['fractions']:
                            alpha=f*wall
                            if alpha<=1.e-12 or not np.any(d):continue
                            try:
                                Y=Z.trial(alpha*d);t=trial(Y,gs,ph,base,name,dict(fraction=alpha,update=(alpha*d).tolist()))
                            except FAIL as exc:
                                state['trials'].append(dict(method=name,fraction=alpha,error=repr(exc)));save();continue
                            if t['eligible'] and (best is None or max(t['scores'])<best[0]):
                                dx=alpha*d;best=(max(t['scores']),Y,t,dx)
                                q=np.einsum('k,kij->ij',dx[:len(ds)],ds)
                                best_pending=(Y,dict(scene=t['scene'],trial=t,basis=Bxyz.name,spatial=q.tolist(),
                                            previous_cap=S.q.tolist(),cap_q=Y.q.tolist()))
                    if best is not None:
                        S,accepted_record=best_pending;state['accepted'].append(accepted_record);best_pending=None
                        save();accepted=True;hold();break
                if not accepted:break
        state['status']='completed periodic-frame and free-cap search'
    except Budget as exc:
        if best_pending is not None:
            S,t=best_pending;state['accepted'].append(t)
        state.update(status='science budget',pending=str(exc))
    except Exception as exc:state.update(status='scientific exception',error=repr(exc));raise
    finally:
        book.limit=full_time
        try:
            g=hold()
            def snapshot(W,y,p,b,order):
                z=Mesh(W,g,b);return dict(complete_six=z.Y,triangles=z.faces)
            state['meshes']=write_meshes(S,g,[0.,np.pi/2,np.pi],out,snapshot)
        except (Budget,*FAIL) as exc:state['terminal_error']=repr(exc)
        save();print('WHOLE_PERIODIC_FRAMES_AND_TWO_STATIONARY_CAPS_FINAL',state.get('status'),len(state['accepted']),
                     len(state['trials']),sum(book.calls.values()),sum(book.work.values()),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','source','moments','spatial','waist','gauss','caps','output'):p.add_argument('--'+k,required=True,type=Path)
    x=p.parse_args();run(json.loads(x.config.read_bytes()),[x.source,x.moments,x.spatial,x.waist,x.gauss,x.caps],x.output)
