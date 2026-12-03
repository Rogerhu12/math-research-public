"""Bind the two signed original-48 equilibria and the 60-degree partial center to its actual shared reference."""
import argparse
import hashlib
import json
from pathlib import Path


SIXTY='47180386168/1/fold-source-a60-actual-original48-K65-M5-to-M7/15775505382/f01746ae01c17b022f99d9649638a4311d39481c1732619b44c7b340f986c800'
MANIFEST='8eda78abd817c9346b8830fee94372fe25c0ff81fb5da93ef2f4cffc0a85c145'
REQUEST='parameters/fold_source_a60_K65_original48_actual_M5_to_M7_4f20805d.json'
COMPONENT='reference_matrices/original48_M7_components.json'
PAIR='3ed48ba9f8475ab28d4f3735808c6366af2ea65b7b319f7b1901cf02fdb40fe0'
MODEL_INPUTS={
  45:('parameters/fold_a45_K65_original48_actual_lower_side_4f20805d.json','center'),
  30:('parameters/fold_actual_a30_original48_K81_two_sides_4f20805d.json','parent')}
NEW81=('fold_K81_M7_shared_reference','fold_K81_angular_deformed_border','fold_K81_original48_M5_to_M7_center',
       'fold_K81_original48_angular_inputs','fold_wall_K81_native_reference_border','fold_K65_original48_M5_to_M7_center')


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def need(ok,why):
    if not ok:raise ValueError(why)


def signed(base,path,checksum):
    f=base/path
    need(sha(f)==checksum,'Different signed physical input '+path)
    return json.loads(f.read_bytes())


def output(base,name,v):
    dest=base/name;dest.parent.mkdir(exist_ok=True,parents=True)
    dest.write_text(json.dumps(v,indent=2)+'\n')
    return sha(dest)


def root_of(producer):
    run,att,case,_,_=producer.split('/')
    return f'results/runs/{run}/extension-{att}-{case}/'


def main(base):
    current=root_of(SIXTY)
    mf=signed(base,current+'run.json',MANIFEST)
    p=signed(base,REQUEST,'6a534aeb39a7e3f7a25331ef041eaad864b8bcdd43a8a88ce66e94882b504086')
    need(mf['solver_step']=='success' and mf['job']['script']=='fold_K65_original48_M5_to_M7_center_4f20805d.py' and
         mf['script_sha256']=='e6c3bcc996fdd6097cb65ea89021976d7a8e52561db5e80d0b70c470536037aa',
         'Different first angular calculation')
    pair=signed(base,current+'output/rule_pair.json',PAIR)
    need(mf['outputs']['rule_pair.json']['sha256']==PAIR and not pair['both_center_equations_solved'] and
         list(pair['centers'])==['G3'],'Different true 60-degree outcome')
    src=pair['centers']['G3'];obs=src['observation'];field=mf['outputs'][src['checkpoint_file']]
    need(src['status']=='outer_iteration_budget' and obs['outer']==12 and obs['all_fixed_coefficients']==2932 and
         field['sha256']==src['checkpoint_sha256'] and field['npy_raw_payload_sha256']['x.npy']==src['x_sha256'] and
         abs(obs['force_N'])>1e-7 and obs['fixed_section_lambda_min']>0,'Different or terminal source section')
    ptr_sha=mf['outputs'][COMPONENT]['sha256']
    ptr=signed(base,current+'output/'+COMPONENT,ptr_sha)
    need(ptr['done']==ptr['total']==464 and mf['outputs']['reference_matrices/'+ptr['state']+'/index.json']['sha256']==ptr['index_sha256'],
         'Actual original-48 reference components have not returned in full')
    shared=dict(producer=SIXTY,manifest_sha256=MANIFEST,pointer_sha256=ptr_sha)
    rec=dict(producer=SIXTY,source_revision=mf['source_sha'],entry_sha256=mf['script_sha256'],manifest_sha256=MANIFEST,
       source_pair_sha256=PAIR,source_progress_sha256=mf['outputs']['G3/progress.json']['sha256'],prior_M5=pair['original'],
       true_last_G3=src,returned_G5=False,M7_center_converged=False,shared_native_components=dict(shared,pointer=ptr),
       scope='The 60-degree G3 center has exhausted its first 12 outer steps. Its true saved state can continue. The shared natural matrices are complete.')
    output(base,'results/fold_a60_original48_K65_M7_actual_first_budget_received_4f20805d.json',rec)
    jobs=[dict(name='fold-a60-original48-K65-M7-continue-actual-G3-budget',script=mf['job']['script'],
               args=[*mf['job']['args'],'--resume',SIXTY])]
    for angle,(previous,role) in MODEL_INPUTS.items():
        side=json.loads((base/previous).read_bytes())
        ref=side[role]
        prod=ref['producer']
        folder=root_of(prod)
        manifest=signed(base,folder+'run.json',ref.get('receipt_sha256',ref.get('manifest_sha256')))
        m=manifest['outputs']
        old_pair=signed(base,folder+'output/rule_pair.json',m['rule_pair.json']['sha256'])
        need(m['rule_pair.json']['sha256']==ref.get('report_sha256',ref.get('pair_sha256')) and
             old_pair['source_center_h_adjacent_2pct'] and old_pair['all_complete_fixed_sections_positive'] and
             old_pair['angle_deg']==angle and old_pair['original_control_grid']==[48,128,21,5] and
             old_pair['source_plan_sha256']==side['model_plan_sha256'],'Different accepted M5 center')
        K=old_pair['target_K']
        need(K==(65 if angle==45 else 81),'Wrong meridian level for the independent angular change')
        stages={}
        for lab,point in old_pair['centers'].items():
            state=point['checkpoint_file'];d=Path(state).parent.parent
            pr=(d/'progress.json').as_posix();index=(d/'states/blocks/full_section/index.json').as_posix()
            need(point['status']=='solved' and point['x_sha256']==ref['x_sha256'] and
                 m[state]['sha256']==point['checkpoint_sha256'] and m[state]['npy_raw_payload_sha256']['x.npy']==ref['x_sha256'] and
                 m[pr]['sha256']==point['progress_sha256'],'Different source parent or canonical progress')
            stages[lab]=dict(field=state,npz_sha256=m[state]['sha256'],progress=pr,progress_sha256=m[pr]['sha256'],
                             index=index,index_sha256=m[index]['sha256'])
        c=old_pair['centers']['G5']
        parent=dict(producer=prod,receipt_sha256=sha(base/(folder+'run.json')),rule_pair_sha256=m['rule_pair.json']['sha256'],
                    x_sha256=c['x_sha256'],h_mm=c['h_mm'],C_mm=c['C_mm'])
        operators=dict(p['additional_source'])
        if K==81:
            for name in NEW81:
                path='scripts/'+name+'_4f20805d.py'
                operators[path]=sha(base/path)
        q=dict(degree=angle,original_ring=[48,128],K=K,M=[5,7],fold_plan=side['model_plan'],
                fold_plan_sha256=side['model_plan_sha256'],parent=parent,stages=stages,existing_components=shared,
                additional_source=operators)
        name=f'parameters/fold_a{angle}_original48_K{K}_M7_actual_shared_reference_4f20805d.json'
        h=output(base,name,q)
        jobs.append(dict(name=f'fold-a{angle}-original48-K{K}-M5-to-M7-shared-natural',script=f'fold_K{K}_original48_M5_to_M7_center_4f20805d.py',
            args=['--cache','{cache}','--grid-dir','{grid}','--out','{out}','--request',name,'--request-sha',h,'--minutes','278']))
    output(base,'parameters/fold_actual_original48_M7_three_jobs_4f20805d.json',dict(jobs=jobs))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    main(parser.parse_args().base)
