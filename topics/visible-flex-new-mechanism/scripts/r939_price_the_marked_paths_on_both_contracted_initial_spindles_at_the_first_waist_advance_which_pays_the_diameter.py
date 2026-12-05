"""Directed path comparisons after transferring the actual certified vertices through each nonlinear deformation."""
import argparse
import bisect
import hashlib
import json
import math
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb, ctx
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree

import r939_enclose_the_complete_diameter_of_two_nonlinearly_contracted_spindles_from_all_fifty_seven_certified_center_slabs_and_the_true_transformed_receivers as size

SCALE = 2**30
R = Q(28384,100000)
C = Q(float(1.485))
ar, hi, lo, up, down = size.ar, size.hi, size.lo, size.up, size.down


def surplus(raw,parts):
    K=[parts[0]]*5+parts+[parts[-1]]*5
    mass=[(K[i+6]-K[i])/6 for i in range(3,len(K)-9)]
    out=[]
    for c in np.split(raw,6)[4:]:
        integral=[Q(0)]
        for m,v in zip(mass,c): integral.append(integral[-1]+m*Q(float(v)))
        integral[-1]=Q(0)
        integral=[max(Q(0),x) for x in integral]
        coeff=[Q(0)]*3+[(b-a)/m for a,b,m in zip(integral,integral[1:],mass)]+[Q(0)]*3
        g=[Q(0)]
        for i,d in enumerate(coeff): g.append(g[-1]+(K[i+6]-K[i])*d/(6*C))
        assert g[-1]==0 and min(g)>=0
        out.append(([K[0]]+K+[K[-1]],g,6))
    return out


def angular_integral(x,A,B):
    s,c=A.sin(),A.cos()
    # Integral_0^1 exp(i B t^2) dt. Taylor along the imaginary axis
    # has remainder at most |B|^(n+1)/((n+1)! (2n+3)).
    real=arb(0); imag=arb(0); power=arb(1)
    for j in range(17):
        term=power/(math.factorial(j)*(2*j+1))
        if j%4==0:real+=term
        elif j%4==1:imag+=term
        elif j%4==2:real-=term
        else:imag-=term
        power*=B
    res=x*(c*real-s*imag)
    err=abs(x*power)/(math.factorial(17)*35)
    return (res-err).union(res+err)


class Position:
    def __init__(self,raw,edges,m):
        self.parts=[Q(float(z)) for z in edges];self.m=m
        a,end,_=size.canonical(raw,self.parts)
        self.scale=ar(end).cos()
        fields=a+surplus(raw,self.parts)
        self.tables=[];self.cache={}
        height=ar(self.parts[0])
        for L,H in zip(self.parts,self.parts[1:]):
            polynomials=[size.local_poly(v,L,H)[0] for v in fields]
            # Bound first/second derivatives on t in [0,1] in the local
            # power basis. The s<.91 constraint is proved by canonical().
            th=(polynomials[0]+polynomials[1])*(arb(1)/2)
            def norm(poly,n):
                return sum(abs(poly[j])*math.prod(range(j-n+1,j+1)) for j in range(n,len(poly)))
            th1,th2=norm(th,1),norm(th,2)
            s1,s2=norm(polynomials[2],1),norm(polynomials[2],2)
            b1,b2=norm(polynomials[3],1),norm(polynomials[3],2)
            if Q(91,100)*(self.parts[-1]-self.parts[0])/C>=Q(1,2):raise ArithmeticError('Need a tighter bound on tan(theta)')
            K2=(th1+6*s1+b1)**2+2*th1**2+th2+65*s1**2+6*s2+b2
            def speed(t):
                x,y,s,b=[v(t) for v in polynomials[:4]]
                return ((x+y)/2).cos()*(1-s*s).sqrt()*(-b).exp()
            pref=[height];dz=ar((H-L)/m);err=dz*K2/(24*m*m)
            for j in range(m):
                val=dz*speed(arb(2*j+1)/(2*m))
                height+=(val-err).union(val+err)
                pref.append(height)
            self.tables.append((polynomials,pref,K2))
        self.top=height

    def station(self,z):
        if z in self.cache:return self.cache[z]
        i=bisect.bisect_right(self.parts,z)-1;L,H=self.parts[i:i+2]
        f,pref,K2=self.tables[i]
        t=(z-L)/(H-L);j=int(t*self.m);back=Q(j,self.m);tail=t-back
        k=(t+back)/2
        X,Y,s,b=[v(ar(k)) for v in f[:4]]
        speed=((X+Y)/2).cos()*(1-s*s).sqrt()*(-b).exp()
        err=ar((H-L)*tail**3)*K2/24
        height=pref[j]+ar((H-L)*tail)*speed+(arb(0)-err).union(err)
        values=[f[idx](ar(t)) for idx in (0,1,4,5)]
        ans=height,values;self.cache[z]=ans
        return ans

    def point(self,xyz):
        x,y,z=[Q(float(j)) for j in xyz];s=1 if z>=0 else -1;z=abs(z)
        if z<=self.parts[0]:return [ar(x),ar(y),ar(s*z)]
        if z>=self.parts[-1]:return [ar(x)*self.scale,ar(y)*self.scale,s*(self.top+ar(z-self.parts[-1])*self.scale)]
        height,(ax,ay,bx,by)=self.station(z)
        return [angular_integral(ar(v),a,b*ar(v/C)**2) for v,a,b in ((x,ax,bx),(y,ay,by))]+[s*height]


def vertices(P,L,H):
    mid=(L+H)/2;lower=np.empty_like(L);upper=np.empty_like(H)
    for i,p in enumerate(mid):
        # The old point and the nominal one must share the domain
        # on which the nonlinear deformation has proved Lipschitz constant 1.
        if sum(Q(float(z))**2 for z in p[:2])>C*C:raise ArithmeticError('Nominal point outside the contraction cylinder')
        d=maximal_radius(p,L[i],H[i])
        Y=P.point(p)
        lower[i]=[lo(q-d) for q in Y];upper[i]=[hi(q+d) for q in Y]
    return lower,upper


def maximal_radius(p,L,H):
    d=[max(abs(Q(float(i))-Q(float(z))),abs(Q(float(j))-Q(float(z)))) for z,i,j in zip(p,L,H)]
    return ar(sum(v*v for v in d)).sqrt()


def charges(d):
    ratio=up(d/lo(ar(2*R)));u=up(ratio*ratio)
    assert u.max()<1.
    c=Q(1);coeff=[]
    for j in range(24):
        coeff.append(hi(ar(c)));c*=Q((2*j+1)**2,2*(j+1)*(2*j+3))
    val=up(hi(ar(c))/down(1-u))
    for a in reversed(coeff):val=up(a+up(u*val))
    return np.maximum(1,np.ceil(up(d*val)*SCALE)).astype(np.int64)


def new_graph(L,H,marks,cut):
    pairs=cKDTree((L+H)/2).query_pairs(cut,output_type='ndarray')
    a,b=pairs.T
    D=np.maximum(np.abs(up(H[a]-L[b])),np.abs(down(L[a]-H[b])))
    sq=up(D*D);d=up(np.sqrt(up(up(sq[:,0]+sq[:,1])+sq[:,2])))
    good=d<lo(ar(2*R));a,b,d=a[good],b[good],d[good];c=charges(d)
    G=coo_matrix((np.r_[c,c],(np.r_[a,b],np.r_[b,a])),shape=(len(L),len(L))).tocsr()
    cost,pred=dijkstra(G,indices=marks,return_predecessors=True)
    if not np.isfinite(cost).all() or cost.max()>2**52:raise ArithmeticError('Disconnected or unverified integer path')
    for i,source in enumerate(marks):
        v=np.flatnonzero(np.arange(len(L))!=source);pa=pred[i,v]
        assert np.array_equal(cost[i,v],cost[i,pa]+np.asarray(G[pa,v]).ravel())
    return G,cost[:,marks].astype(np.int64),pred,len(c)


def exact_chord_squared(L,H,a,b):
    d=[max(Q(0),Q(float(l))-Q(float(v)),Q(float(u))-Q(float(h))) for l,h,u,v in zip(L[a],H[a],L[b],H[b])]
    return sum(x*x for x in d)


def run(args,cfg):
    ctx.prec=160;start=time.perf_counter()
    old=cfg['graph']['files'];fields=cfg['path_test']['fields']
    with np.load(args.input/'graph'/old[0]['name']) as a:
        L,H,marks=(a[k] for k in ('lo','hi','marks'))
    with np.load(args.input/'graph'/old[1]['name']) as a:
        assert np.array_equal(marks,a['ids']) and int(a['scale'])==SCALE
        oldU=a['upper']
    out=dict(status='running',radius=str(R),phase='9/48',bodies=[])
    def flush():
        out['seconds']=time.perf_counter()-start
        (args.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    flush()
    keep=np.r_[np.arange(48),96+np.arange(48)]
    later=marks[np.r_[(np.arange(48)+9)%48,96+(np.arange(48)+9)%48]]
    if np.abs(np.r_[L[later,2],H[later,2]]).max()>=.116:raise ArithmeticError('A marked shoulder would move under the initial map')
    for tag in fields:
        with np.load(args.input/'contracted'/tag) as a:P=Position(a['controls'],a['knots'],cfg['path_test']['integral_panels'])
        lo1,hi1=vertices(P,L,H);G,U,pre,count=new_graph(lo1,hi1,marks,cfg['path_test']['tree_radius'])
        name='transported-'+tag;fp=args.out/name
        np.savez_compressed(fp,lo=lo1,hi=hi1,marks=marks,upper=U,old_upper=oldU,scale=np.int64(SCALE))
        def test(i,j):
            d2=exact_chord_squared(L,H,later[i],later[j]);a,b=keep[i],keep[j]
            ell=Q(int(U[a,b]),SCALE);ex=d2-Q(1000001,999999)*ell**2
            return ex,d2,ell
        top=max((test(i,j)[0],i,j) for i in range(len(keep)) for j in range(i))
        def witness(i,j):
            ex,d2,ell=test(i,j);a,b=int(keep[i]),int(keep[j]);v=int(marks[b]);src=int(marks[a]);path=[v];w=[]
            while v!=src:
                p=int(pre[a,v]);w.append(int(G[p,v]));path.append(p);v=p
            assert sum(w)==U[a,b]
            return dict(native_mark_rows=[a,b],terminal_vertex_ids=[int(later[i]),int(later[j])],initial_path=path[::-1],
                        integer_edge_uppers=w[::-1],weight=sum(w),old_weight=int(oldU[a,b]),length_upper=hi(ar(ell)),
                        terminal_chord_lower=lo(ar(d2).sqrt()),terminal_chord_squared_lower=str(d2),
                        squared_excess_lower=lo(ar(ex)),epsilon_lower=lo(ar((d2-ell**2)/(d2+ell**2))))
        v=dict(field=tag,enclosed_vertices=len(L),edges=count,file=name,bytes=fp.stat().st_size,
               sha256=hashlib.sha256(fp.read_bytes()).hexdigest(),transformed_box_width=float(up((hi1-lo1).max())),
               largest=witness(top[1],top[2]),critical=witness(17,35),previous_quarter_pair=witness(15,33))
        out['bodies'].append(v);flush()
    out['status']='complete';flush()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for f in ('input','out','config'):p.add_argument('--'+f,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);run(a,json.loads(a.config.read_bytes()))
