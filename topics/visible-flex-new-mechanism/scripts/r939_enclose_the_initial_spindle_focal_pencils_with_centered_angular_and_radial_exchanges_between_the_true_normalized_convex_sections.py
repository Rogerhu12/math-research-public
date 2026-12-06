"""Enclose complete remaining physical cells using centered differences of normalized convex support profiles."""
from fractions import Fraction as Q
from math import comb
import numpy as np
from flint import arb
import r939_enclose_the_lower_initial_spindle_after_preserving_the_signed_mirror_and_native_station_differences_and_the_true_bounded_field_cofactor as phys
p,transform,I=phys.p,phys.transform,phys.I
one=I(1)
Tensor,bounded_displacement,radial_frame,final_margins,take,insert=phys.Tensor,phys.bounded_displacement,phys.radial_frame,phys.final_margins,phys.take,phys.insert


def intersection(a,b):
    l=np.maximum(a.l,b.l);u=np.minimum(a.h,b.h)
    if np.any(l>u):raise ArithmeticError('Two rigorous support enclosures are disjoint')
    return I(l,u)


class TightFrozen(p.Frozen):
    def __init__(self,data,div):
        t=p.Table.hermite(data);P=t.knots[-1]
        self.axes=[p.bound(t.value(Q(0))),p.bound(t.value(P/4))]
        factor=p.arf(p.aq(P)/(2*arb.pi()));records=[];kn=[]
        for i,(l,r) in enumerate(zip(t.knots,t.knots[1:])):
            D=r-l
            for j in range(div):
                kn.append(l+D*j/div)
                v=p.clip(t.polys[i],Q(j,div),Q(j+1,div))
                dv=p.coeff.cert.derivative(v,D/div);dd=p.coeff.cert.elevate(p.coeff.cert.derivative(dv,D/div),5)
                h2=[p.bound(x)+factor.sq()*p.bound(y) for x,y in zip(v,dd)]
                records.append((p.bound(min(v),max(v)),factor*p.bound(min(dv),max(dv)),I(min(float(k.l) for k in h2),max(float(k.h) for k in h2))))
        self.values=[p.join([r[j] for r in records]) for j in range(3)]
        trig=[2*arb.pi()*p.aq(z/P) for z in kn]
        self.cos=p.join([p.arf(z.cos()) for z in trig]);self.sin=p.join([p.arf(z.sin()) for z in trig])
        kn.append(P);self.approx=np.asarray([float(k/P) for k in kn]);self.size=len(records)
        self.anchor=[]
        for d in (0,1):
            values=[]
            for i,(le,ri) in enumerate(zip(t.knots,t.knots[1:])):
                span=ri-le
                row=t.polys[i] if d==0 else p.coeff.cert.derivative(t.polys[i],span)
                for j in range(div):
                    a=Q(j,div);value=sum(c*Q(comb(len(row)-1,k))*a**k*(1-a)**(len(row)-1-k) for k,c in enumerate(row))
                    values.append(p.bound(value) if d==0 else factor*p.bound(value))
            self.anchor.append(p.join(values))
        self.maxspan=float(max(z-y for y,z in zip(kn,kn[1:]))/P)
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
        return [intersection(h,h0*cd+b0*sd+rho*dcos),intersection(b,-h0*sd+b0*cd+rho*sd),rho]



def centered_full(M,M0,fr,terms,tr,mid,W,extra,dz,du):
    full=p.components(M,fr,terms,tr)
    point=p.components(M0,fr,terms,mid)
    n=len(full);weights=[[w[d] for w in W[:n+1]] for d in range(3)]
    # ∂φφ h=ρ−h. Centering differences is particularly effective for the
    # coefficient weight derivatives multiplying h_i−h_j and ∂z(h_i−h_j).
    def scalar(row,i):
        if i==0:return row[0],row[1],row[3]
        if i==1:return row[1],row[2],row[4]
        if i==3:return row[3],row[4],row[5]-row[0]
        raise ValueError('Unsupported derivative')
    def mix(slot,d):
        w=weights[d];anchor=int(np.argmax([v.mid() for v in w[:-1]]))
        if slot not in (0,1,3):return p.lookup_sum([f[slot] for f in full],w)
        v,rz,rt=scalar(full[anchor],slot);v0=point[anchor][slot]
        result=w[-1]*intersection(v,v0+dz*rz+du*rt)
        for i,f in enumerate(full):
            if i==anchor:continue
            a,az,at=scalar(f,slot)
            diff=intersection(a-v,(point[i][slot]-v0)+dz*(az-rz)+du*(at-rt))
            result=result+w[i]*diff
        return result
    V=[mix(i,0) for i in range(6)]
    V[1]+=mix(0,1);V[2]+=2*mix(1,1)+mix(0,2);V[4]+=mix(3,1)
    c=W[n+1:]
    if len(c)!=7:raise ValueError('Unexpected number of angular corrections')
    for i,(d,a) in enumerate(((0,0),(1,0),(2,0),(0,1),(1,1),(0,2))):
        V[i]+=sum((w[d]*g[a] for w,g in zip(c,extra)),I(0))
    return V

def main(cfg,src,out):
    import json,time
    from flint import ctx
    import r939_enclose_the_full_spindle_support_polygon_and_the_signed_radial_curvature_pencils_on_the_remaining_initial_geometry as sharp
    ctx.prec=120;start=time.perf_counter();op=cfg['support_belt']
    meta=json.loads((src/op['metadata']).read_text());lo,hi=p.q(meta['domain_lo']),p.q(meta['domain_hi'])
    doc=json.loads((src/'rational-shared-hermite-spindle-input.json').read_text())
    with np.load(src/op['metadata'].replace('.json','.npz')) as a:terms=p.profiles(a,meta);w=p.controls(a,lo,hi)
    with np.load(src/'inner-physical-flow-0-quadratic.npz') as a:theta=a['theta']
    mer=[p.Table.hermite(m) for m in doc['meridians']]
    fr=[TightFrozen(doc[f'angular_{j}'][0],op['frozen_subdivision']) for j in (0,1)]
    with np.load(src/'bounded-reference-endpoint-0.npz') as a:
        knots=a['knots'];n=int(a['angular']);rad_min=float(a['radial'][1])
        control=np.zeros((len(knots)-6,n,3));control[3:-3]=a['coeff'].reshape(-1,n,3)
        tensor=Tensor(knots,control,op['angular_basis_subdivision']);budget=I(float(a['initial_radius']));width=I(float(a['initial_cut_width']))
    prior=json.loads((src/'prior-focal-focus-summary.json').read_text())
    archive=json.loads((src/'radially-refined-natural-remaining-boxes.json').read_text())
    if prior['refined']!=3073664 or prior['remaining']!=1969586 or prior['failed_by_pencil']!=[0,1969586,0,0,0]:
        raise ArithmeticError('The retained physical cells and their original curvature coverage changed')
    ka=op['cartesian_angle_parts'];kz=op['cartesian_height_parts']
    sectors=prior['sectors']*ka
    failures=np.zeros(5,dtype=int);violations=np.zeros(5,dtype=int);small=np.full(5,np.inf);small_upper=np.full(5,np.inf)
    witness=[]
    alltr=p.trigonometry(sectors)
    angles=[arb.pi()*(2*i+1)/sectors for i in range(sectors)]
    central={m:(p.join([p.arf((m*v).cos()) for v in angles]),p.join([p.arf((m*v).sin()) for v in angles])) for m in alltr}
    du=p.arf(arb.pi()/sectors);du=I(-du.h,du.h)
    N=op['support_normals'];rays=sharp.ray_grid(N);extra=p.angular_corrections(rays);cosine=p.arf((arb.pi()/N).cos())
    r=I(356055)/I(1000000);total=failed=patch_count=oldball_boxes=0;rows=[];strips=[]
    for band,row in enumerate(archive):
        a,b=map(Q,row['z']);old=np.asarray(row['failed'],dtype=int)
        if not len(old):
            rows.append(dict(z=[str(a),str(b)],failed=[],inherited=True))
            if strips and strips[-1][1]==str(a):strips[-1][1]=str(b)
            else:strips.append([str(a),str(b)])
            continue
        idsall=(old[:,None]*ka+np.arange(ka)).ravel()
        tr={m:(x[idsall],y[idsall]) for m,(x,y) in alltr.items()};ex=p.angular_corrections(tr);mid={m:(co[idsall],si[idsall]) for m,(co,si) in central.items()}
        for j in range(kz):
            l,u=a+(b-a)*j/kz,a+(b-a)*(j+1)/kz;z=p.bound(l,u)
            M=[v.span(l,u) for v in mer];W=[v.span(l,u) for v in w]
            zmid=(l+u)/2;M0=[v.span(zmid,zmid) for v in mer]
            H=centered_full(M,M0,fr,terms,tr,mid,W,ex,p.bound(-(u-l)/2,(u-l)/2),du)
            if min(H[0].l.min(),H[5].l.min())<=0:
                ids=idsall;mins=None;visits=0
            else:
                outer=sharp.radius_bound(M,fr,terms,rays,W,extra,cosine,z)
                state=transform.start_state(z,H,*tr[1])
                rr=H[0].sq()+H[3].sq()
                # The angular support polygon bounds horizontal radius independently of z inside this height band.
                polygon=outer.sq()-z.sq();rr=I(rr.l,np.minimum(rr.h,polygon.h))
                if np.any(rr.l>rr.h):raise ArithmeticError('Two radius enclosures are disjoint')
                gauge=((one-I(op['width']))/(one+I(op['width']))).sq()*(I(op['budget']).sq()-z.sq())-rr
                active=np.flatnonzero(gauge.l<=0)
                size=len(idsall);gram=[I(np.ones(size)),I(np.zeros(size)),I(np.ones(size))]
                if len(active):
                    S=transform.horizontal(take(state,active),I(op['budget']),I(op['width']));state=insert(state,active,S)
                    for idx,(ii,jj) in enumerate(((0,0),(0,1),(1,1))):
                        g=transform.dot(S[1][ii],S[1][jj]);a0=gram[idx].l.copy();b0=gram[idx].h.copy();a0[active]=g.l;b0[active]=g.h;gram[idx]=I(a0,b0)
                # In the natural horizontal normal frame these scalar products have only two terms.
                h,pz,_,hp,_,_=H;a0=(one+pz.sq()).sqrt()
                R2=rr+z.sq();dots=[hp,(h*pz+z)/a0,(h-z*pz)/a0]
                if len(active):
                    X,P,N,_=state
                    def put(x,y):
                        lo=x.l.copy();hi=x.h.copy();lo[active]=y.l;hi[active]=y.h;return I(lo,hi)
                    Y=X[active]
                    R2=put(R2,sum((Y[:,i].sq() for i in range(3)),I(0)))
                    dots=[put(q,transform.dot(v[active],Y)) for q,v in zip(dots,[*P,N])]
                if tensor.lo<u and l<tensor.hi:
                    if not tensor.lo<=l<=u<=tensor.hi:raise ArithmeticError('Ambient cutoff seam was not split')
                    X=state[0];actual_horizontal=(X[:,0].sq()+X[:,1].sq()).sqrt()
                    if np.any(actual_horizontal.l<=rad_min):raise ArithmeticError('The physical bearing still meets its radial cutoff')
                    C=tensor.read(X,l,u)
                    state,gram,R2,dots=bounded_displacement(state,C,budget,width,gram,R2,dots);oldball_boxes+=len(idsall)
                state,gram=radial_frame(state,I(op['radial_identity']),I(op['radial_width']),I(op['outer_slope']),gram=gram,square=R2,dots=dots)
                visits=0;margins=final_margins(state,gram,r,theta)
                ids=idsall[~np.logical_and.reduce([x.l>0 for x in margins])]
                mins=[float(x.l.min()) for x in margins]
                failures+=np.array([(v.l<=0).sum() for v in margins]);violations+=np.array([(v.h<0).sum() for v in margins])
                small=np.minimum(small,mins);small_upper=np.minimum(small_upper,[v.h.min() for v in margins])
                for k,mm in enumerate(margins):
                    ids_local=np.argsort(mm.h)[:2]
                    witness.extend(dict(z=[str(l),str(u)],sector=int(idsall[ii]),pencil=k,
                           lower=float(mm.l[ii]),upper=float(mm.h[ii])) for ii in ids_local)
                if len(witness)>1000:
                    witness=[v for k in range(5) for v in sorted((r for r in witness if r['pencil']==k),key=lambda r:r['upper'])[:24]]
            patch_count+=visits;total+=len(idsall);failed+=len(ids)
            rows.append(dict(z=[str(l),str(u)],failed=ids.tolist(),margins=mins,patch_box_applications=visits))
            if not len(ids):
                if strips and strips[-1][1]==str(l):strips[-1][1]=str(u)
                else:strips.append([str(l),str(u)])
        if band%40==0:
            (out/'centered-support-remaining-physical-boxes.json').write_text(json.dumps(rows,allow_nan=False))
            print('REGISTERED_CENTERED_SUPPORT_INTERVALS_PACKET',band,total,failed,flush=True)
    if total!=prior['remaining']*ka*kz:raise ArithmeticError('Failed-sector count mismatch')
    (out/'centered-support-remaining-physical-boxes.json').write_text(json.dumps(rows,allow_nan=False))
    witness=[v for k in range(5) for v in sorted((r for r in witness if r['pencil']==k),key=lambda r:r['upper'])[:24]]
    (out/'pointwise-refinement-addresses.json').write_text(json.dumps(witness,allow_nan=False))
    report=dict(seconds=time.perf_counter()-start,height_domain=prior['height_domain'],sectors=sectors,refined=total,
                passed=total-failed,remaining=failed,inherited=(prior['passed']+prior['inherited'])*ka*kz,old_ball_boxes=oldball_boxes,full_circle_height_strips=strips,failed_by_pencil=failures.tolist(),strictly_wrong=violations.tolist(),smallest_lower=small.tolist(),smallest_upper=small_upper.tolist())
    (out/'summary.json').write_text(json.dumps(report,allow_nan=False));print('REGISTERED_CENTERED_SUPPORT_INTERVALS',json.dumps(report),flush=True)


if __name__=='__main__':
    import sys,json
    from pathlib import Path
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
