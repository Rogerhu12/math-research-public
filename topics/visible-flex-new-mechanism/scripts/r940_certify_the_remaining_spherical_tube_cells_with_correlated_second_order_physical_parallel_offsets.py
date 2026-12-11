"""Enclose only surviving physical contacts after correlating both Steiner parameters in each time cell."""
from collections import defaultdict
from pathlib import Path
import json,sys
import numpy as np
from flint import arb,ctx
import r940_refine_only_the_remaining_material_and_time_cells_of_the_balanced_sphere_and_test_actual_representative_contacts as retained
cert=retained.cert;parent=cert.parent;bridge=cert.bridge;initial=cert.initial;mass=cert.mass;dy=cert.dy;full=bridge.full

def correlated_offsets(ends,left,right,second_M,second_E,base,rad,eref):
    """A linear interpolation of the two physical normal offsets with a true second-order enclosure."""
    Ml,El=ends(left);Mr,Er=ends(right);h=dy(right-left)
    Emin=min(El.lower(),Er.lower())-second_E*h*h/8
    assert Emin>0
    Estep=abs(Er-El)/h+h*second_E/2
    root=Emin.sqrt()
    sqrt_second=second_E/(2*root)+Estep*Estep/(4*Emin*root)
    ans=[]
    for sign in (-1,1):
        factor=(base+sign*rad)/eref.sqrt()
        vl=factor*El.sqrt()-Ml/(4*arb.pi())
        vr=factor*Er.sqrt()-Mr/(4*arb.pi())
        remainder=h*h*(abs(factor)*sqrt_second+second_M/(4*arb.pi()))/8
        ans.append(vl.union(vr)+arb(0,1)*remainder)
    return (float(ans[0].lower())-2e-8,float(ans[1].upper())+2e-8,
            float((Emin/eref).sqrt().lower())-1e-9)


def coarsen(ranges,source_n,n):
    if source_n==n:
        return np.unique(np.concatenate([np.arange(start,start+length,dtype=np.int64) for start,length in ranges]))
    spacing=source_n//n
    assert n*spacing==source_n
    occupied=set();width=2*source_n
    for start,length in ranges:
        first=int(start);last=first+int(length)
        while first<last:
            row,x=divmod(first,width);stop=min(last,(row+1)*width)
            y=(stop-1)%width
            occupied.update(2*n*(row//spacing)+i for i in range(x//spacing,y//spacing+1))
            first=stop
    return np.asarray(sorted(occupied),dtype=np.int64)


def main():
    cases=json.loads(Path(sys.argv[1]).read_text());cfg=cases[sys.argv[4]]
    root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    ctx.prec=192
    get=lambda name:np.load(next(root.rglob(name)))
    st=get('frozen-full-tensor-parallel-physical-and-material-movie.npz')
    saved=get('physical-complete-angle-and-time-subdivision.npz')
    previous_correlated=bool(cfg.get('previous_correlated'))
    if previous_correlated:
        recent=get('correlated-time-focal-subdivision.npz')['remaining']
    elif cfg.get('previous_angular_refinement'):
        recent=get('exact-unresolved-spacetime-ranges-after-the-new-refinement.npz')['remaining']
    else:
        recent=saved['remaining']
    history=saved['history'];assert history[0,0]==0 and history[-1,1]==1
    assert np.array_equal(history[:-1,1],history[1:,0])
    P=st['physical'];axis=st['axes'];assert len(P) in (3,5)
    raw=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    S=mass.build_samples(axis,np.vstack((P,raw['coeff'][[0]])))
    F=np.moveaxis(S[:,:,:len(P)],2,0)
    (A0,M0),_,_=initial.price.true_moments(S[:,:,-1]);eref=M0*M0-4*arb.pi()*A0
    assert eref>0
    ep=json.loads(next(root.rglob('directed-two-ends-and-the-positive-polynomial-material-map.json')).read_text())
    rad=arb(ep['radius']);base=dy(float(bal['offset']))+dy(float(st['offset']))+M0/(4*arb.pi())
    original={tuple(z[:2]):z for z in history if z[5]>0}
    runs=defaultdict(list)
    for a,b,n,start,length in recent:runs[a,b,int(n)].append((int(start),int(length)))
    if previous_correlated:
        extended={}
        for a,b,n in runs:
            ix=int(np.searchsorted(history[:,1],a,side='right'))
            assert ix<len(history)
            row=history[ix]
            assert row[0]<=a<b<=row[1] and row[5]>0
            extended[a,b]=row
        original=extended
    assert all((a,b) in original for a,b,n in runs)
    unresolved_by_time={}
    for (a,b,nf),v in runs.items():
        n=nf if cfg.get('start_at_the_actual_retained_grid') else int(original[a,b][4]);assert (a,b) not in unresolved_by_time
        unresolved_by_time[a,b]=(n,coarsen(v,nf,n))
    assert sum(sum(length for start,length in v) for v in runs.values())==cfg['old_remaining']
    identity=np.eye(len(P))
    global_weights=([identity[0],(identity[0]+identity[1])/2+2*identity[2],identity[1]]
                    if len(P)==3 else parent.quartic_controls(*identity))
    def controls(l,h):
        return np.asarray(parent.restrict_bezier(global_weights,l,h))
    def field(t):
        m=4*t*(1-t);weights=[1-t,t,m]
        if len(P)==5:weights.extend([m*(2*t-1),m*m])
        return np.einsum('i,iabc->abc',weights,F)
    moments={}
    def ends(t):
        if t not in moments:
            (A,M),_,_=initial.price.true_moments(field(t));moments[t]=(M,M*M-4*arb.pi()*A)
        return moments[t]
    if cfg.get('probe_retained_focal_points'):
        axes_arb=[[dy(v) for v in row] for row in axis]
        candidates=[[] for _ in range(3)]
        for (l,h),(n,cells) in unresolved_by_time.items():
            t=(l+h)/2;m=4*t*(1-t);w=[1-t,t,m,m*(2*t-1),m*m] if len(P)==5 else [1-t,t,m]
            ids=cells[::max(1,int(np.ceil(len(cells)/cfg['probe_retained_focal_points'])))]
            rule=mass.WorldGrid.axes(None,2*n,False,False)
            blob=np.einsum('i,iabc->abc',w,F);nodes=full.cert.sample.sparse_grid(rule,ids,blob,n)
            Mt,Et=ends(t);scale=(eref/Et).sqrt();shift=base-scale*Mt/(4*arb.pi())
            radii=retained.ratemode(nodes,float(scale.mid()),float(shift.mid()))
            for side in range(3):
                k=np.argmin(radii[:,side]);number=int(ids[k]);theta=(number//(2*n))*np.pi/n;phi=(number%(2*n))*np.pi/n
                ray=[np.sin(theta)*np.cos(phi),np.sin(theta)*np.sin(phi),np.cos(theta)]
                candidates[side].append((float(radii[k,side]),t,ray))
        data=[];failed=False
        for side,rows in enumerate(candidates):
            used=[]
            for _,t,ray in sorted(rows,key=lambda z:z[0]):
                if any(abs(t-u)<.01 and np.dot(ray,v)>.995 for u,v in used):continue
                tt=dy(t);m=4*tt*(1-tt);w=[1-tt,tt,m,m*(2*tt-1),m*m] if len(P)==5 else [1-tt,tt,m]
                cf=[sum(x*dy(y) for x,y in zip(w,row)) for row in P.T]
                Mt,Et=ends(t);sc=(eref/Et).sqrt();shift=base-sc*Mt/(4*arb.pi())
                val=bridge.section_values(ray,cf,axes_arb,sc,shift)
                if val is None or val[side] is None:continue
                q=val[side];data.append([side,t,ray,str(q)]);used.append((t,ray))
                if side<2 and q>0 and q<arb(ep['diameter'][0]).lower()/10:failed=True
                if len(used)>=5:break
        print('ACTUAL DIRECTED RADII ON THE LAST PHYSICAL CELLS',data,'strict focal obstruction',failed,flush=True)
        (out/'true-focal-radii-on-the-retained-physical-contacts.json').write_text(json.dumps(dict(contacts=data,strict_focal_failure=failed)))
        if failed:return
    if not cfg.get('endpoint_transfer_already_enclosed'):
        for t in (0.,1.):
            M,E=ends(t);shift=base*(E/eref).sqrt()-M/(4*arb.pi())
            lo=min(0.,float(shift.lower()))-5e-8;hi=max(0.,float(shift.upper()))+5e-8
            table,bad,_=bridge.certify_region([field(t)],lo,hi,[96,192,384,768,1536],40000,{})
            print('ENDPOINT PARALLEL TRANSFER',t,lo,hi,table[-1],flush=True);assert not len(bad)
    probe=mass.WorldGrid.axes(None,192,False,False);blocks={};pieces=cfg['pieces']
    for l,h in unresolved_by_time:
        j=int(pieces*((l+h)/2))
        assert j/pieces<=l<h<=(j+1)/pieces
        if j in blocks:continue
        L=j/pieces;H=(j+1)/pieces
        if cfg.get('real_moment_grid'):
            import r940_enclose_the_real_first_variation_integrals_and_second_time_derivatives_of_the_quartic_spherical_steiner_offsets as real
            blocks[j],meta=real.real_bounds(F,L,H,cfg['real_moment_grid'])
            va,vc,vb=ends(L),ends((L+H)/2),ends(H)
            for k,slot in enumerate((2,4)):
                sec=(va[k]+vb[k]-2*vc[k])/dy((H-L)**2/4)
                assert sec.overlaps(arb(meta[slot])),('real integral and time secant',k,str(sec),meta)
        else:
            source=np.einsum('ki,iabc->kabc',controls(L,H),F)
            fn,meta=(parent.time_moments(source[0],source[-1],source[1]) if len(P)==3 else parent.quartic_moments(list(source)))
            blocks[j]=[v*pieces**2 for v in fn.second_bounds]
        print('ACTUAL TIME DERIVATIVE BOUNDS ON THE SURVIVING BLOCK',j,[str(v) for v in blocks[j]],meta,flush=True)
    offset_cache={}
    def window(l,h,old):
        key=(l,h)
        if key not in offset_cache:
            ss=blocks[int(pieces*((l+h)/2))]
            offset_cache[key]=correlated_offsets(ends,l,h,ss[0],ss[1],base,rad,eref)
        el,eh,invscale=offset_cache[key];assert invscale>0
        return max(el,old[0]),min(eh,old[1]),invscale
    remain=[];counts=[];latest={};fallback=np.array([.999,.995,.99,.975,.95,.9]);fail_small=np.zeros(len(fallback),dtype=np.int64)
    for parent_l,parent_h in sorted(unresolved_by_time):
        n,cells=unresolved_by_time[parent_l,parent_h];row=original[parent_l,parent_h]
        old=(float(row[2]),float(row[3]));l,h=parent_l,parent_h
        # The restricted Bernstein controls enclose every spatial two-jet on this interval.
        source=np.einsum('ki,iabc->kabc',controls(l,h),F)
        ms=np.max([mass.bounds(mass.grid(v,probe),96) for v in source],axis=0)+1e-7
        active=[(l,h,cells)]
        for lev in range(cfg['levels']):
            if not active:break
            nn=n if lev==0 else n*2**lev
            pool=np.unique(np.concatenate([np.unique(retained.vertices(v,nn)) for _,_,v in active]))
            rule=mass.WorldGrid.axes(None,2*nn,False,False)
            Z=np.stack([full.cert.sample.sparse_grid(rule,pool,blob,nn) for blob in F])
            next_time=[];seen=0
            def check(a,b,work,depth):
                nonlocal seen
                if not len(work):return
                seen+=len(work);lo,hi,invscale=window(a,b,old);assert lo<=hi
                W=controls(a,b);unused=[]
                for first in range(0,len(work),cfg['batch']):
                    chosen=work[first:first+cfg['batch']]
                    ids,inv=np.unique(retained.vertices(chosen,nn),return_inverse=True)
                    U=np.einsum('ti,inv->tnv',W,Z[:,np.searchsorted(pool,ids)])
                    bad,gaps=full.region(np.ascontiguousarray(U),inv.reshape(-1,4),ms,lo,hi,nn)
                    if len(bad):
                        unused.append(chosen[bad])
                        if lev+1==cfg['levels']:
                            smaller=inv.reshape(-1,4)[bad]
                            for j,ratio in enumerate(fallback):
                                # One directed 1/scale lower bound suffices on
                                # this complete time interval for both offset ends.
                                gain=float((rad*(1-dy(ratio))).lower())*invscale-2e-9
                                assert gain>0
                                again,_=full.region(np.ascontiguousarray(U),smaller,ms,lo+gain,hi-gain,nn)
                                fail_small[j]+=len(again)
                                if not len(again):break
                if not unused:return
                extra=np.concatenate(unused)
                if lev==0 and depth<cfg['time_depth']:
                    mid=(a+b)/2;check(a,mid,extra,depth+1);check(mid,b,extra,depth+1)
                elif lev+1<cfg['levels']:next_time.append((a,b,retained.children(extra,nn)))
                else:
                    for part in np.split(extra,np.flatnonzero(np.diff(extra)!=1)+1):
                        remain.append([float(a),float(b),int(nn),int(part[0]),int(len(part))])
            for a,b,work in active:check(a,b,work,0)
            counts.append([float(l),float(h),nn,seen,sum(len(v) for _,_,v in next_time)])
            active=next_time
        latest[(parent_l,parent_h)]=True
        if len(latest)==1:
            test_mid=(l+h)/2
            print('FIRST ORIGINAL AND CORRELATED PHYSICAL WINDOWS',list(old),list(window(l,h,old)),
                  'actual middle moments',[str(v) for v in ends(test_mid)],flush=True)
        if len(latest)%16==0:
            print('CORRELATED RETAINED TIME LEAVES',len(latest),len(unresolved_by_time),'remaining',sum(q[-1] for q in remain),flush=True)
            np.savez_compressed(out/'correlated-time-focal-subdivision.npz',time=np.asarray(list(latest)),remaining=remain,counts=counts)
    np.savez_compressed(out/'correlated-time-focal-subdivision.npz',time=np.asarray(list(latest)),remaining=remain,counts=counts)
    print('DIRECTED CORRELATED TUBE COMPLETION',len(latest),len(original),len(moments),sum(q[-1] for q in remain),flush=True)
    print('FULL FRACTIONS OF THE REQUESTED RADIUS AND REMAINING CELLS',fallback,fail_small,flush=True)
    (out/'complete-lower-normal-radii.json').write_text(json.dumps(dict(ratios=fallback.tolist(),unresolved=fail_small.tolist(),radius=str(rad))))
if __name__=='__main__':main()
