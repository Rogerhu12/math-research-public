"""A single true open mixed cell can disprove a requested radius on the exact finite solid."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json,sys
import numpy as np
from scipy.spatial import cKDTree
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def plus(x,y):return [a+b for a,b in zip(x,y)]
def sub(x,y):return [a-b for a,b in zip(x,y)]
def mul(v,x):return [v*t for t in x]
def lin(v,rows):return [sum(a*b for a,b in zip(v,c)) for c in zip(*rows)]
def solve(A,b):
    a=[list(row)+[v] for row,v in zip(A,b)];n=len(a)
    for i in range(n):
        p=next(j for j in range(i,n) if a[j][i]);a[i],a[p]=a[p],a[i]
        x=a[i][i];a[i]=[v/x for v in a[i]]
        for j in range(n):
            if j!=i:a[j]=sub(a[j],mul(a[j][i],a[i]))
    return [q[-1] for q in a]
def sign2(a,b,t):
    # Sign of a+b sqrt(t), with t strictly positive.
    if a==0:return int(b>0)-int(b<0)
    if b==0 or (a>0)==(b>0):return int(a>0)-int(a<0)
    k=a*a-b*b*t;sg=int(k>0)-int(k<0)
    return sg if a>0 else -sg
def numeric(data,fast=160):
    A=data['true_centers'];X=data['X'];w=data['weights'] if 'weights' in data else np.full(len(A),1.03)
    mean=data['active_mean'] if 'active_mean' in data else X-data['local_radius'][:,None]*data['N']
    tr=cKDTree(np.column_stack((A,np.sqrt(np.maximum(0.,2*(w.max()**2-w*w))))))
    ind=np.argsort(data['local_radius'])[:fast];chosen=[];den=2**23
    for i in ind:
        vv=2*X[i]-mean[i];_,jj=tr.query(np.r_[vv,0.],k=10)
        for size in (2,3,4):
            for ii in combinations(jj,size):
                ids=list(map(int,ii));a=A[ids];D=a[1:]-a[0];G=D@D.T
                if np.linalg.cond(G)>1.e10:continue
                cen=a[0]+np.linalg.solve(G,((D*D).sum(axis=1)-2*(w[ids[1:]]**2-w[ids[0]]**2))/2)@D
                coef=np.linalg.solve(G,D@(mean[i]-a[0]));lam=np.r_[1-coef.sum(),coef]
                if lam.min()<-.04:continue
                lam=np.maximum(lam,.003);lam/=lam.sum()
                zint=np.maximum(1,np.rint(lam*den).astype(int));zint[0]+=den-zint.sum()
                c=zint@a/den;K=np.sum((a[0]-cen)**2)-2*w[ids[0]]**2;guess=vv-cen
                if size<4:
                    d=guess-np.linalg.solve(G,D@guess)@D;sq=np.sum((c-cen)**2)-2*K
                    if d@d<1.e-14 or sq<=1.e-12:continue
                    v=cen+np.sqrt(sq/(d@d))*d;rs=(np.sum((c-cen)**2)-K)/2
                else:
                    d=mean[i]-cen
                    if K<=0 or d@d<1.e-12:continue
                    c=cen+np.sqrt(2*K/(d@d))*d;v=cen;rs=K/2
                    cf=np.linalg.solve(G,D@(c-a[0]))
                    if min(1-cf.sum(),cf.min())<1.e-6:continue
                if rs<=0 or rs>=.98**2:continue
                dist,near=tr.query(np.r_[v,0.],k=9)
                if not set(ids).issubset(set(near)):continue
                vals=np.sum((a-v)**2,axis=1)-2*w[ids]**2
                best=float(dist[0]**2-2*w.max()**2)
                if vals.max()-best>1.e-8:continue
                for j,di in zip(near,dist):
                    if j not in ids:
                        margin=di**2-2*w.max()**2-best;break
                if margin<1.e-8:continue
                chosen.append(dict(ids=ids,numerator=list(map(int,zint)),denom=den,
                     d=[float(v0) for v0 in (guess if size<4 else d)],radius=float(np.sqrt(rs)),
                     numerical_margin=float(margin),vertex=int(i)))
        if len(chosen)>50:break
    return sorted(chosen,key=lambda c:c['radius'])
def exact(data,rec,limit):
    A=data['true_centers'];weights=data['weights'] if 'weights' in data else np.full(len(A),1.03)
    loc=rec['ids'];a=[[F.from_float(float(x)) for x in A[i]] for i in loc]
    ws=[F.from_float(float(weights[i]))**2 for i in loc]
    D=[sub(x,a[0]) for x in a[1:]];G=[[dot(u,v) for u in D] for v in D]
    cf=solve(G,[(dot(v,v)-2*(w-ws[0]))/2 for v,w in zip(D,ws[1:])]);o=plus(a[0],lin(cf,D))
    K=dot(sub(o,a[0]),sub(o,a[0]))-2*ws[0]
    u=[F.from_float(float(t)) for t in rec['d']]
    if len(loc)<4:
        y=sub(u,lin(solve(G,[dot(v,u) for v in D]),D))
        lam=[F(b,rec['denom']) for b in rec['numerator']];assert all(b>0 for b in lam) and sum(lam)==1
        z=sub(lin(lam,a),o);sqr=(dot(z,z)-2*K)/dot(y,y);assert sqr>0
        radius2=(dot(z,z)-K)/2
    else:
        y=[F(0),F(0),F(0)];sqr=2*K/dot(u,u);assert sqr>0
        c0=solve(G,[dot(v,sub(o,a[0])) for v in D]);c1=solve(G,[dot(v,u) for v in D])
        interior=[sign2(e,f,sqr)>0 for e,f in zip([1-sum(c0)]+c0,[-sum(c1)]+c1)]
        assert all(interior);radius2=K/2
    assert 0<radius2<limit*limit
    count=[0,0,0]
    for i,p in enumerate(A):
        b=[F.from_float(float(x)) for x in p];w=F.from_float(float(weights[i]))**2
        ba=sub(b,a[0]);U=dot(ba,sub(plus(b,a[0]),mul(2,o)))-2*(w-ws[0])
        val=sign2(U,-2*dot(y,ba),sqr);count[1+val]+=1
        if i in loc:assert val==0
        elif val<=0:return None
    assert count[0]==0 and count[1]==len(loc)
    return dict(**rec,all_exact_power_signs=count,squared_radius=[str(radius2.numerator),str(radius2.denominator)],
           required_radius=[limit.numerator,limit.denominator],all_claims_exact_binary_inputs=True)
def run(path,out):
    data=np.load(path);out=Path(out);out.mkdir(exist_ok=True,parents=True);short=numeric(data)
    ans=None
    for rec in short:
        ans=exact(data,rec,F(98,100))
        if ans:break
    value=dict(candidates=len(short),sites=len(data['true_centers']),exact_witness=ans)
    (out/'open-mixed-face-radius-certificate.json').write_text(json.dumps(value,separators=(',',':')))
    print('EXACT_POWER_FOCAL',json.dumps(value,separators=(',',':')),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
