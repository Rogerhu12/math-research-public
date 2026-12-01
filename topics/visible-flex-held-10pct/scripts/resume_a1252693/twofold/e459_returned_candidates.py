"""Read and verify the actual two-sided returned e459 candidate at its exact input and emitted field."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def read(path):
    return json.loads(path.read_text())


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--joint-artifact',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--fraction',type=float,help='Select a specific accepted proposal fraction')
    a=p.parse_args()
    base=a.joint_artifact.resolve();manifest=read(base/'joint-sha256.json')
    def signed(path):
        key=path.relative_to(base).as_posix()
        if sha(path)!=manifest.get(key):raise ValueError('Digest mismatch for '+key)
        return dict(path=key,sha256=manifest[key])
    reports=[]
    for entry in read(base/'coupled-steps.json'):
        target,shell,rim=(base/entry[k] for k in ('target','ring','shoulder'))
        packet=rim/'dirichlet-001';final=read(shell/'final.json');hist=read(shell/'history.json')
        j=read(rim/'joint-readback.json');sh=read(packet/'summary.json');t=read(target)
        paths=dict(target=target,target_npz=target.with_suffix('.npz'),final=shell/'final.json',history=shell/'history.json',
                   field=shell/final['field'],geometry=shell/final['geometry'],joint=rim/'joint-readback.json',
                   shoulder_summary=packet/'summary.json',raw=packet/'state.npz',physical=packet/'physical.npz')
        proofs={k:signed(v) for k,v in paths.items()}
        def sid(k):return proofs[k]['sha256']
        if not(all(entry[k]==value for k,value in j.items()) and final in hist and final['accepted'] and final['fraction']==1
               and final['target_sha256']==sid('target') and t['packet']==sid('target_npz')
               and final['field_sha256']==j['annular_field']==sh['specification_sha256']==sid('field')
               and final['geometry_file_sha256']==j['annular_geometry_file']==sid('geometry')
               and sh['annular_metric']==j['complete_metric']==final['metric']==final['fixed_full_geometry']
               and sh['solver_success'] and sh['fixed'] and sh['quintic_sha256']==j['new_physical']==sid('physical')
               and sh['raw_sha256']==j['new_shoulder']==sid('raw') and sh['axis_support_gap']==j['G']
               and j['original_annular_equation_max']<3e-9 and j['annular_min_domain']>0 and j['angular']==4096
               and len(j['slope_gap_fourier'])==len(j['second_gap_fourier'])==33):
            raise ValueError('The target, accepted annulus, and actual shoulder readbacks name different states')
        with np.load(paths['field']) as z, np.load(paths['target_npz']) as tz:
            H=z['Hphysical'].astype('<f8');coeff=z['coefficients'].astype('<f8')
            if not(tz['Hphysical'].astype('<f8').tobytes()==H.tobytes() and z['geometry'].item()==j['complete_metric']
                   and tz['source_shoulder'].item()==t['source_shoulder'] and tz['source_tail'].item()==t['source_tail']
                   and tz['source_tangent'].item()==t['source_tangent']
                   and hashlib.sha256(H.tobytes()).hexdigest()==j['imposed_height_sha256']==t['H_sha256']
                   and [float(h).hex() for h in H]==t['target_height_hex']==final['target_height_hex']
                   and [float(h).hex() for h in sh['imposed_height']]==t['target_height_hex']
                   and [float(v).hex() for v in coeff]==t['coefficients_hex']==final['coefficients_hex']
                   and float(sh['peak']).hex()==t['peak_hex']):
                raise ValueError('Different physical boundary or macro metric')
        reports.append(dict(fraction=t['fraction'],requested_correction_fraction=t.get('original_slope_fraction'),
                            G=j['G'],q=j['q'],slope=j['slope_gap'],second=j['second_gap'],minS=final['minS'],
                            sampled_K=final['sampled_local_principal'],nonconstant_slope=j['nonconstant_slope_max'],
                            prior_seed_raw=t['source_shoulder'],current_seed_raw=sh['raw_sha256'],
                            frame_seam_verified=False,deep_at_current_U=j['new_deep_endpoint_evaluated'],
                            proofs=proofs,metric=j['complete_metric']))
    if not reports:raise ValueError('No completed physical candidate')
    if a.fraction is not None:
        reports=[r for r in reports if r['fraction']==a.fraction]
        if len(reports)!=1:raise ValueError('Requested fraction is absent or ambiguous')
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(reports,indent=2,allow_nan=False)+'\n')
    for row in reports:
        print(json.dumps({k:v for k,v in row.items() if k!='proofs'}),flush=True)

if __name__=='__main__':
    main()
