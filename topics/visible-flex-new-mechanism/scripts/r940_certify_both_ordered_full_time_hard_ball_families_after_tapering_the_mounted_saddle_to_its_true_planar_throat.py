"""Entire cross-piece tangent-ball proof for a winding saddle strip ending in a narrower true material throat."""
import json
import sys
from pathlib import Path
from functools import lru_cache
import separator as s
from separator import g, rat, arb, sq, dot, n2, v, sc, un
out=Path('throat');out.mkdir(exist_ok=True)
R=s.rw;S=rat(92,100);A=rat(75,1000);ell=arb.pi()/4
rt=(1-A**4).sqrt()
def enclosure(e):return arb(0,e.upper())
def positive(x):return max(rat(0),x.lower()).union(max(rat(0),x.upper()))
def component_bounds(t,x,y):
    # The constants come from generator chords relative to their plateau values.
    p=t*A;q=A/t;ap=(1-sq(p)).sqrt();aq=(1-sq(q)).sqrt()
    dx=positive(ell-x);dy=positive(ell-y)
    err=S*rat(2,3)*((p+p*p/ap)*dx**3+(q+q*q/aq)*dy**3)
    px=S*(x-ell-A*A*(y-ell));py=S*rt*(y-ell)
    tilt=rat(4)*((p/ap)*sq(dx)+(q/aq)*sq(dy))/rt
    P=(px+enclosure(err),py+enclosure(err),enclosure(err))
    N=(enclosure(tilt),enclosure(tilt),rat(-1).union((-1+sq(tilt)/2).upper()))
    return P,N
@lru_cache(maxsize=25000)
def lower(box):
    t=g.interval(*box[0:2]);a=g.interval(*box[2:4]);v0=g.interval(*box[4:6]);x=a+v0;y=a-v0
    if x>ell and y>ell:return None,None
    if x>rat(62,100) and y>rat(62,100):return component_bounds(t,x,y)
    raw=(box[0],box[1],box[2]+box[4],box[3]+box[5],box[2]-box[5],box[3]-box[4]);return g.xyz(raw)[:2]
@lru_cache(maxsize=12000)
def upper(k,b):
    return s.material(k,g.interval(*b[:2]),g.interval(*b[2:]))
def both(p,n,q,m):
    return n2(v(v(p,n,-R),v(q,m,R),-1))>sq(2*R) and n2(v(v(q,m,-R),v(p,n,R),-1))>sq(2*R)
def box_halves(b,i):
    k=(b[i]+b[i+1])//2
    if k==b[i]:raise ArithmeticError(('could not separate physical intervals',b,i))
    for j in (0,1):
        c=b.copy();c[i+j]=k;yield c
def prove(k,reg,ilo,ihi):
    sr=(-1350000,755000,-50000,50000) if reg=='wide' else (730000,806000,-3000,3000)
    ur=(0,0) if k=='arc' else (-3000,3000)
    queue=[([ilo,ihi,*sr,0,1000000,*ur],0)];count=close=depth=0
    while queue:
        b,lev=queue.pop();count+=1;depth=max(depth,lev);p,n=lower(tuple(b[:6]))
        if p is None:close+=1;continue
        q,m=upper(k,tuple(b[6:10]))
        if both(p,n,q,m):continue
        if lev>64 or count>14000000:raise ArithmeticError(('unresolved',k,reg,b,lev,count))
        # Scale by first-order sensitivities to these dimensionful parameters.
        near=b[2]>620000
        scales=[0.12 if not near else .035,1.8,1.8,{'arc':4.,'first':.012,'rounding':1.7,'plane':.07}[k],2.2]
        if near:scales[0]=max(.0015,.11*max(0.,(.79-b[2]/1e6)))
        i=max(range(5),key=lambda j:(b[2*j+1]-b[2*j])*scales[j])*2
        for child in box_halves(b,i):queue.append((child,lev+1))
    return dict(chart=k,material=reg,mu=[ilo,ihi],boxes=count,pure_plane_boxes=close,depth=depth)
def setup():
    # Plateau subcases of the whole narrow rectangle are physically on the bottom of one fixed convex core + R-ball.
    xy=rat(809,1000)-ell;xx=S*(1+A*A)*xy;yy=S*xy
    assert sq(xx+abs(s.C[0]))+sq(yy+abs(s.C[1]))+sq(R-s.C[2])<sq(s.B)
    edge_height=R-s.C[2];assert edge_height>0 and edge_height<s.B
    # This inward ball and an antipodal point of the continuous first separator force D0 > 4.72.
    hard=s.material('first',rat(0),rat(3,1000))
    a0=v(hard[0],hard[1],-R);u0=v(a0,s.O,-1);t0=dot(u0,s.normal);r0=n2(v(u0,s.normal,-t0)).sqrt()
    assert (sq(t0)+sq(r0+s.radius)).sqrt()+2*R>rat(472,100)
    for ph in (s.phi0-rat(3,1000),s.phi0+rat(3,1000)):
        ed=v(v(s.C,(ph.cos(),ph.sin(),rat(0)),s.r),(0,0,1),edge_height)
        y=ed[1]/(S*rt);x=ed[0]/S+A*A*y
        assert x>0 and y>0
    y=rat(11,1000)/(S*rt);x=rat(11,1000)/S+A*A*y
    assert ell+(x+y)/2<rat(806,1000) and abs(x-y)/2<rat(3,1000)
    # Previous long strip enters a true ordinary inner ball, independent of all free sites.
    P,N=g.xyz((10000000,10000000,790000,790000,890000,890000))[:2]
    Q,_=s.material('rounding',rat(26,34),rat(3,1000));q0=rat(47,100)
    bad=n2(v(Q,v(P,N,-q0),-1)).sqrt()-q0;lim=n2(v(Q,P,-1))/(-2*dot(v(Q,P,-1),N))
    assert bad<rat(-15,10000) and lim<rat(469,1000)
    return dict(old_ordinary_defect=str(bad),old_reach_upper=str(lim),convex_plateau=True,real_overlap=True)
if __name__=='__main__':
    tag=sys.argv[1];rows=[]
    if tag=='setup':rows.append(setup())
    else:
        k,reg,num=tag.split(':');bins=[100000,250000,550000,1000000,2000000,4500000,7500000,10000000];i=int(num)
        rows.append(prove(k,reg,bins[i],bins[i+1]))
    print(json.dumps(rows));(out/(tag.replace(':','-')+'.json')).write_text(json.dumps(rows,indent=2))
