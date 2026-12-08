"""Integrate the signed sum of the unit physical shell and its literal field.

Only the partition containing the seventeen shell elements is re-evaluated.
The other seven certified field-complement bounds are taken from their receipts.
"""
import hashlib
import json
import runpy
import sys
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from material_terminal_moments import Bank
from r508_material_scalar import Ball, ballstack, prefix
from r596_selected_meridian_adjoint import gauss10
from r596_refined_compact_control import shape_models

def at(z,key):
    return Ball(np.asarray(z.c)[key],np.broadcast_to(z.r,np.shape(z.c))[key])

def leg(x,n):
    out=[Ball(np.ones(np.shape(x.c))),x]
    for k in range(2,n+1):
        out.append(((2*k-1)*x*out[-1]-(k-1)*out[-2])/k)
    return out

def poly(c,x):
    p=c[-1]
    for a in reversed(c[:-1]):
        p=p*x+a
    return p

def contract(a,b):
    return (a*b).sum(axis=-1)

def basis_coefficients():
    # Exact Lagrange coefficients on nine dyadic points from -1 to 1.
    table=[]
    xs=[F(k-4,4) for k in range(9)]
    for i,xi in enumerate(xs):
        p=[F(1)]
        for j,xj in enumerate(xs):
            if i==j:continue
            p=[(-xj*(p[d] if d<len(p) else 0)+(p[d-1] if d else 0))/(xi-xj)
               for d in range(len(p)+1)]
        table.append(p)
    c=np.array(table,dtype=float).T
    return Ball(c,(abs(c)+1)*2e-16)

def literal_moments(merged,grid_index,interval,jets,indices,bank,fit):
    y,p,q=jets
    a,b=interval
    i=grid_index
    left,right=merged
    # Dyadic fractions keep the interpolation nodes inside the common interval.
    fractions=np.arange(9)[:,None]/8
    offset=(Ball(right)-left)*fractions
    z=((Ball(left)-grid[i])+offset)/(Ball(grid[i+1])-grid[i])
    h=Ball(grid[i+1])-grid[i]
    p0=Ball(p[i,0])*h;q0=Ball(q[i,0])*h*h
    v=Ball(y[i+1])-y[i]-p0-q0/2
    d=Ball(p[i,1])*h-p0-q0;e=Ball(q[i,1])*h*h-q0
    coeff=[Ball(y[i]),p0,q0/2,10*v-4*d+e/2,-15*v+7*d-e,6*v-3*d+e/2]
    field=poly(coeff,z);vt=poly([k*x for k,x in enumerate(coeff) if k],z)/h
    j,k,plus,minus,sg=indices
    va=field*(-3*k)
    w=at((2*((Ball(left)-a)+offset)-(Ball(b)-a))/(Ball(b)-a),(slice(None),None,slice(None)))
    raw=[]
    for channel in range(4):
        # Mode 400 is the last sum frequency 354+46.
        bc=poly([Ball(bank[m,channel,:401]) for m in range(4)],w)
        bc=at(bc,(slice(None),0,slice(None)))
        add=at(bc,(slice(None),plus));diff=at(bc,(slice(None),minus))
        if channel==1:diff=diff*sg
        raw.append(((add+diff)/2,(add-diff)/2))
    expand=lambda f:at(f,(slice(None),None,slice(None)))
    P=-contract(raw[0][0],expand(vt))-contract(raw[1][0],expand(va))
    Q=-contract(raw[3][0],expand(field))+(contract(raw[1][1],expand(vt))-contract(raw[2][1],expand(va)))*(3*j)
    def fitpoly(v):
        return [
            (at(fit,(m,slice(None),None))*v).sum(axis=0) for m in range(9)]
    return fitpoly(P),fitpoly(Q)

def coeff_controls(b,held):
    j=np.arange(355);k=np.arange(4);plus=j[:,None]+k;minus=abs(j[:,None]-k);sg=np.sign(k-j[:,None])
    def mix(c,p,odd=False,diff=False):
        a=Ball(b[:,c,plus]);d=Ball(b[:,c,minus])
        if odd:d=d*sg
        return ((a-d if diff else a+d)*p/2).sum(axis=2)
    a=held[:4];t=-3*k*a
    # The angular test derivative has been folded into each value coefficient.
    return (Ball(b[:,4,:355])-mix(0,a), -mix(1,t,True),
            Ball(b[:,6,:355])+mix(1,a,True,True)*(3*j),
            Ball(b[:,5,:355])-mix(3,a)-mix(2,t,False,True)*(3*j))

def run(root):
    root=Path(root)
    notes=Path(__file__).resolve().parents[1]
    ref=notes/'2026-12-07-e68bc6c3-R577-interior-shell-response.py'
    env={'__file__':str(ref)}
    argv=sys.argv[:];sys.argv=[str(ref),str(root),'models']
    try:exec(compile(ref.read_text().split('def prepare():')[0],str(ref),'exec'),env)
    finally:sys.argv=argv
    mesh=next(root.rglob('nodes.npy'))
    if hashlib.sha256(mesh.read_bytes()).hexdigest()!='83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff':
        raise ValueError('wrong physical endpoints')
    nodes=np.load(mesh)
    bank=Bank(list(root.rglob('rows.bin')),next(root.rglob('ritz-clock.json')),next(root.rglob('directional-head.json')))
    grid=np.array(bank.head['grid']);anchor=bank.head['anchor']
    file=next(root.rglob('unit-shell.bin'))
    if hashlib.sha256(file.read_bytes()).hexdigest()!='ca70cbdbcbc4b5e7af1316376722883ed4d2620ef5b42c47a541432b3bcc28e0':
        raise ValueError('wrong unit column')
    y=np.fromfile(file,dtype='<f8')[:-2].reshape(len(grid),47)
    slopes=runpy.run_path(str(notes/'2026-12-06-e68bc6c3-R487-low-schur-ritz-polynomial.py'))['slopes']
    p,q=slopes(y,grid,anchor)
    for v in (p,q):v[anchor-1,1]=v[anchor,0]=(v[anchor-1,1]+v[anchor,0])/2
    lo,hi=env['lower'],env['upper']
    shell=np.unique(np.r_[lo,hi,nodes[(nodes>lo)&(nodes<hi)],bank.starts[(bank.starts>lo)&(bank.starts<hi)],
                          np.linspace(lo,hi,1+int(np.ceil((hi-lo)*2**19)))])
    (d0,_),(d1,_)=shape_models(env,shell[:-1],shell[1:])
    first=(len(nodes)-1)*6//8;end=(len(nodes)-1)*7//8
    assert first<3142 and 3159<end
    coarse=np.unique(np.r_[grid,bank.starts,nodes,lo,hi])
    j=np.arange(355);k=np.arange(47);mass=np.where(j,.5,1.)
    indices=(j,k,j[:,None]+k,abs(j[:,None]-k),np.sign(k-j[:,None]))
    _,ws=gauss10();xs=at(gauss10()[0],(slice(None),0,0));ww=at(ws,(slice(None),0,0))
    x=at(xs,(None,slice(None)));w=at(ww,(None,slice(None),None))
    l=leg(xs,9);fit=basis_coefficients()
    powers=lambda v:[at(v,m) for m in range(v.c.shape[0])]
    totals=[];inside=[]
    for parent in range(first,end):
        left,right=nodes[parent:parent+2];h=Ball(right)-left
        sub=coarse[np.searchsorted(coarse,left):np.searchsorted(coarse,right)+1]
        histories=[];offset=Ball(np.zeros(355))
        for a,b in zip(sub[:-1],sub[1:]):
            idx=np.searchsorted(grid,a,'right')-1;ki=np.searchsorted(bank.starts,a,'right')-1
            ca,cb,*_=bank.rows[ki][0];bc=bank.data(ki)
            assert b<=min(grid[idx+1],cb)
            P,Q=literal_moments((a,b),idx,(ca,cb),(y,p,q),indices,bc,fit)
            has=lo<=a and b<=hi
            edges=np.r_[a,shell[(a<shell)&(shell<b)],b] if has else np.r_[a,b]
            band=coeff_controls(bc,env['held']) if has else None
            for start in range(0,len(edges)-1,32):
                L=edges[start:start+32,None];R=edges[start+1:start+33,None]
                L=L[:len(R)];seg=Ball(R)-L
                # Local coordinates use differences before adding quadrature nodes.
                def pos(l,r):
                    return ((Ball(L)-l)+(Ball(R)-r)+seg*x)/(Ball(r)-l)
                ex=lambda z:at(z,(slice(None),slice(None),None))
                xp=ex(pos(a,b));pc=poly(P,xp);qc=poly(Q,xp)
                if has:
                    ids=np.searchsorted(shell,L[:,0],'right')-1
                    assert np.all(R[:,0]<=shell[ids+1])
                    us=ex(pos(shell[ids,None],shell[ids+1,None]))
                    shape=lambda d:poly([Ball(d[m,ids,None,None]) for m in range(len(d))],us)
                    s0,s1=shape(d0),shape(d1);tb=ex(pos(ca,cb))
                    b1,b0,v1,v0=[poly(powers(xb),tb) for xb in band]
                    pc=pc+b1*s1+b0*s0;qc=qc+v1*s1+v0*s0
                def outer(z):return at(z,(None,slice(None),None))
                moment=[(qc*w*outer(t)).sum(axis=1)*(2*m+1)/2 for m,t in enumerate(l[:9])]
                acc=at(moment[0],(slice(None),None,slice(None)))*(1+outer(xs))
                for m in range(1,9):
                    acc=acc+at(moment[m],(slice(None),None,slice(None)))*outer(l[m+1]-l[m-1])/(2*m+1)
                prev=prefix(moment[0]*seg)
                pc=pc-(offset+at(prev,(slice(None,-1),None,slice(None))))-acc*ex(seg)/2
                offset=offset+at(prev,-1)
                histories.append((pc,leg(pos(left,right),5),ex(seg)))
        # Any dyadic approximation is allowed in the eliminated polynomial span.
        numerator=np.zeros((6,355))
        for pc,lh,ds in histories:
            for m in range(6):
                val=((pc*w*at(lh[m],(slice(None),slice(None),None))).sum(axis=1)*at(ds,(slice(None),0,slice(None)))/2).sum(axis=0)
                numerator[m]+=val.c
        anchorpoly=numerator*(2*np.arange(6)[:,None]+1)/h.c
        error=Ball(0.)
        for pc,lh,ds in histories:
            for m in range(6):
                pc=pc-at(lh[m],(slice(None),slice(None),None))*anchorpoly[m]
            error=error+((pc*pc*w/mass*ds/2).sum())
        ec=float(error.mag())*(1+1e-9)+1e-130
        totals.append(ec)
        if 3142<=parent<3159:inside.append(ec)
    # These seven whole-part H1-dual radii are rounded upward from run
    # 48008663377, parts 0,1,2,3,4,5,7. Only part 6 contains the shell.
    outside=np.array([5.132711e-14,1.071206e-12,1.512005e-12,2.402736e-12,
                      2.823532e-12,3.814543e-12,3.305316e-15])
    other=np.sum(outside**2)*(1+1e-11)
    computed=np.sqrt(sum(totals)*1.00000001)
    # The seven old pieces use full H1 dual; conversion to the pure radial
    # derivative norm is reported separately. The newly integrated form
    # already acts directly on the radial derivative.
    print(json.dumps(dict(first=first,end=end,shell=np.sqrt(sum(inside)*1.00000001),part=computed,
        other=np.sqrt(other)*1.00000001,derivative=np.sqrt(1.532**2*other+computed**2)*1.00000001,
        h1=np.sqrt(other+computed**2)*1.00000001)),flush=True)
if __name__=='__main__':run(sys.argv[1])
