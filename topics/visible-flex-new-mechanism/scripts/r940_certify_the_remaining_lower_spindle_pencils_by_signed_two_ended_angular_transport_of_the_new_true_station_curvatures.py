"""Evaluate the actual unresolved lower geometry with a contracted native inverse and factored signed determinants."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys
import numpy as np
from flint import arb
import r940_bound_all_six_live_support_differences_through_each_shoulder_fade_with_signed_angular_forcing_and_two_homogeneous_hessians as signed
import r940_certify_the_last_spindle_belt_cells_by_completing_the_square_in_the_horizontal_curvature_direction as schur
p,transform,I,one=signed.p,signed.transform,signed.I,signed.one
phys,centered,intersection=signed.phys,signed.centered,signed.intersection
rank,previous=signed.rank,signed.previous
LiveNative,Tensor,take,insert,whole=signed.LiveNative,signed.Tensor,signed.take,signed.insert,signed.whole
compact_rank_one,SignedDiscrepancy=signed.compact_rank_one,signed.SignedDiscrepancy

class TwoEndedSigned(signed.SignedDiscrepancy):
    """Transport signed discrepancy from both exact station directions across every query arc."""
    def __init__(self,raw,i,frozen,cells):
        super().__init__(raw,i,frozen,cells)
        pref=f'curve_{i}_'
        self.values[2]=I(raw[pref+'signed_forcing_lo'],raw[pref+'signed_forcing_hi'])
        ids=np.roll(np.arange(self.size),-1)
        h0,p0=self.anchor
        h1,p1=h0[ids],p0[ids]
        cd=self.cos*self.cos[ids]+self.sin*self.sin[ids]
        sd=self.cos*self.sin[ids]-self.sin*self.cos[ids]
        if np.any(cd.l<=0) or np.any(sd.l<=0):raise ArithmeticError("An entire support cell is no longer an acute positive arc")
        cd=I(cd.l,np.ones(self.size));sd=I(np.zeros(self.size),sd.h)
        dc=sd.sq()/(one+cd);cd=intersection(cd,one-dc)
        rho=self.values[2]
        self.values[0]=intersection(self.values[0],intersection(h0*cd+p0*sd+rho*dc,h1*cd-p1*sd+rho*dc))
        self.values[1]=intersection(self.values[1],intersection(-h0*sd+p0*cd+rho*sd,h1*sd+p1*cd-rho*sd))

    def read(self,x,y):
        mid=np.arctan2(y.mid(),x.mid())/(2*np.pi)
        rr=np.stack([np.arctan2(Y,X)/(2*np.pi) for X in (x.l,x.h) for Y in (y.l,y.h)])
        unwrapped=mid+(rr-mid+.5)%1-.5
        def idx(v):
            n=np.floor(v);return n.astype(int)*self.size+np.searchsorted(self.approx,v-n,side='right')-1
        lo=idx(unwrapped.min(axis=0));hi=idx(unwrapped.max(axis=0))
        for _ in range(6):
            left=lo%self.size;right=(hi+1)%self.size
            a=self.cos[left]*y-self.sin[left]*x;b=x*self.sin[right]-y*self.cos[right]
            # Arc length is also checked with outward rational endpoint trigonometry: the cross of its two ends must be positive.
            narrow=self.cos[left]*self.sin[right]-self.sin[left]*self.cos[right]
            too=(hi-lo+1)>self.size//3
            if np.any(too):raise ArithmeticError('Candidate support cone crosses a half circle')
            badlo=a.l<0;badhi=b.l<0
            if np.all(~badlo&~badhi&(narrow.l>0)):break
            lo-=badlo|(narrow.l<=0);hi+=badhi|(narrow.l<=0)
        else:raise ArithmeticError('The proposed exact angular enclosure was not verified')
        ids=np.minimum(lo[:,None]+np.arange(int((hi-lo).max())+1),hi[:,None])%self.size
        h,b,rho=[I(f.l[ids].min(axis=1),f.h[ids].max(axis=1)) for f in self.values]
        base=lo%self.size;cn=self.cos[base];sn=self.sin[base]
        norm=(x.sq()+y.sq()).sqrt();sd=(cn*y-sn*x)/norm;cd=(cn*x+sn*y)/norm
        if np.any(cd.l<=0):return [h,b,rho]
        dcos=sd.sq()/(one+cd);cd=intersection(cd,one-dcos)
        h0,b0=[v[base] for v in self.anchor]
        # Variation of constants for h''+h=rho on the entire bracket from its left edge.
        h=intersection(h,h0*cd+b0*sd+rho*dcos)
        b=intersection(b,-h0*sd+b0*cd+rho*sd)
        right=(hi+1)%self.size;cn=self.cos[right];sn=self.sin[right]
        zr=(sn*x-cn*y)/norm;cr=(cn*x+sn*y)/norm
        if np.any(cr.l<=0):return [h,b,rho]
        dr=zr.sq()/(one+cr);cr=intersection(cr,one-dr);h1,b1=[v[right] for v in self.anchor]
        return [intersection(h,h1*cr-b1*zr+rho*dr),intersection(b,h1*zr+b1*cr-rho*zr),rho]


def main(cfg,src,out):
    global HESSIAN_LO
    import json,time
    from flint import ctx
    import r939_enclose_the_full_spindle_support_polygon_and_the_signed_radial_curvature_pencils_on_the_remaining_initial_geometry as sharp
    ctx.prec=120;start=time.perf_counter();op=cfg['support_belt']
    u=(4-arb(5).sqrt())/11
    amin=(1-u)**3*(1-27*u+66*u*u)
    HESSIAN_LO=p.arf(amin)
    previous.HESSIAN_LO=HESSIAN_LO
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
    prior=json.loads((src/"signed-donor-parent-summary.json").read_text())
    archive=json.loads((src/"incoming-five-signed-curves-remaining-live-cells.json").read_text())
    if list(map(Q,prior["height_domain"]))!=[lower,upper] or prior["remaining"]!=op["expected_remaining"]:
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
    deferred=0;result=[];strips=[];remaining=0;patches_hit=0;rhov=np.inf;cost=0;wrong=np.zeros(5,dtype=int);failure_counts=np.zeros(5,dtype=int);witness=[];failed_by_class={}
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
        if step%48==0:(out/'two-ended-forcing-remaining-focal-cells.json').write_text(json.dumps(result))
    (out/'two-ended-forcing-remaining-focal-cells.json').write_text(json.dumps(result,allow_nan=False))
    report=dict(seconds=time.perf_counter()-start,height_domain=[str(lower),str(upper)],sectors=n,actual_arms=len(arms),
        radial_bands=len(rows),minimum_rho=float(rhov),patch_applications=patches_hit,boxes=cost,deferred_nonfading=deferred, inherited=(prior['passed']+prior['inherited'])*ka*kz,
        strictly_wrong=wrong.tolist(),failed_by_pencil=failure_counts.tolist(),failed_by_class=failed_by_class,passed=cost+deferred-remaining,remaining=remaining,complete_circle_strips=strips)
    witness=[v for k in range(5) for v in sorted((a for a in witness if a['pencil']==k),key=lambda a:a['upper'])[:24]]
    (out/'two-ended-forcing-limiting-focal-cells.json').write_text(json.dumps(witness,allow_nan=False))
    if cost+deferred!=prior['remaining']*ka*kz:raise ValueError('Selected chamber count changed')
    (out/'summary.json').write_text(json.dumps(report,allow_nan=False));print('REGISTERED_TWO_ENDED_NATIVE_FOCAL',json.dumps(report),flush=True)

if __name__=='__main__':
    import sys,json
    from pathlib import Path
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
