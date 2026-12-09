"""A lower Hilbert Gram bound for the four physical observations actually tested."""
import argparse
from fractions import Fraction as F
from math import isqrt
import hashlib
import io
import json
from zipfile import ZipFile

import numpy as np

BINARY_SCALE=2**48
NODES='432ea424618de3ee72054905900f3773cafea7935b8b9640220d4f9864315451'
TERMINAL='1029a8f6fc009b565da07990f40032f9b11aae4d40751164ad7b12a02d4887ee'
PARTS=[(1677,1709,1717,'a3de5f0e20de2a5215701ae16059709e49dba3e9e5cc51b6eda30262f9b25099'),
       (2790,2822,2834,'ed92ef93030d2ae2167780d3039e6707ea24aa5edb1df5794e6b7f5a546554cc')]
def tanh_down(x):
    """tanh(x) from Taylor's positive lower sum for exp(2*x)."""
    x=min(x,F(16))
    step=total=F(1)
    for j in range(1,53):
        step*=2*x/j
        total+=step
    return F(((total-1)/(total+1)*BINARY_SCALE).__floor__(),BINARY_SCALE)



def member(path,filename,sha):
    with ZipFile(path) as z:
        key,=[k for k in z.namelist() if k.split('/')[-1]==filename];b=z.read(key)
    if hashlib.sha256(b).hexdigest()!=sha:raise ValueError('wrong member '+filename)
    return b


def run(nodes,terminal,proposals):
    raw=json.loads(member(terminal,'four-observations-complete-meridian.json',TERMINAL))
    upper=[[F(x) for x in row] for row in raw['lower']['traceGram']]
    with np.load(io.BytesIO(member(nodes,'signed-original-adjoint-local-rows.npz',NODES)),allow_pickle=False) as z:
        nd=z['nodes'].copy()
    gram=[[F(0) for _ in range(4)] for _ in range(4)]
    # The previously proved complete original two-test Loewner lower bound.
    gram[0][0]=gram[1][1]=F('57.19330967')
    for i,(path,(l,m,r,sha)) in enumerate(zip(proposals,PARTS)):
        with np.load(io.BytesIO(member(path,f'local-trace-proposals-{l}-{r}.npz',sha)),allow_pickle=False) as z:
            p=z[f'n{m}v0TraceCovector'].copy()
        dl=F(float(nd[m]))-F(float(nd[l]));dr=F(float(nd[r]))-F(float(nd[m]))
        ans=F(0)
        for j,coef in enumerate(p):
            if not coef:continue
            x=(1+9*j*j)*BINARY_SCALE**2
            k=isqrt(x);k=F(k+int(k*k!=x),BINARY_SCALE)
            # k*coth(k*l) is increasing. Bound the Dirichlet trace energy from above.
            cost=(F(1,2) if j else F(1))*k*(1/tanh_down(k*dl)+1/tanh_down(k*dr))
            ans+=F((F(float(coef))**2/cost*2**85).__floor__(),2**85)
        gram[i+2][i+2]=ans
        for j in range(2):gram[j][i+2]=gram[i+2][j]=upper[j][i+2]
    eig=min(row[i]-sum(abs(x) for k,x in enumerate(row) if i!=k) for i,row in enumerate(gram))
    if eig<=0:raise ValueError('the four true functionals were not separated')
    result=dict(lowerGram=[[str(x) for x in row] for row in gram],lowerEigen=str(eig),
                candidates=raw['lower']['compactTrials'],members=[NODES,TERMINAL]+[v[-1] for v in PARTS])
    print(json.dumps(result,sort_keys=True))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('nodes');p.add_argument('terminal');p.add_argument('proposals',nargs=2)
    a=p.parse_args();run(a.nodes,a.terminal,a.proposals)
