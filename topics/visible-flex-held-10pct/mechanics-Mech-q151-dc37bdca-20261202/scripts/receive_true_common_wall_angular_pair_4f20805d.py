"""Receive the paired material-angle test at a fixed thin-wall thickness without changing its fields."""
import argparse
import json
import math
from pathlib import Path

from receive_actual_M13_and_escape_angular_4f20805d import read_inputs,difference,require


def receive(p,manifest,documents):
    d=documents['common_wall_angular_readback.json']
    require((d['K'],d['M'],d['h_mm'],d['angle_deg'])==(p['K'],5,p['h_mm'],90) and
            d['original_grid']==[64,128,25,5] and d['new_equilibria']==0 and d['new_spectra']==0,
            'A different real physical source was measured')
    out={}
    for role,point in d['points'].items():
        evidence=point['odd_numerical_receipt']
        require(evidence['completed_blocks']==556 and evidence['dimension']==33*p['K']+15 and
                point['actual_x_sha256']==evidence['physical_field_sha256']==p['fields'][role] and
                manifest['outputs'][evidence['index']]['sha256']==evidence['index_sha256'],'Changed field or incomplete orbit')
        for state in (point['even128'],point['composite256']):
            measured=(state['min_area_ratio']>0 and state['section_inf']<=1e-8 and abs(state['signed_C_force_N'])<=1e-7)
            require(measured==state['fixed_section_and_released_C_first_order'],'Inconsistent first variation')
        for row in point['observable_changes'].values():
            difference(row,'original_128','composite_256','relative_to_abs_256','adjacent_2pct')
        out[role]=dict(x_sha256=point['actual_x_sha256'],original_even=point['even128'],combined_256=point['composite256'],
                       observable_changes=point['observable_changes'],odd_block_index_sha256=evidence['index_sha256'],
                       original_source_status_128=point['source_section_status_128'],new_odd_blocks=evidence['completed_blocks'])
    b=d['held_pair_difference']
    require(set(out)=={'saddle','minimum'},'Two true signed fields are required')
    for key in ('energy_difference_J','ratio_to_prescribed'):
        difference(b[key],'original_128','composite_256','relative_to_abs_256','adjacent_2pct')
    B=.168745121242193*(p['h_mm']/.6)**3
    for actual,record in (('original_128','original_even'),('composite_256','combined_256')):
        barrier=out['saddle'][record]['energy_J']-out['minimum'][record]['energy_J']
        require(math.isclose(barrier,b['energy_difference_J'][actual],rel_tol=1e-12) and
                math.isclose(barrier/B,b['ratio_to_prescribed'][actual],rel_tol=1e-12),'Wrong common-wall energy difference')
    return dict(source=p,original_fixed_wall_producer=d['original'],fixed_fields=out,held_pair_difference=b,
                complete_composite_deformed_spectrum=d['composite256_radial_stability_or_fold_rank_measured'],
                displacement_space_verified_by_this_orbit=False,thin_limit_verified=False,new_equilibria=0)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--plan',type=Path,required=True)
    ap.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument('--out',type=Path,required=True)
    a=ap.parse_args()
    p=json.loads(a.plan.read_bytes())
    result=receive(p,*read_inputs(a.base,p))
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/p['filename']).write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
