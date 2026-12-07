"""Use independently enclosed static hard boxes and actual lower-center boxes on the revised material strip."""
import sys,json,math
from functools import lru_cache
from pathlib import Path
import numpy as np
import throat as t
from throat import g,s,R,rat,arb,sq,v,sc,un
out=Path('bank');out.mkdir(exist_ok=True)
SCALE=10_000_000
def integer_box(a):
    # At the bounded arguments below binary64 conversion and scaling have error < 1e-6 grid unit.
    # The additional two grid units cover both directions. No float distance is used for a sign decision.
    lo=[];hi=[]
    for z in a:
        l=float(z.lower());h=float(z.upper())
        if not (math.isfinite(l) and math.isfinite(h)) or max(abs(l),abs(h))>30:return None
        lo.append(math.floor(l*SCALE)-2);hi.append(math.ceil(h*SCALE)+2)
    return np.array(lo,dtype=np.int64),np.array(hi,dtype=np.int64)
def true_static(k,ub,tb):
    z=g.interval(*ub);phi=s.phi0+g.interval(*tb)
    U=(phi.cos(),phi.sin(),rat(0));edge=v(v(s.C,U,s.r),(0,0,1),s.he);down=(0,0,-1)
    if k=='rounding':
        ns=sc(v(edge,s.C,-1),1/s.B);normal=un(v(sc(down,1-z),ns,z))
        return edge,v(edge,normal,2*R)
    if k=='plane':
        P=v(sc((rat(11,1000),rat(11,1000),rat(0)),1-z),v(edge,down,R),z)
        return v(P,down,-R),v(P,down,R)
    if k=='first':normal=s.spherical((s.he+rat(8,1000)*z)/s.B,phi)
    else:normal=s.material('arc',z,rat(0))[1]
    return v(s.C,normal,s.a-R),v(s.C,normal,s.a+R)
def static_bank(k):
    nu={'plane':90,'rounding':380,'first':20,'arc':420}[k];nv=1 if k=='arc' else 12
    U=np.linspace(0,1000000,nu+1).astype(int);V=np.linspace(-3000,3000,nv+1).astype(int);boxes=[]
    for a,b in zip(U[:-1],U[1:]):
        for c,d in zip(V[:-1],V[1:]):
            A,B=true_static(k,(int(a),int(b)),(int(c),int(d)));boxes.append((*integer_box(A),*integer_box(B)))
    return np.transpose(np.array(boxes,dtype=np.int64),(1,0,2))
def separated(a,lo,hi):
    lower,upper=a
    d=np.maximum(np.maximum(lower-hi,lo-upper),0)
    return bool(np.all(np.einsum('ij,ij->i',d,d)>(9800000)**2))
def prove(k,num,reg):
    fixed=static_bank(k);la,ha,lb,hb=fixed;bins=[100000,250000,550000,1000000,2000000,4500000,7500000,10000000]
    small=reg=='narrow';domain=[730000,806000,-3000,3000] if small else [-1350000,755000,-50000,50000]
    todo=[([bins[num],bins[num+1],*domain],0)];ct=0;deep=0;plane=0
    while todo:
        b,lev=todo.pop();ct+=1;deep=max(deep,lev);p,n=t.lower(tuple(b))
        if p is None:plane+=1;continue
        al=integer_box(v(p,n,-R));bl=integer_box(v(p,n,R))
        if al is not None and bl is not None and separated(al,lb,hb) and separated(bl,la,ha):continue
        if lev>57 or ct>2500000:raise ArithmeticError(('unresolved localized lower box',k,b,lev,ct))
        near=b[2]-max(abs(b[4]),abs(b[5]))>620000
        widths=[(0 if near else 1.65e6/max(1,b[0]))*(b[1]-b[0]),1.7*(b[3]-b[2]),1.7*(b[5]-b[4])]
        i=2*widths.index(max(widths))
        for child in t.box_halves(b,i):todo.append((child,lev+1))
    return dict(chart=k,region=reg,slab=num,lower_boxes=ct,upper_boxes=len(la),depth=deep,pure_plane=plane)
if __name__=='__main__':
    k,reg=sys.argv[1:3]
    for num in map(int,sys.argv[3:]):
        row=prove(k,num,reg);print(json.dumps(row),flush=True);(out/(k+'-'+reg+'-'+str(num)+'.json')).write_text(json.dumps(row,indent=2))
