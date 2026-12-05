"""Release the terminal cap's entire rigid pose and test the two retained marked circles."""
import argparse
import json
import math
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog


def iv(lo,hi):
    return arb(float(lo)).union(arb(float(hi)))


def aq(q):
    return arb(str(q.numerator))/int(q.denominator)


def dot(a,b):
    return sum((x*y for x,y in zip(a,b)),arb(0))


def up(a):
    return math.nextafter(float(a.upper()),math.inf)


def down(a):
    return math.nextafter(float(a.lower()),-math.inf)


def angular(n,k):
    t=2*arb.pi()*(k%n)/n
    return t.cos(),t.sin()


def row_data(t,b,hard,circ,dist,k2):
    i,k,j,l=t
    D=[v-w for v,w in zip(hard[i],hard[k])]
    V=[v-w for v,w in zip(circ[j],circ[l])]
    U=aq(dist[i][j]+dist[k][l]);rhs=dot(D,D)+dot(V,V)-k2*U**2
    return rhs,[2*D[d]*V[e] for e in range(2) for d in range(3)]


def source_diameter(x,y,U):
    D=[q-p for q,p in zip(x,y)];d2=dot(D,D);s2=aq(U)**2
    return dict(distance_floor=down(d2.sqrt()),path_upper=up(aq(U)),ratio=down(d2.sqrt()/aq(U)),
                arbitrary_g_epsilon=down((d2-s2)/(d2+s2)))


def yaw_test(rows,n=8192):
    b=np.array([float(v[0].mid()) for v in rows])
    A=np.array([[float(p.mid()) for p in v[1]] for v in rows])
    # True orthonormal horizontal columns are (cos,sin,0),(-sin,cos,0).
    a=A[:,0]+A[:,4];c=A[:,1]-A[:,3]
    keep=[];best=None
    for first in range(0,n,256):
        ids=np.arange(first,min(n,first+256));phi=2*np.pi*(ids+.5)/n
        scores=b[:,None]-a[:,None]*np.cos(phi)-c[:,None]*np.sin(phi)
        for p,i in enumerate(ids):
            j=int(scores[:,p].argmax());beta,B=rows[j]
            z=2*arb.pi()*(2*int(i)+1)/(2*n);aa=B[0]+B[4];cc=B[1]-B[3]
            v=beta-aa*z.cos()-cc*z.sin()-(abs(aa)+abs(cc))*arb.pi()/n
            if not v>0:keep.append(int(i))
            elif best is None or down(v)<best:best=down(v)
    def segments(ids):
        result=[]
        for i in ids:
            if not result or result[-1][1]!=i:result.append([i,i+1])
            else:result[-1][1]=i+1
        return result
    return dict(yaw_cells=n,unexcluded=len(keep),unexcluded_bins=segments(keep),
                smallest_positive_squared_margin=best)


def main(args,cfg):
    ctx.prec=160;start=time.perf_counter();op=cfg['pose_release']
    ar=np.load(args.input/'graph_return'/cfg['graph_return']['vertices']['name'])
    paths=np.load(args.input/'graph_return'/cfg['graph_return']['paths']['name'])
    ix=ar['marks'];n=len(ix)//4;assert np.array_equal(ix,paths['ids']) and n==48
    scale=int(paths['scale']);upper=paths['upper'];lo=ar['lo'][ix][:n];hi=ar['hi'][ix][:n]
    hard0=[[iv(a,b) for a,b in zip(x,y)] for x,y in zip(lo,hi)]
    hf=(lo+hi)/2;U=upper[:n,n:2*n];uf=U/scale
    distances=[[Q(int(v),scale) for v in row] for row in U]
    dpol=Q(1000001,999999);k2=aq(dpol)
    radius=arb(1.10)*arb(.83).sin()
    # At h=1 the terminal cap is a round disk. Its axes and translation are free.
    circ=[[radius*a,radius*b] for a,b in [angular(n,j) for j in range(n)]]
    cf=np.array([[float(v.mid()) for v in p] for p in circ]);traj=[]
    weights=[]
    doc=dict(status='running',phases=[],phase_count=n,n=n,arc_scale=scale)
    def flush():
        doc['seconds']=time.perf_counter()-start
        (args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    flush()
    for phase in range(n):
        ids=(np.arange(n)+phase)%n;h=hf[ids];hard=[hard0[int(i)] for i in ids]
        d=np.linalg.norm(h[:,None,:]-h[None,:,:],axis=2);u=upper[:n,:n]/scale
        np.fill_diagonal(u,np.inf);best=np.unravel_index(np.argmax(d/u),d.shape)
        i,k=map(int,best);vv=source_diameter(hard[i],hard[k],Q(int(upper[i,k]),scale))
        rec=dict(shift=phase,lower_pair=[i,k],self_test=vv);doc['phases'].append(rec)
        if phase not in op['test_rigid_phases']:continue
        keep=np.argsort(uf,axis=0)[:op['near'],:]
        keys=set()
        for j in range(n):
            for step in [4,8,12,16,20,24]:
                l=(j+step)%n
                for i in keep[:,j]:
                    for k in keep[:,l]:
                        if i!=k:keys.add((int(i),int(k),j,l))
        keys=np.array(sorted(keys),dtype=int);i,k,j,l=keys.T
        D=h[i]-h[k];V=cf[j]-cf[l]
        b=(D*D).sum(1)+(V*V).sum(1)-float(dpol)*(uf[i,j]+uf[k,l])**2
        A=(2*V[:,:,None]*D[:,None,:]).reshape(-1,6)
        lp=linprog(np.r_[np.zeros(6),1.],A_ub=np.column_stack((-A,-np.ones(len(A)))),b_ub=-b,
                   bounds=[(-1.,1.)]*6+[(None,None)],method='highs')
        if not lp.success:raise ArithmeticError(lp.message)
        w=np.rint(np.maximum(0.,-lp.ineqlin.marginals)*2**34).astype(np.int64);sel=np.flatnonzero(w)
        if not len(sel):raise ArithmeticError('No nonnegative row selected')
        B=arb(0);T=[arb(0)]*6;records=[]
        for p in sel:
            q=int(w[p]);key=list(map(int,keys[p]));rr,yy=row_data(key,b,hard,circ,distances,k2)
            B+=q*rr;T=[v+q*a for v,a in zip(T,yy)];records.append([*key,q])
        val=(B-sum(abs(v) for v in T))/int(w[sel].sum())
        rec.update(rigid_rows=len(keys),relaxed_objective=float(lp.fun),rigid_pose_lower=down(val),dual=records)
        # The full yaw orbit is inexpensive to verify on a representative
        # selection of exact rows. Additional rows could shrink the surviving set.
        angles=np.linspace(0,2*np.pi,128,endpoint=False)
        chosen=np.unique(np.argmax(b[:,None]-(A[:,0]+A[:,4])[:,None]*np.cos(angles)-
                                        (A[:,1]-A[:,3])[:,None]*np.sin(angles),axis=0))
        qr=[row_data(list(map(int,keys[p])),b,hard,circ,distances,k2) for p in chosen]
        rec['yaw']=yaw_test(qr)
        if phase==n//4:
            j=26;i=36;y=arb(-.25)+arb.pi()/2;cs,sn=y.cos(),y.sin()
            x0,x1=circ[j];X=[cs*x0-sn*x1,sn*x0+cs*x1]
            rec['vertical_translation_pair']=dict(ids=[i,j],**source_diameter(hard[i][:2],X,distances[i][j]))
        flush()
    worst=max(doc['phases'],key=lambda p:p['self_test']['ratio'])
    doc['largest_invariant_lower_rim_ratio']=worst
    doc.update(status='complete');flush()


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for k in ['input','out','config']:cli.add_argument('--'+k,type=Path,required=True)
    args=cli.parse_args();args.out.mkdir(exist_ok=True);main(args,json.loads(args.config.read_bytes()))
