"""Re-evaluate only the measured surviving space-time cells of the nine-profile Hersch movie."""
from collections import defaultdict
from pathlib import Path
import json,sys
import numpy as np
from flint import arb,ctx
import r940_certify_the_complete_normal_tube_of_the_nine_profile_hersch_world_with_exact_degree_eight_time_controls as nine
mass,prior,moments,dy=nine.mass,nine.prior,nine.moments,nine.dy
full,ret=prior.full,prior.retained

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    ctx.prec=192
    get=lambda name:np.load(next(root.rglob(name)))
    state=get('new-quartic-world-and-positive-postmap-on-the-joined-hersch-sphere.npz')
    assert list(state['layer_kinds'])==[0,1,1] and list(state['physical_bernstein_indices'])==[1,3,5,7]
    ep=json.loads(next(root.rglob('directed-full-composed-endpoints-of-the-nine-profile-hersch-sphere.json')).read_text())
    data=get(cfg['start_member'])
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    P=state['physical'];axes=state['axes'];S=mass.build_samples(axes,np.vstack((P,old['coeff'][[0]])));F=np.moveaxis(S[:,:,:len(P)],2,0)
    assert len(F)==9 and np.max(abs(F))<4
    (A0,M0),_,_=nine.initial.price.true_moments(S[:,:,-1]);ref=M0*M0-4*arb.pi()*A0
    R=arb(ep['radius']);base=dy(float(bal['offset']))+M0/(4*arb.pi())
    refine(F,R,base,ref,data,cfg,out,'nine-profile-retained-time-and-normal-cells.npz','nine-profile-whole-radius-and-lower-fractions.json')

def refine(F,R,base,ref,data,cfg,out,retained_member,summary_member):
    hist=data['history'];prev=data['remaining'];assert sum(int(x[4]) for x in prev)==cfg['old_remaining']
    oldwindows={(q[0],q[1]):q[2:4] for q in hist}
    by=defaultdict(list)
    for l,h,n,start,length in prev:by[l,h,int(n)].append((int(start),int(length)))
    cache={};blocks={};wind={};pieces=cfg['pieces']
    def ends(t):
        if t not in cache:cache[t]=nine.true_time_moments(F,t)
        return cache[t]
    def window(a,b,old):
        if (a,b) not in wind:
            i=int(pieces*((a+b)/2));l=i/pieces;h=(i+1)/pieces
            assert l<=a<b<=h
            if i not in blocks:blocks[i]=moments.real_bounds(F,l,h,cfg['moment_grid'],nine.controls)[0]
            wind[a,b]=prior.correlated_offsets(ends,a,b,*blocks[i],base,R,ref)
        L,H,iv=wind[a,b]
        return max(old[0],L),min(old[1],H),iv
    history={};remaining=[];rates=np.array([.999,.995,.99,.975,.95,.9]);failure=np.zeros(len(rates),dtype=np.int64)
    probe=mass.WorldGrid.axes(None,192,False,False)
    def save():
        np.savez_compressed(out/retained_member,history=np.array([(*k,*v) for k,v in sorted(history.items())]),remaining=remaining)
    for it,((l,h,n0),ranges) in enumerate(sorted(by.items())):
        ids=np.unique(np.concatenate([np.arange(s,s+k,dtype=np.int64) for s,k in ranges]))
        old=oldwindows[l,h];work=[(l,h,ids)];V=[nine.combine(F,w)[0] for w in nine.controls(9,l,h)[0]]
        ms=np.max([mass.bounds(mass.grid(v,probe),96) for v in V],axis=0)+1e-7
        for lev in range(cfg['levels']):
            if not work:break
            n=n0*2**lev
            pool=np.unique(np.concatenate([np.unique(ret.vertices(c,n)) for a,b,c in work]))
            rule=mass.WorldGrid.axes(None,2*n,False,False);Z=np.stack([full.cert.sample.sparse_grid(rule,pool,f,n) for f in F])
            nex=[]
            def test(a,b,cells,depth):
                if not len(cells):return
                L,H,iv=window(a,b,old);assert L<=H and iv>0
                rows=nine.controls(9,a,b)[0];W=np.array([[float(w) for w in row] for row in rows]);assert np.max(np.sum(abs(W),axis=1))<16
                badlist=[]
                for start in range(0,len(cells),cfg['batch']):
                    c=cells[start:start+cfg['batch']];verts,ix=np.unique(ret.vertices(c,n),return_inverse=True);ix=ix.reshape(-1,4)
                    U=np.ascontiguousarray(np.einsum('ki,imv->kmv',W,Z[:,np.searchsorted(pool,verts)]))
                    bad,_=full.region(U,ix,ms,L,H,n)
                    if not len(bad):continue
                    badlist.append(c[bad])
                    if lev==cfg['levels']-1:
                        for j,x in enumerate(rates):
                            gain=float((R*(1-dy(x))).lower())*iv-2e-9;assert gain>0
                            left,_=full.region(U,ix[bad],ms,L+gain,H-gain,n)
                            failure[j]+=len(left)
                            if not len(left):break
                if not badlist:return
                bad=np.concatenate(badlist)
                if lev==0 and depth<cfg['time_depth']:
                    mid=(a+b)/2;test(a,mid,bad,depth+1);test(mid,b,bad,depth+1);return
                if lev+1<cfg['levels']:
                    nex.append((a,b,ret.children(bad,n)));return
                history[a,b]=(L,H,n,len(bad))
                for group in np.split(bad,np.flatnonzero(np.diff(bad)!=1)+1):
                    remaining.append([a,b,n,int(group[0]),len(group)])
            for a,b,c in work:test(a,b,c,0)
            work=nex
        if it%8==0:save();print('RETAINED SPACETIME PARENT',it+1,len(by),sum(int(z[4]) for z in remaining),flush=True)
    save();print('COMPLETE RETAINED SPACETIME CELL CHECK',len(by),len(cache),sum(int(z[4]) for z in remaining),rates.tolist(),failure.tolist(),flush=True)
    (out/summary_member).write_text(json.dumps(dict(radius=str(R),fractions=rates.tolist(),unresolved=failure.tolist())))
if __name__=='__main__':main()
