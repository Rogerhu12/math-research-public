"""Continue the five fixed half-amplitude measurements using the observed 53-array material frame."""
import json
from pathlib import Path
import shutil
import time
import numpy as np

import amplitude_archived_canonical_material_frame_4f20805d as archived
import amplitude_H060_five_joint_half_material_corrections_4f20805d as joint
import amplitude_radial_finish_4f20805d as pieces
import fold_source_blocks_4f20805d as blocks
from fold_wall_complete_material_virtual_work_4f20805d import forces

survey,radial,require=joint.survey,joint.radial,joint.require


def g3_replay(a,old,canonical,oldsolver,row_data,rule,xs,past,identity,tmp):
    """A changed native-row signature gets a direct G3 force on each original field in both coordinate systems."""
    folder=a.out/'initial_gradient_replay'
    folder.mkdir(exist_ok=True)
    file=folder/'G3.npz'
    manifest=None
    if a.resume:
        run,attempt,case,_,_=a.resume.split('/')
        manifest=json.loads((a.base/f'results/runs/{run}/extension-{attempt}-{case}/run.json').read_bytes())
        key='initial_gradient_replay/G3.npz'
        if key in manifest['outputs'] and not file.exists():
            found,_=archived.archive.fetch_members(a,a.resume,[key],tmp)
            shutil.copyfile(found/key,file)
    state=dict(old_gradient=np.zeros((5,2985)),canonical_gradient=np.zeros((5,3009)),energies=np.zeros((5,2)),
               minarea=np.full(5,np.finfo(float).max))
    first=0
    if file.is_file():
        with np.load(file,allow_pickle=False) as z:
            require(str(z['signature'])==identity,'Different force replay or physical frame')
            first=int(z['done'])
            require(0<first<=328,'Invalid source force replay cursor')
            for name,blank in state.items():
                v=z[name]
                require(v.shape==blank.shape and v.dtype==blank.dtype and np.isfinite(v).all(),'Invalid stored '+name)
                state[name]=v.copy()
    labels=blocks.spans(rule)
    require(len(labels)==328 and rule.meta['order']==3,'Wrong source gradient rule')
    for count,(chart,side,sl) in enumerate(labels[first:],first+1):
        tile=pieces.ChartBlock(rule,chart,side,sl)
        (b,j,sign),=radial.SplitQuadrature(old,tile,False).blocks()
        (c,jc,sg),=radial.SplitQuadrature(canonical,tile,False).blocks()
        joint.union.same_bulk(b,c)
        require(sg==sign and (b.h,b.Cm,b.Cb)==(c.h,c.Cm,c.Cb) and
                max(np.max(abs(u-v))/max(1.,np.max(abs(v))) for u,v in
                    [(j,jc),(b.s.weights,c.s.weights),*zip(b.grid.y0,c.grid.y0,strict=True)])<=1e-9,
                'Different source material in the two coordinate systems')
        for i,x in enumerate(xs):
            _,f,em,eb,jac=forces(b,x)
            state['energies'][i]+=(em.sum(),eb.sum())
            state['old_gradient'][i]+=b.basis.adj(f)
            state['canonical_gradient'][i]+=c.basis.adj(f)
            state['minarea'][i]=min(state['minarea'][i],float(np.min(jac/j)))
        if count%8==0 or count==328 or time.monotonic()>=a.deadline:
            joint.metric.sweeps.write_npz(file,signature=identity,done=count,**state)
            if count<328 and time.monotonic()>=a.deadline:raise TimeoutError('Saved initial force replay at G3 block '+str(count))
    fields=[]
    recent=[]
    for i,((previous_o,previous_c,log),x,point) in enumerate(zip(past,xs,row_data,strict=True)):
        go=state['old_gradient'][i]
        gc=state['canonical_gradient'][i]
        obs=radial.assess(old,oldsolver,point['row'],x,go)
        saved=point['original']['G3']
        energy=state['energies'][i]/1000
        require(state['minarea'][i]>0 and obs['constraint_pose_pass'] and obs['stationarity_pass'] and
                abs(obs['C_reaction_N']-saved['C_reaction_N'])<1e-7 and abs(obs['torque_Nm']-saved['torque_Nm'])<1e-8
                and all(abs(v-saved[k])<=max(1e-12,1e-8*abs(saved[k])) for k,v in zip(('membrane_J','bending_J'),energy,strict=True)),
                'The original field, source energies or reactions did not replay on the registered controls')
        record=dict(log,old_gradient_sha256=radial.digest(go),canonical_gradient_at_original_field_sha256=radial.digest(gc))
        fields.append((go,gc,record))
        recent.append(dict(degree=point['row']['degree'],actual_field_sha256=radial.digest(x),
           old_source_force_sha256=log['old_gradient_sha256'],current_old_force_sha256=record['old_gradient_sha256'],
           canonical_source_force_sha256=log['canonical_gradient_at_original_field_sha256'],
           current_canonical_force_sha256=record['canonical_gradient_at_original_field_sha256'],
           old_force_max_difference=float(np.max(abs(go-previous_o))),canonical_force_max_difference=float(np.max(abs(gc-previous_c))),
           current_original_energies_J=energy.tolist(),current_original_force_N=obs['C_reaction_N']))
    radial.save(folder/'receipt.json',dict(signature=identity,from_block=first,total=328,checkpoint_sha256=radial.sha(file),fields=recent))
    return fields


def run(a,p,tmp):
    archived.install(a,p['archived_native_frame'],tmp,p['first_point'])
    physical={}
    restore_history=archived.proxy(survey.history,prepared_model=archived.prepare)
    actual_spaces=archived.bind(survey.spaces,history=restore_history)
    def spaces(*args):
        setup=actual_spaces(*args)
        for i,k in ((0,'old'),(1,'solver'),(2,'canonical'),(6,'records')):
            physical[k]=setup[i]
        return setup
    def parents(a,p,tmp,rules,inputs,xs):
        spec=p['work']
        run_id,att,case,_,_=spec['producer'].split('/')
        path=a.base/f'results/runs/{run_id}/extension-{att}-{case}'
        mf=joint.signed(a,path/'run.json',spec['manifest_sha256'])
        baseline=joint.signed(a,spec['parent_plan'],spec['parent_plan_sha256'])
        argv=mf['job']['args']
        require(mf['source_sha']==spec['source_sha'] and mf['solver_step']=='success' and
                argv[argv.index('--plan-sha')+1]==spec['parent_plan_sha256'] and
                all(p[k]==baseline[k] for k in ('degrees','first_point','legacy_plan_sha256','captured_native_grid')),
                'Different source survey or half-amplitude controls')
        def read(n):
            return joint.signed(a,path/'output'/n,mf['outputs'][n]['sha256'])
        summary=read('half_amplitude_phase_work_summary.json')
        original=read('survey_identity.json')
        prev=original['inputs']
        require(inputs['original']['old_reference_sha256']==prev['original']['old_reference_sha256']
                and all(inputs[k]==prev[k] for k in ('dictionary_sha256','canonical_reference_sha256'))
                and original['contract']==summary['contract'],'Changed signed source chart or natural quadratic form')
        row_names=('original_native_physical_rows_sha256','canonical_native_physical_rows_sha256')
        exact=all(inputs[k]==prev[k] for k in row_names)
        physical['rows_exact']=exact
        radial.save(a.out/'initial_control_rows.json',dict(source={k:prev[k] for k in row_names},
            current={k:inputs[k] for k in row_names},all_row_hashes_equal=exact,
            initial_force_source='original same-frame force' if exact else 'current G3 replay on all five original fields'))
        if exact:return joint.load_parent(a,p,tmp,rules,inputs,xs)
        names=[f'source_work/G{rule.meta["order"]}.npz' for rule in rules]
        local,proof=archived.archive.fetch_members(a,spec['producer'],names,tmp)
        result={}
        for rule,name in zip(rules,names,strict=True):
            label='G'+str(rule.meta['order'])
            fields=[]
            rows=read(label+'_five_field_work.json')['fields']
            official=summary['source_rules'][label]
            require(official['rule']==rule.meta and proof['members'][name]==official['sha256'],'Wrong measured source grid or force file')
            with np.load(local/name,allow_pickle=False) as z:
                require(str(z['contract'])==joint.nested.signature(dict(contract=summary['contract'],rule=rule.meta))
                    and int(z['done'])==official['total_blocks']==(328 if label=='G3' else 556),'Incomplete prior source pass')
                for i,(degree,x) in enumerate(zip(survey.ANGLES,xs,strict=True)):
                    item=rows[str(degree)]
                    go=z['old_gradient'][i].copy();gc=z['canonical_gradient'][i].copy()
                    require(item['legacy_field']['field']['x_sha256']==radial.digest(x) and
                        item['old_gradient_sha256']==radial.digest(go) and item['canonical_gradient_at_original_field_sha256']==radial.digest(gc)
                        and summary['fields'][str(degree)]['two_rule_rejection'],'Wrong historical source force identity')
                    fields.append((go,gc,item))
            result[label]=fields
        sig=joint.nested.signature(dict(physical_source=spec['manifest_sha256'],capture=a.archived_material[1]['npz_sha256'],
            current_rows=[inputs[k] for k in row_names],x=[radial.digest(x) for x in xs],rule=rules[0].meta))
        result['G3']=g3_replay(a,physical['old'],physical['canonical'],physical['solver'],physical['records'],
                                rules[0],xs,result['G3'],sig,tmp)
        return result,proof
    def force(*args,**kwargs):
        if not physical['rows_exact']:
            # The former G5 gradient is historical when the control-row arithmetic differs.
            # Always evaluate the final source on this frame, including an unchanged Cartesian x.
            kwargs['previous']=None
            args=args[:6]
        return joint.source_at(*args,**kwargs)
    def point(*args,**kwargs):
        doc=archived.bind(joint.point,source_at=force)(*args,**kwargs)
        doc['G3_correction_used_saved_initial_old_and_canonical_forces']=physical['rows_exact']
        doc['initial_G3_force_provenance']='original source archive' if physical['rows_exact'] else 'current signed-frame source read'
        radial.save(args[1]/'result.json',doc)
        return doc
    def restore(a,identity,tmp):
        if not a.resume:return
        run_id,att,case,_,_=a.resume.split('/')
        mf=json.loads((a.base/f'results/runs/{run_id}/extension-{att}-{case}/run.json').read_bytes())
        if 'joint_identity.json' in mf['outputs']:
            joint.restore(a,identity,tmp)
        else:
            require('initial_gradient_replay/G3.npz' in mf['outputs'] and
                    mf['script_sha256']==radial.sha(Path(__file__)),'No signed numerical prefix for this continuation')
    archived.bind(joint.run,survey=archived.proxy(survey,spaces=spaces),load_parent=parents,restore=restore,point=point)(a,p,tmp)


if __name__=='__main__':
    import py_compile
    for name in (__file__,archived.__file__):py_compile.compile(name,doraise=True)
    archived.bind(joint.main,run=run)()
