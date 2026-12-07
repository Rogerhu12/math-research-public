"""Refine only the initial normal at each already registered transverse zero."""
import json, math, subprocess
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from math import isqrt
import numpy as np
from scipy.optimize import minimize
from flint import arb
import base as b
Q=b.Q
G=10**10
K=2**20
q=b.q
ctx=b.ctx
ctx.prec=128


@lru_cache(maxsize=None)
def circle(j):
    t=arb.pi()*j/(2*K)
    return t.cos(),t.sin(),(2*t).cos(),(3*t).cos(),(3*t).sin()


@lru_cache(maxsize=None)
def source(i,j):
    p=b.av(q)*i/K;w=1+p*p;c,s,c2,c3,s3=circle(j)
    return ((p+p/w)*c-p**3*c3/3,(p-p/w)*s+p**3*s3/3,p*p*c2-(1-p*p)/(2*w))


def iround(x,g):
    v=round(float(x.mid())*g)
    if not abs(x*g-v)<1:raise ArithmeticError("unverified directed source coordinate")
    return v


@lru_cache(maxsize=None)
def node(i,j):
    return tuple(iround(x,G) for x in source(i,j))


def value(z):
    p,u=z;s,c=math.sin(u),math.cos(u);w=1+p*p
    return np.array([(p+p/w)*c-p**3*math.cos(3*u)/3,(p-p/w)*s+p**3*math.sin(3*u)/3,
                     p*p*math.cos(2*u)-(1-p*p)/(2*w)])


def foot(y):
    v=np.abs(y).astype(float)/Q;v[2]=y[2]/Q
    def cost(z):
        d=value(z)-v
        return d@d
    seeds=[(float(q)*i/8,math.pi*j/24) for i in range(9) for j in range(13)]
    best=min(seeds,key=cost)
    for z in sorted(seeds,key=cost)[:8]+[(0,0),(float(q),0),(float(q),math.pi/2)]:
        result=minimize(cost,z,bounds=[(0,float(q)),(0,math.pi/2)],tol=1e-12)
        if cost(result.x)<cost(best):best=result.x
    i,j=round(best[0]*K/float(q)),round(best[1]*2*K/math.pi)
    i=max(0,min(K,i));j=max(0,min(K,j));a=source(i,j)
    direction=(1 if y[0]>=0 else -1,1 if y[1]>=0 else -1,1)
    return tuple(iround(x,Q)*s for x,s in zip(a,direction)),math.sqrt(cost(best))


def continuous_distance_lower(y,target):
    # On the first quadrant the x and y components of the inner center are nonnegative:
    # x/cos(u) >= p+p/w-p^3/3, y/sin(u)>=p^3(1/w-1/3). Independent reflections are exact.
    y=(abs(y[0]),abs(y[1]),y[2])
    yg=tuple(int(t)*G for t in y)
    todo=[(0,K,0,K)];count=0
    while todo:
        i,I,j,J=todo.pop();count+=1
        corners=[node(a,c) for a in (i,I) for c in (j,J)]
        axis=tuple(4*yg[k]-Q*sum(x[k] for x in corners) for k in range(3))
        projection=min(sum(axis[k]*(yg[k]-Q*x[k]) for k in range(3)) for x in corners)
        dp=q*F(I-i,K);du=F(355,226)*F(J-j,K)
        # Full-vector bounds, including the second derivatives of the inward normal offset.
        err=b.ceiling(G*(F(51,10)*dp**2+F(15,2)*du**2)/8)+2
        length=b.up(sum(t*t for t in axis))
        if length and projection>length*(int(target)*G+Q*err):continue
        if (I-i<=1 and J-j<=1) or count>=160000:return None
        if dp>=du and I-i>1 or J-j<=1:
            m=(i+I)//2;todo.extend(((i,m,j,J),(m,I,j,J)))
        else:
            m=(j+J)//2;todo.extend(((i,I,j,m),(i,I,m,J)))
    return count


def refined_initial(out):
    z=np.load(next(Path('physical').rglob('true-new-physical-source-integers.npz')))
    with open('sites.txt','w') as f:
        f.write(f"{len(z['A'])} {int(z['nh'])} {Q} {Q//2} {int(z['e'])} {int(z['v'])} {int(z['eta'])}\n")
        np.savetxt(f,z['A'],fmt='%d')
    old=str(next(Path('previous').rglob('initial-four-directed-brackets.txt')));candidate=set()
    def call(mode):
        with open('extra.txt','w') as f:
            f.write(str(len(candidate))+'\n')
            for a in sorted(candidate):f.write(' '.join(map(str,a))+'\n')
        subprocess.run(['./sharper','sites.txt',old,'extra.txt',mode,'low.txt','duals.txt',str(out/'sharper-initial-four.txt')],check=True)
        return np.loadtxt('duals.txt',dtype=np.int64)
    for it in range(8):
        oldn=len(candidate)
        for id,*row in call('propose'):
            a,_=foot(tuple(map(int,row[:3])))
            candidate.add(a)
        if len(candidate)==oldn:break
    certified=[]
    for id,*row in call('propose'):
        y=tuple(map(int,row[:3]));other=int(row[3]);a,upper=foot(y)
        target=min(other,math.floor(Q*upper))
        for slack in [2,8,32,128,512,2048,8192]:
            low=max(0,target-slack);count=continuous_distance_lower(y,low)
            if count is not None:break
        else:raise ArithmeticError('hard distance remains unresolved')
        certified.append((int(id),*y,low))
        print('FULL_CONTINUOUS_DUAL_DISTANCE',int(id),y,other,low,count,flush=True)
    np.savetxt('low.txt',certified,fmt='%d')
    call('apply')
    (out/'exact-hard-support-thresholds.txt').write_text(Path('low.txt').read_text())
    return {int(a[0]):list(map(int,a[1:])) for a in np.loadtxt(out/'sharper-initial-four.txt',dtype=np.int64)}


def main():
    out=Path('out');out.mkdir(exist_ok=True)
    initial=refined_initial(out)
    data=json.loads(next(Path('marks').rglob('two-free-mark-work.json')).read_text())['summary']['best_normal']
    for k,item in enumerate(data):
        results=[];segs=[]
        for i,id in enumerate(item['pair']):
            row=initial[id];a=item['track'][1]
            seg=b.make_segment([F(v,Q) for v in row[:3]],row[3:6],a['positions'][i],a['normals'][i],F(0),F(1,20),
                               F(row[9],Q)+F(3,10**6),F(2*row[10],row[11])+F(3,10**6))
            rec=b.certify(seg);segs.append(seg);results.append(rec)
            print('FIRST_INTERVAL_WITH_TRUE_INITIAL_NORMAL',id,rec,flush=True)
        pair=b.compare_free(*segs)
        report=dict(group=k,hard_free=results,free_free=pair,rows=initial)
        (out/f'sharper-first-segment-group-{k}.json').write_text(json.dumps(report,indent=2))
        print('FULL_NONINTERSECTION_FIRST_SEGMENT',k,all(x['ok'] for x in results) and pair['ok'],flush=True)


if __name__=='__main__':main()
