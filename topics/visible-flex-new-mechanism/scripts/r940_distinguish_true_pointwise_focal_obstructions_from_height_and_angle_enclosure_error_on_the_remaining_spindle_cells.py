"""Resolve why the last signed initial focal cells remain uncertain and test real paired subdivisions or point exclusions."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys,time
import numpy as np
from flint import arb
import r940_enclose_the_last_positive_focal_determinant_using_one_common_direction_for_every_live_native_and_stopped_shoulder_component as joint

core=joint.q
p,phys,one,I=core.p,core.phys,core.one,core.I
transform,centered,previous,rank=core.transform,core.centered,core.previous,core.rank
Tensor,take,insert,compact_rank_one=core.Tensor,core.take,core.insert,core.compact_rank_one
TwoEndedSigned,LiveNative=core.TwoEndedSigned,joint.prior.DirectionalNative


def two_sided(state,gram,alpha,H,r,theta):
    old=joint.original_margins(state,gram,alpha,H,r,theta)
    E,F,G=[v+r*s for v,s in zip(gram,state[3])]
    t=r*alpha;a=(one+H[1].sq()).sqrt();rho=H[5]
    ids=np.flatnonzero((old[3].l<=0)&(E.l>0)&(t.l>0))
    if not len(ids):return old
    es,fs,gs,ts,aa,rr,bb,kk=[x[ids] for x in (E,F,G,t,a,rho,H[4],H[2])]
    shift=aa*fs/es;den=rr+ts/(es*aa)
    y=I((bb.mid()+shift.mid())/den.mid())
    bound=joint.full_projection(joint.ctx,y,ids)
    bound=joint.intersection(bound,-kk+2*y*bb-y.sq()*rr)
    left=(gs-fs.sq()/es)*aa*aa.sq()/ts+bound+2*y*shift-y.sq()*ts/(es*aa)
    left+=(bb+shift-y*den).sq()/den
    det=(es+ts/(aa*rr))*(ts/(aa*aa.sq()))*left
    L=old[3].l.copy()
    L[ids]=np.maximum(L[ids],det.l)
    U=old[3].h.copy()
    U[ids]=np.minimum(U[ids],det.h)
    if np.any(L>U):raise ArithmeticError("Disjoint true focal determinant enclosures")
    old[3]=I(L,U)
    return old


def angular(ids,n,point):
    lo=[2*arb.pi()*int(i)/n for i in ids]
    hi=[2*arb.pi()*(int(i)+1)/n for i in ids]
    center=[arb.pi()*(2*int(i)+1)/n for i in ids]
    def bounds(xx):
        return {m:(p.join([p.arf((x*m).cos()) for x in xx]),p.join([p.arf((x*m).sin()) for x in xx])) for m in (0,1,2,4,6,8,10,12)}
    mid=bounds(center);tr=mid if point else bounds([x.union(y) for x,y in zip(lo,hi)])
    half=p.arf(arb.pi()/n)
    return tr,mid,I(0) if point else I(-half.h,half.h)


def main(cfg,src,out,continuation=None):
    joint.counts.update(original_remaining_rechecked=0,new_strict_determinants=0,narrower_determinants=0)
    phys.lower_field_terms=joint.prior.lower_field_terms;core.signed.live.components=joint.prior.components
    import json,time
    from flint import ctx
    import r939_enclose_the_full_spindle_support_polygon_and_the_signed_radial_curvature_pencils_on_the_remaining_initial_geometry as sharp
    ctx.prec=120;start=time.perf_counter();op=cfg['support_belt']
    u=(4-arb(5).sqrt())/11
    amin=(1-u)**3*(1-27*u+66*u*u)
    previous.HESSIAN_LO=p.arf(amin)
    if not amin > -arb(966351)/1000000:
        raise ArithmeticError("The attained global Hessian minimum enclosure failed")
    meta=json.loads((src/op['metadata']).read_text());lo,hi=p.q(meta['domain_lo']),p.q(meta['domain_hi'])
    doc=json.loads((src/'rational-shared-hermite-spindle-input.json').read_text())
    mer=[p.Table.hermite(m) for m in doc['meridians']]
    fr=[centered.TightFrozen(doc[f'angular_{j}'][0],op['frozen_subdivision']) for j in (0,1)]
    stop=p.q(meta['normalized_d']);fade=p.q(meta['normalized_fade'])
    rel=meta['released_options'];release=p.q(rel['release']);end=p.q(rel['end'])
    clocks=[(stop,fade)]+[(p.q(d),p.q(f)) for d,f in rel['clocks']]
    lower=lo;upper=lo+max(2*d+f for d,f in clocks);table=LiveNative(src)
    first=mer[0].knots[0];last=mer[0].knots[-1];blend=p.q(.0002)
    if table.na!=3072 or len(table.z)!=361:raise ArithmeticError("The contracted physical inverse atlas is not active")
    table.first=first;table.signed=[]
    with np.load(src/'five-signed-angular-curvature-forcings-and-true-station-node-errors.npz') as d:
        for i in range(5):
            pref=f'curve_{i}_';axes=[I(a,b) for a,b in zip(d[pref+'axis_h_lo'],d[pref+'axis_h_hi'])]
            table.signed.append(dict(axes=axes,h=I(d[pref+'cell_h_abs'].max()),p=I(d[pref+'cell_phi_abs'].max()),vn=I(max(abs(d[pref+'h_lo']).max(),abs(d[pref+'h_hi']).max())),pn=I(max(abs(d[pref+'p_lo']).max(),abs(d[pref+'p_hi']).max())),forcing=I(d[pref+'cell_curvature_error_abs'].max())))
        seam=[[I(a,b) for a,b in d[f'radial_axis_{i}_discrepancy']] for i in (0,1)]
    if mer[1].knots[0]!=first or first+blend>table.z[-1] or upper>=last:raise ValueError('The two true mirror cut spans or their certified donor coverage changed')
    if table.z[0]!=lo or table.z[-1]<lo+max(Q(3,2)*d for d,f in clocks):raise ValueError("Native atlas does not cover all five true stations")
    if not lower<upper<hi-2*stop-fade:raise ValueError(('Invalid actual certified-height window',str(lower)))
    with np.load(src/op['metadata'].replace('.json','.npz')) as a:
        terms=p.profiles(a,meta);w=p.controls(a,lo,hi);arms=[p.bound(p.q(v)) for v in a['release_weights']]
        for i,clock in enumerate(clocks[1:]):
            pref=f'released_arm_{i}_';grid=[p.q(x) for x in a[pref+'poly_grid']]
            nodes=[[p.q(v) for v in row] for row in a[pref+'poly_nodes']]
            fr.append(centered.TightFrozen(dict(knots=grid,jets=nodes+[nodes[0]]),op['frozen_subdivision']))
    sources=[doc['angular_0'][0]]
    with np.load(src/op['metadata'].replace('.json','.npz')) as a:
        for i in range(4):
            key=f'released_arm_{i}_';grid=[p.q(x) for x in a[key+'poly_grid']]
            nodes=[[p.q(v) for v in row] for row in a[key+'poly_nodes']]
            sources.append(dict(knots=grid,jets=nodes+[nodes[0]]))
    with np.load(src/'five-signed-angular-curvature-forcings-and-true-station-node-errors.npz') as a:
        for i,(frozen,source) in enumerate(zip([fr[0],*fr[2:]],sources)):
            table.signed[i]['signed']=TwoEndedSigned(a,i,frozen,source)
    if len(arms)!=4 or len(fr)!=6:raise ValueError('Four actual released profiles are required')
    for i,frozen in enumerate([fr[0],*fr[2:]]):
        # Every angle is at most half of one original angular cell from a certified node.
        d=table.signed[i];half=p.arf(arb.pi())*I(p.UP(frozen.maxspan))*I(op['frozen_subdivision'])
        v=d['vn']+half*d['pn']+half.sq()*d['forcing']/2
        deriv=half*d['vn']+d['pn']+half*d['forcing']
        d['h']=I(min(float(v.h),float(d['h'].h)));d['p']=I(min(float(deriv.h),float(d['p'].h)))
    with np.load(src/'inner-physical-flow-0-quadratic.npz') as a:theta=a['theta']
    with np.load(src/'bounded-reference-endpoint-0.npz') as a:
        knots=a['knots'];n=int(a['angular']);rad_min=float(a['radial'][1])
        control=np.zeros((len(knots)-6,n,3));control[3:-3]=a['coeff'].reshape(-1,n,3)
        tensor=Tensor(knots,control,op['angular_basis_subdivision']);budget=I(float(a['initial_radius']));width=I(float(a['initial_cut_width']))
    patches=[]
    for it in range(4):
        with np.load(src/f'accepted-initial-physical-focal-release-{it}.npz') as a:
            for C,E,V,R,co in zip(a['centers'],a['normals'],a['tangents'],a['radii'],a['coeff']):
                if co:patches.append((C,E,V,R,co))
    if len(patches)!=186:raise ValueError('Unexpected first four compact layers')

    old=json.loads((src/'signed-donor-parent-summary.json').read_text())
    archive=json.loads((src/'incoming-five-signed-curves-remaining-live-cells.json').read_text())
    limiting=json.loads((src/'common-direction-limiting-cells.json').read_text())
    if old['remaining']!=op['expected_remaining'] or sum(len(v['failed']) for v in archive)!=old['remaining']:
        raise ArithmeticError("The new sparse diagnostic uses exactly the last retained residual table")
    n=old['sectors'];goal=I(356055)/I(1000000);necessary=I(3558)/I(10000)
    rrays=sharp.ray_grid(op['support_normals']);rex=p.angular_corrections(rrays);cosine=p.arf((arb.pi()/op['support_normals']).cos())
    def test(l,u,ids,n,point):
        tr,mid,du=angular(ids,n,point);ex=p.angular_corrections(tr);z=p.bound(l,u);W=[v.span(l,u) for v in w]
        H,M=joint.capture(l,u,fr,terms,W,tr,mid,ex,arms,release,end,clocks,table,lo,(first,blend,mer,table,seam),du)
        if min(H[0].l.min(),H[5].l.min())<=0:raise ArithmeticError("Positive horizontal support or curvature radius was lost")
        simple=H[0].sq()+H[3].sq()
        gauge_test=((one-I(op['width']))/(one+I(op['width']))).sq()*(I(op['budget']).sq()-z.sq())-simple
        if np.any(gauge_test.l<=0):
            hr=phys.lower_field_terms(z,M,fr,terms,W,rrays,rex,arms,release,end,clocks,table,l,u,lo)[0]
            polygon=(I(float(hr.h.max()))/cosine).sq()
        else:polygon=I(float(simple.h.max()))
        r=goal
        state=transform.start_state(z,H,*tr[1])
        zero=I(np.zeros(len(ids)));factor=I(np.ones(len(ids)))
        state=(*state[:3],[zero,zero,zero])
        rr=H[0].sq()+H[3].sq();rr=I(rr.l,np.minimum(rr.h,polygon.h))
        if np.any(rr.l>rr.h):raise ArithmeticError('The full-circle convex support polygon and section radius disagree')
        gauge=((one-I(op['width']))/(one+I(op['width']))).sq()*(I(op['budget']).sq()-z.sq())-rr
        active=np.flatnonzero(gauge.l<=0);gram=[I(np.ones(len(ids))),I(np.zeros(len(ids))),I(np.ones(len(ids)))]
        h,pz,_,hp,_,_=H;a0=(one+pz.sq()).sqrt()
        R2=rr+z.sq();dots=[hp,(h*pz+z)/a0,(h-z*pz)/a0]
        if len(active):
            st,gamma=rank.horizontal(take(state,active),I(op['budget']),I(op['width']));state=insert(state,active,st)
            def put(x,y):
                a=x.l.copy();b=x.h.copy();a[active]=y.l;b[active]=y.h;return I(a,b)
            factor=put(factor,gamma)
            y,T,N,_=st
            R2=put(R2,sum((y[:,i].sq() for i in range(3)),I(0)))
            dots=[put(v,transform.dot(t,y)) for v,t in zip(dots,[*T,N])]
            gram=[put(v,transform.dot(T[i],T[j])) for v,(i,j) in zip(gram,((0,0),(0,1),(1,1)))]
        if tensor.lo<u and l<tensor.hi:
            if not tensor.lo<=l<=u<=tensor.hi:raise ArithmeticError('Ambient cutoff seam was not split')
            X=state[0];actual_horizontal=(X[:,0].sq()+X[:,1].sq()).sqrt()
            if np.any(actual_horizontal.l<=rad_min):raise ArithmeticError('The physical bearing meets the radial cutoff')
            C=tensor.read(X,l,u);state,gram,R2,dots,gamma=rank.bounded_displacement(state,C,budget,width,gram,R2,dots)
            factor=factor*gamma
        state,gram,gamma=rank.radial_frame(state,I(op['radial_identity']),I(op['radial_width']),I(op['outer_slope']),gram=gram,square=R2,dots=dots)
        factor=factor*gamma
        any_local=np.zeros(len(ids),dtype=bool)
        hits=0
        for C,e,v,rad,co in patches:
            if state[0].l[:,2].min()>p.UP(C[2]+rad) or state[0].h[:,2].max()<p.DOWN(C[2]-rad):continue
            any_local|=~phys.compact_support_witness(state[0],C,rad)
            state,gram,factor,q=compact_rank_one(state,gram,factor,C,e,v,rad,co);hits+=q

        robust=two_sided(state,gram,factor,H,r,theta)[3]
        small=two_sided(state,gram,factor,H,necessary,theta)[3] if np.any(robust.h<0) else None
        neg=np.zeros(len(ids),bool) if small is None else small.h<0
        if continuation is not None:return dict(low=robust.l,high=robust.h,excluded_at_required=neg)
        raw=joint.original_margins(state,gram,factor,H,r,theta)[3]
        return dict(low=robust.l,high=robust.h,excluded_at_required=neg,raw=raw.l,
                widths=np.stack([(a.h-a.l) for a in H],axis=1),compact=any_local)
    if continuation is not None:return continuation(cfg,src,out,test,n,archive)
    rows=[i for i,a in enumerate(archive) if len(a['failed'])]
    extrema={}
    lookup={tuple(a['z']):i for i,a in enumerate(archive)}
    for v in limiting:
        if v['pencil']!=3 or tuple(v['z']) not in lookup:continue
        i=lookup[tuple(v['z'])];k=v['sector']
        if k in archive[i]['failed']:extrema.setdefault(i,set()).add(k)
    profile=cfg['diagnostic'];nr=profile['spread_bands'];na=profile['angles_per_band']
    extra=np.argsort([-len(archive[i]['failed']) for i in rows])[:8]
    chosen=set(rows[i] for i in np.unique(np.r_[np.linspace(0,len(rows)-1,min(nr,len(rows)),dtype=int),extra]));chosen.update(extrema)
    data=[];complete=0;wrong=0;actual=0;counts={}
    rest=[dict(row) for row in archive]
    for i in sorted(chosen):
        source=archive[i];l,u=map(Q,source['z']);midz=(l+u)/2;orig=np.asarray(source['failed'],int)
        ids=np.unique(np.r_[orig[np.unique(np.linspace(0,len(orig)-1,min(na,len(orig)),dtype=int))],np.asarray(sorted(extrema.get(i,[])),dtype=int)]).astype(int)
        full=test(l,u,ids,n,False);zonly=test(midz,midz,ids,n,False);aonly=test(l,u,ids,n,True);center=test(midz,midz,ids,n,True)
        child_ids=np.stack((2*ids,2*ids+1),axis=1).ravel()
        children=[test(left,right,child_ids,2*n,False) for left,right in ((l,midz),(midz,u))]
        child_lo=np.stack([q['low'].reshape(-1,2).min(axis=1) for q in children]).min(axis=0)
        proved=(full['low']>0)|(child_lo>0)
        rest[i]['failed']=np.setdiff1d(orig,ids[proved]).tolist()
        complete+=int(np.count_nonzero(proved));actual+=len(ids);wrong+=int(np.count_nonzero(center['excluded_at_required']))
        for k,res in (('whole',full),('fix_height',zonly),('fix_angle',aonly),('exact_center',center)):
            counts[k]=counts.get(k,0)+int(np.count_nonzero(res['low']>0))
        for k,j in enumerate(ids):
            data.append(dict(row=i,sector=int(j),z=source['z'],compact=bool(full['compact'][k]),full=[float(full['low'][k]),float(full['high'][k])],
                fix_height=float(zonly['low'][k]),fix_angle=float(aonly['low'][k]),center=[float(center['low'][k]),float(center['high'][k])],
                true_point_excludes_necessary=bool(center['excluded_at_required'][k]),all_four_lower=float(child_lo[k]),
                whole_support_width=full['widths'][k].tolist(),point_support_width=center['widths'][k].tolist()))
        if len(data)%128<2*na:
            print('REGISTERED_DIRECTIONAL_FOCAL_DIAGNOSTIC_BATCH',i,len(data),complete,counts,flush=True)
    remaining=sum(len(d['failed']) for d in rest)
    if remaining+complete!=old['remaining']:raise ArithmeticError("Residual partition failed")
    report=dict(seconds=time.perf_counter()-start,original=old['remaining'],sampled_parents=actual,full_four_children_passed=complete,
                location_checks=counts,proved_wrong_at_or_below_necessary_radius=wrong,remaining=remaining,
                worst_exact_center=min(data,key=lambda q:q['center'][1]),smallest_closed_child=min(data,key=lambda q:q['all_four_lower']))
    (out/'signed-focal-representative-centers-and-directional-subcells.json').write_text(json.dumps(data,allow_nan=False))
    (out/'residual-after-proved-anisotropic-focal-rectangles.json').write_text(json.dumps(rest,allow_nan=False))
    (out/'summary.json').write_text(json.dumps(report,allow_nan=False))
    print('REGISTERED_RESIDUAL_FOCAL_DIRECTIONAL_CELLS',json.dumps(report,allow_nan=False),flush=True)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
