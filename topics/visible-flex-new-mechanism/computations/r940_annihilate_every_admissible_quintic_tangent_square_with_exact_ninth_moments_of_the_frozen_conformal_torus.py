"""Directed lower bounds independent of every Cartesian quintic world on the selected material mesh."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json,math
import numpy as np
from flint import arb,ctx
import physical_product_coframe_update as law
from actual_conformal_crossover import RUN,HASH,REPORT,PARAMETERS
OUT='attained_polynomial_approximation_obstructions_for_the_fixed_conformal_torus_metric.json'
DT=np.longdouble
mk=law.parent.certified.marks
def af(x):return arb(x.numerator)/arb(x.denominator)
def stencil(q,n,d):
    ret=[mk.cardinal(v,n,d) for v in q]
    ids=np.array([[i for i,w in a] for a in ret]);weights=np.array([[DT(w.numerator)/DT(w.denominator) for i,w in a] for a in ret],dtype=DT)
    return ids,weights
def rect(X,x,y,d):
    ix,wx=stencil(x,X.shape[0],int(d==0));iy,wy=stencil(y,X.shape[1],int(d==1))
    temp=np.zeros((len(x),X.shape[1],X.shape[2]),dtype=DT)
    for a in range(6):temp+=wx[:,a,None,None]*X[ix[:,a]]
    out=np.zeros((len(x),len(y),X.shape[2]),dtype=DT)
    for a in range(6):out+=wy[None,:,a,None]*temp[:,iy[:,a],:]
    return out
def fractions(points):
    if len(points)!=10 or sorted(set(points))!=points or points[0]<0 or points[-1]>1:raise ValueError('ten different coordinates required')
    weights=[1/math.prod(a-b for b in points if b!=a) for a in points];n=sum(abs(w) for w in weights)
    weights=[w/n for w in weights]
    if any(sum(w*a**k for a,w in zip(points,weights)) for k in range(9)):raise ArithmeticError('inexact annihilation of a moving quintic tangent square')
    return weights
def approximate(ref,f,rd,hd,w,c,points,weights,d,transverse):
    sh=ref.shape[1:3];flo=np.array([DT(b.numerator)/DT(b.denominator) for b in weights]);tot=np.zeros(sh,dtype=DT);den=tot.copy();base=None
    for a,l in zip(points,flo):
        x=[(F(i)+(a if d==0 else transverse))/sh[0] for i in range(sh[0])]
        y=[(F(j)+(transverse if d==0 else a))/sh[1] for j in range(sh[1])]
        h=rect(f[:,:,None],x,y,2)[:,:,0]/hd
        t0=rect(ref[0],x,y,d)/rd;t1=rect(ref[1],x,y,d)/rd
        g=((1-w)*np.sum(t0*t0,axis=2)+w*np.sum(t1*t1,axis=2))*c
        if base is None:base=h.copy()
        tot+=l*np.expm1(h-base)*g;den+=abs(l)*np.exp(h-base)*g
    return np.abs(tot)/den
def value_at(z,i,j,x,y):
    a=mk.cardinal(x,z.shape[0],i);b=mk.cardinal(y,z.shape[1],j)
    return [sum(p*q*int(z[u,v,k]) for u,p in a for v,q in b) for k in range(z.shape[2])]
def witness(ref,f,rd,hd,w,c,points,weights,axis,I,J,offset,sub=1):
    t=[];sh=ref.shape[1:3]
    for a,l in zip(points,weights):
        x=(I+(a if axis==0 else offset))/(sub*sh[0]);y=(J+(offset if axis==0 else a))/(sub*sh[1])
        A,B=[[z/rd for z in value_at(net,int(axis==0),int(axis==1),x,y)] for net in ref]
        g=c*((1-w)*sum(v*v for v in A)+w*sum(v*v for v in B));h=value_at(f[:,:,None],0,0,x,y)[0]/hd
        if g<=0:raise ArithmeticError('lost the true positive material direction')
        t.append((l,g,h))
    if sum(a*b for a,b,_ in t)!=0:raise ArithmeticError('fixed product Gram fails its exact polynomial moment')
    h=t[0][2];den=arb(0);num=arb(0)
    for l,g,u in t:
        ex=af(u-h).exp();num+=af(l*g)*(ex-1);den+=af(abs(l)*g)*ex
    lo=abs(num)/den
    return max(0.,math.nextafter(float(lo.lower()),-math.inf)),dict(axis=axis,cell=[int(I),int(J)],refinement=sub,offset=[offset.numerator,offset.denominator],interval=str(lo))
def main():
    ctx.prec=240;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);receipt=json.loads((p/REPORT).read_text());j=receipt['selected'];row=receipt['trials'][j]
    if j is None or not receipt['finished'] or not row['ep']['valid'] or row['tube']['remaining_box_counts']!=[0,0]:raise ValueError('no completed physical candidate associated with this frozen metric')
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:ref=z['controls'][[0,-1]];clock=z['clock']
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        f=z['log_metric'];hd=int(z['log_metric_denominator']);rd=int(z['reference_spatial_denominator']);prod=tuple(map(int,z['initial_product']))
        if not np.array_equal(f.ravel(),row['f']) or not np.array_equal(ref,z['reference_controls']) or not np.array_equal(clock,z['clock']) or int(z['choice'])!=j or f.shape!=(9,11):raise ValueError('frozen reference changed')
    w,c=F(prod[0],8),F(prod[1],prod[2]);unit=1<<18
    points=[F(round((1-math.cos(math.pi*k/9))*unit/2),unit) for k in range(10)];v=fractions(points)
    rr=dict(finished=False,source=RUN,archive=HASH,grid=list(ref.shape[1:3]),nodes=[[x.numerator,x.denominator] for x in points],checked=[],best_per_mesh={})
    def save():(o/OUT).write_text(json.dumps(rr))
    finals=[]
    for axis in (0,1):
        for b in (F(1,7),F(1,2),F(6,7)):
            proxy=approximate(ref,f,rd,hd,float(w),float(c),points,v,axis,b)
            ids=np.argpartition(proxy.ravel(),-9)[-9:]
            for k in ids:
                i,j=map(int,np.unravel_index(k,proxy.shape));score,z=witness(ref,f,rd,hd,w,c,points,v,axis,i,j,b)
                rr['checked'].append([score,z]);finals.append((score,axis,i,j,b))
    for n in (1,2,4):
        best=None
        for score,axis,i,j,b in sorted(finals,key=lambda q:-q[0])[:7]:
            for u in range(n):
                # The transverse point is kept physically identical; the longitudinal interval is refined.
                ix=i*n+(u if axis==0 else int(n*b));iy=j*n+(int(n*b) if axis==0 else u);y=n*b-int(n*b)
                s,z=witness(ref,f,rd,hd,w,c,points,v,axis,ix,iy,y,sub=n)
                if best is None or s>best[0]:best=[s,z]
        rr['best_per_mesh'][str(n)]=best;save()
    rr['finished']=True;save();print('strict mesh-dependent scalar error via actual positive metric and exact ninth moments',rr['best_per_mesh'],flush=True)
if __name__=='__main__':main()
