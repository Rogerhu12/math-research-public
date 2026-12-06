"""Directed whole-domain test on one actual one-sided receiving annulus."""
from fractions import Fraction
from pathlib import Path
import json,sys
from flint import arb,ctx
import directed as d
ctx.prec=105
rat=d.rat;zero=arb(0);pi=arb.pi();r=rat('.4651')
cc=rat('2.678');yy=rat('-.166');zz=rat('.601');rad=rat('.4721');beta=rat('.8');width=rat('.01')
cosb=beta.cos();sinb=beta.sin();az=pi/5;el=11*pi/90
e=[el.cos()*az.cos(),el.cos()*az.sin(),el.sin()];f=[-az.sin(),az.cos(),zero]
g=[-el.sin()*az.cos(),-el.sin()*az.sin(),el.cos()]
center=[cc*E+yy*F+zz*G for E,F,G in zip(e,f,g)]
pairs=[(-1,0,1),(1,0,1),(0,-1,1),(0,1,1),(-1,1,2),(1,-1,2)]
def sq(x):
    lo=x.lower();hi=x.upper()
    assert x.is_finite()
    low=lo*lo if lo>0 else hi*hi if hi<0 else zero
    return low.union(max(lo*lo,hi*hi))
def norm(x):return d.root(sum(sq(v) for v in x))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def add(a,s,b):return [x+s*y for x,y in zip(a,b)]
def interval(i,m):return (arb(i)/(1<<m)).union(arb(i+1)/(1<<m))
def support(v):
    # All offsets of the known lid are within this convex enclosure, using only the total excess
    # of true arclength over rs*d(gamma) on each quarter (τ), never a polygonal lid.
    x,y,z=v;h=norm([x,y]);L=d.ell+rat('.0001')
    return L*h+(d.cc*y).max(0)+(-d.g*z).max(-(d.g+d.side)*z)+(d.rs+2*d.tau)*norm(v)
def lid_distance(P,s):
    x,y,z=P
    dy=(-y).max(0).max(y-d.cc)
    xy=(norm([x,dy])-d.ell-rat('.0001')).max(0)
    dz=(z+d.g).max(0).max(-d.g-d.side-z)
    return norm([xy,dz])-(d.rs+s*r+2*d.tau)
def lid_farthest(P,s):
    x,y,z=P
    xy=norm([x,y]).max(norm([x,y-d.cc]))+d.ell+rat('.0001')
    dz=abs(z+d.g).max(abs(z+d.g+d.side))
    return norm([xy,dz])+d.rs+s*r+2*d.tau
def lid_test(box):
    (i,m),=box;t=interval(i,m)*2*pi
    U=[t.cos()*a+t.sin()*b for a,b in zip(f,g)]
    N=add([cosb*v for v in U],sinb,e)
    X=add(center,rad,U);P=[add(X,j*r,N) for j in (-1,0,1)]
    vals=[lid_distance(P[i+1],j)-k*r-width for i,j,k in pairs]
    vals+= [rat('4.6503936')-2*r-lid_farthest(P[0],-1)-width]
    return vals
def upper_test(box):
    (i,m),(j,h)=box
    X,N=d.cap(d.q*interval(i,m),2*pi*interval(j,h),0);X[2]+=d.H
    P=[add(X,j*r,N) for j in (-1,0,1)]
    vals=[]
    for s,t,k in pairs:
        Z=[v-b for v,b in zip(P[t+1],center)]
        H=dot(Z,e)-s*r*sinb
        L=norm([dot(Z,f),dot(Z,g)])-rad-s*r*cosb
        vals.append(norm([H,L])-k*r-width)
    Z=[v-b for v,b in zip(P[0],center)]
    D=norm([dot(Z,e)+r*sinb,norm([dot(Z,f),dot(Z,g)])+rad-r*cosb])+2*r+width
    return vals+[rat('4.6503936')-D]
def phase_test(box):
    (i,m),(j,h),(k,l)=box
    p=d.q*interval(i,m);u=2*pi*interval(j,h);t=pi/2*interval(k,l)
    X,_=d.cap(p,u,0);X[2]+=d.H
    Y,_=d.cap(p,u,t);Y[2]+=d.H
    c=cc-width
    xm=dot(X,e);A=add(X,2*(c-xm),e);V=[a-b for a,b in zip(A,Y)]
    # Length of the reflected broken path versus the true terminal chord. Its squared
    # difference is affine in the static label, so the entire lid is bounded by one support.
    val=dot(V,[a+b for a,b in zip(A,Y)])-2*support(V)
    return [c-xm,c-support(e),val]
def cover(name,depth,test,budget,out):
    todo=[[(0,0)]*len(depth)];kept=[];openrows=[];lo=None;vis=0
    while todo:
        box=todo.pop();v=test(box);vis+=1
        if all(x>0 for x in v):
            ll=[float(x.lower())-1e-11 for x in v];lo=ll if lo is None else list(map(min,zip(ll,lo)))
            kept.append(box);continue
        # Split the leaf on its weighted largest remaining physical span.
        i=max(range(len(depth)),key=lambda h:depth[h]-box[h][1])
        if box[i][1]>=depth[i] or vis>=budget:
            openrows.append(box);continue
        a,b=box[i]
        for s in (0,1):
            new=box.copy();new[i]=(2*a+s,b+1);todo.append(new)
    def area(rows):
        return sum((Fraction(1,2**sum(v[1] for v in box)) for box in rows),Fraction())
    A=area(kept);B=area(openrows);assert A+B==1
    dat=dict(name=name,visited=vis,accepted=len(kept),unresolved=len(openrows),area=str(A),open_area=str(B),
             directed_display_lower=lo,passed=kept,remaining=openrows)
    out.mkdir(exist_ok=True,parents=True)
    (out/(name+'.json')).write_text(json.dumps(dat,separators=(',',':')))
    print('OPEN_SIDE_COLLAR',name,vis,len(kept),len(openrows),str(A),str(B),lo,flush=True)
def main(name,out):
    if name=='lower':cover(name,[16],lid_test,30000,out)
    elif name=='upper':cover(name,[13,15],upper_test,40000,out)
    else:cover(name,[8,10,9],phase_test,250000,out)
if __name__=='__main__':main(sys.argv[1],Path(sys.argv[2]))
