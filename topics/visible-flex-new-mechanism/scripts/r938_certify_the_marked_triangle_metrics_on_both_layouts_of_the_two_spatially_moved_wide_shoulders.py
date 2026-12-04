"""Read four stored physical layouts and certify the boundary-marked distortion of their exact triangulated metrics."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
import r938_compute_the_annular_harmonic_coordinates_both_hard_boundary_fluxes_and_their_spatial_variations as harmonic
import r938_compute_the_two_marked_annular_trial_energies_their_exact_boundary_pairing_and_their_physical_stresses as energy
import r938_bound_the_two_exact_finite_element_energies_of_a_marked_wide_annulus_with_integer_triangles as integer

def main():
    ap=argparse.ArgumentParser()
    for n in ('config','input','out'):ap.add_argument('--'+n,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_text());out=a.out;out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();report=dict(status='reading exact registered triangle trials',previous_steps=0,meshes=[])
    def save():
        report['inner_ns']=time.perf_counter_ns()-start
        (out/'summary.json').write_text(json.dumps(report,allow_nan=False)+'\n')
    save()
    try:
        for i in range(2):
            for j in range(2):
                k=f'{i}_full{j}';pin=cfg['energy_return'][k];path=a.input/'energy_return'/pin['name'];raw=path.read_bytes()
                if len(raw)!=pin['bytes'] or hashlib.sha256(raw).hexdigest()!=pin['sha256']:raise ValueError('source world changed')
                with np.load(path,allow_pickle=False) as z:
                    x=z['x'];v=z['v'];P=z['W'][0];c=z['trial_coeff']
                b=energy.MeanBoundaryBasis(x,v,cfg['knots'],cfg['modes'])
                V=harmonic.coordinates(b,energy.UnitInterval(),c)[0].reshape(len(x),len(v),2)
                p,h,angular,unit=integer.pack(P,V[:,:,0],(V[:,:,1]-v[None,:])/(2*np.pi))
                row=dict(body=i,grid=j,shape=list(h.shape),spatial_denominator=str(2**36),trial_denominator=str(unit),
                    maximum_vertex_displacement=float(np.linalg.norm(p/(2**36)-P,axis=2).max()),checks=[])
                report['meshes'].append(row);save()
                for pattern in (-1,-2,0,1):
                    row['checks'].append(dict(diagonal=pattern,**integer.bounds(p,h,angular,unit,pattern)));save()
                f=out/f'exact-spatial-vertices-and-marked-trials-{i}-{j}.npz'
                np.savez_compressed(f,P=p,h=h,a=angular,space_den=2**36,trial_den=unit)
                rr=f.read_bytes();row['archive']=dict(name=f.name,bytes=len(rr),sha256=hashlib.sha256(rr).hexdigest());save()
        report.update(status='complete',scope='The exact piecewise flat annular metrics and the piecewise affine boundary markings are the objects tested. An application to a smooth physical realization additionally needs a boundary-registered quasiconformal homeomorphism and its distortion bound. No force, shape, or angular PDE was run again.');save()
    except BaseException as e:
        report.update(status='partial',issue=repr(e));save();raise
if __name__=='__main__':main()
