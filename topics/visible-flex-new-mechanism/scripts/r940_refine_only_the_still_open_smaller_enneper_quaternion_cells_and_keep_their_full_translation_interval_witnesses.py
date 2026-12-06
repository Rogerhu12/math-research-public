"""Refine the actual level-four open rotation cells, retaining earlier work."""
import json,sys,time,itertools
from pathlib import Path
import numpy as np
from cover import Fixture,quaternion
from poseheight import Slab
from scipy.spatial.transform import Rotation

def main(fixture,previous,out,last):
    out.mkdir(exist_ok=True,parents=True)
    with np.load(fixture) as z:data={k:z[k] for k in z.files}
    old=json.loads(previous.read_text());face=old['face'];todo=old['remaining']
    C=Fixture(data,3,5);D=Fixture(data,2,3);E=Fixture(data,1,1)
    nboxes=0;rows=[];clock=time.time()
    witnesses=[]
    for d in range(old['depth']+1,int(last)+1):
        work=[(2*i+a,2*j+b,2*k+c) for i,j,k in todo for a,b,c in itertools.product((0,1),repeat=3)]
        todo=[];half=2.**(-d)
        for i,j,k in work:
            mid=-1+half*(1+2*np.array([i,j,k]));M,dq=quaternion(face,mid,half)
            ok,n=C.test(M,dq,5);nboxes+=n
            if not ok:ok,n=D.test(M,dq,7);nboxes+=n
            if not ok:ok,n=E.test(M,dq,8);nboxes+=n
            if not ok:
                todo.append([i,j,k])
                if len(witnesses)<5:
                    s=Slab(data,np.pi/4,M,1);_,_,bounds,_=s.cover(8)
                    if any(b[-1] for b in bounds):
                        witnesses.append(dict(depth=d,cell=[i,j,k],rotation=Rotation.from_matrix(M).as_rotvec().tolist(),
                                              physical_translations=[b for b in bounds if b[-1]]))
        row=dict(depth=d,tested=len(work),open=len(todo),translation_boxes=nboxes,time=time.time()-clock)
        rows.append(row);print('ONLY_PREVIOUS_OPEN_QUATERNIONS',face,json.dumps(row),flush=True)
        (out/'refined.json').write_text(json.dumps(dict(face=face,rows=rows,depth=d,remaining=todo,witnesses=witnesses)))
        if not todo or witnesses:break
if __name__=='__main__':main(*map(Path,sys.argv[1:4]),sys.argv[4])
