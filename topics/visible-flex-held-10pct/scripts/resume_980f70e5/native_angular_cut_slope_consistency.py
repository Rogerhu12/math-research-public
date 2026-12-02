"""Compare the two original slope differentiation formulas on the 32 actual directions only."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np


def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def run(a):
    rx=json.loads((a.stage/'return.json').read_bytes())
    with np.load(a.stage/'common-directions.npz') as pack:
        assert sha(a.stage/'common-directions.npz')==rx['emitted']
        root=a.lower/'root-quad';dec=root/'graph-decimal.txt';assert sha(dec)==rx['source_graph']
        G=np.asarray(dec.read_text().splitlines(),np.longdouble).reshape(32,32)
        with np.load(root/'verified-state.npz') as z:assert G.astype(np.float64).tobytes()==z['graph'].tobytes()
        checks={}
        for m in (32,40,48):
            p=a.stage/f'material{m}.json';c=json.loads(p.read_bytes());assert sha(p)==rx['first_cell_evidence'][str(m)]['material'];f=np.longdouble
            K=2*m;Q=np.eye(m,dtype=f)[:,:32];pi=np.zeros((m,32),dtype=f);pi[:32]=f(c['rho'])*G;U=np.vstack([Q,pi])
            J=np.array(c['fieldJacobian'],dtype=f).reshape(K+2,K);g=c['g'];r=f(g['r']);dr=f(g['drdx']);R=f(.295);freq=np.array(c['freq'],dtype=f)[:,None]
            normalized=pack[f'm{m}_dP'][1:];slope=(r**4/R)*normalized;alt=r**4/dr*(J[:m]@U)+4*r**3*Q
            diff=R/r**4*abs(slope-alt);linear=(freq**2*r**3)*Q
            root=slope-linear
            work=R/r**4*(abs(linear)+abs(root)+abs(4*r**3*Q)+abs(r**4/dr)*(abs(J[:m])@abs(U)))
            rel=diff/(work+np.finfo(f).tiny)
            def at(ij):
                i,j=map(int,ij);return dict(output=2*(i+1),input=2*(j+1),projected=float(normalized[i,j]),ode=float(R/r**4*alt[i,j]),absolute=float(diff[i,j]),work_relative=float(rel[i,j]))
            checks[m]=dict(worst_absolute=at(np.unravel_index(diff.argmax(),diff.shape)),worst_work_relative=at(np.unravel_index(rel.argmax(),rel.shape)))
            if m>32:checks[m]['mode66_from_64']=at((32,31))
    result=dict(source=sha(Path(__file__)),projection_sha=sha(a.stage/'return.json'),directions=32,checks=checks)
    a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(checks))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('stage','lower','out'):p.add_argument('--'+k,type=Path,required=True)
    run(p.parse_args())
