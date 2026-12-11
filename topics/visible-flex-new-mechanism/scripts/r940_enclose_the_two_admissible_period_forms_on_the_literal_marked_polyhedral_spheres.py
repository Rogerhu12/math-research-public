"""Directed trial energies and an exhaustive integral lattice test on two literal marked meshes."""
import hashlib,json,sys,itertools
from pathlib import Path
import numpy as np
from flint import arb,ctx,fmpq


def exact(x):
    n,d=float(x).as_integer_ratio()
    return arb(fmpq(n,d))


def sq(v):
    return sum(x*x for x in v)


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def matrix(file):
    z=np.load(file)
    f=z['covered_faces'];cp=z['covered_to_sphere_vertices'];base=z['sphere_faces'];marks=z['ordered_mark_vertices']
    assert np.array_equal(cp[f],np.tile(base,(2,1)))
    assert np.array_equal(np.sort(np.flatnonzero(np.bincount(cp)==1)),np.sort(marks))
    assert np.all(np.isin(np.bincount(cp),[1,2]))
    loc=z['integer_face_primitive'].astype(np.int64)
    dloc=loc[:,[1,2,0]]-loc
    # Match opposite cochain values on every edge. Distinguish multiple edges
    # using their true cut paths in the independent incidence reconstruction.
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import dijkstra,connected_components
    n=int(base.max())+1;nface=len(base);e=base[:,[0,1,1,2,2,0]].reshape(-1,2)
    order=np.argsort(e.min(axis=1)*n+e.max(axis=1))
    lo,hi=order[::2],order[1::2];assert np.array_equal(e[lo],e[hi,::-1])
    ed=np.sort(e[lo],axis=1);i,j=ed.T;physical=z['sphere_positions']
    weight=np.linalg.norm(physical[i]-physical[j],axis=1)
    graph=coo_matrix((np.tile(weight,2),(np.r_[i,j],np.r_[j,i])),shape=(n,n)).tocsr()
    idx={(int(a),int(b)):k for k,(a,b) in enumerate(ed)}
    def path(a,b,blocked):
        g=graph.copy();rr,cc=g.nonzero();g.data[np.isin(rr,blocked)|np.isin(cc,blocked)]=np.inf
        dist,parent=dijkstra(g,indices=int(a),directed=False,return_predecessors=True)
        assert np.isfinite(dist[b]);ret=[int(b)]
        while ret[-1]!=a:ret.append(int(parent[ret[-1]]))
        return ret[::-1]
    a,b,c,d=marks;first=path(a,b,[c,d]);second=path(c,d,first)
    assert not set(first)&set(second)
    cuts=np.zeros(len(ed),np.int64)
    for path0 in (first,second):
        assert len(set(path0))==len(path0)
        for left,right in zip(path0,path0[1:]):cuts[idx[min(left,right),max(left,right)]]=1
    stride=3*nface;A=np.r_[lo,lo+stride];B=np.r_[hi+stride*cuts,hi+stride*(1-cuts)]
    covered=f[:,[0,1,1,2,2,0]].reshape(-1,2)
    assert np.array_equal(covered[A],covered[B,::-1])
    one=dloc.reshape(-1,2);assert np.array_equal(one[A],-one[B])
    # Integer values on edges give integral periods, and intersection ±1 is unimodular.
    e1,e2=(loc[:,1]-loc[:,0]).T,(loc[:,2]-loc[:,0]).T
    inter=int((e1[0]*e2[1]-e1[1]*e2[0]).sum())
    assert abs(inter)==2
    X=[[exact(v) for v in row] for row in physical]
    Y=[[exact(v) for v in row] for row in z['dyadic_vertex_potential']]
    H=[arb(0),arb(0),arb(0)]
    for ff,ll in zip(f,loc):
        aa,bb,cc=[X[cp[k]] for k in ff]
        v=[b-a for a,b in zip(aa,bb)];w=[c-a for a,c in zip(aa,cc)]
        E,F,G=sq(v),dot(v,w),sq(w);den=2*(E*G-F*F).sqrt();assert den>0
        w1=[Y[ff[1]][k]-Y[ff[0]][k]+int(ll[1,k]-ll[0,k]) for k in range(2)]
        w2=[Y[ff[2]][k]-Y[ff[0]][k]+int(ll[2,k]-ll[0,k]) for k in range(2)]
        for k,(i,j) in enumerate(((0,0),(0,1),(1,1))):
            H[k]+=(G*w1[i]*w1[j]-F*(w1[i]*w2[j]+w2[i]*w1[j])+E*w2[i]*w2[j])/den
    return H,dict(file=file.name,sha=hashlib.sha256(file.read_bytes()).hexdigest(),vertices=len(X),faces=len(f),twice_intersection=inter,U=list(map(str,H)))


def main():
    q=json.loads(Path(sys.argv[1]).read_text());base=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=q['bits']
    H=[];reports=[]
    for tag in ('initial','terminal'):
        arr,rep=matrix(next(base.rglob(tag+'-integral-period-pair-and-dyadic-potentials.npz')))
        H.append(arr);reports.append(rep)
    A,B,C=H[0];D,E,F=H[1];det=D*F-E**2
    # H0 <= U0 and H1 >= U1/detU1. Account for the full GL(2,Z).
    c=arb(fmpq(q['ratio'][0],q['ratio'][1]));maxentry=q['enumeration_bound']
    assert min(D,F)>0 and det>0 and ((maxentry+1)**2)*det/(D+F)>c*det*max(A,C)
    def quad(v,w):
        a,b=v;e,f=w
        return a*e*D+(a*f+b*e)*E+b*f*F
    choices=list(itertools.product(range(-maxentry,maxentry+1),repeat=2));checked=0
    for x in choices:
        for y in choices:
            if abs(x[0]*y[1]-x[1]*y[0])!=1:continue
            h=c*det*A-quad(x,x);k=c*det*C-quad(y,y);b=c*det*B-quad(x,y)
            assert h<0 or k<0 or h*k-b*b<0
            checked+=1
    err=(c-1)/(c+1)
    rep=dict(surfaces=reports,forbidden_dilatation=str(c),minimum_metric_error=str(err),tested=checked)
    (out/'directed-trials-and-lattice-exclusion.json').write_text(json.dumps(rep,indent=2));print('CERTIFIED POLYHEDRAL PERIODS',json.dumps(rep))


if __name__=='__main__':main()
