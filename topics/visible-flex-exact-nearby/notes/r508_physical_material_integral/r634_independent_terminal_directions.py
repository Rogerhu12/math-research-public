"""All 357+357 endpoint loads, without prescribing a common graph of directions."""
import argparse
from pathlib import Path
import numpy as np
import r634_common_nodal_turns as old
import r634_joint_terminal_inertia as verify

# The old install has -I on the south rows. The north rows instead inject
# into the second summand here, with the same two scalar signs as before.
K=old.N+2
P=2*K
old.PORT=verify.N=P
def second(_):
    return np.eye(K,P,k=K,dtype=np.int64)*old.SCALE
old.frame=second

def certify(rows,tag):
    n=len(rows)
    assert n==P and all(len(x)==P for x in rows)
    a=np.asarray(rows,float)
    assert np.all(np.isfinite(a)) and np.array_equal(a,a.T)
    k=0
    while np.max(abs(a))>=32:
        a/=2;k+=1
    # At most 714*(2**24-1)**2 < 2**58 per digit product.
    d,r=verify.spectrum(a)
    r+=130*P
    p=sum(x>r for x in d);q=sum(x<-r for x in d)
    left=max(0,min(q,K)-2); right=min(P,max(P-p,K)+2)
    print('INDEPENDENT_FORM',tag,'rescale',k,'positive',p,'negative',q,'error',r,
          'first',left,'centers',list(d[left:right]),flush=True)
    return a,k

def joint(root,out):
    l,h,rot,phys,t,e=old.before_witness(root)
    assert np.array_equal(rot,second(None))
    assert 8773825+int(l['negative'])-int(h['negative'])+old.inertia(phys)-2==8773827
    out.mkdir(exist_ok=True,parents=True)
    forms={}
    for k in (-1,1,0,16):
        rows=[row.copy() for row in t]
        for i in range(2):rows[i][i]+=k*e
        w,a=old.conditional(rows,2)
        assert w[0][0]>0 and w[0][0]*w[1][1]>w[1][0]**2
        val,s=certify(a,'witness'+str(k))
        forms['k'+str(k)]=np.ldexp(val,s)
    val,s=certify([row[2:] for row in t[2:]],'before')
    forms['direct']=np.ldexp(val,s)
    forms['W']=np.array([r[:2] for r in t[:2]],float)
    forms['F']=np.array([r[2:] for r in t[:2]],float)
    np.savez_compressed(out/'independent-terminals.npz',**forms)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('action',choices=['side','join'])
    p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--side',type=int,choices=[-1,1])
    z=p.parse_args()
    if z.action=='side':old.side_run(z.root,z.side,z.out)
    else:joint(z.root,z.out)
