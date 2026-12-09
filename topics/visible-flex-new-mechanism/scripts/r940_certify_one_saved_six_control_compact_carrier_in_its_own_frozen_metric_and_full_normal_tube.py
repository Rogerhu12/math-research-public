"""Recover one native integral state directly and certify its literal closed position on its own controlled metric."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from flint import arb
from r940_change_the_actual_compact_darboux_metric_with_six_implicit_radial_controls import ControlledProfile,Profile
from r940_reprice_the_frozen_radial_quotient_in_extended_precision_and_resolve_the_full_radial_frequency_of_the_closed_cartesian_cap import Wide
from r940_close_the_actual_developed_frozen_waist_by_a_half_turn_and_match_both_cartesian_radial_jets_to_its_cylinder import HalfTurn
from r940_freeze_a_literally_closed_finite_Fourier_cap_and_enclose_the_exact_frozen_mass_on_each_native_material_cell import freeze_position
from r940_enclose_all_three_Gram_entries_of_the_literally_closed_frozen_cap_on_every_Fourier_and_Hermite_material_point import table,ex,low,out
from r940_enclose_the_principal_curvature_of_the_literal_frozen_cap_and_its_whole_spherical_normal_tube import certify

def whole_position(position,closed,beta,controls,output,*,parts=512,horizontal_max=85,shape_angles=512):
    output=Path(output);output.mkdir(parents=True,exist_ok=True)
    path,mass=freeze_position(position,closed,beta,controls,output,parts,horizontal_max,shape_angles)
    print('NEW CONTROLLED MASS',json.dumps(mass,separators=(',',':')),flush=True)
    gs,g=table(path,0,1,output/'retained-Gram-rows.json')
    (output/'complete-Gram.json').write_text(json.dumps(dict(summary=gs,rows=g),separators=(',',':'),allow_nan=False))
    print('ENTIRE CONTROLLED CARTESIAN GRAM',json.dumps(gs,separators=(',',':')),flush=True)
    result=dict(mass=mass,gram=gs)
    gram=gs['maximum_relative_Gershgorin'];support=gs['minimum_positive_unit_radial_support']
    if gram<1:
        ks,k=certify(path,0,1,output/'retained-curvature-rows.json',metric_error=gram)
        (output/'complete-curvature.json').write_text(json.dumps(dict(summary=ks,rows=k),separators=(',',':'),allow_nan=False))
        result['curvature']=ks
        if support>0:
            reach=min(ex(support),arb(1)/ex(ks['max_abs_principal_curvature']))
            result['reach_lower']=low(reach);result['reach_minus_D_over_ten_lower']=low(reach-ex(gs['centered_D_upper'])/10)
    return result

def main():
    a=argparse.ArgumentParser();a.add_argument('file',type=Path);a.add_argument('sha256');a.add_argument('out',type=Path)
    a.add_argument('--cells',type=int,default=512);a.add_argument('--horizontal',type=int,default=85)
    a.add_argument('--world-angles',type=int,default=512);a.add_argument('--turn-modes',type=int,default=84);a.add_argument('--turn-samples',type=int,default=400)
    q=a.parse_args()
    if hashlib.sha256(q.file.read_bytes()).hexdigest()!=q.sha256:raise ValueError("unmatched parent")
    with np.load(q.file) as a:
        z=a['state'].copy();controls=a['controls'].copy();K=int(a['K']);N=int(a['N'])
        if not np.array_equal(z[:-1].reshape(K+1,N),a['integral_parameters']):raise ValueError("integral coordinates mismatch")
    profile=ControlledProfile(Profile(),controls);pos=Wide(profile,z,K,N)
    closed=HalfTurn(profile,z,K,N,modes=q.turn_modes,samples=q.turn_samples,position=pos)
    r=whole_position(pos,closed,float(z[-1]),controls,q.out,parts=q.cells,horizontal_max=q.horizontal,shape_angles=q.world_angles)
    r['parent_sha256']=q.sha256;r['K']=K;r['N']=N;r['beta']=float(z[-1]);r['controls']=controls.tolist()
    (q.out/'actual-full-controlled-cap.json').write_text(json.dumps(r,separators=(',',':'),allow_nan=False))
    print('COMPLETE CHANGED MATERIAL SPHERE',json.dumps(r,separators=(',',':')),flush=True)

if __name__=='__main__':main()