"""Register the completed original F15/M9 60-degree G3/G5 center and its actual scope."""
import argparse
import hashlib
import json
from pathlib import Path


def read(root,path,digest):
    raw=(root/path).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=digest:
        raise ValueError('Changed source document '+path)
    return json.loads(raw)


def reduce(root):
    case='fold-a60-original48-M9-actual-G3-complete-G5-433-block-continuation'
    folder='results/runs/47270394616/extension-1-'+case+'/output/'
    pair_hash='fcd533c0ac4131e6a9074dcc5654ff2068b36f3fe3d6dc37b2276e8026d8afa3'
    final_hash='ca08fd9bec4aa93cf2dd1126dcd9eb971ef237d7298b9eababbc7763abb6ba2a'
    p=read(root,folder+'rule_pair.json',pair_hash)
    m=read(root,folder+'G5/progress.json',final_hash)
    a,b=p['centers']['G3'],p['centers']['G5']
    checks=[p['angle_deg']==60,p['native_grid']==[48,128,21,5],p['reference_seed_h_mm']==.028,
            p['both_center_equations_solved'],a['status']==b['status']==m['status']=='solved',
            b['checkpoint_sha256']==m['checkpoint_sha256'],b['observation']==m['latest_observation'],
            a['order']==3,b['order']==5,p['critical_h_radial_source_2pct'],
            not p['critical_h_adjacent_angular_2pct'],not p['source_side_brackets_verified'],
            not p['adjacent_radial_space_at_M9_measured']]
    checks.extend(a[k]==b[k]==m[k] for k in ('x_sha256','h_mm','C_mm','K','M'))
    if not all(checks):
        raise ValueError('Wrong original near-full fold or scope')
    assessments={}
    for tag,item in [('G3',a),('G5',b)]:
        obs=item['observation']
        if not (obs['fixed_section_minimum_resolved'] and obs['fixed_section_lambda_min']>1e-7
                and obs['projected_inf']<=m['solver_tolerances']['inner']):
            raise ValueError('The registered source fixed section was unresolved')
        assessments[tag]={k:obs[k] for k in ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs',
            'interior_abs','projected_inf','force_N','k_N_per_mm','fixed_section_lambda_min','fixed_section_lambda_max')}
    return dict(schema='q151-a60-original-M9-F15-complete-source-fold-v1',
        run=47270394616,job=144831388266,case=case,source_sha='10299d12c452c9e5233a92c7642a3bd5ac608cd3',
        artifact=15813861865,ZIP_SHA256='3bd00fc23dee2141ba2280e4edea15a03e2ad8c31e1f677af628e2895c602f6c',
        ZIP_bytes=924200918,official_manifest_metadata=dict(bytes=407085,git_blob_sha1='29314971e9d03abc44fb1e6f04a7da09ec10e0f1'),
        authoritative_small_documents={folder+'rule_pair.json':pair_hash,folder+'G5/progress.json':final_hash},
        original_fixed_control='48 radial / 128 angular native grid and its two original material rings',
        material_ring_q=m['original_ring_q'],meridional_K=65,angular_M=9,phase_dictionary='original F15',
        critical_h_mm=m['h_mm'],C_mm=m['C_mm'],x_sha256=m['x_sha256'],
        fixed_section_directions=3712,source_assessments=assessments,
        source_G3_G5=p['source_center_observables'],critical_h_G3_G5=p['source_rule_h_and_C']['h_mm'],
        critical_h_M7_M9=p['angular_M7_to_M9']['h_mm'],new_side_brackets_measured=False,
        includes_one_added_material_phase_chord=False,
        scope='Fold of the near-full local equilibrium branch within the original F15 displacement space.')


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument('--out',type=Path)
    a=ap.parse_args()
    target=a.out or a.base/'results/fold_actual_a60_original_F15_M9_complete_source_4f20805d.json'
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(json.dumps(reduce(a.base),indent=2)+'\n')
