"""Use an enclosing support polygon and the exact tangent-frame radial curvature formula on remaining cells."""
import json
import sys
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r939_refine_only_unresolved_true_spindle_support_cells_through_the_full_positive_radial_second_jet_of_the_corrected_initial_shape as prev
p=prev.parent
I=prev.I
physical=prev.physical


class FineFrozen(p.Frozen):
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
        return [I(f.l[ids].min(axis=1),f.h[ids].max(axis=1)) for f in self.values]


def ray_grid(n):
    a=[2*arb.pi()*j/n for j in range(n)]
    return {m:(p.join([p.arf((m*z).cos()) for z in a]),p.join([p.arf((m*z).sin()) for z in a])) for m in (0,1,2,4,6,8,10,12)}


def radius_bound(mer,frozen,terms,tr,wt,angular,cosine,z):
    A,B=mer[0][0],mer[1][0];C,S=tr[1];v=[]
    for f in frozen:
        x=A*C/f.axes[0];y=B*S/f.axes[1]
        v.append((x.sq()+y.sq()).sqrt()*f.read(x,y)[0])
    x,y=A*C,B*S
    for group in terms:
        v.append(sum(((m[0]*x.sq()+2*m[1]*x*y+m[2]*y.sq()).sqrt()/scale for m,scale in group),I(0)))
    h=p.lookup_sum(v,[w[0] for w in wt[:len(v)+1]])
    for w,ang in zip(wt[len(v)+1:],angular):h=h+w[0]*ang[0]
    # The enclosed physical section is convex; at its point of largest horizontal norm,
    # at least one sampled normal is within pi/n of that point's own radial direction.
    radius=I(float(h.h.max()))/cosine
    return (radius.sq()+z.sq()).sqrt()


def scalar(f):
    return I(np.maximum(0,f.l),np.maximum(0,f.h))


def project(z,V,tr,theta,op,outer):
    h,pz,k,d,b,rho=V;c,s=tr[1]
    a=(1+pz.sq()).sqrt();R=(h.sq()+d.sq()+z.sq()).sqrt()
    R=I(R.l,np.minimum(R.h,outer.h))
    if np.any(R.h<R.l):raise ArithmeticError('Disjoint radial upper enclosures')
    start=I(op['radial_identity']);width=I(op['radial_width']);slope=I(op['outer_slope'])
    independent=R.h<=start.l;r=I(356055)/I(1000000)
    initial=I(1)/(a*rho);mix=-b*initial/a;last=(b.sq()/rho-k)/(a*a.sq())
    lower=I(1)-r*initial;upper=I(1)+r*initial
    ok=independent&(lower.l>0)&(upper.l>0)&((lower*(I(1)-r*last)-(r*mix).sq()).l>0)&((upper*(I(1)+r*last)-(r*mix).sq()).l>0)
    ids=np.flatnonzero(~independent)
    if len(ids):
        sel=lambda x:x[ids]
        h,pz,d,aa,initial,mix,last,RR=map(sel,(h,pz,d,a,initial,mix,last,R))
        c,s=sel(c),sel(s)
        def law(X):
            t=(X-start)/width;t=I(np.clip(t.l,0,1),np.clip(t.h,0,1));q=I(1)-slope;v=t.sq()
            # Concavity makes each of f(R)/R and f'(R) nonincreasing.
            out=X-q*width*(v.sq()*(I(5)/2-3*t+v)+scalar((X-start-width)/width))
            l=I(1)-q*t*v*(I(10)-15*t+6*v)
            return out/X,l
        ml,ll=law(I(RR.l));mh,lh=law(I(RR.h))
        m=I(np.maximum(slope.l,mh.l),np.minimum(1,ml.h));l=I(np.maximum(slope.l,lh.l),np.minimum(1,ll.h))
        raw=(RR-start)/width;t=I(np.clip(raw.l,0,1),np.clip(raw.h,0,1))
        # t(1-t) ranges by concavity.
        g_l=I(t.l)*(I(1)-I(t.l));g_h=I(t.h)*(I(1)-I(t.h))
        g=I(np.maximum(0,np.minimum(g_l.l,g_h.l)),np.where((t.l<=.5)&(t.h>=.5),.25,np.maximum(g_l.h,g_h.h)))
        f2=-30*(I(1)-slope)*g.sq()/width
        mp=(l-m)/RR;mp=I(mp.l,np.minimum(0,mp.h));q=m/l;q=I(np.maximum(1,q.l),q.h)
        nu=(h-pz*z)/(aa*RR);t0=d/RR;t1=(pz*h+z)/(aa*RR)
        norm=(1+(q.sq()-1)*nu.sq()).sqrt();checks=[]
        for sign in (-1,1):
            diag=norm*m.sq()-sign*r*nu*q*mp
            rank=norm*(l.sq()-m.sq())-sign*r*nu*(q*f2-(q+2)*mp)
            A=diag+sign*r*m*initial;B=sign*r*m*mix;C=diag+sign*r*m*last
            first=A+rank*t0.sq()
            det=A*C-B.sq()+rank*(A*t1.sq()+C*t0.sq()-2*B*t0*t1)
            checks.extend((first.l>0,det.l>0))
        x=h*c-d*s;y=h*s+d*c
        qv=(q-1)*nu/RR
        nx=(c/aa+qv*x)/norm;ny=(s/aa+qv*y)/norm;nz=(-pz/aa+qv*z)/norm
        A,B,C,D,fx,fy=map(I,theta);xx=m*x-r*nx;yy=m*y-r*ny;zz=m*z-r*nz
        flow=nx*(A*xx+B*yy-fx)+ny*(B*xx+C*yy-fy)+nz*D*zz
        checks.append(flow.l>0);ok[ids]=np.logical_and.reduce(checks)
    return ok,independent

def main(cfg,src,out):
    op=cfg['support_belt'];ctx.prec=120;clock=time.perf_counter()
    old=json.loads((src/'new-remaining-upper-support-boxes.json').read_text())
    prior=json.loads((src/'refined-upper-belt-summary.json').read_text())
    doc=json.loads((src/'rational-shared-hermite-spindle-input.json').read_text())
    meta=json.loads((src/op['metadata']).read_text());lo,hi=p.q(meta['domain_lo']),p.q(meta['domain_hi'])
    with np.load(src/op['metadata'].replace('.json','.npz')) as z:
        terms=p.profiles(z,meta);wt=p.controls(z,lo,hi)
    with np.load(src/'inner-physical-flow-0-quadratic.npz') as f:theta=f['theta']
    mer=[p.Table.hermite(m) for m in doc['meridians']]
    fr=[FineFrozen(doc[f'angular_{j}'][0],op['frozen_subdivision']) for j in (0,1)]
    nz,na=op['sharp_z'],op['sharp_angle'];sectors=op['sectors']*op['refine_angle']*na
    trig=p.trigonometry(sectors);rays=ray_grid(op['support_normals']);angle=p.angular_corrections(rays)
    cosine=p.arf((arb.pi()/op['support_normals']).cos())
    remaining=passed=total=active=full_inactive=0;strips=[];records=[]
    for row in old:
        a,b=map(Q,row['z']);ii=np.asarray(row['failed'],dtype=int)
        if len(ii):
            ids=(ii[:,None]*na+np.arange(na)).ravel()
            tr={m:(v[0][ids],v[1][ids]) for m,v in trig.items()};ex=p.angular_corrections(tr)
        sub=nz if len(ii) else 1
        for j in range(sub):
            l,r=a+(b-a)*j/sub,a+(b-a)*(j+1)/sub;zz=p.bound(l,r)
            if len(ii):
                M=[t.span(l,r) for t in mer];W=[t.span(l,r) for t in wt]
                outer=radius_bound(M,fr,terms,rays,W,angle,cosine,zz)
                H=p.full(M,fr,terms,tr,W,ex)
                ok,identity=project(zz,H,tr,theta,op,outer)
                failed=ids[~ok];passed+=int(ok.sum());total+=len(ok);active+=int((ok&~identity).sum())
                if outer.h<=op['radial_identity']:full_inactive+=1
                records.append(dict(z=[str(l),str(r)],failed=failed.tolist(),confirmed=int(ok.sum()),circumscribed_radius=float(outer.h)))
            else:
                failed=ii;records.append(dict(z=[str(l),str(r)],failed=[],inherited=True))
            if len(failed)==0:
                if strips and strips[-1][1]==str(l):strips[-1][1]=str(r)
                else:strips.append([str(l),str(r)])
            remaining+=len(failed)
    if total!=prior['remaining']*nz*na:raise ValueError('Mismatch in the count of inherited unresolved angular sectors')
    inherited=prior['total_covered_children']*nz*na
    summary=dict(seconds=time.perf_counter()-clock,angular_sectors=sectors,new_tested=total,newly_passed=passed,
                 inherited_passed=inherited,total_passed=inherited+passed,remaining=remaining,full_circle_height_strips=strips,
                 tested_height_strips_with_radial_gauge_certified_identity_by_the_support_polygon=full_inactive,
                 newly_passed_with_possible_compression=active)
    (out/'sharp-remaining-initial-support-boxes.json').write_text(json.dumps(records,allow_nan=False))
    (out/'summary.json').write_text(json.dumps(summary,allow_nan=False));print('REGISTERED_SHARP_RADIAL',json.dumps(summary),flush=True)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
