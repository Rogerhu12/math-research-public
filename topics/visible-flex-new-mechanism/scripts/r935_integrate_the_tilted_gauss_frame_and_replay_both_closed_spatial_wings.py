"""Shoot the full physical waist frame and fit both folded meridians on the measured 48-operation shell."""
import argparse
from fractions import Fraction
from hashlib import sha256
from pathlib import PurePosixPath
from zipfile import ZipFile
import json
from pathlib import Path
import numpy as np

from r885_complete_named_scientific_operands import raw,sha,put
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import Material
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_solve_the_cross_shoulder_splines_and_opposite_image import grid,solve_step
from r935_follow_the_actual_marked_extrema_and_ball_partners import measured
from r935_actual_joint_cap_and_three_coordinate_frame_steps import Directions
from r935_solve_the_two_stationary_grip_poses_and_the_complete_curvature_contacts import compact,loss,GROUPS
from r935_genuine_free_cap_flux_and_two_rim_harmonic_reconstruction import RouteBasis
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import fit
from r935_independent_spatial_wings_and_complete_ordered_contacts import Pair,Cloud,observe
from r935_solve_for_two_spatially_independent_annuli_and_true_cap_placements import verify
from r935_recover_measured_sharp_hessian_and_polygon_boundary_steps import restore
from r935_shoot_the_true_waist_frame_to_the_entire_folded_return import stages
from r935_full_cartesian_steps_for_the_two_sharp_covariant_hessian_blocks import tensors,summary as spectral_summary

FAIL=(ValueError,ArithmeticError,np.linalg.LinAlgError)


def regions(W,g,phases,limits):
    angles=np.unique(np.mod(np.concatenate([g.p+t for t in phases]),2*np.pi))
    y,p=np.meshgrid(g.y,angles,indexing='ij');Y=W.orbit(y,p,0.)['six']
    D,_,_,m,_=W.base.radial_data(g.y)
    T=Y[:,:,1:3]/np.stack((m,D),axis=1)[:,None,:,None]
    R=T@T.swapaxes(-2,-1)-np.eye(2);ev=np.linalg.eigvalsh(R);res=[]
    for a,b in zip(limits[:-1],limits[1:],strict=True):
        inside=(g.y>=a)&(g.y<=b)
        if not np.any(inside):continue
        w=np.max(abs(ev[inside]),axis=-1)
        i,j=np.unravel_index(np.argmax(w),w.shape)
        res.append(dict(interval=[a,b],eta=float(w[i,j]),raw_label=[float(g.y[inside][i]),float(angles[j])],
                        extremal_actual_relative_Gram=R[inside][i,j].tolist(),
                        absolute_component_max=np.max(abs(R[inside]),axis=(0,1)).tolist()))
    return res


def run(c,files,out):
    out.mkdir(parents=True,exist_ok=True);book=PublicRun(c['seconds'],c['cache_mb']);F=Material(book,c['panels'])
    failed=c.get('failed_shoulder_evaluation')
    old_archive=files[-1] if failed else None
    S,bud,hist,parent=restore(F,c,files[:-1] if failed else files);common=float(c['uniform_weak_floor']);lift=c['admissible_lift']
    if not 0<Fraction.from_float(common)<(min(Fraction(47,40),Fraction.from_float(47/40))+Fraction.from_float(lift[0]))/5:
        raise ValueError('invalid radius floor from the two stationary regions')
    screen=dict(c['extra_rows'],active_per_group=c['active_per_group'],common_radius_floor=common,
                diameter_upper=float(Fraction(bud['ten_over_rootK_upper'])))
    state=dict(material=F.tag(),initial=sha(raw(S.tag())),source=parent,accepted=[],trials=[],models=[],held=[],
               continuous=False,whole_qualification=False)
    if failed:
        if old_archive.stat().st_size!=failed['size'] or sha256(old_archive.read_bytes()).hexdigest()!=failed['sha256']:
            raise ValueError('different complete failed shoulder archive')
        with ZipFile(old_archive) as archive:
            names=[n for n in archive.namelist() if PurePosixPath(n).name=='summary.json']
            if len(names)!=1:raise ValueError('expected a single saved failed numerical summary')
            old=json.loads(archive.read(names[0]))
        if (old['initial']!=state['initial'] or old['scene']!=state['initial'] or old['material']!=state['material']
            or old['error']!=failed['terminal_error'] or old['accepted'] or old['trials']
            or [sum(old['calls'].values()),sum(old['costs'].values())]!=failed['charged']):
            raise ValueError('failed archive has another material, spatial state, exit point or cost')
        kept=old['held'][-1]
        if kept['scene']!=state['initial']:raise ValueError('old independent read covers a different spatial body')
        state['held'].append(kept)
        hist=list({sha(raw(row)):row for row in [kept['whole']['peak'],*hist]}.values())
        parent=dict(parent,watchpoints=sorted({tuple(p) for p in parent['watchpoints']}|
                     {tuple(row['raw_label']) for wing in kept['regions'] for row in wing}))
        state['previous_measured_work']=dict(receipt=failed,calls=old['calls'],costs=old['costs'],reuse=old['reuse'],
              mesh_reference=old.get('meshes'),independent_read_reused=True)
        print('REUSED_TRUE_48_OPERATION_INDEPENDENT_SHELL',kept['scene'],compact(kept['whole']),failed['charged'],flush=True)
    def save():
        state.update(scene=sha(raw(S.tag())),poses=[[w.angle_end,w.lift_end] for w in S.sides],
                     calls=dict(book.calls),costs=dict(book.work),reuse=dict(book.reuse));put(out/'summary.json',state)
    def actual(Y,gs,ph,j=False,full=False):
        data=[book.unit('complete two-wing physical shell after the equatorial Gauss shot and the common Cartesian correction',
                [Y.tag(),g.id,list(ph),screen,j,full],lambda g=g:observe(Y,g,ph,dict(screen,physical_each_phase=full),j)) for g in gs]
        old=[book.unit('recorded material and physical partners following the new full-waist evolution',
                [Y.tag(),v,j],lambda v=v:measured(Y,v,j,mesh_type=Cloud)) for v in hist]
        values=[v for v,_ in data]
        return values,[row for _,rs in data+old for row in rs],loss(Y,values,[v for v,_ in old],c['merit'])
    def region_rows(Y,g,ph):
        return [book.unit('true spatial Gram on each central and outer material interval',
                [w.tag(),F.tag(),g.id,list(ph),c['intervals']],lambda w=w:regions(w,g,ph,c['intervals'])) for w in Y.sides]
    def original_peaks(Y,tau):
        if not parent['watchpoints']:return []
        y,p=np.array(parent['watchpoints']).T
        return [book.unit('spectral and three Gram errors at the previous actual working and independent shoulder labels',
                [w.tag(),F.tag(),parent['watchpoints'],tau],
                lambda w=w:spectral_summary(*tensors(w,y,p),tau,y,p)) for w in Y.sides]
    def hold():
        g=grid(F,c['holdout'],'independent complete through-shoulder waist shells');ph=np.pi*np.asarray(c['holdout_phases'])
        if (state['held'] and state['held'][-1]['scene']==sha(raw(S.tag())) and
            sha(raw(state['held'][-1]['whole']['grid']))==sha(raw(g.id))):
            return g
        vals=actual(S,[g],ph,False,True)[0][0];r=region_rows(S,g,ph)
        state['held'].append(dict(scene=sha(raw(S.tag())),whole=vals,regions=r,spectral_at_inherited_peaks=original_peaks(S,.1*vals['D'])));save()
        print('GAUSS_EQUATOR_SHELL_INDEPENDENT',len(state['accepted']),compact(vals),r,flush=True)
        return g
    pending=None;deadline=book.limit;book.limit-=c['terminal_reserve']
    try:
        hold()
        for level,C in enumerate(c['levels']):
            gs=[grid(F,v,'tilted equatorial full-ring shooting candidate '+str(level)) for v in C['grids']]
            ph=np.pi*np.asarray(C['phases'])
            for it in range(C['rounds']):
                center=S;before,_,baseline=actual(S,gs,ph);tau=.1*max(v['D'] for v in before)
                cfg=dict(C['shoulder'],current_working_radius=tau,witness_radii=sorted({v[0] for v in parent['watchpoints']}))
                dt=[];caps=[];models=[];ins=[];tabs=[]
                for i,W in enumerate(S.sides):
                    tables,poses,meta=book.unit('actual equatorial frame, independent cap endpoint shooting and spatial controls across the full shoulder',
                                                [W.tag(),F.tag(),cfg],lambda W=W:stages(W,cfg))
                    b=RouteBasis(C['breaks'],C['angles'],tables);fields=[]
                    for j in range(len(tables)):
                        h=np.zeros((b.raw.size,3));h[b.bulk.raw.size+j]=1.;fields.append(h)
                    dt.append(Directions(W,b,fields));caps.append(poses);tabs.append(tables)
                    ins.append(len(tables));models.append(dict(prototype=meta,cartesian_prediction=[]))
                    print('TRUE_EQUATORIAL_SHOT_AND_FOLDED_RETURN',i,meta['whole_shoot'],flush=True)
                Z=Pair(*dt);rec=dict(level=level,it=it,models=models);state['models'].append(rec);save()
                best=None
                if not any(v['available'] for m in models for v in m['prototype']['finite_table_end_debits']):break
                def attempt(label,d):
                    nonlocal best,pending
                    wall=1.;off=0
                    for i,W in enumerate(dt):
                        end=off+Z.widths[i];rate=float(d[end-W.basis.n:end].sum())
                        if rate>0:wall=min(wall,(W.limits[1]-W.lift_end)/rate)
                        if rate<0:wall=min(wall,(W.limits[0]-W.lift_end)/rate)
                        off=end
                    if not np.any(d) or wall<=0:return
                    x=d*wall
                    try:
                        Y=Z.trial(x)
                        if sha(raw(Y.tag()))==sha(raw(center.tag())):return
                        vals,_,scores=actual(Y,gs[:1],ph)
                        first=vals[0]
                        first_ok=(first['duplicates']==0 and first['grip_over_D']>=.2 and first['seam']<c['seam_limit']
                                  and first['stationary_cap_six_error']<c['seam_limit'] and all(k==2 for k in first['topology']))
                        if (not first_ok or scores[0]>=baseline[0]-c['minimum_decrease']) and not label.startswith('complete Gauss'):
                            state['trials'].append(dict(method=label,eligible=False,reason='first complete working shell gate',scores=scores,
                                                        working=[compact(first)]));save()
                            print('FIRST_WORKING_SHOULDER_REJECTION',label,scores[0],baseline[0],compact(first),flush=True);return
                        second,_,qscore=actual(Y,gs[1:],ph);vals+=second;scores+=qscore
                        ok=all(v['duplicates']==0 and v['grip_over_D']>=.2 and v['seam']<c['seam_limit'] and
                                v['stationary_cap_six_error']<c['seam_limit'] and all(k==2 for k in v['topology']) for v in vals)
                        passed=bool(ok and all(a<b-c['minimum_decrease'] for a,b in zip(scores,baseline,strict=True)))
                        row=dict(method=label,eligible=passed,scores=scores,working=[compact(v) for v in vals],
                                 spectral_at_inherited_peaks=original_peaks(Y,.1*max(v['D'] for v in vals)))
                        if passed or label.startswith('complete Gauss'):
                            row['actual_regions']=region_rows(Y,gs[0],ph)
                        state['trials'].append(row);save()
                        print('COMPLETE_SHOULDER_AND_HARD_CAP_TRIAL',label,passed,
                              [[v['eta'],v['curvature_ratio'],v['squared_ball_margin'],v['best_phase_separation']] for v in row['working']],flush=True)
                        if passed and (best is None or max(scores)<best):
                            best=max(scores);ops=[];step=len(state['accepted'])
                            for i,dx in enumerate(np.split(x,[Z.widths[0]])):
                                n=len(dt[i].fields);q=np.einsum('k,kij->ij',dx[:n],dt[i].fields);paths=[]
                                for j,tbl in enumerate(tabs[i]):
                                    name=f'gauss-shot-{step}-{i}-{j}.npz';np.savez_compressed(out/name,y=tbl.y,c=tbl.c);paths.append(name)
                                ops.append(dict(previous_cap=center.sides[i].q.tolist(),cap=Y.sides[i].q.tolist(),tables=paths,
                                             knots=C['breaks'],angles=C['angles'],coeff=q.tolist()))
                            pending=(Y,dict(previous=sha(raw(center.tag())),scene=sha(raw(Y.tag())),sides=ops,trial=row))
                    except FAIL as e:state['trials'].append(dict(method=label,error=repr(e)));save()
                def direction(j,fac,bulk=0.):
                    d=np.zeros(Z.basis.count);off=0
                    for i,W in enumerate(dt):
                        n=len(W.fields);d[off+j]=fac;d[off+n:off+Z.widths[i]]=fac*caps[i][j]
                        if bulk and n>ins[i]:d[off+ins[i]]=bulk
                        off+=Z.widths[i]
                    return d
                # An actual complete replacement is tested even if its Cartesian derivative model has not improved.
                for j,frac in C['opening_trials']:
                    if any(j>=n for n in ins):continue
                    info=[m['prototype']['finite_table_end_debits'][j] for m in models]
                    if all(not v['available'] for v in info):
                        print('UNAVAILABLE_WHOLE_SHOULDER_PROPOSAL',j,[v.get('error') for v in info],flush=True);continue
                    attempt('complete Gauss '+info[0]['method']+' '+str(frac),direction(j,frac))
                # The actual whole-shell replays above precede any Cartesian fit or physical Jacobian.
                if c.get('include_additional_frame_fit',True):
                    frame_sides=enumerate(center.sides)
                else:frame_sides=()
                for i,W in frame_sides:
                    h=dt[i];b=h.xyz;fields=list(h.fields);j=C['repair_variant']
                    d=np.zeros(len(fields)+W.basis.count);d[j]=C['repair_fraction']
                    d[len(fields):]=C['repair_fraction']*caps[i][j]
                    mid=h.trial(d);models[i]['center']=sha(raw(mid.tag()))
                    samples=[(g.y,np.unique(np.mod(np.concatenate([g.p+t for t in ph]),2*np.pi))) for g in gs]
                    for rho in C['frame_weights']:
                        try:
                            q,inf=book.unit('whole two-jet correction at the actual through-shoulder spatial prototype',
                                [mid.tag(),b.bulk.name,[g.id for g in gs],list(ph),tau,rho,C],
                                lambda rho=rho:fit(mid,samples,b.bulk,1/tau,rho,2,C['damping'],C['bulk_trust'],C['fit_iterations']))
                        except FAIL as exc:
                            models[i]['cartesian_prediction'].append(dict(reason=repr(exc)));continue
                        v=np.zeros((b.raw.size,3));v[:b.bulk.raw.size]=q;fields.append(v)
                        models[i]['cartesian_prediction'].append(inf)
                    dt[i]=Directions(W,b,fields)
                Z=Pair(*dt);save()
                for f in C['repair_scales']:
                    if any(len(w.fields)>ins[i] for i,w in enumerate(dt)):
                        attempt('Cartesian repair around new prototype '+str(f),direction(C['repair_variant'],C['repair_fraction'],f))
                check=book.unit('actual signed derivative of both through-shoulder shells and their stationary caps',
                            [Z.tag(),gs[0].id,c['signed_step']],lambda:verify(Z,gs[0],c['signed_step']))
                rec['joint_differential']=check;save()
                if check['max']<=c['signed_tolerance']:
                    _,rows,_=actual(Z,gs,ph,True)
                    scale=np.concatenate([np.r_[np.ones(len(h.fields)),np.full(h.basis.count,C['pose_trust'])] for h in dt])
                    rows=[(k,v,u*scale) for k,v,u in rows]
                    for objective in C['objectives']:
                        dx,status=book.unit('joint registered Cartesian, spherical-frame and stationary cap proposal with both physical contact orders',
                            [Z.tag(),[g.id for g in gs],list(ph),objective,C],lambda:solve_step(rows,len(scale),objective,1.,c['regularize'],GROUPS))
                        rec.setdefault('lp',[]).append(status)
                        if dx is not None:
                            for f in C['lp_scales']:attempt('combined Gauss transport, Cartesian field and two real cap displacements '+str(f),f*dx*scale)
                if pending is None:break
                S,op=pending;pending=None;state['accepted'].append(op);save();hold()
        state['status']='finite Gauss transports and physical recovery completed'
    except Budget as e:
        if pending is not None:S,op=pending;state['accepted'].append(op)
        state.update(status='science budget',next_unit=str(e))
    except Exception as e:state.update(status='scientific exception',error=repr(e));raise
    finally:
        book.limit=deadline
        try:
            g=hold()
            def snap(s,y,p,beta,n):
                M=Cloud(s,g,beta);return dict(complete_six=M.Y,triangles=M.faces)
            if failed and sha(raw(S.tag()))==state['initial'] and state['previous_measured_work']['mesh_reference']:
                state['retained_meshes_in_previous_archive']=failed['artifact']
            else:state['meshes']=write_meshes(S,g,[0.,np.pi/2,np.pi],out,snap)
        except (Budget,*FAIL) as e:state['terminal_error']=repr(e)
        save();print('REGISTERED_EQUATORIAL_GAUSS_TRANSPORT_AND_BOTH_FOLDED_WINGS_FINAL',state.get('status'),len(state['accepted']),
                     len(state['trials']),sum(book.calls.values()),sum(book.work.values()),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--config',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
    p.add_argument('--inputs',nargs='+',type=Path,required=True);a=p.parse_args();run(json.loads(a.config.read_bytes()),a.inputs,a.output)
