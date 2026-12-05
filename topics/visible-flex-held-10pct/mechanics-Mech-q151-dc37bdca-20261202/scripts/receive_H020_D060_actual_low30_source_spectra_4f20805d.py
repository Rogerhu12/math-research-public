"""Read two existing fixed-phase 30-degree tangents from their original numerical archives."""
import argparse
import hashlib
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as source


def registered(spec):
    return source.original(source.BASE / spec[0], spec[1])


def digest_array(array):
    return hashlib.sha256(np.ascontiguousarray(array).tobytes()).hexdigest()


def collect(case, entry, archive, folder):
    config = json.loads(registered(case['original_registration']))
    spec = config['history_point']
    point = json.loads(registered(case['source_point']))
    previous = json.loads(registered(case['previous_point']))
    check = source.require
    check(case['source_point'][1] == spec['members'][spec['point']] and
          case['previous_point'][1] == spec['members'][spec['previous']] and
          point['field']['x_sha256'] == spec['x_sha256'] and
          point['actual_previous_parent']['document_sha256'] == case['previous_point'][1] and
          point['actual_previous_parent']['field'] == previous['field'] and
          point['actual_previous_parent']['node_contract'] == previous['node_contract'] and
          (previous['index'],previous['degree'],point['index'],point['degree']) == (5,25.,6,30.) and
          point['contract'] == spec['history_contract'] and point['source_stationarity_both'] and
          point['control'] == {'degree':30.,'target_mm':None}, 'Different 25-to-30 history state')
    names = set(archive.namelist())
    check(len(names)==len(archive.namelist()), 'Duplicate archive members')
    folder.mkdir(parents=True,exist_ok=True)
    def get(name, keep=False):
        data = archive.read(name)
        if keep:
            target = folder / name
            target.parent.mkdir(exist_ok=True,parents=True)
            target.write_bytes(data)
        return json.loads(data), source.digest(data)

    result = dict(label=case['label'], body=spec['body'], h_mm=spec['h_mm'], degree=30.,
                  x_sha256=spec['x_sha256'], measured_point=case['source_point'], producer=case['case'], job_id=case['job_id'], archive_id=case['archive_id'],
                  archive_sha256=case['archive_sha256'], archive_bytes=case['archive_bytes'],
                  source_commit=case['source_commit'], sources={}, full_tangent_classification=None)
    if 'incomplete.json' in names:
        result['original_stop'], result['original_stop_sha256'] = get('incomplete.json')
    if 'low30_fixed_phase_inertia.json' not in names:
        result['status']='original_summary_absent'
        return result
    report,sig = get('low30_fixed_phase_inertia.json',True)
    node,nsig = get('tangent_identity.json',True)
    check(report['size'] == node['size'] == point['size'] == spec['body'] and
          report['h_mm'] == node['h_mm'] == point['h_mm'] == spec['h_mm'] and
          report['field'] == node['field'] == point['field'] and report['control'] == node['control'] == point['control'] and
          report['previous_parent'] == point['actual_previous_parent'] and report['original_source'] == spec['producer'] and
          report['source_members'] == spec['members'] and
          node['entry_sha256'] == entry[1] and node['plan_sha256'] == case['original_registration'][1] and
          node['point_sha256'] == case['source_point'][1] and node['history_contract'] == point['contract'] and
          report['new_equilibrium_solves'] == report['new_natural_integrals'] == 0 and
          len(report['sixjet_relative']) == 6, 'Different measured field, history or tangent producer')
    result.update(summary_sha256=sig, identity_sha256=nsig, C0_mm=report['C0_mm'],
                  actual_forces=report['G3_G5_source'], sixjet_relative=report['sixjet_relative'])
    for tag,order,blocks in [('G3',3,328),('G5',5,556)]:
        force=report['G3_G5_source'][tag]
        check(force['C_mm']>0 and force['g_inf']<=config['stationarity_gate'] and
              node['force_sha256'][tag]==point[tag+'_force']['g_payload_sha256'] and
              node['field']['x_sha256']==point[tag+'_force']['x_sha256'],
              'Different current force or amplitude interior')
        prefix='source_tangents/'+tag+'/'
        row=report['tangents'].get(tag)
        index_path=prefix+'states/blocks/full_section/index.json'
        out={}
        result['sources'][tag]=out
        if index_path in names:
            index,idx_sha=get(index_path)
            check(index['phase']=='full_section' and index['total']==blocks and 0<=index['completed']<=blocks,
                  'Different source derivative cursor')
            out['source_blocks']=dict(completed=index['completed'],total=index['total'],
                index_sha256=idx_sha,contract_sha256=index['contract_sha256'])
        if not row:
            out['complete']=False
            continue
        out.update(status=row['status'], complete=row['complete'])
        if not row['complete']:
            continue
        check(row['document']==prefix+'tangent.json','Unexpected tangent member')
        t,tsig=get(row['document'],True)
        gen=t['generalized']
        rule=next(rule for rule in node['source_rules'] if rule['order']==order)
        physical=t['phase_only_interior']
        check(tsig==row['sha256'] and t['x_sha256']==spec['x_sha256'] and t['source_rule']==rule and
              t['control']==point['control'] and t['C_mm']>0 and t['source_stationarity']['stationarity_pass'] and
              not t['source_stationarity']['active_C_nonnegative'] and
              t['complete'] and t['actual_complete_H_blocks_preserved'] and gen['all_modes_assembled'] and
              t['physical_coordinates']==3009 and
              t['all_feasible_coordinates']==gen['n']==row['dimension']==physical['whole_fixed_S_tangent']==3002 and
              row['physical']==physical and physical['C_positive'] and physical['amplitude_is_free'] and
              t['case']=='positive_low30' and t['classification']==row['classification'] and
              t['archived_gradient_relative_replay']==row['force_replay'] and
              t['source_blocks']['full_section']['index_sha256']==out['source_blocks']['index_sha256'] and
              t['source_blocks']['full_section']['completed_blocks']==out['source_blocks']['completed']==blocks,
              'Different fixed-phase tangent, source or field')
        model=source.digest(json.dumps(dict(parent=node,rule=rule,label=tag),sort_keys=True).encode())
        saved,ssig=get(prefix+'complete_spectrum.json')
        binding=saved['binding']
        data=archive.read(prefix+'complete_spectrum.npz')
        check(saved['all_modes'] and model==t['identity']==binding['identity'] and
              binding['x_sha256']==spec['x_sha256'] and binding['dimension']==3002 and
              binding['H0_sha256']==node['natural_H_sha256'] and
              binding['H_sha256']==t['assembly']['symmetric_H_sha256'] and
              source.digest(data)==saved['npz_sha256']==t['completed_spectral_cache']['npz_sha256'],
              'Different stored eigensystem or physical derivatives')
        with np.load(io.BytesIO(data),allow_pickle=False) as arrays:
            lam=arrays['eigenvalues'];mode=arrays['lowest_physical_dx']
            check(lam.shape==(3002,) and np.isfinite(lam).all() and np.all(np.diff(lam)>=0) and
                  mode.shape==(3009,) and digest_array(mode)==saved['physical_mode_sha256'] and
                  digest_array(lam)==saved['eigenvalues_sha256']==gen['eigenvalues_sha256'] and
                  gen['lambda_min']==row['lambda_min']==lam[0] and gen['lambda_max']==lam[-1] and
                  gen['lowest_ten']==lam[:10].tolist() and gen['lowest_eigenpair_residual']==row['lowest_residual'],
                  'The raw source eigenvalues differ from the reported inertia')
            tolerance=gen['sign_gate']
            check(tolerance==config['spectral_sign_gate'] and
                  gen['negative']==row['negative']==int(np.count_nonzero(lam < -tolerance)) and
                  gen['near_zero']==row['near_zero']==int(np.count_nonzero(abs(lam)<=tolerance)),
                  'The stored inertia differs at the original sign resolution')
        out.update(classification=t['classification'],dimension=gen['n'],negative=gen['negative'],
                   near_zero=gen['near_zero'],lambda_min=gen['lambda_min'],lambda_max=gen['lambda_max'],
                   lowest_residual=row['lowest_residual'],force_replay=row['force_replay'],
                   spectrum_index_sha256=ssig,spectrum_npz_sha256=saved['npz_sha256'],
                   eigenvalues_sha256=saved['eigenvalues_sha256'],tangent_sha256=tsig,
                   free_amplitude_derivative_N=physical['amplitude_first_variation_N'],
                   phase_reaction_N=physical['phase_constraint_reaction_N'],torque_Nm=physical['reported_torque_Nm'])
    if all(v['complete'] for v in result['sources'].values()):
        coarse,fine=(result['sources'][tag]['classification'] for tag in ('G3','G5'))
        klass=coarse if coarse==fine else 'source_signs_disagree_or_unresolved'
        check(klass==report.get('two_source_classification'),'Different joint source classification')
        result['full_tangent_classification']=klass
        result['status']='read_both_original_source_spectra'
    else:
        result['status']='partial_original_source_tangents'
    return result


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    a=parser.parse_args()
    plan=json.loads(source.original(source.BASE/a.registration,a.sha256))
    registered(plan['archive_reader']);registered(plan['original_entry'])
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    rows=[]
    for case in plan['cases']:
        with TemporaryDirectory(dir=a.grid_dir) as tmp:
            path=Path(tmp)/'numerical.zip'
            source.archive_download(case,path)
            with ZipFile(path) as archive:
                row=collect(case,plan['original_entry'],archive,a.out/case['label'])
        rows.append(row)
        source.save(a.out/'actual_low30_spectra_readback.json',rows)
        print(json.dumps(row,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    main()
