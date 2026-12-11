"""Recover only unresolved focal/support spacetime cells; share the raw spherical node jets across all their clocks."""
import json,sys
from pathlib import Path
from collections import defaultdict
import numpy as np
from flint import arb,ctx
import r940_certify_the_positive_common_parallel_of_the_changed_full_tensor_sphere_at_all_material_and_physical_times as cert
parent=cert.parent;bridge=cert.bridge;initial=cert.initial;mass=cert.mass;dy=cert.dy;full=bridge.full


def vertices(cells,n):
    a=cells//(2*n);b=cells%(2*n)
    return np.stack([(a+i)*2*n+(b+j)%(2*n) for i,j in ((0,0),(0,1),(1,0),(1,1))],axis=1)


def children(cells,n):
    a=2*(cells//(2*n));b=2*(cells%(2*n))
    return np.stack([(a+i)*4*n+b+j for i,j in ((0,0),(0,1),(1,0),(1,1))],axis=1).ravel()


def ratemode(X,s,d):
    u,g,h,a,b,c=X.T;x=g/u;y=h/u;w=1+x*x+y*y
    tr=(a+c-(a*x*x+2*b*x*y+c*y*y)/w)/np.sqrt(w)
    gap=np.sqrt(np.maximum(tr**2-4*(a*c-b*b)/w**2,0.))
    return np.stack((s/np.maximum((tr+gap)/2,1e-12)+d,s/np.maximum((gap-tr)/2,1e-12)-d,s/(u*np.sqrt(w))+d),axis=1)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    ctx.prec=192
    get=lambda n:np.load(next(root.rglob(n)))
    st=get('frozen-full-tensor-parallel-physical-and-material-movie.npz')
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    data=get('physical-complete-angle-and-time-subdivision.npz')
    hist=data['history'];remaining=data['remaining'];P=st['physical'];axes=st['axes']
    assert len(P)==3 and hist[0,0]==0 and hist[-1,1]==1 and np.array_equal(hist[1:,0],hist[:-1,1])
    end=json.loads(next(root.rglob('directed-two-ends-and-the-positive-polynomial-material-map.json')).read_text())
    radius=arb(end['radius']);D0=arb(end['diameter'][0])
    S=mass.build_samples(axes,np.vstack((P,old['coeff'][[0]])))
    raw=np.moveaxis(S[:,:,:3],2,0);ref=S[:,:,3];(A0,M0),_,_=initial.price.true_moments(ref)
    E0=M0*M0-4*arb.pi()*A0;offset=dy(float(bal['offset']))+dy(float(st['offset']))
    axis=[[dy(x) for x in a] for a in axes]
    def par(t):
        weights=np.array([1-t,t,4*t*(1-t)]);X=np.einsum('i,iabc->abc',weights,raw)
        (A,M),_,_=initial.price.true_moments(X);sc=(E0/(M*M-4*arb.pi()*A)).sqrt()
        return sc,offset+(M0-sc*M)/(4*arb.pi())
    def field(t):return (1-t)*raw[0]+t*raw[1]+4*t*(1-t)*raw[2]
    def get_nodes(rule,ids,n):
        return np.stack([full.cert.sample.sparse_grid(rule,ids,blob,n) for blob in raw])
    clocks={tuple(row[:2]):(float(row[2]),float(row[3]),int(row[4]),int(row[5])) for row in hist}
    groups=defaultdict(lambda:defaultdict(list))
    for a,b,n,start,length in remaining:
        groups[int(n)][(a,b)].append(np.arange(int(start),int(start+length),dtype=np.int64))
    groups={n:{ab:np.concatenate(r) for ab,r in g.items()} for n,g in groups.items()}
    assert all(clocks[ab][2:]==(n,len(v)) for n,g in groups.items() for ab,v in g.items())
    assert sum(len(v) for g in groups.values() for v in g.values())==int(hist[:,5].sum())
    probe=mass.WorldGrid.axes(None,192,False,False);minima=[[] for k in range(3)]
    for n,g in groups.items():
        picks={ab:c[::max(1,int(np.ceil(len(c)/220)))] for ab,c in g.items()}
        ids=np.unique(np.concatenate(list(picks.values())))
        rule=mass.WorldGrid.axes(None,2*n,False,False);Z=get_nodes(rule,ids,n)
        for (l,h),v in picks.items():
            t=(l+h)/2;lo,hi=clocks[l,h][:2];s=2*float(radius.mid())/(hi-lo);d=s*(hi+lo)/2
            w=np.array([1-t,t,4*t*(1-t)]);X=np.einsum('i,inv->nv',w,Z[:,np.searchsorted(ids,v)])
            q=ratemode(X,s,d)
            for k in range(3):
                i=np.argmin(q[:,k]);cell=int(v[i]);th=(cell//(2*n))*np.pi/n;ph=(cell%(2*n))*np.pi/n
                ray=[np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)]
                minima[k].append([float(q[i,k]),t,ray,cell,n])
    exact=[];physical_failure=False
    for k,grp in enumerate(minima):
        chosen=[]
        for row in sorted(grp):
            v,t,ray,cell,n=row
            if any(abs(t-a)<.018 and np.dot(ray,b)>.993 for a,b in chosen):continue
            chosen.append((t,ray));sc,d=par(t);tt=dy(t)
            co=[(1-tt)*dy(a)+tt*dy(b)+4*tt*(1-tt)*dy(c) for a,b,c in zip(*P)]
            q=bridge.section_values(ray,co,axis,sc,d)
            val=q[k] if q is not None else None
            if val is not None:
                exact.append([k,t,ray,str(val)])
                if k in (0,1) and val<D0.lower()/10:physical_failure=True
            if len(chosen)>=cfg['witnesses']:break
    print('DIRECTED ACTUAL CONTACTS FROM THE OLD UNRESOLVED CELLS',exact,'radius',str(radius),'true focal obstruction',physical_failure,flush=True)
    (out/'actual-directed-representative-contacts-on-the-unresolved-cells.json').write_text(json.dumps(dict(radius=end['radius'],minimum=exact,physical_failure=physical_failure)))
    if physical_failure:return
    n=min(groups);counts=[];left=[]
    while n<=cfg['maximum_n'] and groups:
        g=groups.pop(n,{})
        if not g:n*=2;continue
        # Process the inherited resolutions before creating the next level.
        if n==cfg['maximum_n']:
            left=[(a,b,n,int(x[0]),len(x)) for (a,b),v in g.items() for x in np.split(np.sort(v),np.flatnonzero(np.diff(np.sort(v))!=1)+1)]
            break
        nn=2*n
        nxt={ab:children(v,n) for ab,v in g.items()}
        ids=np.unique(np.concatenate([np.unique(vertices(v,nn)) for v in nxt.values()]))
        rule=mass.WorldGrid.axes(None,2*nn,False,False);Z=get_nodes(rule,ids,nn)
        survived={};total=0;marg=np.full(3,np.inf)
        for (l,h),v in nxt.items():
            a,b=clocks[l,h][:2]
            w0=np.array([1-l,l,4*l*(1-l)]);w1=np.array([1-h,h,4*h*(1-h)]);wm=(w0+w1)/2;wm[2]+=2*(h-l)**2
            W=np.stack((w0,wm,w1))
            raw_windows=[field(l), (field(l)+field(h))/2+2*(h-l)**2*raw[2],field(h)]
            ms=np.max([mass.bounds(mass.grid(x,probe),96) for x in raw_windows],axis=0)+1e-7
            for start in range(0,len(v),cfg['batch']):
                cells=v[start:start+cfg['batch']];idx=vertices(cells,nn)
                loc,inv=np.unique(idx,return_inverse=True)
                chosen=np.searchsorted(ids,loc);sample=np.einsum('ti,inv->tnv',W,Z[:,chosen])
                bad,margin=full.region(np.ascontiguousarray(sample),inv.reshape(-1,4),ms,a,b,nn)
                marg=np.minimum(marg,margin);total+=len(cells)
                if len(bad):survived.setdefault((l,h),[]).append(cells[bad])
        for ab,parts in survived.items():
            assert ab not in groups.get(nn,{})
            groups.setdefault(nn,{})[ab]=np.concatenate(parts)
        remaining_count=sum(len(a) for g0 in groups.values() for a in g0.values())
        counts.append([nn,total,len(ids),remaining_count,marg.tolist()])
        print('ONLY REMAINING TIME AND ANGULAR ADDRESSES REFINED',counts[-1],flush=True)
        (out/'refined-time-and-physical-address-counts.json').write_text(json.dumps(counts))
        n=nn
    np.savez_compressed(out/'exact-unresolved-spacetime-ranges-after-the-new-refinement.npz',remaining=left)
    print('FINAL UNRESOLVED PHYSICAL CELLS',sum(x[-1] for x in left),len(left),flush=True)
if __name__=='__main__':main()
