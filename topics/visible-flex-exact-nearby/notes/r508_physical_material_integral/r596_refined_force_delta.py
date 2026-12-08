"""Signed change of the retained P6 force under selective radial refinement."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from r596_selected_meridian_adjoint import gauss10
from r508_material_scalar import Ball


def tape(directory,k):
    header=next(directory.rglob('force-'+str(k)+'.json'))
    ab=np.asarray(json.loads(header.read_text()))[:,:2]
    if len(ab)==0 or np.any(ab[:,0]>=ab[:,1]) or np.any(ab[1:,0]!=ab[:-1,1]):
        raise ValueError('incomplete physical time')
    x=np.memmap(header.with_suffix('.bin'),'<f8','r',shape=(len(ab),308,10))
    if header.with_suffix('.bin').stat().st_size!=x.size*8:
        raise ValueError('material moment dimensions')
    return ab,x


def run(root,k):
    old,co=tape(root/'old',k);new,cn=tape(root/'new',k)
    if old[0,0]!=new[0,0] or old[-1,1]!=new[-1,1]:
        raise ValueError('different physical domain')
    mesh=next((root/'mesh').rglob('nodes.npy'))
    if hashlib.sha256(mesh.read_bytes()).hexdigest()!='83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff':
        raise ValueError('changed material mesh')
    nodes=np.load(mesh)
    first=np.searchsorted(nodes,new[0,0],side='right')-1
    end=np.searchsorted(nodes,new[-1,1]);n=end-first
    cen=np.zeros((n,7,308));err=np.zeros_like(cen);q2=np.zeros((n,308));oldq=np.zeros_like(q2)
    g,gw=gauss10();x,w=[Ball(z.c[:,:,0],z.r[:,:,0]) for z in (g,gw)]
    j=np.arange(47,355);nu=.5*(1+9*j*j)
    m=0;on=0;count=0
    for i,(l,r) in enumerate(new):
        while old[m,1]<=l:m+=1
        L,R=old[m]
        if not (L<=l<r<=R):raise ValueError('child crosses an old interval')
        if np.min(cn[i,:,9])<0 or np.min(co[m,:,9])<0:raise ValueError('nonpositive radius')
        change=not (l==L and r==R and np.array_equal(cn[i],co[m]))
        on+=int(change)
        t=l
        while t<r:
            cell=np.searchsorted(nodes,t,side='right')-1
            a,b=nodes[cell:cell+2];v=min(b,r)
            if not t<v:raise ValueError('time order')
            h=Ball(v)-t;ix=cell-first
            q2[ix]+=h.mag()*cn[i,:,9]**2*(1+2e-12)+1e-170
            oldq[ix]+=h.mag()*co[m,:,9]**2*(1+2e-12)+1e-170
            if change:
                def coordinate(left,right):
                    return ((Ball(t)-left)+(Ball(v)-right)+h*x)/(Ball(right)-left)
                def polynomial(coeff,z):
                    f=Ball(coeff[:,8])
                    for e in range(7,-1,-1):f=f*z+coeff[:,e]
                    return f
                d=(polynomial(cn[i],coordinate(l,r))-polynomial(co[m],coordinate(L,R)))*w*h/2
                z=coordinate(a,b);leg=[Ball(np.ones_like(z.c)),z]
                for e in range(2,7):leg.append(((2*e-1)*z*leg[-1]-(e-1)*leg[-2])/e)
                shape=[(1-z)/2,(1+z)/2]+[(leg[e]-leg[e-2])/(2*e-1) for e in range(2,7)]
                for e,y in enumerate(shape):
                    vq=(d*y).sum(axis=0)
                    err[ix,e]+=(vq.r+2e-15*(abs(vq.c)+abs(cen[ix,e])))*(1+1e-11)+1e-166
                    cen[ix,e]+=vq.c
                count+=1
            t=v
    h=np.diff(nodes)[first:end]
    w0=h[:,None]*nu[None,:]/56
    ar=np.sum(err[:,:2]**2/w0[:,None,:])
    for e in range(2,7):ar+=np.sum(err[:,e]**2*h[:,None]*(2*e-1)/2)
    out=root/('refined-delta-'+str(k)+'.npz')
    np.savez_compressed(out,first=first,end=end,domain=np.array([old[0,0],old[-1,1]]),
                 delta=cen,q2=q2*(1+4e-10)+1e-149,nodes=nodes,
                 retainedArithmetic=np.array(np.sqrt(ar)*(1+2e-9)+1e-131))
    print('SIGNED_HIGH_REFINEMENT',json.dumps(dict(k=k,original=len(old),refined=len(new),
        changedOutputs=on,changedOverlaps=count,first=int(first),end=int(end),
        actualModel=float(np.sqrt(np.sum(q2/nu))*(1+4e-9)),oldModel=float(np.sqrt(np.sum(oldq/nu))*(1+4e-9)),
        ar=float(np.sqrt(ar)*(1+2e-9)),sha=hashlib.sha256(out.read_bytes()).hexdigest())),flush=True)


if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]))
