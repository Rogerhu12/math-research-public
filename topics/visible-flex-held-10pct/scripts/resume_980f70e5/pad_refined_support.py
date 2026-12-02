"""Represent the identical analytic center with zero coefficients in all unused vertical modes."""
import argparse,json
from pathlib import Path
import numpy as np
from cartesian_band_domain import read,sha


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--tensor',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    assert sha(a.tensor)==read(a.tensor.with_suffix('.json'))['arrays']
    with np.load(a.tensor) as z:data={k:z[k] for k in z.files}
    n=len(data['core_coefficients']);even=data['even'];assert np.array_equal(data['core_frequencies'],even[:n])
    data['core_coefficients']=np.r_[data['core_coefficients'],np.zeros(len(even)-n)]
    data['core_frequencies']=even.copy();raw=a.out.with_suffix('.npz');np.savez_compressed(raw,**data)
    a.out.write_text(json.dumps(dict(source=sha(Path(__file__)),unmodified_tensor=sha(a.tensor),arrays=sha(raw),old_modes=n,total_modes=len(even),exact_added_coefficients=0),indent=2)+'\n')


if __name__=='__main__':main()
