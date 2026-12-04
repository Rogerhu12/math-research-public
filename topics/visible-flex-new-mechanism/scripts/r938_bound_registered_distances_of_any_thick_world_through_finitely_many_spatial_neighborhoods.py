"""Bound an entire class of reach-constrained completions using fixed marked boundaries and spatial neighborhoods."""
from fractions import Fraction as Q
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from flint import arb,ctx,fmpq

def aq(x):
    x=Q(x);return arb(fmpq(x.numerator,x.denominator))
def vec(x):
    return [aq(Q.from_float(float(z))) for z in x]
def plus(a,b):return [x+y for x,y in zip(a,b)]
def minus(a,b):return [x-y for x,y in zip(a,b)]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def norm(a):return dot(a,a).sqrt()
def cross(a,b):return [a[(j+1)%3]*b[(j+2)%3]-a[(j+2)%3]*b[(j+1)%3] for j in range(3)]
def outward(v,up):
    k=Q.from_float(float(v.upper() if up else v.lower()))
    for pad in (Q(1,10**14),Q(1,10**11),Q(1,10**8)):
        a=k+(pad if up else -pad)
        if (aq(a)>v if up else aq(a)<v):return str(a)
    raise ValueError('No outward rational bound')

class Mouths:
    def __init__(self,co,count):
        self.co=co;self.count=count;self.cache={};self.tangents={}
        self.C=[(2*arb.pi()*j/count).cos() for j in range(count)]
        self.S=[(2*arb.pi()*j/count).sin() for j in range(count)]
    def endpoint(self,side,idx):
        idx=int(idx)%self.count;key=(side,idx)
        if key not in self.cache:
            co=self.co[side]
            def row(radial,angular):
                result=[arb(0) for _ in range(3)]
                for k,z in enumerate(co[radial]):
                    j=idx*k%self.count
                    # Re[i*k*(a+ib)*exp(iku)] or Re[(a+ib)*exp(iku)].
                    for d,q in enumerate(z):
                        A=aq(Q.from_float(float(q.real)));B=aq(Q.from_float(float(q.imag)))
                        result[d]+=-k*(A*self.S[j]+B*self.C[j]) if angular else A*self.C[j]-B*self.S[j]
                return result
            X=row(0,0);U=row(0,1);T=row(1,0)
            N=cross(U,T);m=norm(N)
            if not m>0:raise ValueError('Hard tangent plane is singular')
            self.cache[key]=(X,[z/m for z in N]);self.tangents[key]=T
        return self.cache[key]
    def lower(self,j,offset,r):
        P,n=self.endpoint(0,j);Q1,m=self.endpoint(1,j+offset)
        D=minus(Q1,P);d=norm(D)
        if not d>0:raise ValueError('Zero hard chord')
        b=1/r
        low=d
        for v in (n,m):
            sine=abs(dot(D,v))/d
            # Only a lower endpoint of sine is needed. The floor avoids division
            # problems if a rounded interval at one includes a value above one.
            lower=max(Q(0),min(Q(1),Q(outward(sine,False))))
            angle=aq(lower).asin();a=angle/b if angle/b<d/2 else aq(max(Q(0),min(Q(outward(angle/b,False)),Q(outward(d/2,False)))))
            low+=a-(angle.sin()-(angle-b*a).sin())/b
        return low

class Network:
    def __init__(self,points,nodes,count,radius,maxedge,grid):
        # Index 0..G-1 is the lower circle, G..2G-1 the upper.
        self.pts=points;self.G=count;self.r=radius;self.grid=grid
        pairs=cKDTree(points).query_pairs(maxedge,output_type='ndarray')
        self.i,self.j=pairs.T;self.dist=np.linalg.norm(points[self.i]-points[self.j],axis=1)
        keep=(self.dist>1e-14)
        self.i,self.j,self.dist=self.i[keep],self.j[keep],self.dist[keep]
        self.free=(np.arange(len(points))>=2*count).astype(int)
        self.src=np.arange(0,count,grid);self.nodes=nodes
    def read(self,slack,offsets):
        d=self.dist+slack*(self.free[self.i]+self.free[self.j])
        ok=d<2*self.r
        i=self.i[ok];j=self.j[ok];w=2*self.r*np.arcsin(d[ok]/(2*self.r))
        g=coo_matrix((np.r_[w,w],(np.r_[i,j],np.r_[j,i])),shape=(len(self.pts),len(self.pts))).tocsr()
        dist,pred=dijkstra(g,indices=self.src,return_predecessors=True,directed=False)
        out=[]
        for k in offsets:
            dest=self.G+(self.src+k)%self.G;row=np.arange(len(self.src))
            route=dist[row,dest];ix=int(np.argmin(route))
            if not np.isfinite(route[ix]):out.append(None);continue
            p=int(dest[ix]);seq=[p]
            while p!=self.src[ix]:
                p=int(pred[ix,p])
                if p<0:raise ValueError('Broken predecessor chain')
                seq.append(p)
            out.append(dict(phase=int(self.src[ix]),offset=int(k),chain=seq[::-1],upper=float(route[ix])))
        return out
    def certify(self,chosen,mouths,slack,r):
        chain=chosen['chain'];n=self.G;pts=[];tags=[]
        for j in chain:
            if j<2*n:
                p=mouths.endpoint(j//n,j%n)[0];tags.append(dict(mouth=j//n,phase_index=j%n))
            else:
                p=vec(self.pts[j]);tags.append(dict(held_node=self.nodes[j-2*n],center_dyadic=[float(v).hex() for v in self.pts[j]]))
            pts.append(p)
        def upper(delta):
            cost=arb(0);longest=arb(0)
            for j in range(len(chain)-1):
                chord=norm(minus(pts[j+1],pts[j]))+delta*int(self.free[chain[j]]+self.free[chain[j+1]])
                if not chord<2*r:return None
                cost+=2*r*(chord/(2*r)).asin()
                longest=chord if chord>longest else longest
            return cost
        return tags,upper

def heading_budget(mouths,j,lower,epsilon):
    # Xs, including the right trace, is oriented in increasing bridge arclength.
    X0,_=mouths.endpoint(0,j);X1,_=mouths.endpoint(1,j)
    T=[]
    for side in (0,1):
        t=mouths.tangents[(side,j)];speed=norm(t);T.append([v/speed for v in t])
    axis=plus(*T);a=norm(axis)
    if not a>0:return dict(status='opposing end tangents')
    axis=[v/a for v in axis];part=dot(minus(X1,X0),axis)
    co=dot(T[0],axis);required=lower*((1-epsilon)/(1+epsilon)).sqrt()
    if not (co>0 and part>0):return dict(status='the acute tangent cone is inapplicable')
    upper=part/co
    obj=dict(status='positive projected chord',cone_cosine=outward(co,False),
        projected_chord_upper=outward(part,True),endpoint_cone_length_upper=outward(upper,True),
        rotated_pair_length_required=outward(required,False),excludes_full_endpoint_cone=bool(upper<required))
    if co<1 and part/required<1:
        obj['heading_excursion_past_end_cone_radians_lower']=outward((part/required).acos()-co.acos(),False)
    return obj
