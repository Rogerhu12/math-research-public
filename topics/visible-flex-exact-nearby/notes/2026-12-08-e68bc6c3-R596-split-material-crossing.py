"""Bound the missing rows for specified input/output subbands of the genuine 47-mode annular field."""
from pathlib import Path
import json
import math
import sys
import numpy as np

root = Path(sys.argv[1])
def path(name):
    files = list(root.rglob(name))
    if len(files) != 1:
        raise RuntimeError(name)
    return files[0]

strip = .07158
caps = np.array([157., 12.3, 36.3, 130.])
inflate = 1 + 1.e-9
# A[j,i] dominates the even or odd cosine/sine Fourier product in orthonormal
# real coordinates. i=0 has factor sqrt(2) and j+i is then the same term.
def plan(first, last, target):
    i = np.arange(first, last+1)[None,:]
    j = np.arange(target, last+93)[:,None]
    a, b = j-i, j+i
    return (np.minimum(a,93), np.minimum(b,93),
            (i!=0), np.where(i==0, math.sqrt(2),1.))
def perron(B):
    # Nonnegative upper matrix with deterministic positive test vectors.
    # Collatz gives an upper bound at every iteration, without convergence.
    x = np.ones((4,B.shape[2],1))
    u = np.sqrt((B.sum(axis=2).max(axis=1))*(B.sum(axis=1).max(axis=1)))
    for _ in range(4):
        v = B.transpose(0,2,1) @ (B @ x)
        u = np.minimum(u,np.sqrt((v/x).max(axis=(1,2)))*inflate)
        x = v/np.maximum(1e-150,v.max(axis=1,keepdims=True)) + .000001
    return u*inflate
windows=[(0,46,47),(0,24,47),(25,39,47),(40,46,47),
         (0,46,80),(0,46,105),(0,46,129),(0,46,160),(0,46,257)]
plans=[plan(a,b,j) for a,b,j in windows]
emp=np.zeros((len(windows),5))
tail=math.sqrt(2)*1.558*math.exp(-strip*93)*caps*inflate
coverage=[]
for shard in range(4):
    clock=json.loads(path(f'operator6-{shard}.json').read_text())
    rows=np.memmap(path(f'operator6-{shard}.bin'),dtype='<f8',mode='r',shape=(len(clock),7,93,8))
    for cell in clock:
        l,r,idx=cell[:3]
        coverage.append((l,r))
        data=rows[int(idx),:4]
        ub=(np.abs(data[:,:,:7]).sum(axis=2)+data[:,:,7])*inflate+1e-220
        ub=np.pad(ub,((0,0),(0,1)))
        for t,((lo,hi,J),(a,b,nonzero,sc)) in enumerate(zip(windows,plans)):
            direct=math.sqrt(2)*math.exp(-strip*(J-hi))*caps*inflate
            if a.shape[0]:
                B=(ub[:,a]*sc+ub[:,b]*nonzero)*inflate
                op=np.minimum(direct,perron(B)+tail)*inflate
            else:
                op=direct
            D,S,G,V=op
            grad=.5*(D+G+math.hypot(D-G,2*S))
            gain=math.hypot(grad,V/math.sqrt(1+(3*J)**2))
            emp[t]=np.maximum(emp[t],[D,S,G,V,gain])
coverage.sort()
assert len(coverage)==11906 and all(l<r for l,r in coverage) and all(a[1]==b[0] for a,b in zip(coverage,coverage[1:]))
print("R596_SPLIT_CROSSING",json.dumps(dict(zip(map(str,windows),(emp*inflate).tolist()))),flush=True)
