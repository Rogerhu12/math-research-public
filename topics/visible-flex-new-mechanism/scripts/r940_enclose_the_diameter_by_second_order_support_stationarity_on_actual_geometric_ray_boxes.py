"""Use the actual center and two first jets to bound both supports of every diameter."""
from fractions import Fraction
from pathlib import Path
import json
import subprocess
import sys
import numpy as np

_SCALE=2**21


class Node:
    def __init__(self,index,x,err):
        self.idx=index;v=x[index];self.lo=v.min(axis=0);self.hi=v.max(axis=0);self.error=int(err[index].max())
        self.children=[]
        if len(index)>14:
            axis=int(np.argmax(self.hi-self.lo));order=index[np.argsort(v[:,axis],kind='stable')];k=len(order)//2
            self.children=[Node(order[:k],x,err),Node(order[k:],x,err)]


def pairs_to_refine(x,err,goal):
    root=Node(np.arange(len(x)),x,err);queue=[(root,root)];suspects=set();seen=0;tested=0
    while queue:
        a,b=queue.pop();seen+=1
        delta=np.maximum(a.hi-b.lo,b.hi-a.lo);available=goal-a.error-b.error
        if available>=0 and int(delta@delta)<=available**2:continue
        if not (a.children or b.children):
            i=a.idx[:,None];j=b.idx[None,:];dv=x[i]-x[j];rest=goal-err[i]-err[j]
            mask=(rest<0)|(np.sum(dv*dv,axis=-1)>rest**2)
            rows,cols=np.nonzero(mask);tested+=mask.size
            for r,c in zip(rows,cols):
                u,v=int(a.idx[r]),int(b.idx[c])
                suspects.add(u if err[u]>=err[v] else v)
            continue
        if a is b:
            c,d=a.children;queue+= [(c,c),(c,d),(d,d)]
        elif a.children and (not b.children or len(a.idx)>=len(b.idx)):
            queue += [(z,b) for z in a.children]
        else:
            queue += [(a,z) for z in b.children]
    return suspects,seen,tested


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    coefficient=next(root.rglob('endpoint-0-exported-intervals.txt'))
    exe=out.parent/'directional_initial_diameter'
    cpp=Path(__file__).with_suffix('.cpp')
    subprocess.run(['g++','-std=c++17','-O3','-fno-fast-math','-ffp-contract=off',str(cpp),'-o',str(exe)],check=True)
    level=cfg['start'];m=2**level
    new=[(s,level,i,j) for s in range(6) for i in range(m) for j in range(m)]
    leaves={};history=[];goal=int(Fraction(cfg['diameter_goal'])*_SCALE)
    for step in range(cfg['rounds']):
        addresses=out.parent/'next-diameter-cells.txt';result=out.parent/'returned-diameter-cells.txt'
        np.savetxt(addresses,new,fmt='%d')
        subprocess.run([str(exe.resolve()),str(coefficient),str(addresses),str(result)],check=True)
        rows=np.loadtxt(result,ndmin=2)
        if len(rows)!=len(new) or not np.array_equal(rows[:,:4],new):raise ArithmeticError('incomplete cell evaluator')
        bad=[]
        for row in rows:
            key=tuple(int(z) for z in row[:4])
            if row[-1]<0 or row[-1]>10:
                bad.append(key);continue
            vals=row[4:10].reshape(3,2)*_SCALE
            lo=np.floor(vals[:,0]).astype(np.int64);hi=np.ceil(vals[:,1]).astype(np.int64)
            if np.max(abs(vals))>2**28:raise ArithmeticError('integer coordinates exceed the verified square-product range')
            center=(lo+hi)//2
            e=int(np.ceil(row[-1]*_SCALE))+int(np.maximum(center-lo,hi-center).sum())
            if e>2**27:raise ArithmeticError('integer radius exceeds the verified range')
            leaves[key]=(center,e)
        seen=tested=0
        if leaves:
            keys=list(leaves);x=np.array([leaves[k][0] for k in keys],dtype=np.int64)
            err=np.array([leaves[k][1] for k in keys],dtype=np.int64)
            ids,seen,tested=pairs_to_refine(x,err,goal);bad.extend(keys[i] for i in ids)
            for i in ids:del leaves[keys[i]]
        covered=sum(Fraction(1,4**k[1]) for k in list(leaves)+bad)
        if covered!=6:raise ArithmeticError(('incomplete cube cover',str(covered)))
        h=[step,len(rows),len(leaves),len(bad),seen,tested]
        print('TRUE INITIAL DIAMETER SUPPORT TEST',h,flush=True);history.append(h)
        if not bad or max(z[1] for z in bad)>=cfg['max_depth']:break
        new=[(f,l+1,2*i+a,2*j+b) for f,l,i,j in bad for a in (0,1) for b in (0,1)]
    keys=list(leaves);x=np.array([leaves[k][0] for k in keys],dtype=np.int64)
    e=np.array([leaves[k][1] for k in keys],dtype=np.int64)
    np.savez_compressed(out/'actual-fourth-initial-diameter-by-stationary-normal-supports.npz',address=np.array(keys),integer_center=x,
               integer_error=e,unresolved=np.array(bad,dtype=np.int32),scale=_SCALE,integer_goal=goal,statistics=history)
    print('VERIFIED ENTIRE INITIAL DIAMETER' if not bad else 'UNRESOLVED INITIAL DIAMETER CELLS',
          goal/_SCALE,len(bad),flush=True)
if __name__=='__main__':main()
