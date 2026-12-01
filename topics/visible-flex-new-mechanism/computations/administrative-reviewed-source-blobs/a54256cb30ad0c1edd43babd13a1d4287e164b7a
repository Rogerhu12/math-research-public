"""Restore a named real endpoint archive and continue its two legs on the same frozen metric."""
import argparse
import json
from pathlib import Path
import time
from r935_restore_one_frozen_projective_material_and_its_actual_cartesian_polynomials import ProjectiveWorld
from r935_continue_the_two_returned_octic_states_by_free_positive_temporal_numerators import OcticWorld
from r935_directed_endpoints_of_both_full_material_time_numerators import FullEndpoint
from r935_directed_full_rational_time_endpoints_on_the_octic_closed_sphere import OcticEndpoint
from r935_a_bounded_circular_residue_seed_on_the_projective_material import extend
from r935_continue_real_rational_endpoint_fields_with_two_transverse_material_clocks import run


def main(cfg,folder,out):
    out.mkdir(parents=True,exist_ok=True);cost={};io=0
    meta=dict(status='opening the indicated immutable archives',records={},costs=cost)
    start=time.monotonic_ns()
    def pay(name,fn):
        now=time.monotonic_ns()
        try:return fn()
        finally:cost[name]=time.monotonic_ns()-now
    def save():
        nonlocal io
        total=time.monotonic_ns()-start-io
        meta.update(preparation_ns=total,unclassified_preparation_ns=total-sum(cost.values()))
        now=time.monotonic_ns()
        try:
            tmp=out/'recovery.tmp';tmp.write_text(json.dumps(meta,separators=(',',':'))+'\n');tmp.replace(out/'recovery.json')
        finally:io+=time.monotonic_ns()-now
    def load_report(path):
        nonlocal io
        now=time.monotonic_ns()
        try:return json.loads(path.read_text())
        finally:io+=time.monotonic_ns()-now
    def read(name,receipt):
        doc=load_report(folder/(name+'.json'))
        if 'fixed_metric_sha256' in doc and 'metric' in receipt and doc['fixed_metric_sha256']!=receipt['metric']:
            raise ValueError('wrong material identity in '+name)
        fee=doc['exclusive_science_ns']
        if fee<receipt.get('last_printed_fee_ns',0) or ('cost_ns' in receipt and fee!=receipt['cost_ns']):
            raise ValueError('archive cost mismatch in '+name)
        if fee<0:raise ValueError('negative archived science cost')
        meta['records'][name]=dict(archive=receipt['artifact'],sha256=receipt['sha256'],exclusive_science_ns=fee)
        return doc
    save()
    try:
        cont=read('continuation',cfg['continuation'])
        original=read('original',cfg['ancestors']['original'])
        if sum(int(v[1]) for v in cont['costs'].values())!=cont['exclusive_science_ns']:
            raise ValueError('the source endpoint cost table does not balance')
        for i,b in enumerate(cont['branches']):
            if 'endpoint' in b:
                rows=[q for side in b['true_radius_finite_reads'] for q in side]
                print('ARCHIVED_RATIONAL_BRANCH',i,b['parent_index'],b['class_name'],b['accepted'],
                     b['endpoint']['diameter_upper'],b['endpoint']['lower_ratio'],max(q['curvature_ratio'] for q in rows),
                     min(q['ball_gap'] for q in rows),flush=True)
        if cfg['family']=='octic':
            admin=load_report(folder/'continuation_preparation.json')
            if admin['fixed_metric_sha256']!=cont['fixed_metric_sha256'] or admin['original_fee']!=original['exclusive_science_ns']:
                raise ValueError('incorrect original octic restore record')
            prep=admin['new_restore_science_ns'];split=sum(admin['common_costs'].values())
            if prep<split or prep<0:raise ValueError('invalid prior reconstruction charge')
            meta['archived_original_preparation_ns']=prep
            print('ARCHIVED_OCTIC_ORIGINAL_FEE',prep,split,cont['exclusive_science_ns'],flush=True)
        if cont['reuse_cost_ns']!=original['exclusive_science_ns']:
            raise ValueError('restart attached to a different original fee')
        if cfg['family']=='projective':
            w=pay('restore projective profile, full Jacobi polynomials and physical parent controls',lambda:ProjectiveWorld(original))
            endpoint_type=FullEndpoint
        else:
            donor=read('donor',cfg['ancestors']['donor'])
            if original['source']['artifact']!=cfg['ancestors']['donor']['artifact'] or original['source_cost_ns']!=donor['exclusive_science_ns'] or original['source']['metric']!=donor['fixed_metric_sha256']:
                raise ValueError('wrong donor for the frozen octic')
            w=pay('restore octic profile, full position and all three archived donor displacements',lambda:OcticWorld(original,donor))
            transfer=w.transfer
            def endpoint_type(world,A,B):return OcticEndpoint(world,A,B,transfer)
        if w.digest!=cont['fixed_metric_sha256'] or cont['status']!='completed':
            raise ValueError('incomplete source continuation or different fixed common metric')
        grids=[pay('native and conjugate material chart '+str(j),lambda g=g:w.chart(g)) for j,g in enumerate(cfg['grids'])]
        w,grids=pay('restore tagged Cartesian scalar channels on the new complete chart pair',
                    lambda:extend(w,grids))
        meta.update(status='restored',material=w.digest,complete_prior_records=[
            [i,b['class_name'],b['accepted']] for i,b in enumerate(cont['branches']) if 'endpoint' in b]);save()
    except Exception as err:meta.update(status='restore failed',error=repr(err));save();raise
    print('CROSSED_CLOCK_RESTORED',json.dumps(meta['records'],separators=(',',':')),meta['preparation_ns'],flush=True)
    run(w,grids,cont,cfg,out,endpoint_type)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for v in ('config','input','output'):p.add_argument('--'+v,type=Path,required=True)
    args=p.parse_args();main(json.loads(args.config.read_text()),args.input,args.output)
