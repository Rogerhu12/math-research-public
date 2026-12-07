"""Close only the unresolved narrow charts using their exact shared planar continuation."""
from functools import lru_cache
import json,sys
from pathlib import Path
import star
from star import g,s,t,rat,arb,sq,R,v,n2,dot,M,actual
out=Path("tail");out.mkdir(exist_ok=True)
bins=[100000,250000,550000,1000000,2000000,4500000,7500000,10000000]
def flo(x):return x.lower()
def polynomial(a,b):
    x=v(a,M,-1);y=v(b,a,-1)
    # The endpoint value is nonnegative by the independent original hard-pair theorem.
    lin=dot(y,x)
    if lin>=0:return True
    v0=n2(v(b,M,-1))-4*sq(R)
    G=n2(y)-4*sq(R)
    if G<=0:return False
    h=n2(x)
    if lin+h<=0:return v0>0
    return (G*h-sq(lin))>0
@lru_cache(maxsize=30000)
def fixed(k,sl,sh,vl,vh):
    u=g.interval(sl,sh);v0=g.interval(vl,vh);p,n=s.material(k,u,v0)
    return v(p,n,-R),v(p,n,R)
def certify(k,idx):
    # Above ell+.003 both generating tangent vectors are on their literal plane plateaus.
    # Its true inward center is in the initial convex static core (the previously proved rectangle bound).
    # Its true exterior ball then avoids every static inward segment and conversely.
    queue=[((bins[idx],bins[idx+1],730000,788399,-3000,3000,0,1000000,-3000,3000),0)]
    visited=plateau=0;deep=0
    assert g.interval(788399,788399)-rat(3,1000)>g.L
    while queue:
        box,depth=queue.pop();visited+=1;deep=max(deep,depth)
        lo,hi,sl,sh,vl,vh,il,ih,al,ah=box
        if g.interval(sl+min(vl,-vh),sl+min(vl,-vh))>=g.L:plateau+=1;continue
        p,n=actual(tuple(box[:6]));a,b=v(p,n,-R),v(p,n,R)
        A,B=fixed(k,il,ih,al,ah)
        if polynomial(a,B) and polynomial(A,b):continue
        weights=[(.005e6*max(.05, (.80e6-sl)/.07e6))*(hi-lo)/lo,sh-sl,vh-vl,(ih-il)*{'plane':.07,'rounding':2.,'first':.03}[k],2.2*(ah-al)]
        js=[u for u in range(5) if box[2*u+1]-box[2*u]>1]
        if not js or depth>90 or visited>8000000:raise ArithmeticError(('remaining',k,idx,box,depth,visited,tuple(map(str,(dot(v(B,a,-1),v(a,M,-1)),dot(v(b,A,-1),v(A,M,-1)))))))
        j=2*max(js,key=lambda j:weights[j])
        for ch in t.box_halves(list(box),j):queue.append((tuple(ch),depth+1))
    return dict(chart=k,slab=idx,visited=visited,depth=deep,pure_plateau=plateau)
if __name__=="__main__":
    for a in map(int,sys.argv[2:]):
        row=certify(sys.argv[1],a);print(json.dumps(row),flush=True);(out/(sys.argv[1]+"-"+str(a)+".json")).write_text(json.dumps(row))
