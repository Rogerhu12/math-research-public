"""Recover only the two requested predecessor chains from the saved true point boxes."""
import argparse
import heapq
import json
import math
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree


S=2**30
down=lambda x:np.nextafter(x,-np.inf)
up=lambda x:np.nextafter(x,np.inf)


def upper_edges(lo,hi,i,js):
    # Exact real interval operations in the identical order to graph.charge.
    dl=down(lo[js]-hi[i]);dh=up(hi[js]-lo[i])
    z=up(np.maximum(np.abs(dl),np.abs(dh))**2)
    v=up(up(up(z[:,0]+0.)+z[:,1])+z[:,2])
    d=up(np.sqrt(v));good=d<.58
    # Use the archived charge routine for the selected candidate edges. Its
    # final dyadic costs must equal the integers in the original path table.
    return d,good


def lowdist(lo,hi,i,js):
    q=np.maximum(0,np.maximum(down(lo[js]-hi[i]),down(lo[i]-hi[js])))
    z=np.maximum(0,down(q*q));ss=np.maximum(0,down(down(z[:,0]+z[:,1])+z[:,2]))
    return np.maximum(0,np.floor(down(np.sqrt(ss))*S)).astype(np.int64)


def truecost(lo,hi,i,js):
    # Exact clone of the positive-endpoint operations in the original I charge.
    # Fraction coefficient converted with the same Arb outward export. Squared
    # length uses I.sq(), addition starts with I(0), then I.sqrt().
    from flint import arb
    d,keep=upper_edges(lo,hi,i,js);d=d[keep];js=js[keep]
    div=up(1./(38/64));x=up(d*div);u=up(x*x)
    val=np.zeros_like(x);p=np.ones_like(x)
    coeff=Q(1)
    def hi(q):return up(float((arb(str(q.numerator))/int(q.denominator)).upper()))
    for j in range(10):
        val=up(val+up(hi(coeff)*p));p=up(p*u)
        coeff*=Q((2*j+1)**2,2*(j+1)*(2*j+3))
    bot=down(1-u)
    tail=up(up(hi(coeff)*p)*up(1/bot))
    cost=np.maximum(1,np.ceil(up(d*up(val+tail))*S)).astype(np.int64)
    return js,cost


def one(lo,hi,tree,src,dst,limit):
    n=len(lo);mid=lo/2+hi/2;h=lowdist(lo,hi,dst,np.arange(n))
    todo=[(int(h[src]),0,src)];best={src:0};parent={};calls=0;visited=0;cache={}
    while todo:
        f,g,i=heapq.heappop(todo)
        if g!=best[i]:continue
        if i==dst:break
        visited+=1
        js=np.asarray(tree.query_ball_point(mid[i],.375),dtype=int)
        choose=(js!=i)&(h[js]+g+lowdist(lo,hi,i,js)<=limit)
        js,cost=truecost(lo,hi,i,js[choose]);calls+=len(js)
        for j,c in zip(js,cost):
            j=int(j);c=int(c);val=g+c
            if val+int(h[j])<=limit and val<best.get(j,limit+1):
                best[j]=val;parent[j]=(i,c)
                heapq.heappush(todo,(val+int(h[j]),val,j))
    if dst not in best:raise ArithmeticError('The archived path cost was not recovered')
    vertices=[dst];edges=[]
    while vertices[-1]!=src:
        i,c=parent[vertices[-1]];vertices.append(i);edges.append(c)
    vertices.reverse();edges.reverse()
    total=sum(edges)
    if total>limit:raise ArithmeticError('An extracted path exceeds its archived upper bound')
    fx=lambda v:Q(float(v))
    # An independent exact rational check of every selected edge. Replace
    # sqrt(d2) by ceil(sqrt(d2)*2^60)/2^60, then sum the positive asin series.
    for i,j,c in zip(vertices,vertices[1:],edges):
        d2=sum(max(abs(fx(lo[j,k])-fx(hi[i,k])),abs(fx(hi[j,k])-fx(lo[i,k])))**2 for k in range(3))
        zz=d2*2**120;a=math.isqrt(zz.numerator//zz.denominator)
        if a*a*zz.denominator<zz.numerator:a+=1
        d=Q(a,2**60);x=d/Q(38,64);u=x*x;coef=Q(1);p=Q(1);q=Q(0)
        assert 0<=x<1
        for k in range(10):
            q+=coef*p;p*=u;coef*=Q((2*k+1)**2,2*(k+1)*(2*k+3))
        assert d*(q+coef*p/(1-u))<=Q(c,S)
    return dict(vertices=list(map(int,vertices)),edge_numerators=edges,total=total,denominator=S,
                certificate=str(Q(total,S)),visited=visited,candidate_edge_evaluations=calls,
                exact_fraction_edge_checks=len(edges))


def main(args,cfg):
    from flint import ctx
    ctx.prec=224;start=time.perf_counter()
    base=args.input/'graph_return';p=cfg['graph_return']
    v=np.load(base/p['vertices']['name']);d=np.load(base/p['paths']['name'])
    ids=v['marks'];lo=v['lo'];hi=v['hi'];U=d['upper'];n=len(ids)//4
    assert n==48 and int(d['scale'])==S and np.array_equal(ids,d['ids'])
    tree=cKDTree(lo/2+hi/2);report=dict(status='working',pairs=[])
    for i,j in ((15,33),(36,n+26)):
        rec=one(lo,hi,tree,int(ids[i]),int(ids[j]),int(U[i,j]))
        report['pairs'].append(dict(mark_indices=[i,j],**rec))
        report['seconds']=time.perf_counter()-start
        (args.out/'summary.json').write_text(json.dumps(report)+'\n')
    report['status']='complete'
    (args.out/'summary.json').write_text(json.dumps(report)+'\n')


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for k in ['input','out','config']:cli.add_argument('--'+k,type=Path,required=True)
    args=cli.parse_args();args.out.mkdir(exist_ok=True);main(args,json.loads(args.config.read_bytes()))
