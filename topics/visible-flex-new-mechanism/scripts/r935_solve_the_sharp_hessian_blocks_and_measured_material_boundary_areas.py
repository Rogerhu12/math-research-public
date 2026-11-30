"""Use finite Cartesian boundary-area constraints to move both measured annuli, comparing the assembled physical shell."""
import argparse
import json
from pathlib import Path
from fractions import Fraction
import numpy as np
from r885_complete_named_scientific_operands import raw,sha,put
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import Material
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_solve_the_cross_shoulder_splines_and_opposite_image import grid,solve_step
from r935_follow_the_actual_marked_extrema_and_ball_partners import measured
from r935_actual_joint_cap_and_three_coordinate_frame_steps import Directions
from r935_solve_the_two_stationary_grip_poses_and_the_complete_curvature_contacts import compact,loss,GROUPS
from r935_independent_spatial_wings_and_complete_ordered_contacts import Pair,Cloud,observe
from r935_solve_for_two_spatially_independent_annuli_and_true_cap_placements import verify
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import Basis
from r935_restore_the_real_open_rim_radius_return_before_spatial_spectral_steps import restore
from r935_material_rectangle_vector_areas_and_reach_from_its_boundary_nodes import Cover,make_rectangles
from r935_fixed_axis_spatial_boundary_steps_for_material_rectangle_areas import axis_fields
from r935_full_cartesian_steps_for_the_two_sharp_covariant_hessian_blocks import finite_step,actual_blocks

FAIL=(ArithmeticError,ValueError,np.linalg.LinAlgError)


def run(c,files,out):
    out.mkdir(parents=True,exist_ok=True);book=PublicRun(c['seconds'],c['cache_mb']);F=Material(book,c['panels'])
    S,budget,hist,src=restore(F,c,files);common=c['uniform_weak_floor'];lim=c['admissible_lift']
    if not 0<Fraction.from_float(common)<(min(Fraction(47,40),Fraction.from_float(47/40))+Fraction.from_float(lim[0]))/5:
        raise ValueError('wrong common diameter floor')
    screen=dict(c['extra_rows'],active_per_group=c['active_per_group'],common_radius_floor=common,
                diameter_upper=float(Fraction(budget['ten_over_rootK_upper'])))
    state=dict(material=F.tag(),input=src,initial=sha(raw(S.tag())),accepted=[],trials=[],models=[],held=[],
               continuous=False,whole_qualification=False)
    def save():
        state.update(scene=sha(raw(S.tag())),poses=[[w.angle_end,w.lift_end] for w in S.sides],calls=dict(book.calls),
                     costs=dict(book.work),reuse=dict(book.reuse));put(out/'summary.json',state)
    def body(Y,gs,ph,j=False,full=False):
        a=[book.unit('obtained two-sided body on both true caps after finite boundary displacements',
                [Y.tag(),g.id,list(ph),screen,j,full],lambda g=g:observe(Y,g,ph,dict(screen,physical_each_phase=full),j)) for g in gs]
        h=[book.unit('registered earlier partners under new boundary positions',[Y.tag(),q,j],lambda q=q:measured(Y,q,j,mesh_type=Cloud)) for q in hist]
        values=[v for v,_ in a]
        return values,[s for _,rows in a+h for s in rows],loss(Y,values,[v for v,_ in h],c['merit'])
    def areas(Y,covers,diam):
        def observe_area(w,C):
            p,a=C.shape(w)
            return C.observation(p,a,.1*diam,common)
        return [book.unit('actual Cartesian polygon area, edge chords, moment bounds and tracked-node displacement scale',
                  [w.tag(),cv.desc,diam,common],lambda w=w,cv=cv:observe_area(w,cv)) for w,cv in zip(Y.sides,covers,strict=True)]
    def report_areas(a):
        return [{k:v for k,v in info.items() if k not in ('all_ratios','lower','upper')} for info in a]
    def makeset(limits,angles,widths,offset,n,eta):
        rect=[]
        low,high=limits
        for dy,dp in widths:
            center=np.linspace(low+dy,high-dy,6)
            for z in center:
                for p in angles:rect.append((float(z-dy),float(z+dy),float(p+offset-dp),float(p+offset+dp)))
        return Cover(F,rect,eta,n)
    hold_cfg=c['area_holdout'];hold_cover=book.unit('fixed independent material rectangle areas and rational arc lengths',
            [F.tag(),hold_cfg],lambda:makeset(hold_cfg['range'],np.pi*np.asarray(hold_cfg['angular_fractions']),
                                              hold_cfg['halfwidths'],hold_cfg['offset'],hold_cfg['subdivisions'],hold_cfg['eta']))
    def hold():
        g=grid(F,c['holdout'],'separate whole shell and unreused rectangle positions')
        v=body(S,[g],np.pi*np.asarray(c['holdout_phases']),False,True)[0][0]
        a=areas(S,[hold_cover]*2,v['D'])
        ph=np.pi*np.asarray(c['holdout_phases'])
        blocks=[book.unit('independent registered Hessian spectral blocks through all held phases',
                    [w.tag(),F.tag(),g.id,list(ph),v['D']],lambda w=w:actual_blocks(w,g,ph,.1*v['D'])) for w in S.sides]
        record=dict(scene=sha(raw(S.tag())),whole=v,areas=a,independent_sharp_blocks=blocks)
        print('INDEPENDENT_FIXED_METRIC_HESSIAN_BLOCKS',blocks,flush=True)
        state['held'].append(record);save()
        print('HOLDOUT_SHELL_AND_INDEPENDENT_POLYGON_AREAS',len(state['accepted']),compact(v),report_areas(a),flush=True)
        return g
    pending=None;end=book.limit;book.limit-=c['terminal_reserve']
    try:
        hold()
        for il,r in enumerate(c['levels']):
            ph=np.pi*np.asarray(r['phases']);gs=[grid(F,s,'moving observed polygon boundaries '+str(il)) for s in r['grids']]
            for it in range(r['rounds']):
                center=S;vv,_,base=body(S,gs,ph);D0=max(v['D'] for v in vv)
                gold=Basis(r['breaks'],r['angles']);fit_cfg=dict(r['boundary_solver'],common_floor=common)
                dt=[];covers=[];model=[]
                for side,w in enumerate(S.sides):
                    loc=vv[side%len(vv)]['actual_hemisphere_components'][side]['locations']
                    sites=[(l[0],l[1]+l[2]) for l in loc if l is not None]
                    fields,info=book.unit('finite one-axis polygon displacements with convex area and chord norms',
                           [w.tag(),F.tag(),gold.name,list(ph),fit_cfg,sites,D0],lambda:
                            axis_fields(w,gs,ph,gold,.1*D0,fit_cfg,sites))
                    fields=list(fields);info=dict(info)
                    xyz,stats=book.unit('finite Cartesian minimax correction to the sharp trace and deviatoric Hessian blocks',
                            [w.tag(),F.tag(),gold.name,[g.id for g in gs],list(ph),D0,common,r['spectral']],
                            lambda w=w:finite_step(w,gs,ph,gold,.1*D0,common,r['spectral']))
                    info['sharp_spectral_fit']=stats;info['spectral_index']=None
                    if xyz is not None:
                        info['spectral_index']=len(fields);fields.append(xyz)
                    if not fields:raise ValueError('no viable Cartesian directions from either model')
                    dt.append(Directions(w,gold,fields));model.append(info)
                    print('FINITE_SHARP_CARTESIAN_FIT',side,stats['start'],stats.get('end'),flush=True)
                    pp=np.unique(np.r_[np.pi*np.asarray(fit_cfg['angular_fractions']),ph])
                    rect=[]
                    for width in fit_cfg['halfwidths']:rect.extend(make_rectangles(fit_cfg['range'],pp,width,sites))
                    rr=list(dict.fromkeys(rect))
                    covers.append(book.unit('rational triangle-free polynomial target moments with true material clock',
                            [F.tag(),rr,fit_cfg['eta'],fit_cfg['subdivisions']],lambda:Cover(F,rr,fit_cfg['eta'],fit_cfg['subdivisions'])))
                rec=dict(level=il,it=it,models=model);state['models'].append(rec);save()
                Z=Pair(*dt);before=areas(S,covers,D0)
                def debt(observations):
                    return max(0.,*[max(a['max_lower'],a['max_upper'],a['largest_edge_row'],a['actual_intrinsic_chord_row']) for a in observations])
                peak0=debt(before);best=None
                def attempt(name,d):
                    nonlocal best,pending
                    wall=1.;off=0
                    for i,w in enumerate(dt):
                        endi=off+Z.widths[i];dr=float(d[endi-w.basis.n:endi].sum())
                        if dr>0:wall=min(wall,(w.limits[1]-w.lift_end)/dr)
                        if dr<0:wall=min(wall,(w.limits[0]-w.lift_end)/dr)
                        off=endi
                    if wall<=0 or not np.any(d):return
                    x=wall*d
                    try:
                        Y=Z.trial(x)
                        if sha(raw(Y.tag()))==sha(raw(center.tag())):
                            state.setdefault('unchanged_proposals',[]).append(name);save();return
                        v,_,scores=body(Y,gs,ph);after=areas(Y,covers,max(u['D'] for u in v))
                        decrease=all(a+fit_cfg['merit_weight']*debt(after)<b+fit_cfg['merit_weight']*peak0-c['minimum_decrease']
                                         for a,b in zip(scores,base,strict=True))
                        physical=all(e['duplicates']==0 and e['seam']<c['seam_limit'] and
                                     e['stationary_cap_six_error']<c['seam_limit'] and e['grip_over_D']>=.2 and
                                     all(k==2 for k in e['topology']) for e in v)
                        score=max(scores)+fit_cfg['merit_weight']*debt(after)
                        row=dict(name=name,eligible=bool(decrease and physical),observed=[compact(e) for e in v],
                                  area_debt=debt(after),true_areas=report_areas(after),scores=scores)
                        if row['eligible'] or name.startswith('finite Cartesian correction'):
                            rr=.1*max(a['D'] for a in v)
                            row['actual_working_grid_blocks']=[[book.unit(
                                'both sharp Hessian blocks after the finite spatial step and the new physical cap rotation',
                                [w.tag(),F.tag(),g.id,list(ph),rr],lambda w=w,g=g:actual_blocks(w,g,ph,rr))
                                for g in gs] for w in Y.sides]
                        state['trials'].append(row);save()
                        print('ACTUAL_MOVED_BOUNDARY_AND_BOTH_PHYSICAL_HALVES',name,row['eligible'],row['area_debt'],
                              [[e['eta'],e['curvature_ratio'],e['squared_ball_margin'],e['best_phase_separation']] for e in row['observed']],flush=True)
                        if row['eligible'] and (best is None or score<best):
                            best=score;op=[]
                            for i,b in enumerate(np.split(x,[Z.widths[0]])):
                                w=dt[i];n=len(w.fields);co=np.einsum('k,kij->ij',b[:n],w.fields)
                                op.append(dict(knots=r['breaks'],angles=r['angles'],previous_cap=center.sides[i].q.tolist(),
                                               cap=Y.sides[i].q.tolist(),coeff=co.tolist()))
                            pending=(Y,dict(scene=sha(raw(Y.tag())),previous=sha(raw(center.tag())),sides=op,trial=row))
                    except FAIL as exc:state['trials'].append(dict(name=name,error=repr(exc)));save()
                # Pay at least one actual finite replay before building the large physical Jacobian.
                seed=np.zeros(Z.basis.count);off=0
                for i,w in enumerate(dt):
                    al=model[i]['axes']
                    select=min(range(len(al)),key=lambda j:max(al[j]['actual_lower'],al[j]['actual_upper'],al[j]['actual_edge']))
                    seed[off+select]=1.;off+=Z.widths[i]
                spectral_seed=np.zeros(Z.basis.count);off=0
                for side,w in enumerate(dt):
                    idx=model[side]['spectral_index']
                    if idx is not None:spectral_seed[off+idx]=1.
                    off+=Z.widths[side]
                if np.any(spectral_seed):
                    attempt('finite Cartesian correction from both sharp spectral blocks',r['first_scale']*spectral_seed)
                attempt('first physical replay of the two selected area directions',r['first_scale']*seed)
                chk=book.unit('signed position and all five derivative checks for both cap and area directions',
                               [Z.tag(),gs[0].id,c['signed_step']],lambda:verify(Z,gs[0],c['signed_step']))
                rec['complete_columns']=chk;save()
                if chk['max']<=c['signed_tolerance']:
                    _,rows,_=body(Z,gs,ph,True)
                    scales=np.concatenate([np.r_[np.ones(len(w.fields)),np.full(w.basis.count,r['pose_trust'])] for w in dt])
                    rows=[(k,z,dc*scales) for k,z,dc in rows]
                    for costs in r['objectives']:
                        dx,lp=book.unit('entire active curvature, both ball orders and fixed metric across the two patches',
                                [Z.tag(),[g.id for g in gs],list(ph),costs,r],lambda:solve_step(rows,len(scales),costs,1.,c['regularize'],GROUPS))
                        rec.setdefault('physical_lp',[]).append(lp)
                        if dx is not None:
                            for frac in r['fractions']:attempt('combined boundary-plus-cap direction x '+str(frac),frac*dx*scales)
                for frac in r['fractions']:
                    if frac!=r['first_scale']:
                        if np.any(spectral_seed):attempt('standalone three-coordinate Hessian correction x '+str(frac),frac*spectral_seed)
                        attempt('standalone boundary motion x '+str(frac),frac*seed)
                if pending is None:break
                S,h=pending;pending=None;state['accepted'].append(h);save();hold()
        state['status']='complete finite boundary-area family'
    except Budget as e:
        if pending is not None:S,h=pending;state['accepted'].append(h)
        state.update(status='science budget',next_unit=str(e))
    except Exception as e:state.update(status='scientific exception',error=repr(e));raise
    finally:
        book.limit=end
        try:
            g=hold()
            def snapshot(w,y,p,beta,n):
                C=Cloud(w,g,beta);return dict(complete_six=C.Y,triangles=C.faces)
            state['meshes']=write_meshes(S,g,[0.,np.pi/2,np.pi],out,snapshot)
        except (Budget,*FAIL) as e:state['terminal_error']=repr(e)
        save();print('SPECTRAL_CARTESIAN_AND_BOUNDARY_AREA_FULL_SHELL_FINAL',state.get('status'),len(state['accepted']),
                     len(state['trials']),sum(book.calls.values()),sum(book.work.values()),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--config',required=True,type=Path);p.add_argument('--inputs',required=True,nargs='+',type=Path)
    p.add_argument('--output',required=True,type=Path)
    t=p.parse_args();run(json.loads(t.config.read_bytes()),t.inputs,t.output)
