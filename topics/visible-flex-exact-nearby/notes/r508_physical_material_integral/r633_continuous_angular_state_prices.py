"""Upper bounds for the material angle traces from a retained-energy and a bubble budget."""
import argparse
from fractions import Fraction as F
from hashlib import sha256
from io import BytesIO
import json
from math import comb
from pathlib import Path
from zipfile import ZipFile

import numpy as np

WEIGHTS = '3b722cd74c8817af821c1a154a2fd195e2625374f7814d920f07c919e7a15231'
EXTRA = '1565cfd18968f640b66f16a3e8f6bfced380b670fb4d16260928bb5f0fa37bd3'
DOWN, UP = 1-2e-12, 1+2e-12
ORDER = 3*np.arange(355, dtype=float)
MASS = np.r_[1.,np.full(354,.5)]
PARTS = 8

def read(path,name,wanted):
    with ZipFile(path) as z:
        key, = [k for k in z.namelist() if Path(k).name == name]
        data = z.read(key)
    if sha256(data).hexdigest()!=wanted:
        raise ValueError(name)
    with np.load(BytesIO(data)) as x:
        return {k:x[k] for k in x.files if k in ('nodes','principal','extra','key')}

def convolution(x,y):
    out=[F(0)]*(len(x)+len(y)-1)
    for i,a in enumerate(x):
        for j,b in enumerate(y):out[i+j]+=a*b
    return out

def primitive_residual():
    # On the unit interval, Legendre_k(2x-1) has exact rational coefficients.
    # J(x) is the squared norm of the complementary part of 1_[0,x].
    J=[F(0)]*13;J[1]=1
    for k in range(6):
        I=[F(0)]+[F((-1)**(k-i)*comb(k,i)*comb(k+i,i),i+1) for i in range(k+1)]
        for j,z in enumerate(convolution(I,I)):J[j]-=(2*k+1)*z
    D=len(J)-1; ans=[]
    for a in range(PARTS):
        # Controls in the local Bernstein basis on [a/PARTS,(a+1)/PARTS].
        c=[sum(J[i]*comb(i,j)*F(a,PARTS)**(i-j)/PARTS**j for i in range(j,D+1)) for j in range(D+1)]
        controls=[sum(c[j]*F(comb(i,j),comb(D,j)) for j in range(i+1)) for i in range(D+1)]
        ans.append(max(controls))
    assert sum(J)==0 and J[0]==0 and min(ans)>0 and max(ans)<F(1,4)
    return ans

def tanh_bracket(t):
    # tanh((64/2)log(1+2t/64)) <= tanh(t) <= 6 doublings of min(1,t/64).
    # Push both sides out at every operation. Each doubling is increasing on [0,1].
    x=t*DOWN/64
    lo=x/(1+x)*DOWN
    hi=np.minimum(1,t*UP/64)
    for _ in range(6):
        lo=2*lo/(1+lo*lo)*DOWN
        hi=np.minimum(1,2*hi/(1+hi*hi)*UP)
    return lo,hi

def travel(I,g,lo,hi):
    # The positive endpoint cost is increasing in I and g at fixed tanh.
    # As a function of tanh it is increasing exactly when I <= g.
    t=np.where(I<=g,lo,hi)
    return (g*(I+g*t)/(g+I*t))*DOWN

def fronts(g,lo,hi):
    left=np.zeros((len(g)+1,355));right=np.zeros_like(left)
    for i in range(len(g)):
        left[i+1]=travel(left[i],g[i],lo[i],hi[i])
    for i in reversed(range(len(g))):
        right[i]=travel(right[i+1],g[i],lo[i],hi[i])
    return left,right

def cosh_upper(t):
    # 0 <= t < 1. The tail after the displayed term is at most twice the next one.
    if np.max(t)>=1:raise ValueError('angular strip outside the series certificate')
    term=np.ones_like(t);s=term.copy()
    for k in range(1,13):
        term=term*t*t/((2*k)*(2*k-1));s+=term
    return (s+2*term*t*t/(26*25))*UP

def solve(h,W,beta,zmax):
    v=W[:,2,None]+W[:,1,None]*ORDER**2
    g=np.sqrt(W[:,0,None]*v)*DOWN
    kh=h[:,None]*np.sqrt(v/W[:,0,None])
    lo,hi=tanh_bracket(kh)
    L,R=fronts(g,lo,hi)
    angular=np.array([ORDER**(2*d)*cosh_upper(ORDER*s)**2/MASS for s in (0,.0009) for d in range(3)])*UP
    point=np.zeros((len(h),6));nodes=np.sqrt((1/(L+R))@angular.T)*UP
    for start in range(0,len(h),240):
        sl=slice(start,min(len(h),start+240))
        l0=L[:-1][sl];r1=R[1:][sl];gg=g[sl];kk=kh[sl]
        # Exact prefix/suffix costs inside one constant cell are monotone.
        # All positions in each subinterval are covered by the two endpoint lower costs.
        left=[];right=[]
        for j in range(PARTS+1):
            lt,ut=tanh_bracket(kk*j/PARTS)
            left.append(travel(l0,gg,lt,ut) if j else l0)
            right.append(travel(r1,gg,lt,ut) if j else r1)
        for j in range(PARTS):
            den=np.minimum(left[j],left[j+1])+np.minimum(right[PARTS-j],right[PARTS-j-1])
            if not np.all(den>0):raise ValueError('nonpositive trace cost')
            # The Z coefficient is independent of j. The factor 1/m_j stays in angular.
            inv=1/(den*DOWN)+(beta*float(zmax[j])*UP)*h[sl,None]*UP
            point[sl]=np.maximum(point[sl],np.sqrt(inv@angular.T)*(1+2e-10))
    return point,nodes*(1+2e-10)

def run(weights,extra,out):
    a=read(weights,'installed-weights.npz',WEIGHTS)
    b=read(extra,'extra-physical-principal-weights.npz',EXTRA)
    if not np.array_equal(a['nodes'],b['nodes']):raise ValueError('different material nodes')
    nodes=a['nodes'];h=np.diff(nodes);P=a['principal']
    key='%g:%g:%d:%g:%g'%(4.79154174e-10,2.1e-6,9,.90,.065)
    R=b['extra'][b['key'].tolist().index(key)]
    if P.shape!=(4119,3) or R.shape!=(4119,2) or len(h)!=4119 or min(h)<=0 or min(P.min(),R.min())<0:
        raise ValueError('unexpected material data')
    zmax=primitive_residual();record={};arrays={'nodes':nodes}
    # The flat variant prices the full field directly, including every continuous radial shape.
    # Other variants price the signed P6/Z joint state in their own, explicitly named, metric.
    for name,f,z,rdiv in [('flat',0,0,1),('A-negative',.90,.065,4),
                           ('quarter',.82,.065,16),('quarter-rebalanced',.724,.148,16)]:
        if name=='flat':W=np.ones_like(P);beta=0
        else:
            W=P/(2*(1+1/f))+4.79154174e-10
            W[:,:2]+=R/rdiv
            W*=.999999
            beta=18*(1+1/z)/.0998*UP
        vals,edge=solve(h,W,beta,zmax)
        arrays[name+'-cell']=vals;arrays[name+'-node']=edge
        record[name]=dict(beta=beta,allMax=vals.max(axis=0).tolist(),allArgmax=vals.argmax(axis=0).tolist(),
            negativeMax=vals[1216:3160].max(axis=0).tolist(),negativeArgmax=(1216+vals[1216:3160].argmax(axis=0)).tolist(),
            first=vals[0].tolist(),anchor=vals[2032].tolist(),last=vals[-1].tolist(),
            southCut=edge[0].tolist(),northCut=edge[-1].tolist())
    arrays['bubbleBounds']=np.array([float(x)*UP for x in zmax])
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/'angular-state-observations.npz',**arrays)
    payload=dict(source=[WEIGHTS,EXTRA],zBounds=list(map(str,zmax)),strips=[0,.0009],
                 degrees=[0,1,2],norms=record,npz=sha256((out/'angular-state-observations.npz').read_bytes()).hexdigest())
    data=json.dumps(payload,sort_keys=True,allow_nan=False)+'\n'
    (out/'angular-state-observations.json').write_text(data)
    print('ANGULAR_STATE_PRICES',data.rstrip(),sha256(data.encode()).hexdigest(),flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for name in ('weights','extra','out'):parser.add_argument(name,type=Path)
    args=parser.parse_args()
    run(args.weights,args.extra,args.out)
