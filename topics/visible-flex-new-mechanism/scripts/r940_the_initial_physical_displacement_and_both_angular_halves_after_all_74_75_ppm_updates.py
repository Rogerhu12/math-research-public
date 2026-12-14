"""A numerical reader for the extra first-pose displacement of the
74.75 ppm position with radius .299. The baseline to add it to is the
forty-span physical motion with its original compact and successive
changes and lifted-pressure.npz. All coordinates are physical.
"""
import numpy as np
import hashlib
from pathlib import Path

def evaluate(path,v,phi,L=1.,M=1.):
    """Six jets stacked on the first axis, in order 1,v,p,vv,vp,pp.
    The second axis has size three. All remaining axes follow the
    broadcast shape. Supply L and M for jets in the working scaled
    frame. Leave them at one for literal parameter derivatives.
    """
    if isinstance(path,(str,Path)):
        with np.load(path,allow_pickle=False) as data:
            return evaluate(dict(data),v,phi,L,M)
    mesh=path['mesh'];coeff=path['coeff']
    v,phi,L,M=np.broadcast_arrays(v,phi,L,M)
    assert np.min(v)>=-1.e-13 and np.max(v)<=1.+1.e-13
    assert np.min(phi)>=-1.e-13 and np.max(phi)<=np.pi/2+1.e-13
    out=np.zeros((6,3,v.size))
    arrays=[x.ravel() for x in (v,phi,L,M)]
    for a in range(0,v.size,8192):
        t=slice(a,a+8192)
        r,p,l,m=[x[t] for x in arrays]
        j=np.clip(np.floor(480.*p/np.pi).astype(int),0,239)
        k=np.clip(np.searchsorted(mesh,r,side='right')-1,0,101)
        T=coeff[j,k]
        delta=mesh[k+1]-mesh[k]
        u=(r-mesh[k])/delta
        z=(960./np.pi)*p-(2*j+1)
        from math import comb
        def row(n):
            return np.stack([comb(n,i)*u**i*(1.-u)**(n-i) for i in range(n+1)],axis=1)
        indices=np.arange(9)
        for i,(g,h) in enumerate([(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]):
            Q=np.diff(T,n=g,axis=2)
            P=row(5-g)*(1.,5.,20.)[g]/(l*delta)[:,None]**g
            scale=(960./np.pi/np.where(m==0.,1.,m))**h
            powers=(z[:,None]**np.maximum(0,indices-h))*scale[:,None]
            if h:powers*=indices
            if h==2:powers*=indices-1
            out[i,:,t]=np.einsum("ma,mnab,mb->nm",P,Q,powers)
    return out.reshape((6,3)+v.shape)

def restore():
    import r940_check_the_last_three_motion_cells_on_the_common_74_75_ppm_level_at_radius_299 as changed
    old=changed.old
    import sys
    old.d.initialize(sys.argv[4])
    old.initialize()
    old.components()
    old.needed_original=old.needed
    changed.needed()
    seen=set()
    import json
    recap=json.loads(Path('fresh/global-recap-0.json').read_text())
    for row in recap:
        region=row['region']
        raw=Path('fresh/global-vertices-%d.json'%region).read_bytes()
        assert hashlib.sha256(raw).hexdigest()==row['vertex']
        nodes,items=json.loads(raw)
        old.configure(nodes)
        assert old.region==region
        z=np.zeros((2,72,old.columns,3),dtype='int64')
        for side,t,x in items:
            assert side in (0,1) and 0<=t<71 and not z[side,t].any()
            z[side,t]=x
        bind,parity=old.restrictions()
        assert np.array_equal(z.ravel(),z.ravel()[bind]*parity)
        raw=Path('fresh/global-support-%d.json'%region).read_bytes()
        assert hashlib.sha256(raw).hexdigest()==row['sha256']
        details=json.loads(raw)
        assert {(j,k) for j,k,*_ in details}==old.active
        assert old.active.isdisjoint(seen)
        seen.update(old.active)
        for j,k,level,stats,geo,travel,end,bad in details:
            assert not bad and level<=74.75
            old.allprices[j,k]=level
            old.previous_fields.setdefault((j,k),[]).append((z,old.indices,old.active))
    assert len(seen)==27 and max(old.allprices.values())<=74.75
    old.report('COMPLETE',prices=old.Counter(old.allprices.values()))
    return old

def main():
    old=restore()
    for section in [old.seed,old.upgrade]:
        for name,records in section.items():
            section[name]=[r for r in records if r[1]==0]
    for records in old.previous_fields.values():
        for z,indices,active in records:z[:,1:]=0
    def blank(raw,k,j):
        def zeros():return [[old.Poly([old.zero]) for i in range(6)] for a in range(3)]
        return None,[zeros()],[],[zeros()]
    old.curves=blank
    coeff=np.zeros((240,102,3,6,9))
    for j,k in sorted(old.support.union(old.previous_fields)):
        for i in [j,239-j]:
            T=old.position(None,k,i)[1][0]
            for a in range(3):
                for b,p in enumerate(T[a]):
                    assert len(p)<=9
                    for t in range(len(p)):coeff[i,k,a,b,t]=float((p[t]*old.q.scale).mid())
    assert np.isfinite(coeff).all() and not coeff[:,0].any() and not coeff[:,-1].any()
    mesh=np.array([float(x.mid()) for x in old.mesh])
    np.savez_compressed('initial-extra.npz',mesh=mesh,coeff=coeff)
    r=np.concatenate([(1.-t)*mesh[:-1]+t*mesh[1:] for t in (.125,.5,.875)])
    y=evaluate(dict(mesh=mesh,coeff=coeff),r[:,None],np.linspace(0.,np.pi/2,481)[None,:])
    old.report('SAVE',cells=int(np.any(coeff!=0.,axis=(2,3,4)).sum()),
        motion=np.max(np.linalg.norm(y[0],axis=0)),jet=np.max(abs(y),axis=(1,2,3)).tolist(),
        coeff=hashlib.sha256(coeff.astype('<f8').tobytes()).hexdigest(),
        data=hashlib.sha256(Path('initial-extra.npz').read_bytes()).hexdigest())
if __name__=='__main__':main()