"""Price all time slabs of the saved physical world outside the directed first group."""
from pathlib import Path
import json
import numpy as np
from certify_dynamic_full_step import run

def main():
    p=Path('previous')
    prior=json.loads((p/'directed_full_step_dynamic_slabs_of_the_harmonic_material_torus.json').read_text())
    passed=set(prior['windows'])
    if passed!={0,23,74,105,271,327,331} or prior['remaining_focal'] or prior['remaining_pairs']:
        raise ValueError('wrong predecessor proof')
    ts=np.load(p/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')['time']
    if len(ts)-1!=prior['total_intervals']:raise ValueError('changed time partition')
    run([j for j in range(len(ts)-1) if j not in passed])
if __name__=='__main__':main()
