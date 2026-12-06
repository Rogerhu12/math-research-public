"""The same material bearing enters both endpoints. The second static disk angle ranges over u+[0,pi/2]."""
from pathlib import Path
import json,sys
import numpy as np
from flint import arb
from iv import I,q,sz,ar,dot,sub,norm,PAIRS,up,down
NANG=384;L=q(2.72);H=q(6.08);S=q(1.55);DY=q(.62)
def receipt(root):
    val=None;err=None
    for f in sorted(Path(root).rglob('source.npz')):
        with np.load(f) as z:
            scale=int(z['support_scale']);ix=z['polar_index'];K=int(z['cut_count'][1]);pr=z['price_radius'][:K]
            if val is None:
                val=np.zeros((NANG,K,6),np.int32);err=np.zeros((NANG,K,2),np.int32);available=np.zeros(NANG,bool)
            val[ix]=z['scaled_local_xyz_n'][:,:K];err[ix]=z['scaled_radius_errors'][:,:K];available[ix]=True
    assert available.all()
    native=np.moveaxis(val,-1,0);x,y,z,nx,ny,nz=[sz(a,scale) for a in native]
    delta=ar(arb.pi()/(4*NANG));price=sz(pr,scale)
    # Convert the directed source at the angular midpoint to true local bearing coordinates.
    pe=L*(sz(err[:,:,0],scale)+(price+norm(x,y))*delta)
    ne=sz(err[:,:,1],scale)+(q(2.415662)*price+norm(nx,ny))*delta
    fields=[L*x,L*y,H-L*z,-nx,-ny,nz]
    return [I(down(a.l-d.h),up(a.h+d.h)) for a,d in zip(fields,[pe,pe,pe,ne,ne,ne])]
def data(level,source):
    da,dr=level
    a=np.arange(0,NANG,da);r=np.arange(0,source[0].l.shape[1],dr)
    blocks=[]
    for v in source:
        p=np.minimum.reduceat(np.minimum.reduceat(v.l,a,axis=0),r,axis=1)
        h=np.maximum.reduceat(np.maximum.reduceat(v.h,a,axis=0),r,axis=1)
        blocks.append(I(p,h))
    m=len(a);angle=[(arb(i)/m).union(arb(i+1)/m)*arb.pi()/2 for i in range(4*m)]
    cs=[I(np.array([ar(func(z)).l for z in angle]),np.array([ar(func(z)).h for z in angle]))
        for func in (lambda t:t.cos(),lambda t:t.sin())]
    return blocks,cs,m,r
def at(v,i,j):return I(v.l[i,j],v.h[i,j])
def ang(v,i):return I(v.l[i],v.h[i])
def local(blocks,m,i,j):
    h=i%(2*m);ix=np.where(h<m,h,2*m-1-h);sign=np.where(h<m,1.,-1.)
    a,b,c,n,p,q0=[at(w,ix,j) for w in blocks]
    return [a,b*I(sign),c,n,p*I(sign),q0]
def cart(w,co,si,offset):
    x,y,z=w[offset:offset+3]
    return [co*x-si*y,si*x+co*y,z]
def ring():
    az,el=arb.pi()*110/180,arb.pi()*25/180;sa,ca=ar(az.sin()),ar(az.cos());st,ct=ar(el.sin()),ar(el.cos())
    e=[ca*ct,sa*ct,st];f=[-sa,ca,I(0)];g=[-ca*st,-sa*st,ct]
    h=q(6.317);lat=q(-1.761);vert=q(2.155);a=q(1.2985);ga=arb('-.5406')
    return e,f,g,[h*ee+lat*ff+vert*gg for ee,ff,gg in zip(e,f,g)],h,a,ar(ga.cos()),ar(ga.sin())
def actual_ring(fields,quadrant):
    blocks,cs,m,rad=data((3,9),fields);e,f,g,C,h,a,c,s=ring()
    mins=np.full(8,np.inf);missing=np.zeros(8,int)
    for rr in range(len(rad)):
        i=np.arange(quadrant*m,(quadrant+1)*m);w=local(blocks,m,i,np.full(len(i),rr))
        co,si=ang(cs[0],i),ang(cs[1],i);X=cart(w,co,si,0);N=cart(w,co,si,3);vals=[]
        for k,j,t in PAIRS:
            Z=[x+k*n-y for x,n,y in zip(X,N,C)]
            vals.append(norm(dot(e,Z)-j*s,norm(dot(f,Z),dot(g,Z))-a-j*c)-t)
        Z=[x-n-y for x,n,y in zip(X,N,C)]
        vals.extend((10-2-norm(dot(e,Z)+s,norm(dot(f,Z),dot(g,Z))+a-c),h-dot(e,X)))
        mins=np.minimum(mins,[np.min(v.l) for v in vals]);missing+=np.array([np.sum(v.l<=0) for v in vals])
    foot=np.full(7,np.inf)
    for i in range(512):
        th=(arb(i)/512).union(arb(i+1)/512)*2*arb.pi();co,si=ar(th.cos()),ar(th.sin())
        U=[co*ff+si*gg for ff,gg in zip(f,g)]
        def point(k):return [v+(a+k*c)*u+k*s*ee-y for v,u,ee,y in zip(C,U,e,[I(0),DY,I(0)])]
        vv=[norm(*point(k))-(S+j)-t for k,j,t in PAIRS]+[10-2-norm(*point(-1))-(S-1)]
        foot=np.minimum(foot,[v.l for v in vv])
    return dict(ring_to_upper=mins.tolist(),upper_unresolved=missing.tolist(),ring_to_lower=foot.tolist())
def compare(blocks,cs,m,indices):
    e,_,_,_,h,_,_,_=ring();i,j,r=indices.T
    co,si=ang(cs[0],i),ang(cs[1],i)
    P=cart(local(blocks,m,i,r),co,si,0);Y=cart(local(blocks,m,j,r),co,si,0)
    speed=2*(h-dot(e,P))
    Z=[p+speed*g for p,g in zip(P,e)]
    Z[1]=Z[1]-DY;Y[1]=Y[1]-DY
    D=sub(Z,Y)
    # Difference of squared distances; all lower hemisphere support directions are included.
    return dot(D,[u+v for u,v in zip(Z,Y)])-2*S*norm(D[0],D[1],(-D[2]).max(0))
def run(root,quad,out):
    fields=receipt(root);signed=actual_ring(fields,quad)
    levels=[(8,32),(4,16),(2,8),(1,4),(1,1)]
    unresolved=None;history=[]
    for a,(da,dr) in enumerate(levels):
        blocks,cs,m,rad=data((da,dr),fields)
        if unresolved is None:
            i,j,r=np.meshgrid(np.arange(quad*m,(quad+1)*m),np.arange(m+2),np.arange(len(rad)),indexing='ij')
            cells=np.stack((i,(i+j-1)%(4*m),r),-1).reshape(-1,3)
        else:
            olda,oldr=levels[a-1];ra,rr=olda//da,oldr//dr
            delta=np.array(np.meshgrid(np.arange(ra),np.arange(ra),np.arange(rr),indexing='ij')).reshape(3,-1).T
            cells=(unresolved[:,None,:]*np.array([ra,ra,rr])+delta).reshape(-1,3)
            cells=cells[cells[:,2]<len(rad)]
            diff=(cells[:,1]-cells[:,0])%(4*m)
            cells=cells[(diff<=m+1)|(diff>=4*m-1)]
        tail=[];positive=np.inf;least=np.inf
        for j0 in range(0,len(cells),16384):
            group=cells[j0:j0+16384];v=compare(blocks,cs,m,group)
            least=min(least,float(v.l.min()));ok=v.l>0.
            if np.any(ok):positive=min(positive,float(v.l[ok].min()))
            if not ok.all():tail.append(group[~ok].copy())
        unresolved=np.concatenate(tail,axis=0) if tail else np.zeros((0,3),int)
        history.append(dict(angle=da,radial=dr,checked=len(cells),unresolved=len(unresolved),
                           minimum=least,least_positive=positive))
        if not len(unresolved):break
        if len(unresolved)>2200000:break
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    if len(unresolved):np.savez_compressed(out/'unresolved-material-domains.npz',cells=unresolved)
    rec=dict(quadrant=quad,signed=signed,material=history)
    (out/'complete-receiving-circle-receipt.json').write_text(json.dumps(rec,separators=(',',':')))
    print('DIRECTED_RECEIVING_HEMISPHERE',json.dumps(rec,separators=(',',':')),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]),Path(sys.argv[3]))