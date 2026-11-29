"""Run 116: fair three-family whole-shoulder search and read-only frozen physical refinements."""
import argparse
import json
from pathlib import Path
import numpy as np
from r930_s_section_and_true_caps import Geometry,START,L,B
from r930_all_branch_scalar_inverse import Branch,extend
from r930_sewn_cartesian_world import World
from r930_whole_sphere_observations import Grid,observations,identify,write


def error(exc):
    return dict(type=type(exc).__name__,message=str(exc))


def emit(kind,**row):
    print(json.dumps(dict(event=kind,**row),sort_keys=True,default=lambda z:z.item(),
                     allow_nan=False),flush=True)


def saveword(path,word):
    np.save(path,np.asarray(word,dtype='<f8'),allow_pickle=False)
    return identify(path)


def extrema(rows):
    def numbers(selector):
        out=[]
        for row in rows:
            try:x=selector(row)
            except (TypeError,KeyError):continue
            if x is not None and np.isfinite(x):out.append((float(x),float(row['phase'])))
        return out
    fields=dict(whole_gram=lambda r:r['whole_gram'],principal=lambda r:r['principal'],
                inverse_normal_chord=lambda r:r['ordered_chords']['maximum'],
                tangent_intrusion=lambda r:r['signed_balls']['tangent_intrusion'],
                scalar=lambda r:r['normal_equation']['max_scalar'],
                signed_area_error=lambda r:r['normal_equation']['max_signed_density_error'],
                raw_cap_position=lambda r:r['normal_equation']['unsewn']['raw_cap_position_error'],
                actual_cap_repair=lambda r:r['normal_equation']['unsewn']['correction_position'],
                held_support=lambda r:r['whole_image']['fixed_frame_support_lower'],
                quotient_diameter=lambda r:r['finite_shape']['diameter_quotient_lower'])
    ans={}
    for key,func in fields.items():
        vals=numbers(func);ans[key]=list(max(vals)) if vals else None
    area=numbers(lambda r:r['min_area']);ans['min_area']=list(min(area)) if area else None
    return ans


def compare_world(a,b):
    # Common native labels on both traversals, on both longitudinal arms and
    # both actual axial sides. The reference has its own recorded discrepancy.
    v=np.unique(np.r_[np.linspace(0.,START[-1],19),a.g.marks])
    field=np.zeros(6); ref=np.zeros(6)
    for sign in (-1.,1.):
        sa=sign*a.g.orig.get(v)[:,1]; sb=sign*b.g.orig.get(v)[:,1]
        for arm in (1,-1):
            aa=a.g.sh+sa if arm==1 else 3*a.g.sh+a.g.side-sa
            bb=b.g.sh+sb if arm==1 else 3*b.g.sh+b.g.side-sb
            u=np.unique(np.r_[np.linspace(0.,L,19),6.7,6.7+1.e-6,L-1.e-6])
            for side in (-1,1):
                X,X0=a.field(aa[:,None],u[None,:],side);Y,Y0=b.field(bb[:,None],u[None,:],side)
                field=np.maximum(field,np.max(np.linalg.norm(X-Y,axis=-1),axis=(0,1)))
                ref=np.maximum(ref,np.max(np.linalg.norm(X0-Y0,axis=-1),axis=(0,1)))
    return dict(physical_cartesian_six_jets=field.tolist(),actual_initial_six_jets=ref.tolist())


def one_phase(geo,point,config,t,grid,folder,full,mesh):
    w=World(geo,point,float(t),config)
    rec=observations(w,grid,mesh,full)
    name='phase-'+format(float(t),'.9f')+'.json'
    ref=write(folder/name,rec)
    return rec,ref,w


def passes(geo,word,config,times,folder,full=False,meshtimes=(),previous_level=None):
    folder.mkdir(exist_ok=True,parents=True);grid=Grid(geo,config['mesh_s'],config['mesh_u'])
    rows=[];refs=[];errors=[];meshes=[];compare=[];time_steps=[]
    prev=None
    for t in times:
        m=folder/('closed-sphere-'+format(float(t),'.9f')+'.ply.gz') if any(abs(t-v)<1.e-12 for v in meshtimes) else None
        try:
            row,ref,current=one_phase(geo,word,config,t,grid,folder,full,m)
            rows.append(row);refs.append(ref)
            if m is not None and row.get('mesh') is not None:meshes.append(row['mesh'])
        except Exception as exc:
            errors.append(dict(phase=float(t),where='actual normal development or complete Cartesian sphere',error=error(exc)))
            continue
        if previous_level is not None:
            try:
                pg,pc=previous_level;other=World(pg,word,float(t),pc)
                compare.append(dict(phase=float(t),**compare_world(current,other)))
            except Exception as exc:
                compare.append(dict(phase=float(t),error=error(exc)))
        if full and prev is not None:
            try:
                time_steps.append(dict(from_phase=prev.t,to_phase=float(t),**compare_world(current,prev)))
            except Exception as exc:
                time_steps.append(dict(from_phase=prev.t,to_phase=float(t),error=error(exc)))
        prev=current
    def bound(entries):
        good=[z for z in entries if 'physical_cartesian_six_jets' in z]
        if not good:return None
        return dict(physical_cartesian_six_jets=np.max([z['physical_cartesian_six_jets'] for z in good],axis=0).tolist(),
                    reference_six_jets=np.max([z['actual_initial_six_jets'] for z in good],axis=0).tolist())
    crefs={}
    if compare:crefs['same_word_spatial']=write(folder/'same-word-spatial-refinement.json',compare)
    if time_steps:crefs['same_word_temporal']=write(folder/'same-word-temporal-increments.json',time_steps)
    regions={}
    for row in rows:
        for name,reg in row['regions'].items():
            dst=regions.setdefault(name,{})
            for k in ('gram','principal'):
                if k not in dst or reg[k]>dst[k][0]:dst[k]=[reg[k],row['phase'],reg.get('gram_material') if k=='gram' else None]
    return dict(requested=len(times),real_phases=len(rows),phase_errors=errors,
                independent_measurement_errors=[dict(phase=r['phase'],errors=r['errors']) for r in rows if r['errors']],
                extrema=extrema(rows),regions=regions,raw_phase_identities=refs,meshes=meshes,
                spatial_comparisons=crefs,spatial_sixjet_max=bound(compare),temporal_sixjet_max=bound(time_steps))


def train(geo,config,word,seed,addnoise):
    phases=np.linspace(.9/config['training_phases'],.9,config['training_phases'])
    rng=np.random.default_rng(seed);branches=[]
    for idx in range(12):
        initial=word[idx].copy()
        try:
            prob=Branch(geo,idx,initial.shape,phases,config)
            start=initial
            if addnoise:
                trial=start+config['seed_scale']*rng.standard_normal(start.shape)
                try:prob.residual(trial.ravel());start=trial
                except ValueError:pass
            candidate,data=prob.solve(start);word[idx]=candidate
            branches.append(data)
        except Exception as exc:
            branches.append(dict(branch=idx,error=error(exc),retained_input_branch=True))
    return word,branches


def run_family(spec,family,folder):
    folder.mkdir(exist_ok=True,parents=True)
    all_reports=[];winner=None
    for level,conf in enumerate(spec['levels']):
        config={**family,**conf,'column_step':spec['column_step'],'seed_scale':spec['seed_scale']}
        geo=Geometry(level)
        seeds=family['seeds'] if level==0 else [winner['seed']]
        candidates=[]
        for seed in seeds:
            stage=len(all_reports)
            name=f'{stage:02d}-{family["name"]}-level-{level}-seed-{seed}'
            target=folder/name;target.mkdir(exist_ok=True)
            word=extend(None if level==0 else winner['word'],(12,*config['word']))
            word,branches=train(geo,config,word,int(seed),level==0)
            wid=saveword(target/'point.npy',word)
            attempt=dict(requested=config['valid'],real_phases=0,phase_errors=[],extrema={},regions={})
            try:
                attempt=passes(geo,word,config,np.linspace(0,1,config['valid']),target/'validation')
            except Exception as exc:
                attempt['driver_error']=error(exc)
            data=dict(stage=stage,level=level,family=family['name'],seed=seed,point=wid,branches=branches,
                      validation=attempt,finite_status='complete' if attempt['real_phases']==config['valid'] else 'partial_or_failed')
            ref=write(target/'stage.json',data)
            all_reports.append(ref);emit('real_stage',family=family['name'],level=level,seed=seed,
                    status=data['finite_status'],real_phases=attempt['real_phases'],extrema=attempt['extrema'])
            gram=attempt['extrema'].get('whole_gram') or [1.e100]
            candidates.append(dict(word=word,seed=seed,score=(-attempt['real_phases'],gram[0]),stage=ref))
        winner=min(candidates,key=lambda z:z['score'])
    frozen=saveword(folder/'frozen-word.npy',winner['word'])
    frozen_rows=[];prev=None
    for level in (1,2,3):
        config={**family,**spec['levels'][level]}
        target=folder/f'fixed-level-{level}';geo=Geometry(level)
        try:
            row=passes(geo,winner['word'],config,np.linspace(0,1,config['valid']),target,previous_level=prev)
        except Exception as exc:row=dict(real_phases=0,requested=config['valid'],driver_error=error(exc))
        row['frozen_word']=frozen;frozen_rows.append(write(folder/f'fixed-level-{level}.json',row))
        prev=(geo,config)
        emit('fixed_field',family=family['name'],level=level,real_phases=row['real_phases'],extrema=row.get('extrema'))
    final=folder/'terminal';conf={**family,**spec['levels'][-1]}
    times=np.unique(np.r_[np.linspace(0.,1.,65),spec['terminal_extra']])
    try:
        body=passes(Geometry(3),winner['word'],conf,times,final,full=True,meshtimes=spec['mesh_times'])
    except Exception as exc:body=dict(requested=len(times),real_phases=0,meshes=[],driver_error=error(exc))
    final.mkdir(exist_ok=True)
    body.update(family=family['name'],frozen_word=frozen,source_stage=winner['stage'],
                fixed_field_levels=frozen_rows,requested_mesh_times=spec['mesh_times'])
    terminal=write(final/'closed-geometry-index.json',body)
    summary=dict(family=family['name'],stages=all_reports,frozen_word=frozen,
                 independent_fixed_field_levels=frozen_rows,terminal=terminal,real_terminal_phases=body['real_phases'],
                 real_meshes=len(body['meshes']),extrema=body.get('extrema'))
    write(folder/'family-return.json',summary);emit('terminal',**summary)
    return summary


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--spec',required=True)
    parser.add_argument('--out',required=True)
    parser.add_argument('--family',default='all')
    args=parser.parse_args();spec=json.loads(Path(args.spec).read_text());out=Path(args.out)
    out.mkdir(parents=True,exist_ok=True); reports=[]
    for fam in spec['families']:
        if args.family not in ('all',fam['name']):continue
        try:reports.append(run_family(spec,fam,out/fam['name']))
        except Exception as exc:
            reports.append(dict(family=fam['name'],scientific_failure=error(exc)))
            emit('family_failure',**reports[-1])
    if not reports:raise ValueError('unknown family selector')
    write(out/'run116-return.json',dict(scientific_input=spec['science'],families=reports))


if __name__=='__main__':
    main()
