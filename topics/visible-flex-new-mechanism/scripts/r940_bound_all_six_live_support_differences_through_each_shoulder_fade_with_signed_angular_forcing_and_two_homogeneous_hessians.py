"""Keep each stopped donor's signed angular discrepancy and propagate it through both normalized support Hessians."""
from fractions import Fraction as Q
from pathlib import Path
import json
import numpy as np
from flint import arb
import r940_transport_the_two_original_focal_terms_and_every_later_normal_acceleration_separately_over_the_unresolved_actual_compactly_deformed_shoulder as previous
p,transform,I,one=previous.p,previous.transform,previous.I,previous.one
phys,centered,intersection=previous.phys,previous.centered,previous.intersection
live,rank=previous.live,previous.rank
LiveNative,Tensor,take,insert,whole=previous.LiveNative,previous.Tensor,previous.take,previous.insert,previous.whole
compact_rank_one=previous.compact_rank_one
original_error=phys.centered_stop_error

def inner(x,y):
    return x[0]*y[0]+x[1]*y[1]

def cross(x,y):
    return x[0]*y[1]-x[1]*y[0]

def mul(x,y):
    return [v*w for v,w in zip(x,y)]

def length(x):
    return (x[0].sq()+x[1].sq()).sqrt()

def hull(x,y):
    return I(np.minimum(x.l,y.l),np.maximum(x.h,y.h))

class SignedDiscrepancy:
    read=centered.TightFrozen.read
    def __init__(self,raw,i,frozen,cells):
        key=f'curve_{i}_'
        self.size=len(raw[key+'h_lo'])
        div=frozen.size//self.size
        if self.size*div!=frozen.size:
            raise ValueError("A signed correction uses a different periodic knot vector")
        self.cos=frozen.cos[::div];self.sin=frozen.sin[::div];self.approx=frozen.approx[::div]
        self.anchor=[I(raw[key+d+'_lo'],raw[key+d+'_hi']) for d in ('h','p')]
        self.values=[I(-raw[key+n],raw[key+n]) for n in ('cell_h_abs','cell_phi_abs','cell_curvature_error_abs')]
        tab=p.Table.hermite(cells);factor=p.arf(p.aq(tab.knots[-1])/(2*arb.pi()))
        largest=0.
        for v,le,ri in zip(tab.polys,tab.knots,tab.knots[1:]):
            dv=p.coeff.cert.derivative(v,ri-le)
            third=p.coeff.cert.derivative(p.coeff.cert.derivative(dv,ri-le),ri-le)
            rise=p.coeff.cert.elevate(third,4)
            h=p.join([factor*p.bound(a)+factor*factor.sq()*p.bound(b) for a,b in zip(dv,rise)])
            largest=max(largest,float(h.absup().max()))
        self.lipschitz=I(largest)

def signed_error(D,curve,frame,tr,F,V):
    limits=original_error(D,curve,frame,tr,F,V)
    fixed=curve.axes
    live_axes=[a+b for a,b in zip(fixed,D['axes'])]
    inv=[one/a for a in live_axes];finv=[one/a for a in fixed]
    diff=[-d/(a*f) for d,a,f in zip(D['axes'],live_axes,fixed)]
    c,s=tr[1]
    X=[frame[0][0]*c,frame[1][0]*s];Xz=[frame[0][1]*c,frame[1][1]*s]
    Xzz=[frame[0][2]*c,frame[1][2]*s];Xu=[-frame[0][0]*s,frame[1][0]*c]
    Xzu=[-frame[0][1]*s,frame[1][1]*c]
    Y=mul(inv,X);Z=mul(finv,X);dy=mul(diff,X);S=[hull(a,b) for a,b in zip(Y,Z)]
    ny,nz,ns=length(Y),length(Z),length(S)
    if min(ny.l.min(),nz.l.min(),ns.l.min())<=0:
        raise ValueError("The segment of the positive diagonal transformations crossed the origin")
    def geometry(V,n):
        return [q/n for q in V],[-V[1]/n,V[0]/n]
    ey,ty=geometry(Y,ny);ez,tz=geometry(Z,nz);es,ts=geometry(S,ns)
    hz,dz,rz=curve.read(*Z);hs,ds,rs=curve.read(*S);hy,dyh,ry=curve.read(*Y)
    err,derr,rr=D['signed'].read(*Y)
    g0=[hz*e+dz*t for e,t in zip(ez,tz)]
    gseg=[hs*e+ds*t for e,t in zip(es,ts)]
    dgmid=rs*inner(ts,dy)/ns
    dg=[err*e+derr*t+dgmid*st for e,t,st in zip(ey,ty,ts)]
    dv=ny*err+inner(gseg,dy)
    def led(w):
        return inner(dg,mul(inv,w))+inner(g0,mul(diff,w))
    # The curvature of the fixed curve at the two argument angles differs by at most L times
    # the length of their normalized connecting segment. The native-minus-frozen forcing
    # itself is enclosed on precisely the intersected cells, including across the angular seam.
    shift=D['signed'].lipschitz*length(dy)/ns
    dr=intersection(ry-rz,I(-shift.h,shift.h))
    detf=finv[0]*finv[1];deta=diff[0]*inv[1]+finv[0]*diff[1]
    delta_a=deta/detf;ratio_a=one+delta_a
    # nz/ny - 1 from the difference of squares; dy = Y-Z.
    drad=-inner([a+b for a,b in zip(Y,Z)],dy)/((nz+ny)*ny)
    nr=one+drad
    dscale=delta_a*(one+ratio_a)*nr*nr.sq()+drad*(nr.sq()+nr+one)
    scale=one+dscale
    curvature=(detf.sq()/(nz*nz.sq()))*(scale*(rr+dr)+dscale*rz)
    zz=cross(X,Xz);uu=cross(X,Xu)
    estimates=[dv,led(Xz),led(Xzz)+curvature*zz.sq(),led(Xu),led(Xzu)+curvature*zz*uu,curvature*uu.sq()]
    return [intersection(a,b) for a,b in zip(limits,estimates)]

live.centered_stop_error=signed_error
phys.centered_stop_error=signed_error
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
    sources=[doc['angular_0'][0]]
    with np.load(src/op['metadata'].replace('.json','.npz')) as a:
        for i in range(4):
            key=f'released_arm_{i}_';grid=[p.q(x) for x in a[key+'poly_grid']]
            nodes=[[p.q(v) for v in row] for row in a[key+'poly_nodes']]
            sources.append(dict(knots=grid,jets=nodes+[nodes[0]]))
    with np.load(src/'five-directed-native-minus-frozen-angular-cells-and-first-radial-seam.npz') as a:
        for i,(frozen,source) in enumerate(zip([fr[0],*fr[2:]],sources)):
            table.signed[i]['signed']=SignedDiscrepancy(a,i,frozen,source)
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
    prior=json.loads((src/"rank-two-parent-summary.json").read_text())
    archive=json.loads((src/"rank-two-live-remaining-cells.json").read_text())
    if list(map(Q,prior["height_domain"]))!=[lower,upper] or prior["remaining"]!=1001201:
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
        fading=any(lo+2*d<=l and u<=lo+2*d+f and (k==0 or l<end) for k,(d,f) in enumerate(clocks))
        if not fading:
            remaining+=len(ids);deferred+=len(ids);failure_counts[3]+=len(ids)
            result.append(dict(z=[str(l),str(u)],failed=ids.tolist(),inherited_nonfading=True))
            continue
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
        if step%48==0:(out/'five-signed-curves-remaining-live-cells.json').write_text(json.dumps(result))
    (out/'five-signed-curves-remaining-live-cells.json').write_text(json.dumps(result,allow_nan=False))
    report=dict(seconds=time.perf_counter()-start,height_domain=[str(lower),str(upper)],sectors=n,actual_arms=len(arms),
        radial_bands=len(rows),minimum_rho=float(rhov),patch_applications=patches_hit,boxes=cost,deferred_nonfading=deferred, inherited=(prior['passed']+prior['inherited'])*ka*kz,
        strictly_wrong=wrong.tolist(),failed_by_pencil=failure_counts.tolist(),failed_by_class=failed_by_class,passed=cost+deferred-remaining,remaining=remaining,complete_circle_strips=strips)
    witness=[v for k in range(5) for v in sorted((a for a in witness if a['pencil']==k),key=lambda a:a['upper'])[:24]]
    (out/'five-signed-curves-limiting-live-cells.json').write_text(json.dumps(witness,allow_nan=False))
    if cost+deferred!=prior['remaining']*ka*kz:raise ValueError('Selected chamber count changed')
    (out/'summary.json').write_text(json.dumps(report,allow_nan=False));print('REGISTERED_FIVE_SIGNED_SUPPORTS',json.dumps(report),flush=True)

if __name__=='__main__':
    import sys,json
    from pathlib import Path
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
