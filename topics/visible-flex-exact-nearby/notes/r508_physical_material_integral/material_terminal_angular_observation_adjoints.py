"""Recover transposed trials for eight physical observations at the existing meeting node."""
import argparse
import json
from decimal import Decimal, localcontext
from pathlib import Path

import numpy as np
from scipy.linalg import solve

import material_terminal_bk_physical_responses as bk

MEET = 2032
K = 8
N = bk.N
NAMES = ['frozen scalar', 'mean height', 'whole curvature at zero',
         'whole curvature at pi/3', 'low curvature at zero', 'height at order 354',
         'whole curvature on strip .0009 at zero', 'whole curvature on strip .005 at zero']
DIVISORS = [1,1,2**20,2**20,2**16,1,2**20,2**27]


def targets():
    n = 3*np.arange(N)
    obs = np.zeros((N,K))
    obs[0,1] = 1.
    obs[:,2] = -n*n / DIVISORS[2]
    obs[:,3] = -n*n * (1-2*(np.arange(N)%2)) / DIVISORS[3]
    obs[:47,4] = -n[:47]**2 / DIVISORS[4]
    obs[-1,5] = 1.
    # These two files carry a dyadic observation; its error from the stated
    # translated evaluation is charged separately after the reference solve.
    with localcontext() as ctx:
        ctx.prec = 70
        for col,width in [(6,'.0009'),(7,'.005')]:
            for j in range(1,N):
                x = Decimal(width)*(3*j)
                val = -Decimal((3*j)**2)*(x.exp()+(-x).exp())/(2*DIVISORS[col])
                obs[j,col] = float(val)
    ports = np.zeros((2,K))
    ports[1,0] = 1.
    return obs,ports


class Observations:
    def __init__(self, unused, nodes):
        if len(nodes)!=4120 or float(nodes[MEET])!=5.244888502563817:
            raise ValueError('unexpected physical observation node')
        self.k = self.cols = K
        self.names = NAMES
        self.kind = ['transpose']*K
        self.normal = np.zeros(K, dtype=bool)
        self.scale = np.ones(K)
        self.ports = targets()[1]
        self.cut = np.zeros((2,N,K))
        self.body = self

    def __getitem__(self,key):
        shape = key[1] if isinstance(key,tuple) else slice(None)
        return np.zeros((7,N,K))[shape]


def meeting(a):
    a.out.mkdir(exist_ok=True,parents=True)
    info = json.loads(a.meeting.with_name('summary.json').read_text())
    if info['mesh']!=bk.NODE_SHA or info['files']['meet.npz']!=bk.digest(a.meeting):
        raise ValueError('different frozen meeting')
    with np.load(a.meeting) as src:
        A = src['matrix']
    obs,ports = targets()
    rhs = np.row_stack((obs,ports))
    x = solve(A.T,rhs)
    if not np.isfinite(x).all():
        raise ArithmeticError('non-finite observation solve')
    np.savez(a.out/'solution.npz',meet=MEET,x=x,names=NAMES,kind=['transpose']*K,
             scale=np.ones(K),mesh=bk.NODE_SHA,observation=obs,ports=ports,divisors=DIVISORS)
    er = np.max(abs(A.T@x-rhs),axis=0)
    print('ANGULAR_OBSERVATION_MEETING',json.dumps(dict(names=NAMES,absolute=er.tolist(),
          parameters=x[-2:].tolist(),solution=bk.digest(a.out/'solution.npz'))),flush=True)


def recover(a):
    bk.Loads = Observations
    info = np.load(a.solution,allow_pickle=False)
    obs,ports = targets()
    if int(info['meet'])!=MEET or not np.array_equal(info['observation'],obs) or not np.array_equal(info['ports'],ports):
        raise ValueError('changed signed target')
    old = np.load(a.back,mmap_mode='r',allow_pickle=False)
    n = MEET if a.side=='south' else 4119-MEET
    if old.shape!=(n,N,12):
        raise ValueError('different physical arrow coefficients')
    # For a point load at the meeting and a pure scalar there is no forcing
    # on either open half. The saved first four columns are homogeneous.
    a.forward.mkdir(exist_ok=True,parents=True)
    b = np.lib.format.open_memmap(a.forward/'low-rank-back.npy',mode='w+',dtype='<f8',shape=(n,N,4+K))
    for i in range(0,n,40):
        b[i:i+40,:,:4] = old[i:i+40,:,:4]
        b[i:i+40,:,4:] = 0.
    b.flush()
    del b,old
    np.savez(a.forward/'face.npz',meet=MEET,names=NAMES,kind=['transpose']*K,
             scale=np.ones(K),mesh=bk.NODE_SHA)
    a.loads = None
    bk.backward(a)
    if a.side=='south':
        # One common node and one physical source, irrespective of the half count.
        path=a.out/'weak-actions.npz'
        with np.load(path) as old:
            fields={k:old[k] for k in old.files}
        fields['endpoints'][-1] -= obs
        fields['endpointSum'][-1] += abs(obs)
        np.savez(path,**fields)
        meta=a.out/'part.json'
        data=json.loads(meta.read_text())
        data['files']['weak-actions.npz']=bk.digest(path)
        meta.write_text(json.dumps(data)+'\n')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    subs=parser.add_subparsers(dest='cmd',required=True)
    m=subs.add_parser('meet')
    m.add_argument('--meeting',type=Path,required=True)
    h=subs.add_parser('half')
    h.add_argument('--side',choices=['south','north'],required=True)
    for p in ('back','bk','input','solution','forward'):
        h.add_argument('--'+p,type=Path,required=True)
    j=subs.add_parser('join')
    j.add_argument('--south',type=Path,required=True)
    j.add_argument('--north',type=Path,required=True)
    for cmd in (m,h,j):
        cmd.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    {'meet':meeting,'half':recover,'join':bk.merge}[args.cmd](args)
