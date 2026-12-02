"""Freeze one combined cap/shoulder deformation as compact exact binary Hermite/Fourier functions."""
import argparse,json
from pathlib import Path
import numpy as np
from cartesian_band_domain import sha,read


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('incumbent','original-shoulder','band','cap-bend','shoulder-bend','physical-shoulder','core','registration','domain','out'):p.add_argument('--'+key,type=Path,required=True)
    a=p.parse_args();cb=read(a.cap_bend.with_suffix('.json'));sm=read(a.shoulder_bend.with_suffix('.json'));raw=read(a.physical_shoulder.with_suffix('.json'));core=read(a.core.with_suffix('.json'));base=read(a.domain);reg=read(a.registration)
    assert all(sha(path)==receipt['arrays'] for path,receipt in [(a.cap_bend,cb),(a.shoulder_bend,sm),(a.physical_shoulder,raw),(a.core,core)])
    assert sha(a.original_shoulder)==raw['tensor']==cb['tensor']==reg['tensor']==base['tensor'] and base['registration']==sha(a.registration)
    assert sm['physical_directions']==sha(a.physical_shoulder) and sm['initial_core']==sha(a.core) and read(a.band.with_suffix('.json'))['arrays']==sha(a.band)==sm['band']
    with np.load(a.incumbent) as z:
        assert z['shoulder_band'].item()==sha(a.band) and z['cap_source'].item()==sha(a.cap_bend) and z['shoulder_source'].item()==sha(a.shoulder_bend)
        amplitudes=z['cap_amplitudes'];Q=z['coefficients'];sk=z['knots'];modes=z['angular_modes'].item();assert z['radial_degree']==5 and z['vertical'].item();pole=Q[-1,1];assert not np.any(np.delete(Q[-1],1))
        old=float(z['max_original_grid'])
    with np.load(a.cap_bend) as z:
        cap=z['cartesian_cap_jets'];nc=len(cap);alpha=amplitudes[:nc];cjet=np.tensordot(alpha,cap,axes=1);cr=z['r'];co=z['odd'];ce=z['even_including_mean'];assert not np.any(cjet[:,:,0])
    with np.load(a.physical_shoulder) as z:
        β=amplitudes[nc:];out=np.tensordot(β,z['cartesian_jets'],axes=1);k=z['knots'];odd=z['odd'];even=z['even']
    with np.load(a.original_shoulder) as z:rs=z['radius_jets'][1,0,-1];assert z['radius_jets'][2,0,-1]==0
    with np.load(a.core) as z:
        dc=z['coefficient_dH']@β;cf=z['frequencies'];c0=z['coefficients'];G=float(2*(c0+dc)[cf%4==2].sum())
    dest=a.out.with_suffix('.npz');a.out.parent.mkdir(parents=True,exist_ok=True);np.savez_compressed(dest,cap_r=cr,cap_odd=co,cap_even=ce,cap_jets=cjet,shoulder_s=k,shoulder_odd=odd,shoulder_even=even,shoulder_jets=out,core_frequencies=cf,core_direction=dc,core0=c0,spline_knots=sk,spline_coefficients=Q[:-1],spline_modes=modes,pole_vertical=pole,shoulder_atlas_rs=rs,source_cap_amplitudes=alpha,source_shoulder_amplitudes=β)
    report=dict(source=sha(Path(__file__)),arrays=sha(dest),original_domain=sha(a.domain),original_registration=sha(a.registration),source_incumbent=sha(a.incumbent),original_shoulder=sha(a.original_shoulder),source_cap_bend=sha(a.cap_bend),source_shoulder_bend=sha(a.shoulder_bend),source_physical_shoulder=sha(a.physical_shoulder),source_core=sha(a.core),same_fixed_profile=sm['fixed_target'],same_global_metric=reg['metric'],base_field=reg['field'],base_cap=reg['cap'],training_max_before_binary_combination=old,corrected_axis_gap_numerical=G,cut_spans=240,scope='R199 baseline plus the given finite exact binary coefficient functions, with one shared outer two-jet Hermite lift and fixed global vertical cap correction. The rounded combined coefficients define the candidate. Training data alone do not certify its continuum metric, geometry or fixed-g refinement.')
    a.out.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n');print(sha(dest),old,G)
if __name__=='__main__':main()
