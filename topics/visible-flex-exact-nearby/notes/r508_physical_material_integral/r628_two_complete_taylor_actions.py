"""Two physical source readings of the complete directional Gauss remainder."""
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

ENERGY = 1.080154e-8
UP = 1.00000005
MEREN = '68ea1b5d3d0b2afe0563ef2177f71d1d58f509f12a0ddc684b0fde71d3b6d868'
JET = '1fc79fa774a8a02f9089dff4163fb3554d90ca4c07e95ae16b59415ba3a4325c'
GEOM = 'fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec'
TRACE = np.array([[1.478312e-11, 3.451635e-12], [2.009601e-11, 4.157894e-12]])
POLAR = np.array([1.328553e-13, 6.879503e-13])
SCALE = np.array([.000712, .000128])
SLOPE = np.array([8.754305e-7, 4.790494e-6])
ANGULAR = np.array([6.777445e-8, 3.510294e-7])


def bounded_pair(f,cap):
    """For any positive split s, f*x <= ||s|| E + sum (f-s)_+ cap."""
    if np.any(f<0) or np.any(cap<0):
        raise ValueError('expected nonnegative majorants')
    f,cap=f*UP,cap*UP
    ratios=np.unique((f/(cap+1e-180))[cap>0])
    best=min(np.linalg.norm(f)*ENERGY,f@cap)*UP
    for ratio in ratios[::8]:
        s=np.minimum(f,ratio*cap)
        rem=np.maximum(f-s,0.)+2e-14*f
        best=min(best,(np.linalg.norm(s)*ENERGY+rem@cap)*UP)
    return best


def main(energies,root,out):
    raw=energies.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=MEREN or raw[:8]!=b'MEREN001':
        raise ValueError('different physical test data')
    m=np.frombuffer(raw,dtype='<f8',offset=8).reshape(4119,12)
    budget=json.loads((root/'complete-gauss-directional-budgets.json').read_text())
    if budget['inputs']!={'all-material-real-jets.npz':JET,
                          'full-material-coefficient-budgets.json.gz':GEOM}:
        raise ValueError('different complete Gauss source')
    with np.load(root/'local-gauss-directional-budgets.npz',allow_pickle=False) as z:
        coeff=z['coefficient'];cartan=z['cartanCoefficient2'];nodes=z['nodes']
    if not np.array_equal(m[:,0],nodes[:-1]) or not np.array_equal(m[:,1],nodes[1:]):
        raise ValueError('different material clocks')
    if coeff.shape!=(4119,10) or cartan.shape!=(4119,3):
        raise ValueError('different Taylor coefficient fields')
    if not all(np.isfinite(a).all() and np.min(a)>=0 for a in (m[:,2:8],coeff,cartan)):
        raise ValueError('invalid majorant')
    if np.min(np.diff(nodes))<=0:
        raise ValueError('invalid node order')
    rt=np.sqrt(np.diff(nodes)+2e-13)*UP
    Ap,beta,Av,At,Am,Ac,metric,metric_prime,height,gradient=coeff.T
    ans=[]
    for wave in range(2):
        qt,qa,qv=(m[:,i+wave]*UP for i in (2,4,6))
        qg=np.hypot(qt,qa)*UP
        scalar=.5*bounded_pair(np.r_[Ap*qg,Av*qv],np.r_[rt*gradient,rt*height])*UP
        geom=.5*np.sum(rt*(beta*metric_prime*qg+(At*metric_prime+Am*metric)*qv))*UP
        gcut=.5*sum(Ac[[0,-1]]*SCALE*np.hypot(SLOPE,ANGULAR)*TRACE[:,wave])*UP
        weak=(scalar+geom+gcut)*UP
        cbody=np.sum(rt*(cartan[:,0]*qt+cartan[:,1]*qa+cartan[:,2]*qv))*UP
        ccut=cartan[[0,-1],0]@TRACE[:,wave]*UP
        polar=POLAR@TRACE[:,wave]*UP
        ans.append(dict(test=[1,3][wave],scalarAndGradient=scalar,metric=geom,
                        freeCuts=gcut,divergence=weak,cartanBody=cbody,cartanCuts=ccut,
                        polar=polar,complete=(min(weak,cbody+ccut)+polar)*UP))
    out.mkdir(exist_ok=True,parents=True)
    (out/'two-tests.json').write_text(json.dumps(ans,indent=2)+'\n')
    print('TWO_COMPLETE_R628_GAUSS_ACTIONS',json.dumps(ans),flush=True)


if __name__=='__main__':
    main(*(Path(s) for s in sys.argv[1:]))
