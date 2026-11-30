"""Rigid-translation-free finite displacement cuts for two changing arrays of material positions."""
import heapq
from fractions import Fraction as Q
import numpy as np


def davenport(M):
    M=np.asarray(M);out=np.zeros(M.shape[:-2]+(4,4),dtype=M.dtype)
    tr=np.asarray(np.trace(M,axis1=-2,axis2=-1),dtype=M.dtype)
    v=np.stack((M[...,2,1]-M[...,1,2],M[...,0,2]-M[...,2,0],M[...,1,0]-M[...,0,1]),axis=-1)
    out[...,0,0]=tr;out[...,0,1:]=v;out[...,1:,0]=v
    eye=np.eye(3,dtype=M.dtype)
    out[...,1:,1:]=M+M.swapaxes(-1,-2)-tr[...,None,None]*eye
    return out


def farthest(X):
    # The candidates are hull vertices of the same complete finite initial cloud.
    from scipy.spatial import ConvexHull
    idx=ConvexHull(X).vertices
    best=(-1.,0,0)
    for start in range(0,len(idx),192):
        a=idx[start:start+192];v=X[a,None]-X[idx][None]
        ds=np.einsum('...i,...i->...',v,v)
        i,j=np.unravel_index(np.argmax(ds),ds.shape)
        if ds[i,j]>best[0]:best=(float(ds[i,j]),int(a[i]),int(idx[j]))
    return best


class Component:
    def __init__(self,X,Y,JA,JB,component,AX,AY):
        ids=np.asarray(component['vertices'],int);w=np.asarray(component['weights'],float)
        if len(w)!=len(ids) or np.min(w)<0 or not np.isfinite(w).all() or not w.sum()>0:
            raise ValueError('invalid parity-specific material weights')
        w=w/w.sum();h=int(component['parity'])
        if h not in (-1,1):raise ValueError('incorrect determinant sign')
        def centered(a):
            return a-np.tensordot(w,a,axes=(0,0))
        x,y,a,b=[centered(v[ids]) for v in (X,Y,AX,AY)]
        dx,dy=centered(JA(ids)),centered(JB(ids))
        # Last coordinate is physical XYZ. Columns represent a single common true displacement.
        self.A=np.einsum('i,ij,ij->',w,2*x-a,a)+np.einsum('i,ij,ij->',w,2*y-b,b)
        self.dA=2*(np.einsum('i,ikz,iz->k',w,dx,a)+np.einsum('i,ikz,iz->k',w,dy,b))
        C=(y-b).T@(w[:,None]*a)+b.T@(w[:,None]*x)
        DC=np.einsum('i,ikt,is->kts',w,dy,a)+np.einsum('i,it,iks->kts',w,b,dx)
        mirror=np.array([1.,1.,float(h)])
        self.H=self.A*np.eye(4)-2*davenport(C*mirror)
        self.dH=self.dA[:,None,None]*np.eye(4)-2*davenport(DC*mirror)
        self.parity=h;self.vertices=ids.tolist();self.weights=w.tolist()
    def bottom(self,v):
        H=self.H+np.einsum('k,kij->ij',v,self.dH)
        vals,vec=np.linalg.eigh(H);u=vec[:,0]
        return float(vals[0]),np.einsum('i,kij,j->k',u,self.dH,u),u.tolist()


class OrbitCut:
    def __init__(self,X,Y,AX,AY,witness,gamma,delta):
        self.X=X;self.gamma=gamma;self.delta=delta
        JA=lambda ids:X.columns(ids)[:,:,0]
        JB=lambda ids:Y.columns(ids)[:,:,0]
        self.signs=[Component(X.Y[:,0],Y.Y[:,0],JA,JB,z,AX.Y[:,0],AY.Y[:,0]) for z in witness['components']]
        if set(z.parity for z in self.signs)!={-1,1}:raise ValueError('two rigid components required')
        self.D02=farthest(X.Y[:,0])[0]
    def cut(self,v):
        X=self.X.Y[:,0]+self.delta(v)
        d2,i,j=farthest(X);g=self.X.columns([i,j])[:,:,0]
        dD2=2*(g[0]-g[1])@(X[i]-X[j])
        rows=[];doc=[]
        for comp in self.signs:
            lam,grad,q=comp.bottom(v)
            res=(self.gamma**2*d2-lam)/self.D02
            a=(self.gamma**2*dD2-grad)/self.D02
            rows.append(('rigid_component',float(res-a@v),a))
            doc.append(dict(parity=comp.parity,minimum=lam,quaternion=q,diameter_pair=[i,j],
                       squared_finite_diameter=d2,required_ratio=self.gamma,normalized_squared_shortfall=float(res)))
        return rows,doc


def rational_diameter_bound(X,cap):
    # A dyadic bounding-box tree. Nodes remaining after the pair budget retain a genuine upper bound.
    a=[[float(v).as_integer_ratio() for v in row] for row in X]
    scale=max(q for row in a for _,q in row)
    A=[tuple(p*(scale//q) for p,q in row) for row in a]
    nodes=[]
    def build(ids):
        lo=tuple(min(A[i][k] for i in ids) for k in range(3));hi=tuple(max(A[i][k] for i in ids) for k in range(3))
        n=len(nodes);nodes.append(None);children=[]
        if len(ids)>12:
            k=max(range(3),key=lambda j:hi[j]-lo[j]);s=sorted(ids,key=lambda i:A[i][k]);m=len(s)//2
            children=[build(s[:m]),build(s[m:])]
        nodes[n]=(lo,hi,children,ids if not children else None,len(ids));return n
    def upper(i,j):
        a,b,*_=nodes[i];c,d,*_=nodes[j]
        return sum(max((a[k]-d[k])**2,(b[k]-c[k])**2) for k in range(3))
    def ds(i,j):return sum((u-v)**2 for u,v in zip(A[i],A[j]))
    root=build(list(range(len(A))));_,i,j=farthest(X);best=ds(i,j);heap=[(-upper(root,root),root,root)]
    count=0
    while heap and -heap[0][0]>best and count<cap:
        _,i,j=heapq.heappop(heap);count+=1;ci,cj=nodes[i][2],nodes[j][2]
        if not ci and not cj:
            best=max(best,max(ds(v,w) for v in nodes[i][3] for w in nodes[j][3]));continue
        if i==j:children=[(ci[0],ci[0]),(ci[0],ci[1]),(ci[1],ci[1])]
        elif ci and (not cj or nodes[i][4]>=nodes[j][4]):children=[(v,j) for v in ci]
        else:children=[(i,w) for w in cj]
        for vi,wj in children:
            up=upper(vi,wj)
            if up>best:heapq.heappush(heap,(-up,vi,wj))
    high=max(best,-heap[0][0] if heap else best)
    return Q(best,scale**2),Q(high,scale**2),count


def posdef(A):
    a=[list(row) for row in A]
    for i in range(len(a)):
        d=a[i][i]
        if d<=0:return False
        for j in range(i+1,len(a)):
            for k in range(i+1,len(a)):a[j][k]-=a[j][i]*a[i][k]/d
    return True


def exact_finite_certificate(X,Y,witness,branches=18000,bits=54):
    loD,hiD,count=rational_diameter_bound(X,branches);res=[]
    for comp in witness['components']:
        ids=comp['vertices'];weights=[Q.from_float(float(v)) for v in comp['weights']]
        if not weights or min(weights)<0 or sum(weights)<=0:raise ValueError('invalid exact weights')
        total=sum(weights);w=[v/total for v in weights]
        def exact(A):
            B=np.asarray([[Q.from_float(float(v)) for v in A[i]] for i in ids],dtype=object)
            return B-np.asarray(w,dtype=object)@B
        a,b=exact(X),exact(Y)
        C=(b.T*np.asarray(w,dtype=object))@a
        moment=sum(v*(sum(z*z for z in x)+sum(z*z for z in y)) for v,x,y in zip(w,a,b))
        parity=int(comp['parity'])
        H=moment*np.eye(4,dtype=object)-2*davenport(C*np.asarray([1,1,parity],dtype=object))
        low=Q(0);high=moment+2*sum(abs(e) for e in C.ravel())
        for _ in range(bits):
            mid=(low+high)/2
            if posdef(H-mid*np.eye(4,dtype=object)):low=mid
            else:high=mid
        res.append((parity,low,high))
    if set(r[0] for r in res)!={1,-1} or hiD<=0:raise ValueError('missing rigid component or diameter')
    lower=min(x[1] for x in res)
    return dict(squared_finite_diameter=[str(loD),str(hiD)],visited_diameter_boxes=count,
          both_weighted_squared_minima=[[h,str(lo),str(hi)] for h,lo,hi in res],
          squared_ratio_lower=str(lower/hiD),reaches_three_tenths_on_finite_positions=100*lower>=9*hiD,
          continuous_initial_diameter_enclosed=False,interpolation_enclosed=False)
