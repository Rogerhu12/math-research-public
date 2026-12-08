"""Subtract the two exactly solved gauge directions from the complete meridian adjoints."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from r596_p6_low_adjoint_primitives import mass_matrices,dual
from r596_selected_meridian_adjoint import digest
from r596_full_physical_trial_load import HASH

def weights():
    u=F(43,100)
    return [F(0)]+[(1-u*u)*j*u**(j-1) for j in range(1,47)]

def known(path):
    with np.load(path) as d:
        assert list(d['sources'])==HASH
        cut=d['cut']; anchor=d['anchor']
    assert cut.shape==(2,47,5) and anchor.shape==(47,5)
    s=F(2171,10**10)
    controls=[[1,-s,1,0,0],[1,0,F(-1,2),2,F(-1,2)],[1,s,0,0,1]]
    w=weights(); center=F(150339791332564632726461,2**128);amp=F(29756493648893159442542,2**128)
    out=[]
    for c in controls:
        C=center+sum(x*(F(float(a))-F(float(b))) for a,b,x in zip(cut[0,0],cut[1,0],c))
        A=amp+sum(w[j]*sum(F(float(anchor[j,k]))*z for k,z in enumerate(c)) for j in range(47))
        out.append([float(C),float(A)])
    return np.abs(out).max(axis=0)*(1+1e-13)+1e-140

def select(nodes,loads,anchor):
    n=len(nodes)-1;h=np.diff(nodes);M,D=mass_matrices()
    idx=np.column_stack([6*np.arange(n),6*np.arange(1,n+1),
                         *(6*np.arange(n)+k for k in range(1,6))])
    rows=np.broadcast_to(idx[:,:,None],(n,7,7)).reshape(-1)
    cols=np.broadcast_to(idx[:,None,:],(n,7,7)).reshape(-1)
    numer=np.zeros((2,2));den=np.zeros(2)
    for j,w in enumerate(weights()):
        m=.5 if j else 1.; typ=int(j>0)
        B=m*((1+9*j*j)*h[:,None,None]/2*M+2/h[:,None,None]*D)
        G=coo_matrix((B.reshape(-1),(rows,cols)),shape=(6*n+1,6*n+1)).tocsc()
        r=np.zeros((len(G.indptr)-1,3));np.add.at(r[:,:2],idx,loads[:,:,j,:])
        if j:
            r[6*anchor,2]=float(w)
        else:
            r[0,2]=1.;r[-1,2]=-1.
        # Only a selection. The verification below allows arbitrary binary64 multipliers.
        v=splu(G).solve(r[:,2])
        numer[typ]+=v@r[:,:2];den[typ]+=v@r[:,2]
    return numer/den[:,None]

def run(root):
    p=next(root.rglob('p6-low-adjoints.npz'))
    if digest(p)!='dcc527d96a11ea84f5b54cb1b0874cc4700d171567fd81587d2ce0728ff818b1':
        raise ValueError('wrong full continuous adjoints')
    with np.load(p) as d:
        nodes=d['nodes'];loads=d['p6'];rad=d['radii'];tail=np.sqrt(d['tail2'].sum(axis=(0,1)))*(1+2e-10)
    loc=np.flatnonzero(nodes==5.244888502563817)
    if len(loc)!=1 or np.any(np.diff(nodes)<=0):raise ValueError('different material anchor')
    k=int(loc[0]);w=weights();c=select(nodes,loads,k)
    for cell,slot,z in ((0,0,c[0]),(-1,1,-c[0])):
        loads[cell,slot,0]-=z
        rad[cell,slot,0]+=2e-14*(abs(z)+abs(loads[cell,slot,0]))+1e-150
    for j in range(1,47):
        z=float(w[j])*c[1]
        loads[k,0,j]-=z
        rad[k,0,j]+=2e-14*(abs(z)+abs(loads[k,0,j]))+1e-150
    nominal,err=dual(nodes,loads,rad)
    leakage=np.max(np.diff(nodes))*np.sqrt(1+138**2)/11*(1+1e-12)
    whole=np.hypot(nominal,tail+leakage*nominal)*(1+1e-12)
    g=known(next(root.rglob('field355-prices-0.npz')))
    known_price=(abs(c).T@g)*(1+1e-12)+1e-150
    if not np.all(np.isfinite(whole)) or not np.all(np.isfinite(known_price)):
        raise ArithmeticError('invalid gauge accounting')
    print('GAUGES_ON_TWO_FULL_ADJOINTS',json.dumps(dict(selected=c.tolist(),
          gauge=g.tolist(),knownCharge=known_price.tolist(),nodal=nominal.tolist(),
          arithmetic=err.tolist(),zero=tail.tolist(),whole=whole.tolist())))
if __name__=='__main__':
    run(Path(sys.argv[1]))
