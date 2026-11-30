"""Resume the actual registered shell through directional finite area, second-form, and ordered-ball steps."""
import argparse
import json
from hashlib import sha256
from fractions import Fraction
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

import numpy as np

from r851_native_paid_book import aid,ClockStop
from r938_actual_steps_on_the_registered_shell_with_finite_curvature_and_open_tangents import (
    ROOT,setup,read,selected,prepare,actual_material,operator,save_json,ID,full_ring_operators,
    identical_stationary_blocks,same_input_observers,signed_contacts,stable_segments,driver,
    make_models,good,summary,observe_full,renew,WORLD,SIZE,Candidate,dataset,compact_previous,
    collect,operands,physical_frames,read_parent,finite_lines)
from r938_actual_common_direction_steps_for_signed_balls_and_the_entire_second_form import sweep
from r938_registered_spatial_step_under_finite_principal_curvature_cones import evaluate


def archived_compact_decisions(state,grids,cfg):
    """Decode the exact original acceptance predicate using its saved measurements."""
    from math import pi
    labels=('diameter to fixed radius','maximum absolute principal curvature times radius',
            'maximum ordered signed normal-ball ratio','mixed disk and rim lower bound',
            'marked-region separation','opposite full-triangle witness','held-set diameter')
    cover=('moving source, negative ball','stationary source, negative ball',
           'moving source, positive ball','stationary source, positive ball')
    phases=list(cfg['phases'])+[pi/8];n=len(phases)
    base=state['initial_geometry'];g=np.asarray(base['gates']).reshape(4,-1)
    if g.shape[1]!=11*n:raise ValueError('different original gate layout')
    old_ratios=[Fraction(j['stats']['PL_ratio_lower']) for j in grids]
    head=np.where(g<=1.,1.,g*(1+cfg['geometry_relative_slack']))+1.e-12
    decisions=[]
    for record in state.get('repair_comparisons',[]):
        if 'whole' not in record:
            decisions.append(dict(index=record['index'],domain_error=record.get('domain_error')));continue
        trial=record['whole'];v=np.asarray(trial['gates']).reshape(4,-1);failed=[]
        for i,j in np.argwhere(v>head):
            i=int(i);j=int(j)
            if j<7*n:ph,ix=divmod(j,7);name=labels[ix]
            else:ph,ix=divmod(j-7*n,4);name='stationary-partner enclosure, '+cover[ix]
            failed.append(dict(model=i//2,grid=i%2,phase=phases[ph],field=name,old=float(g[i,j]),
                               trial=float(v[i,j]),allowed=float(head[i,j])))
        for key,slack in [('eta','peak_slack'),('rms','independent_slack')]:
            old=np.asarray(base[key]);new=np.asarray(trial[key]);bound=old*(1+cfg[slack])+1.e-13
            for i in np.flatnonzero(new>bound):
                failed.append(dict(model=int(i)//2,grid=int(i)%2,field=key,old=float(old[i]),
                                   trial=float(new[i]),allowed=float(bound[i])))
        ratios=[Fraction(s) for s in record['two_orbit_lower']]
        orbit=[dict(grid=j,old=str(b),trial=str(x),required=str(min(Fraction(3,10),b)),passed=x>=min(Fraction(3,10),b))
               for j,(x,b) in enumerate(zip(ratios,old_ratios,strict=True))]
        recomputed=not failed
        if recomputed!=record['original_four_chart_comparison']:raise ValueError('different archived whole-shell gate decoding')
        decision=dict(index=record['index'],failed=failed,old_four_chart_pass=recomputed,orbit=orbit,
                      support_gain=(record['transition_curvature_ratio']<=1.00001 and record['original_curvature_ratio']<1.),
                      strict_worst_geometry_gain=bool(np.max(v)<np.max(g)-1.e-8))
        decisions.append(decision)
        print('R938_ARCHIVED_COMPACT_REJECTION_COMPONENTS',json.dumps(decision),flush=True)
    return decisions


def current_source(single_path,previous,curvature,job,cfg):
    z,c,grids,prior,marks,reopen,_=read_parent(single_path,previous,job['previous_schedule'])
    data=curvature.read_bytes();spec=job['curvature_parent']
    if len(data)!=spec['bytes'] or sha256(data).hexdigest()!=spec['sha256']:
        raise ValueError('different finite-curvature artifact')
    with ZipFile(BytesIO(data)) as arc:
        def exact(name):
            paths=[n for n in arc.namelist() if n.rsplit('/',1)[-1]==name]
            if len(paths)!=1:raise ValueError('missing unique current '+name)
            return arc.read(paths[0])
        state=json.loads(exact('finite-curvature-shell-state.json'))
        if state['base_q']!=aid(z) or state['fixed_material']!=ID or state['world']!=WORLD:
            raise ValueError('different material or underlying shell coordinates')
        new=np.asarray(state['correction'],float).reshape(SIZE)
        if not np.isfinite(new).all():raise ValueError('nonfinite source coordinates')
        accepted=state['whole_accepted'];patches=state.get('retained_patches',[])
        whole=state.get('retained_whole') or (accepted[-1]['whole'] if accepted else prior)
        source_decisions=archived_compact_decisions(state,grids,cfg)
        new_grids=[]
        if state.get('complete'):
            for j in (0,1):
                with np.load(BytesIO(exact('finite-curvature-orbit-'+str(j)+'.npz')),allow_pickle=False) as g:
                    if not np.array_equal(new,g['correction']) or not np.array_equal(z,g['base_q']):
                        raise ValueError('different material or shape on saved mesh')
                    st=state['retained_orbit'][j]
                    if aid(g['t'])!=st['true_radial_labels'] or aid(g['phi'])!=st['angular_labels']:
                        raise ValueError('different source material mesh')
                    new_grids.append(dict(vertices=g['vertices'],faces=g['faces'],piece=g['labels'],
                                          t=g['t'],phi=g['phi'],stats=st))
            grids=new_grids;reopen=False
        elif patches or not np.array_equal(c,new):
            reopen=True
        receipt=dict(run=spec['run'],archived_compact_decisions=source_decisions,prior_accepted=len(accepted),prior_units=state.get('new_units'),
                     prior_exclusive_seconds=state.get('new_exclusive_seconds'),prior_stage=state.get('stage'),
                     prior_complete=state.get('complete'),prior_error=state.get('error'),q=aid(z),start_c=aid(new))
        covers=[]
        for record in state.get('repair_comparisons',[]):
            for p in record['patches']:
                key=[p[k] for k in ('s','p','hs','hp')]
                if key not in covers:covers.append(key)
        return z,new,patches,covers,grids,whole,reopen,receipt


def transition_grids(port,z,covers,tau):
    from r938_material_rectangle_rank_and_transition_checks_for_actual_repairs import measured,seed_grid
    from r938_single_cartesian_clock_both_complete_bridge_columns import true_material_time
    from r938_postregistered_cartesian_fields_on_both_complete_bridges import limits
    from r938_two_buffered_spaces_without_the_retired_R924_reference import EXTENSION,RING_END
    sections=[];reports=[]
    for S,p0,hs,hp in covers:
        arm=int(S>=float(RING_END));l,r=limits(arm);origin=float((EXTENSION,RING_END)[arm])
        for j,(nr,na) in enumerate(((13,19),(18,26))):
            sr=np.linspace(-1.08,1.08,nr);ap=np.linspace(-1.08,1.08,na)
            ap[1:-1]+=(.173/na if j else 0.)
            slices=np.unique(np.clip(S-origin+hs*sr,l,r))
            t=np.array([true_material_time(port,arm,si) for si in slices])
            p=np.mod(p0+2*np.arcsin(hp/2)*ap,2*np.pi)
            g=seed_grid(port,z,t,p,'retained actual transition grid')
            s0,s1=g['scales'].T;Y=g['Y']
            A=np.stack((Y[1]/s0[:,None,None],Y[2]/s1[:,None,None]),axis=-1).reshape(-1,3,2)
            report=measured(Y,g['scales'],tau,True)
            if not report['regular']:raise ArithmeticError('irregular retained support chart at '+str([S,p0,j]))
            sections.append(dict(Y=Y,A=A,t=t,p=p,arm=arm,grid='retained support '+str([S,p0,j])))
            reports.append(dict(center=[S,p0],size=[hs,hp],grid=j,**report))
    return sections,reports


def near_rank_and_curvature_marks(port,z,data,tau,per_grid):
    from r929_actual_broadened_Enneper_connector_and_whole_world import unpack
    q,a,_=unpack(z);found=[]
    for g in data:
        Y=g['Y'] if 'Y' in g else port.meridians(g['t'],g['p'],a,port.split(q)[-1])['six']
        t,p=Y[1:3];cross=np.cross(t,p);ar=np.linalg.norm(cross,axis=-1)
        if not np.isfinite(ar).all() or ar.min()<=0:
            raise ArithmeticError('zero or nonfinite tangent area on the complete registered tensor grid')
        N=cross/ar[...,None]
        dot=lambda x,y:np.einsum('...k,...k->...',x,y)
        e,f,h=dot(t,t),dot(t,p),dot(p,p)
        L,Q,G=[dot(N,y) for y in Y[3:]]
        tr=(h*L+e*G-2*f*Q)/ar**2
        det=(L*G-Q*Q)/ar**2
        k=tau*(abs(tr/2)+np.sqrt(np.maximum(0.,(tr/2)**2-det)))
        sigma=np.linalg.svd(g['A'],compute_uv=False)[:,1]
        ids=np.unique(np.r_[np.argsort(sigma)[:per_grid],np.argsort(-k.ravel())[:per_grid]])
        selected=[]
        for idx in ids:
            i,j=divmod(int(idx),len(g['p']))
            selected.append(dict(piece=1,material_time=float(g['t'][i]),material_phi=float(g['p'][j]),
                 tau_abs_k=float(k[i,j]),target_min_stretch=float(sigma[idx]),raw_six=Y[:,i,j].tolist(),
                 native_address=['registered tensor basis',g['arm'],g['grid'],i,j]))
        found.append(dict(grid=g['grid'],arm=g['arm'],phase=0.,curvatures=selected,ordered_balls=[]))
    return found


def solve(args,job):
    out=Path('r938-common-direction-shell');out.mkdir(exist_ok=True)
    cfg=read(args.config);req=read(args.request)
    z,c,patches,covers,grids,prior,reopen,receipt=current_source(args.single,args.previous,args.curvature,job,cfg)
    req['scope']['active_spatial_input']=WORLD;req['scope']['active_metric_variant']=ID
    result=dict(solver=job['solver_identity'],fixed_material=ID,world=WORLD,source=receipt,base_q=aid(z),
                correction=c.tolist(),retained_patches=patches,initial_whole=prior,whole_accepted=[],
                rounds=[],continuous_qualification=False)
    book={}
    def save(stage):
        result['stage']=stage
        if 'fresh' in book:result.update(new_units=book['fresh'].new,new_exclusive_seconds=book['fresh'].cost)
        save_json(out/'common-direction-shell-state.json',result)
    save('received actual physical parents')
    try:
        host=setup(req,cfg,ROOT,book);domain=prepare(host)
        method,sign=cfg['shoulder_constructions'][0];width,offset=cfg['transition_widths_and_six_start_offsets'][0]
        port=Candidate(host,domain,method,sign,cfg['cone_radial_cells'],cfg['angular_control_nodes'],
                       cfg['positive_length_nodes'],width,cfg['radius'],offset)
        port.set_correction(c);port.set_patches(patches)
        if reopen:grids=[renew(port,z,g) for g in grids]
        level=cfg['levels'][0];models=make_models(host,cfg,level)
        settings=[level[k] for k in ('work','independent')];tau=cfg['radius'];old=compact_previous(prior)
        for stage in range(job['directional_rounds']):
            save(['measure actual complete four-grid operands',stage])
            port.set_correction(c)
            data=[dataset(port,z,j,k) for j in (0,1) for k in (0,1)]
            guards,observations=collect(port,z,models,cfg,prior,'trial')
            for g in grids:
                extra,_=operands(port,z,g,job['sampled_yaw_for_local_contact_rows'],tau,job['contact_rows_per_group'])
                guards.extend(extra)
            supp,support_old=transition_grids(port,z,covers,tau)
            observations+=near_rank_and_curvature_marks(port,z,data+supp,tau,job['additional_each_grid'])
            frames=physical_frames(port,observations,tau)
            row=dict(stage=stage,source=aid(c),retained_supports_initial=support_old,trials=[]);result['rounds'].append(row)
            if not frames:row['reason']='no free attained physical curvature mark';break
            row['worst_actual_curvature']=max((f['source'] for f in frames),key=lambda m:m['tau_abs_k'])
            def candidates():
                axes,reports=sweep(port,observations,data,frames,guards,c,job,tau)
                return dict(directions=[dict(score=list(score),coefficients=d.tolist(),detail=detail)
                                       for score,d,detail in axes],all_sweeps=reports)
            produced=host.book.unit('R938_common_world_direction_affine_finite_complete_forms_and_ordered_chords',
                [port.port_id,aid(z),job['solver_identity'],stage],candidates)
            choices=produced['directions']
            save_json(out/('actual-directional-cuts-'+str(stage)+'.json'),produced['all_sweeps'])
            row['axes']=[p['detail'] for p in choices];accepted=False
            print('R938_COMMON_DIRECTION_CANDIDATES',stage,len(choices),
                  json.dumps([dict(axis=v['detail']['axis'],finite_bound_excess=v['detail']['actual_lmi_excess'],
                                   selection_score=v['score']) for v in choices]),flush=True)
            for k,choice in enumerate(choices):
                d=np.asarray(choice['coefficients']).reshape(SIZE)
                np.savez_compressed(out/('direction-'+str(stage)+'-'+str(k)+'.npz'),base_q=z,c=c,direction=d)
                for back in range(job['full_backtracks']):
                    h=2.**-back;v=c+h*d;vmeas=evaluate(data,frames,h*d,tau)
                    tr=dict(choice=k,alpha=h,actual_finite=vmeas,coordinates=aid(v));row['trials'].append(tr)
                    if not vmeas['regular']:continue
                    port.set_correction(v);save(['test measured whole shell',stage,k,h])
                    try:
                        _,support_new=transition_grids(port,z,covers,tau);tr['original_supports']=support_new
                        trial_mesh=[renew(port,z,g) for g in grids];dest=out/('whole-'+str(stage)+'-'+str(k)+'-'+str(back))
                        dest.mkdir(exist_ok=True);full,_=observe_full(dest,host,models,settings,port,z,cfg,save)
                    except (FloatingPointError,ArithmeticError,ValueError) as err:
                        tr['physical_domain_failure']=repr(err);continue
                    tr['whole']=summary(full)
                    source_ratios=[Fraction(g['stats']['PL_ratio_lower']) for g in grids]
                    trial_ratios=[Fraction(g['stats']['PL_ratio_lower']) for g in trial_mesh]
                    tr['actual_orbit_lowers']=[str(x) for x in trial_ratios]
                    orbital=all(x>=min(Fraction(3,10),y) for x,y in zip(trial_ratios,source_ratios,strict=True))
                    tr['original_four_grid_test']=bool(good(full,old,cfg))
                    if k==0 and back==0:
                        finite_lines(port,frames,observations,d,h,tau,max(1.,vmeas['max_ratio'])*1.00001,
                                     out/('finite-rational-physical-line-'+str(stage)+'.json'))
                    physical=float(np.max(full['geometry']))<float(np.max(old['geometry']))-1.e-8
                    metric=(float(np.max(full['eta']))<float(np.max(old['eta']))-1.e-8 and
                            float(np.max(full['geometry']))<=float(np.max(old['geometry']))+1.e-8)
                    safety=(not support_old or max(a['max_tau_k'] for a in support_new)<=max(a['max_tau_k'] for a in support_old)*1.00001)
                    tr['original_support_mesh_curvature_nondegradation']=bool(safety)
                    if orbital and safety and tr['original_four_grid_test'] and (physical or metric):
                        c=v;grids=trial_mesh;prior=tr['whole'];old=full;accepted=True
                        result['correction']=c.tolist();result['whole_accepted'].append(dict(stage=stage,coordinates=aid(c),whole=prior))
                        break
                if accepted:break
            print('R938_COMMON_DIRECTION_STATUS',stage,'updates',len(result['whole_accepted']),'full trials',
                  sum('whole' in tr for tr in row['trials']),flush=True)
            save(['end spatial round',stage,accepted])
            if not accepted:break
        result['complete']=True;result['retained_whole']=prior
        result['retained_orbit']=[g['stats'] for g in grids]
        for j,g in enumerate(grids):
            np.savez_compressed(out/('common-direction-orbit-'+str(j)+'.npz'),base_q=z,correction=c,
                                vertices=g['vertices'],faces=g['faces'],labels=g['piece'],t=g['t'],phi=g['phi'])
        save(None)
    except ClockStop:result['clock_limit']=True;save(book['fresh'].next)
    except Exception as ex:result['error']=repr(ex);save(result.get('stage'));raise
    finally:
        print('R938_COMMON_DIRECTION_FINAL',json.dumps({k:result.get(k) for k in
            ('complete','clock_limit','new_units','new_exclusive_seconds','whole_accepted','error')}),flush=True)


def main():
    p=argparse.ArgumentParser()
    for k in ('single','previous','curvature','request','config','schedule'):p.add_argument('--'+k,type=Path,required=True)
    args=p.parse_args();job=read(args.schedule);out=Path('r938-common-direction-shell');out.mkdir(exist_ok=True)
    for path,expected in job['source_sha256'].items():
        if sha256(Path(path).read_bytes()).hexdigest()!=expected:raise ValueError('different bound source '+path)
    save_json(Path('selected-actual-ray.json'),selected())
    with actual_material(out),operator(out),full_ring_operators(),identical_stationary_blocks(),same_input_observers([]),signed_contacts([]),stable_segments([]),driver.checkpoints():
        solve(args,job)


if __name__=='__main__':main()
