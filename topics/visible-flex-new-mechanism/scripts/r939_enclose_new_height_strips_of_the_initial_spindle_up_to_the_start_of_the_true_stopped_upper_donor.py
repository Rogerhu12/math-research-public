"""Enclose the new height strips on either side of the previously completed initial support band."""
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
    doc=json.loads((src/'rational-shared-hermite-spindle-input.json').read_text())
    meta=json.loads((src/op['metadata']).read_text());lo,hi=p.q(meta['domain_lo']),p.q(meta['domain_hi'])
    d=p.q(meta['normalized_d']);fade=p.q(meta['normalized_fade'])
    with np.load(src/op['metadata'].replace('.json','.npz')) as z:terms=p.profiles(z,meta);wt=p.controls(z,lo,hi)
    with np.load(src/'inner-physical-flow-0-quadratic.npz') as f:theta=f['theta']
    mer=[p.Table.hermite(m) for m in doc['meridians']]
    fr=[FineFrozen(doc[f'angular_{j}'][0],op['frozen_subdivision']) for j in (0,1)]
    rays=ray_grid(op['support_normals']);ar=p.angular_corrections(rays);ca=p.arf((arb.pi()/op['support_normals']).cos())
    n=op['sectors'];tr=p.trigonometry(n);ex=p.angular_corrections(tr)
    lower=max(p.q(1.035),Q(1035,1000),p.q(meta['released_options']['end']),lo+2*d+fade);upper=min(hi-2*d-fade,hi-p.q(2e-4))
    tests=[(lower,Q(209,200)),(Q(259,200),upper)];records=[];strips=[];total=passed=0;global_min=[np.inf,np.inf,np.inf,np.inf]
    for first,last in tests:
        if first>=last:continue
        zs=sorted({first,last,*[x for T in mer+[wt[0]] for x in T.knots if first<x<last]})
        for a,b in zip(zs,zs[1:]):
            count=max(1,int(np.ceil(float(b-a)*op['z_parts_per_unit'])))
            for k in range(count):
                l,u=a+(b-a)*k/count,a+(b-a)*(k+1)/count;zz=p.bound(l,u)
                merz=[m.span(l,u) for m in mer];W=[w.span(l,u) for w in wt];H=p.full(merz,fr,terms,tr,W,ex)
                h,pz,K,dphi,bh,rho=H;outR=radius_bound(merz,fr,terms,rays,W,ar,ca,zz)
                # The older spherical-width clip must be exactly inactive before applying the radial compression.
                sphere=I(op['budget']);width=I(op['width']);rel=((1-width)/(1+width)).sq()
                rhs=rel*(sphere.sq()-zz.sq())
                rad=h.sq()+dphi.sq();rad=I(rad.l,np.minimum(rad.h,(outR.sq()-zz.sq()).h))
                base=physical.start_state(zz,H,tr[1][0],tr[1][1]);r=I(356055)/I(1000000)
                flow=physical.margins(base,r,theta)[-1]
                good=(h.l>0)&(rho.l>0)&((rhs-rad).l>0)
                ok,ident=project(zz,H,tr,theta,op,outR);ok&=good&((~ident)|(flow.l>0))
                failed=np.flatnonzero(~ok);passed+=int(ok.sum());total+=len(ok)
                margins=[np.min(h.l),np.min(rho.l),np.min((rhs-rad).l),np.min(flow.l)]
                global_min=np.minimum(global_min,margins).tolist()
                records.append(dict(z=[str(l),str(u)],failed=failed.tolist(),minimum=margins,radial_upper=float(outR.h)))
                if not len(failed):
                    if strips and strips[-1][1]==str(l):strips[-1][1]=str(u)
                    else:strips.append([str(l),str(u)])
    summary=dict(seconds=time.perf_counter()-clock,intervals=[[str(a),str(b)] for a,b in tests],
                 shared_upper_switches=[str(hi-2*d-fade),str(hi-2*d),str(hi-d),str(hi),str(hi-p.q(2e-4))],
                 native_height_breaks=[str(mer[0].knots[0]),str(mer[0].knots[-1])],domain=[str(lo),str(hi)],
                 stopped_width=str(d),fade=str(fade),total=total,passed=passed,remaining=total-passed,
                 minimum_support_radius_gauge_flow=global_min,full_circle_height_strips=strips)
    (out/'new-end-strips-remaining-boxes.json').write_text(json.dumps(records,allow_nan=False))
    (out/'summary.json').write_text(json.dumps(summary,allow_nan=False));print('REGISTERED_END_STRIPS',json.dumps(summary),flush=True)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
