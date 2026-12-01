"""Compare all native H2 bytes across disjoint, uneven file-column tiles."""
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
import lean_native_assembly as slim
import native_band_file_columns as tiled


def main():
    scripts=slim.io.SOURCE.parent
    native=slim.load(scripts/'3f95_r262_paged_original_lapack.py','original_regularized_band')
    core=native.module(scripts,'2ecf-m12-h2-inplace-direct-lm.py')
    rng=np.random.default_rng(20261201)
    results=[]
    with TemporaryDirectory() as temporary:
        for nr,nc in ((3,7),(7,4),(79,9),(23,17)):
            n,width=nr*nc,min(nr,6)*nc
            H=np.asfortranarray(rng.normal(size=(width,n))*.0002)
            H[0]+=2.
            regularization=1e-7
            S=rng.normal(size=(nc,6,nr))*.1
            S[:,0]+=1.
            gradient=rng.normal(size=(nr,nc))
            reference=H.copy(order='F')
            core.add_h2(reference,S,regularization)
            diagonal=reference[0].copy()
            scale=1/np.sqrt(diagonal)
            for d in range(width):
                reference[d,:n-d]*=scale[d:]*scale[:n-d]
            exact=core.factor_solve(np.array(H,order='F'),S,regularization,gradient)
            field=np.memmap(Path(temporary)/'band',mode='w+',shape=(width,n),dtype='float64',order='F')
            for tile in (1,7,18,256):
                field[:]=H
                actual_scale,actual_diag=tiled.equilibrate(field,S,regularization,step=tile)
                if (field.tobytes(order='F')!=reference.tobytes(order='F') or
                    scale.tobytes()!=actual_scale.tobytes() or diagonal.tobytes()!=actual_diag.tobytes()):
                    raise ArithmeticError((nr,nc,tile,'different normalized native matrix'))
            field[:]=H
            calc=tiled.solve(core,field,S,regularization,gradient)
            if any(a.tobytes(order='A')!=b.tobytes(order='A') for a,b in zip(calc[:3],exact[:3])):
                raise ArithmeticError((nr,nc,'different native factor, scale or direction'))
            results.append(dict(radial=nr,channels=nc,degrees=n,bytes=field.nbytes,
                factor_sha256=hashlib.sha256(field.tobytes(order='F')).hexdigest()))
            del field
    print(json.dumps(dict(all_regularized_bytes_and_both_native_solves_equal=True,
        tile_sizes=[1,7,18,256],cases=results)))


if __name__=='__main__':
    main()
