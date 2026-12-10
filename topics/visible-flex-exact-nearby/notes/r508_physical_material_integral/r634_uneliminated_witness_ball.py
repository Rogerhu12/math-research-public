"""Use the same full signed meridian before eliminating either of the two witnesses."""
import hashlib
from pathlib import Path
import sys
import zipfile
import numpy as np
from r634_common_nodal_turns import before_witness,conditional,inertia
from r634_joint_terminal_inertia import spectrum,N,S,conv

def expose(root):
    for side,job,sha in [
        (-1,16416287440,'aa6faf90417602d737fc03a7dedb0e9c6883c4fefb4a91772eda6a87fde78288'),
        (1,16416876289,'f4fdcf5ebab469583b17eac9af5e6e9623785a0c6064914b4d71acd32535aee2')]:
        path=root/f'{job}.zip'
        with path.open('rb') as f:
            assert hashlib.file_digest(f,'sha256').hexdigest()==sha
        leaf=f'nodal-terminal-{side}.npz'
        with zipfile.ZipFile(path) as z:
            src,=[k for k in z.namelist() if Path(k).name==leaf]
            (root/leaf).write_bytes(z.read(src))
    l,h,rot,phys,t,e=before_witness(root)
    assert 8773825+int(l['negative'])-int(h['negative'])+inertia(phys)-2==8773827
    return t,e

def check(t,e):
    print('witness',[[float(z) for z in row[:2]] for row in t[:2]],'price',str(e),'scale',S,flush=True)
    for multiple in (-1,1,0,-2,2,-4,4,-8,8,-16,16):
        rows=[r.copy() for r in t]
        for i in range(2):rows[i][i]+=multiple*e
        if min(rows[0][0],rows[1][1],rows[0][0]*rows[1][1]-rows[0][1]**2)<=0:
            print('nonpositive witness',multiple,flush=True)
            continue
        w,c=conditional(rows,2)
        a=np.array(c,dtype=float)
        assert a.shape==(N,N) and abs(a).max()<32 and np.array_equal(a,a.T)
        d,r=spectrum(a);r+=conv
        print('ball',multiple,'radius',r,'negative',sum(i+r<0 for i in d),
              'positive',sum(i-r>0 for i in d),'first upper',int(d[0])+r,
              'second lower',int(d[1])-r,'last lower',int(d[-1])-r,flush=True)

if __name__=='__main__':check(*expose(Path(sys.argv[1])))
