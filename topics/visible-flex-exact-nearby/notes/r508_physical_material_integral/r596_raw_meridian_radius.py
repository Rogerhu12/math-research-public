"""Remove the three explicit projection allowances for the original raw derivative."""
import json
from pathlib import Path
import sys

import numpy as np


def recover(root):
    weights=np.array(json.loads((root/'raw-weight-lower.json').read_text()))
    if weights.shape!=(93,) or np.any(weights<.49) or np.any(weights>1.001):
        raise ValueError("lower physical weight masses")
    floor=np.stack([amount*weights*(1-2e-13) for amount in (2e-8,7e-8,7e-7)])
    largest=np.zeros((4,3));smallest=np.ones((4,3));n=0
    for k in range(4):
        path=root/f'operator6-{k}.bin'
        N=len(json.loads((root/f'operator6-{k}.json').read_text()))
        if path.stat().st_size!=N*7*93*8*8:
            raise ValueError("original operator archive shape")
        n+=N
        data=np.memmap(path,dtype='<f8',mode='r+',shape=(N,7,93,8))
        for b,j in enumerate((2,3,5)):
            orig=np.asarray(data[:,j,:,7]).copy()
            refined=np.nextafter(orig-floor[b],np.inf)+3e-15*orig+1e-285
            if not np.all(np.isfinite(refined)) or np.any(refined<0) or np.any(refined>orig):
                raise ValueError("recovered raw interval")
            data[:,j,:,7]=refined
            largest[k,b]=np.max(refined);smallest[k,b]=np.min(refined)
        data.flush();del data
    if n!=11906:
        raise ValueError("original field partition")
    print('RAW_MATERIAL_CLOCK',json.dumps(dict(rows=n,weights=[min(weights),max(weights)],
          smallest=smallest.min(axis=0).tolist(),largest=largest.max(axis=0).tolist())),flush=True)


if __name__=='__main__':
    recover(Path(sys.argv[1]))
