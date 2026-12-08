"""Signed change of the retained P6 force under selective radial refinement."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from r596_selected_meridian_adjoint import gauss10
from r508_material_scalar import Ball


def spans(panels):
    """Connected components of sorted, exact dyadic closed panels."""
    if len(panels)==0 or np.any(panels[:,0]>=panels[:,1]) or np.any(panels[1:,0]<panels[:-1,1]):
        raise ValueError('empty or overlapping source panels')
    cuts=np.flatnonzero(panels[1:,0]!=panels[:-1,1])+1
    return np.column_stack((panels[np.r_[0,cuts],0],panels[np.r_[cuts-1,len(panels)-1],1]))


def tape(directory,k):
    header=next(directory.rglob('force-'+str(k)+'.json'))
    ab=np.asarray(json.loads(header.read_text()))[:,:2]
    order=np.argsort(ab[:,0],kind='stable')
    x=np.memmap(header.with_suffix('.bin'),'<f8','r',shape=(len(ab),308,10))
    if header.with_suffix('.bin').stat().st_size!=x.size*8:
        raise ValueError('material moment dimensions')
    return ab[order],x[order]


def run(root,k):
    old,co=tape(root/'old',k);new,cn=tape(root/'new',k)
    cover=spans(old)
    if not np.array_equal(cover,spans(new)):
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
    np.savez_compressed(out,first=first,end=end,domain=np.array([old[0,0],old[-1,1]]),cover=cover,
                 delta=cen,q2=q2*(1+4e-10)+1e-149,nodes=nodes,
                 retainedArithmetic=np.array(np.sqrt(ar)*(1+2e-9)+1e-131))
    print('SIGNED_HIGH_REFINEMENT',json.dumps(dict(k=k,original=len(old),refined=len(new),
        changedOutputs=on,changedOverlaps=count,first=int(first),end=int(end),
        actualModel=float(np.sqrt(np.sum(q2/nu))*(1+4e-9)),oldModel=float(np.sqrt(np.sum(oldq/nu))*(1+4e-9)),
        ar=float(np.sqrt(ar)*(1+2e-9)),sha=hashlib.sha256(out.read_bytes()).hexdigest())),flush=True)


def join(root):
    total=np.zeros((4119,7,308));rounding=np.zeros_like(total)
    Q=np.zeros((4119,308));ar=0;nodes=None;intervals=[]
    for k in range(16):
        path,=root.rglob('refined-delta-'+str(k)+'.npz')
        with np.load(path) as part:
            if nodes is None:nodes=part['nodes']
            if not np.array_equal(part['nodes'],nodes):
                raise ValueError('different material nodes')
            # Original successful consumers verified contiguous local panels.
            intervals.extend(part['cover'] if 'cover' in part else [part['domain']])
            a,b=int(part['first']),int(part['end'])
            d=part['delta']
            rounding[a:b]+=3e-15*(abs(total[a:b])+abs(d))+1e-164
            total[a:b]+=d
            Q[a:b]+=part['q2'];ar+=float(part['retainedArithmetic'])
    edge=spans(np.asarray(sorted(intervals,key=lambda v:v[0])))
    if not np.array_equal(edge,[[nodes[0],nodes[-1]]]):
        raise ValueError('incomplete global source cover')
    j=np.arange(47,355);nu=.5*(1+9*j*j);h=np.diff(nodes)
    a2=np.sum(rounding[:,:2]**2/((h[:,None]*nu/56)[:,None,:]))
    for e in range(2,7):a2+=np.sum(rounding[:,e]**2*h[:,None]*(2*e-1)/2)
    Q=Q*(1+3e-12)+1e-145
    dfile=root/'delta-physical-high-body.npy';np.save(dfile,total)
    qfile=root/'signed-q-integrals-high.npz';np.savez(qfile,q2=Q,nodes=nodes,order=j)
    price=float(np.sqrt(np.sum(Q/nu))*(1+1e-9)+1e-131)
    out=dict(reference='physical positive shooting sign; add delta to columns 47..354 of each Bernstein load once',
             q2Price=price,retainedArithmetic=(ar+float(np.sqrt(a2)))*(1+1e-9)+1e-131,
             deltaBody=hashlib.sha256(dfile.read_bytes()).hexdigest(),q2=hashlib.sha256(qfile.read_bytes()).hexdigest())
    (root/'refined-load-summary.json').write_text(json.dumps(out)+'\n')
    print('REFINED_PHYSICAL_FORCE',json.dumps(out),flush=True)


if __name__=='__main__':
    root=Path(sys.argv[1]);part=int(sys.argv[2])
    if part<0:join(root)
    else:run(root,part)
