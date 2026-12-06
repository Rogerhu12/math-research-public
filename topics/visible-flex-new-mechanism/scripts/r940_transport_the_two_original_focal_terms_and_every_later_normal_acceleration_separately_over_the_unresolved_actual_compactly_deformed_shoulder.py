"""Propagate two factored native curvatures through the actual gauges and every successive compact ambient change."""
from fractions import Fraction as Q
import numpy as np
from flint import arb
import r940_enclose_the_remaining_live_native_spindle_cells_by_centering_the_physical_support_differences_and_preserving_the_metric_through_each_of_its_compact_rank_one_maps as live
import r940_certify_the_remaining_released_spindle_focal_determinant_by_transporting_its_two_rank_one_curvature_terms_through_the_actual_radial_maps as rank
p,transform,I,one=live.p,live.transform,live.I,live.one
phys,centered,intersection=live.phys,live.centered,live.intersection
LiveNative,Tensor,take,insert,whole=live.LiveNative,live.Tensor,phys.take,phys.insert,live.whole


def compact_rank_one(state,gram,multiplier,center,axis,tangent,radius,co):
    idx=np.flatnonzero(~phys.compact_support_witness(state[0],center,radius))
    if not len(idx):
        return state,gram,multiplier,0
    X,P,N,II=phys.take(state,idx)
    base=[v[idx] for v in gram]
    d=X-I(center);e=I(axis);v=I(tangent);r2=I(radius).sq();co=I(co)
    q=one-transform.dot(d,d)/r2
    q=I(np.maximum(0,q.l),np.minimum(1,np.maximum(0,q.h)))
    q3=q.sq()*q;q4=q.sq().sq();q5=q4*q
    t=transform.dot(d,v);A=q5*t;B=5*t.sq()*q4/r2
    f=t.sq()*q5/2;g=A[:,None]*v-B[:,None]*d
    def grad_dot(w):
        return intersection(transform.dot(g,w),A*transform.dot(v,w)-B*transform.dot(d,w))
    den=one+co*grad_dot(e)
    if np.any(den.l<=0):
        raise ArithmeticError("A local ambient line speed was not enclosed positively")
    alpha=co*transform.dot(N,e)/den
    normal=N-alpha[:,None]*g
    g2=transform.dot(g,g)
    e2=e[0].sq()+e[1].sq()+e[2].sq()
    exact_norm2=one-2*alpha*grad_dot(N)+alpha.sq()*g2
    direct_norm2=sum((normal[:,j].sq() for j in range(3)),I(0))
    norm2=intersection(exact_norm2,direct_norm2)
    dmax=one+I(float(co.absup()))*transform.magnitude(g)*e2.sqrt()
    length=I(np.maximum(norm2.l,(one/dmax.sq()).l),norm2.h).sqrt()
    dp=[transform.dot(d,w) for w in P];vp=[transform.dot(v,w) for w in P]
    gp=[grad_dot(w) for w in P];ep=[transform.dot(w,e) for w in P]
    T=[w+(co*der)[:,None]*e for w,der in zip(P,gp)]
    size_v=v[0].sq()+v[1].sq()+v[2].sq()
    lo=HESSIAN_LO*size_v
    hi=size_v
    mean=(lo+hi)/2
    half=(hi-lo)/2
    new_gram=[];new_second=[]
    for slot,(i,j) in enumerate(((0,0),(0,1),(1,1))):
        hess=q5*vp[i]*vp[j]-10*t*q4*(vp[i]*dp[j]+vp[j]*dp[i])/r2
        hess+=t.sq()*(40*q3*dp[i]*dp[j]/r2.sq()-5*q4*base[slot]/r2)
        # Restrict the exact simple Hessian to the actual old tangent frame.
        if i==j:
            allowed=I((lo*base[slot]).l,(hi*base[slot]).h)
        else:
            size=base[0]*base[2]
            size=I(np.maximum(0,size.l),size.h).sqrt()
            radius=half*size
            allowed=I((mean*base[slot]-radius).l,(mean*base[slot]+radius).h)
        hess=intersection(hess,allowed)
        new_second.append((II[slot]-alpha*hess)/length)
        gi=intersection(transform.dot(T[i],T[j]),base[slot]+co*(gp[i]*ep[j]+gp[j]*ep[i])+co.sq()*e2*gp[i]*gp[j])
        low,high=gram[slot].l.copy(),gram[slot].h.copy()
        low[idx],high[idx]=gi.l,gi.h
        new_gram.append(I(low,high))
    changed=X+(co*f)[:,None]*e,T,normal/length[:,None],new_second
    ratio=multiplier[idx]/length
    low,high=multiplier.l.copy(),multiplier.h.copy()
    low[idx],high[idx]=ratio.l,ratio.h
    return phys.insert(state,idx,changed),new_gram,I(low,high),len(idx)


def main(cfg,src,out):
    global HESSIAN_LO
    import json,time
    from flint import ctx
    import r939_enclose_the_full_spindle_support_polygon_and_the_signed_radial_curvature_pencils_on_the_remaining_initial_geometry as sharp
    ctx.prec=120;start=time.perf_counter();op=cfg['support_belt']
    u=(4-arb(5).sqrt())/11
    amin=(1-u)**3*(1-27*u+66*u*u)
    HESSIAN_LO=p.arf(amin)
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
    table.first=first;table.signed=[]
    with np.load(src/'five-directed-native-minus-frozen-angular-cells-and-first-radial-seam.npz') as d:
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
    prior=json.loads((src/"centered-live-previous-summary.json").read_text())
    archive=json.loads((src/"centered-live-rank-one-focal-cells.json").read_text())
    if list(map(Q,prior["height_domain"]))!=[lower,upper] or prior["remaining"]!=380918:
        raise ArithmeticError("The previous live-shoulder certificate changed")
    ka,kz=op["live_angle_parts"],op["live_height_parts"]
    n=prior["sectors"]*ka
    rows=[]
    for row in archive:
        a,b=map(Q,row["z"]);old=np.asarray(row["failed"],dtype=int)
        if not len(old):
            rows.append((a,b,old));continue
        if np.any(old<0) or np.any(old>=prior["sectors"]) or len(np.unique(old))!=len(old):
            raise ValueError("Invalid parent angular chamber")
        ids=(old[:,None]*ka+np.arange(ka)).ravel()
        rows.extend((a+(b-a)*k/kz,a+(b-a)*(k+1)/kz,ids) for k in range(kz))
    if rows[0][0]!=lower or rows[-1][1]!=upper or any(x[1]!=y[0] for x,y in zip(rows,rows[1:])):
        raise ArithmeticError("Incomplete source height partition")
    all_tr=p.trigonometry(n);ang=[arb.pi()*(2*i+1)/n for i in range(n)]
    mids={m:(p.join([p.arf((m*a).cos()) for a in ang]),p.join([p.arf((m*a).sin()) for a in ang])) for m in all_tr}
    du=p.arf(arb.pi()/n);du=I(-du.h,du.h)
    rrays=sharp.ray_grid(op["support_normals"]);rex=p.angular_corrections(rrays);cosine=p.arf((arb.pi()/op["support_normals"]).cos())
    r=I(356055)/I(1000000)
    result=[];strips=[];remaining=0;patches_hit=0;rhov=np.inf;cost=0;wrong=np.zeros(5,dtype=int);failure_counts=np.zeros(5,dtype=int);witness=[];failed_by_class={}
    def add_strip(l,u):
        if strips and strips[-1][1]==str(l):strips[-1][1]=str(u)
        else:strips.append([str(l),str(u)])
    for step,(l,u,ids) in enumerate(rows):
        if not len(ids):
            add_strip(l,u);result.append(dict(z=[str(l),str(u)],failed=[],inherited=True));continue
        tr={m:(x[ids],y[ids]) for m,(x,y) in all_tr.items()}
        mid={m:(x[ids],y[ids]) for m,(x,y) in mids.items()}
        ex=p.angular_corrections(tr);cost+=len(ids);z=p.bound(l,u);W=[v.span(l,u) for v in w]
        H,M=whole(l,u,fr,terms,W,tr,mid,ex,arms,release,end,clocks,table,lo,(first,blend,mer,table,seam),du)
        rhov=min(rhov,H[5].l.min())
        if min(H[0].l.min(),H[5].l.min())<=0:
            bad=ids;mins=None;hits=0
        else:
            hr=phys.lower_field_terms(z,M,fr,terms,W,rrays,rex,arms,release,end,clocks,table,l,u,lo)[0]
            polygon=(I(float(hr.h.max()))/cosine).sq()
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
            margins=rank.determinant_margins(state,gram,factor,H,r,theta)
            failure_counts+=np.array([(v.l<=0).sum() for v in margins])
            for gate,vv in enumerate(margins):
                for touched,kind in ((any_local,"compact"),(~any_local,"base")):
                    key=f"{kind}-{gate}"
                    failed_by_class[key]=failed_by_class.get(key,0)+int(np.count_nonzero(touched & (vv.l<=0)))
            wrong+=np.array([(v.h<0).sum() for v in margins])
            for k,mm in enumerate(margins):
                for ii in np.argsort(mm.h)[:2]:
                    witness.append(dict(z=[str(l),str(u)],sector=int(ids[ii]),pencil=k,lower=float(mm.l[ii]),upper=float(mm.h[ii])))
            if len(witness)>1000:witness=[v for k in range(5) for v in sorted((a for a in witness if a['pencil']==k),key=lambda a:a['upper'])[:24]]
            bad=ids[~np.logical_and.reduce([v.l>0 for v in margins])];mins=[float(d.l.min()) for d in margins]
        result.append(dict(z=[str(l),str(u)],failed=bad.tolist(),margins=mins,patch_applications=hits))
        remaining+=len(bad);patches_hit+=hits
        if not len(bad):add_strip(l,u)
        if step%48==0:(out/'rank-two-live-remaining-cells.json').write_text(json.dumps(result))
    (out/'rank-two-live-remaining-cells.json').write_text(json.dumps(result,allow_nan=False))
    report=dict(seconds=time.perf_counter()-start,height_domain=[str(lower),str(upper)],sectors=n,actual_arms=len(arms),
        radial_bands=len(rows),minimum_rho=float(rhov),patch_applications=patches_hit,boxes=cost, inherited=(prior['passed']+prior['inherited'])*ka*kz,
        strictly_wrong=wrong.tolist(),failed_by_pencil=failure_counts.tolist(),failed_by_class=failed_by_class,passed=cost-remaining,remaining=remaining,complete_circle_strips=strips)
    witness=[v for k in range(5) for v in sorted((a for a in witness if a['pencil']==k),key=lambda a:a['upper'])[:24]]
    (out/'rank-two-live-refinement-addresses.json').write_text(json.dumps(witness,allow_nan=False))
    if cost!=prior['remaining']*ka*kz:raise ValueError('Selected chamber count changed')
    (out/'summary.json').write_text(json.dumps(report,allow_nan=False));print('REGISTERED_RANK_TWO_LIVE',json.dumps(report),flush=True)

if __name__=='__main__':
    import sys,json
    from pathlib import Path
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
