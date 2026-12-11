"""Check only the remaining time intervals using the actual two-invariant parallel and the two full angular pencils."""
import json,sys
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r940_restore_the_exact_area_and_mean_curvature_through_the_forty_two_physical_sphere_changes as restore

initial=restore.initial
full=initial.full
mass=restore.mass
dy=mass.dy


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=176
    get=lambda name:np.load(next(root.rglob(name)))
    world=get('actual-physical-spherical-changes-and-linear-Steiner-clock.npz')
    previous=get('two-exact-moments-through-the-physical-continuation.npz')
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    offset=dy(float(get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')['offset']))
    raw=mass.build_samples(world['axes'],world['coeff'])
    inp=mass.build_samples(world['axes'],np.vstack((old['coeff'],old['donor'])))
    st=get('recentered-stokes-mass-levels-and-independent-orientation-crosschecks.npz')['stations']
    _,ref,_,_,_,_,_=initial.e.endpoint(inp,0,st[0,3:5],1536,32)
    r=arb(str(cfg['radius']));ticks=previous['time_windows'];remaining=ticks[ticks[:,3]<=float(r)+1e-11]
    assert np.all(remaining[:,0]>=0)
    J96=mass.WorldGrid.axes(None,192,False,False)
    rules={};report=[];unresolved=[];windows=[];minfull=10.
    for j in sorted(set(remaining[:,0].astype(int))):
        X=raw[:,:,j];T=raw[:,:,j+1]-X;fun,k,nn,er=restore.moment_series(X,T)
        def cd(t):
            A,M=fun(t);E=M*M-4*arb.pi()*A
            assert E>0
            sc=(ref[1]/E).sqrt();dd=offset+(ref[0]-sc*M)/(4*arb.pi())
            return (dd-r)/sc,(dd+r)/sc
        ix=set();split=cfg['time_split']
        for _,i,N,*rest in remaining[remaining[:,0]==j]:
            i,N=int(i),int(N);ix.update(range(i*split//N,((i+1)*split+N-1)//N))
        for ii in sorted(ix):
            # Enclose the offset/scale windows in small dyadic time intervals first, then
            # use their hull and the exact linear raw coefficient variation on the larger angle-time box.
            nsub=cfg['moment_subcells'];L=1e7;H=-1e7
            for it in range(ii*nsub,(ii+1)*nsub):
                tt=(arb(it)/(split*nsub)).union(arb(it+1)/(split*nsub));l,h=cd(tt)
                L=min(L,float(l.lower())-2e-9);H=max(H,float(h.upper())+2e-9)
            ta=ii/split;tb=(ii+1)/split
            # All times are dyadic, and raw vertices are evaluated with the polynomial raster rounding allowance.
            verts=[X+ta*T,X+tb*T]
            ms=np.max([mass.bounds(mass.grid(v,J96),96) for v in verts],axis=0)+2e-7
            windows.append([j,ii,split,L,H,k,nn,er])
            cells=None
            for n in cfg['levels']:
                if cells is None:cells=np.arange(2*n*n)
                else:
                    a=2*(cells//n);b=2*(cells%n);cells=np.stack([(a+i)*2*n+(b+h) for i in (0,1) for h in (0,1)],axis=1).ravel()
                if not len(cells):break
                if n not in rules:rules[n]=mass.WorldGrid.axes(None,2*n,False,False)
                a=cells//(2*n);b=cells%(2*n)
                ids,inv=np.unique(np.stack([(a+i)*2*n+(b+h)%(2*n) for i in (0,1) for h in (0,1)],axis=1).ravel(),return_inverse=True)
                vv=np.array([full.cert.sample.sparse_grid(rules[n],ids,v,n) for v in verts])
                bad,mar=full.region(vv,inv.reshape(-1,4),ms,L,H,n)
                report.append([j,ii,n,len(cells),len(bad),*mar]);cells=cells[bad]
                if n>=cfg['stop_level'] and len(cells)>cfg['max_cells']:break
            if len(cells):
                cells=np.sort(cells);s=np.r_[0,np.flatnonzero(np.diff(cells)!=1)+1];e=np.r_[s[1:],len(cells)]
                unresolved.extend([j,ii,n,int(cells[a]),int(b-a)] for a,b in zip(s,e))
        print('ACTUAL TWO SIGNED PENCILS AND SUPPORT AFTER THE CONTINUOUS STEINER CORRECTION',j,len(ix),sum(v[-1] for v in unresolved if v[0]==j),flush=True)
        np.savez_compressed(out/'full-angular-remaining-steiner-tube-check.npz',remaining=unresolved,history=report,windows=windows,radius=cfg['radius'])
    print('COMPLETE TWO-INVARIANT TUBE CHECK INCLUDING ALL PRIOR POSITIVE TRANSFERS',len(windows),sum(z[-1] for z in unresolved),flush=True)
if __name__=='__main__':
    main()
