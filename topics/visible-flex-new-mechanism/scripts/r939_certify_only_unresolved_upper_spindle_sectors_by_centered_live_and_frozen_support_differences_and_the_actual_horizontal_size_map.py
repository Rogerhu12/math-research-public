"""A pointwise angular recovery for a shared C2 Hermite support and a centered bound for two stopped donors."""
import numpy as np
from fractions import Fraction as Q
from flint import arb
import r939_enclose_the_complete_true_spindle_support_in_the_stopped_and_resealed_upper_transition_using_its_maximizing_angle as polar
p=polar.p
sharp=polar.sharp
I=polar.I
one=I(1)
hull=lambda v,w:I(np.minimum(v.l,w.l),np.maximum(v.h,w.h))


class PointFrozen(sharp.FineFrozen):
    def __init__(self,data,div):
        super().__init__(data,div)
        table=p.Table.hermite(data);period=table.knots[-1]
        self.origin=np.asarray([float(x/period) for x in table.knots[:-1]])
        factor=p.arf(p.aq(period)/(2*arb.pi()))
        self.h0=p.join([p.bound(ii[0]) for ii in table.polys])
        self.h1=p.join([factor*p.bound(p.coeff.cert.derivative(ii,r-l)[0]) for ii,l,r in zip(table.polys,table.knots,table.knots[1:])])
        self.co=self.cos[::div];self.si=self.sin[::div]

    def read(self,x,y):
        v=np.arctan2(y.mid(),x.mid())/(2*np.pi)%1
        j=np.searchsorted(self.origin,v,side='left')%len(self.origin)
        k=(j-1)%len(self.origin)
        index=np.where((self.origin[j]-v)%1<=(v-self.origin[k])%1,j,k)
        c=self.co[index];s=self.si[index]
        longitudinal=x*c+y*s
        if np.any(longitudinal.l<=0):return super().read(x,y)
        tangent=(y*c-x*s)/longitudinal
        largest=np.maximum(np.abs(tangent.l),np.abs(tangent.h))
        if np.any(largest>=.125):return super().read(x,y)
        # atan(t) is odd. Truncate at degree 11 and enclose the alternating remainder on both sides of zero.
        t2=tangent.sq()
        polynomial=one/11
        for k in (9,7,5,3,1):polynomial=one/k-t2*polynomial
        remainder=I(largest)
        for _ in range(6):remainder=remainder*I(largest).sq()
        remainder=remainder/13
        alpha=tangent*polynomial+I(-remainder.h,remainder.h)
        # A positive length on the anchor ray suffices. These Cartesian hulls enclose the intervening short arc of directions.
        length=np.hypot(x.mid(),y.mid())
        if np.any(length<=0):raise ArithmeticError('Zero section direction')
        U=super().read(hull(x,c*I(length)),hull(y,s*I(length)))
        h2=U[2]-U[0]
        base=self.h0[index];d=self.h1[index]
        value=polar.intersect(U[0],base+alpha*d+alpha.sq()*h2/2)
        derivative=polar.intersect(U[1],d+alpha*h2)
        return [value,derivative,U[2]]


def centered_mix(native,frozen,wn,zr,ar,middle_native,middle_frozen):
    d=[t-s for t,s in zip(frozen,native)]
    dm=[t-s for t,s in zip(middle_frozen,middle_native)]
    # The sixth entry is H+H_φφ. Integrating the gradient of ΔH on a rectangular parameter cell uses the true H_φφ.
    zz,za,aa=d[2],d[4],d[5]-d[0]
    d[1]=polar.intersect(d[1],dm[1]+zr*zz+ar*za)
    d[3]=polar.intersect(d[3],dm[3]+zr*za+ar*aa)
    d[0]=polar.intersect(d[0],dm[0]+zr*d[1]+ar*d[3])
    V=[polar.intersect(s+wn.v*w,(one-wn.v)*s+wn.v*t) for s,t,w in zip(native,frozen,d)]
    V[1]+=wn.d*d[0];V[2]+=2*wn.d*d[1]+wn.dd*d[0];V[4]+=wn.d*d[3]
    return V

def components(l,u,hi,d,fade,M,fr,terms,tr,midtr,zr,ar,Mm):
    V=p.components(M,fr,terms,tr)
    dl,du=hi-u,hi-l
    if dl>=2*d+fade:return V
    z=polar.station(l,u,hi,d)
    nat=polar.rescale(z,polar.Jet(*M[0]),polar.Jet(*M[1]),tr)
    if du<=2*d:
        V[1]=nat
        return V
    if not 2*d<=dl<=du<=2*d+fade:raise ArithmeticError('Unsplit normalized mixing interval')
    m=(l+u)/2;zm=polar.station(m,m,hi,d)
    nm=polar.rescale(zm,polar.Jet(*Mm[0]),polar.Jet(*Mm[1]),midtr)
    fm=p.components(Mm,fr,terms,midtr)[1]
    w=polar.switch(polar.intersect(p.bound((dl-2*d)/fade,(du-2*d)/fade),I(0,1)),-one/p.bound(fade))
    V[1]=centered_mix(nat,V[1],w,zr,ar,nm,fm)
    return V


def main(cfg,src,out):
    import json,time
    from flint import ctx
    ctx.prec=128;start=time.perf_counter();op=cfg['support_belt']
    old=json.loads((src/'polar-transition-records.json').read_text())
    info=json.loads((src/'old-upper-transition-summary.json').read_text())
    if info['minimum_support_radius_gauge_flow'][1]<=0:raise ArithmeticError('The parent did not certify positive rho on the full domain')
    meta=json.loads((src/op['metadata']).read_text());hi=p.q(meta['domain_hi']);lo=p.q(meta['domain_lo'])
    d=p.q(meta['normalized_d']);fade=p.q(meta['normalized_fade'])
    doc=json.loads((src/'rational-shared-hermite-spindle-input.json').read_text())
    with np.load(src/op['metadata'].replace('.json','.npz')) as a:terms=p.profiles(a,meta);ws=p.controls(a,lo,hi)
    with np.load(src/'inner-physical-flow-0-quadratic.npz') as a:theta=a['theta']
    mer=[p.Table.hermite(m) for m in doc['meridians']]
    fr=[PointFrozen(doc[f'angular_{j}'][0],op['frozen_subdivision']) for j in (0,1)]
    k=op['transition_angle'];N=op['sectors']*k;Z=op['transition_z']
    tr=p.trigonometry(N);ac=sharp.ray_grid(N)
    A=p.arf(arb.pi()/N)
    mid={m:(x*p.arf((arb.pi()*m/N).cos())-y*p.arf((arb.pi()*m/N).sin()),y*p.arf((arb.pi()*m/N).cos())+x*p.arf((arb.pi()*m/N).sin())) for m,(x,y) in ac.items()}
    rays=sharp.ray_grid(op['support_normals']);extras=p.angular_corrections(rays)
    cosine=p.arf((arb.pi()/op['support_normals']).cos())
    ar=I(-A.h,A.h);r=I(356055)/I(1000000);total=remaining=0;records=[];strips=[]
    for row in old:
        a,b=map(Q,row['z']);jj=np.array(row['failed'],dtype=int)
        if len(jj):
            ids=(jj[:,None]*k+np.arange(k)).ravel()
            t={m:(x[ids],y[ids]) for m,(x,y) in tr.items()}
            tmid={m:(x[ids],y[ids]) for m,(x,y) in mid.items()}
            extra=p.angular_corrections(t)
        for j in range(Z if len(jj) else 1):
            if len(jj):
                l,u=a+(b-a)*j/Z,a+(b-a)*(j+1)/Z;m=(l+u)/2
                MM=polar.mirror_bounds(l,u,mer);Mm=polar.mirror_bounds(m,m,mer);w=[x.span(l,u) for x in ws]
                H=polar.combined(components(l,u,hi,d,fade,MM,fr,terms,t,tmid,p.bound(l-m,u-m),ar,Mm),w,extra)
                zz=p.bound(l,u);rad=H[0].sq()+H[3].sq()
                # All angles in this parent domain have already proved rho>0. At each new height
                # we need only these exact ray values for a circumscribed support polygon.
                RH=polar.combined(polar.true_components(l,u,hi,d,fade,MM,fr,terms,rays),w,extras)[0]
                horizontal=I(float(RH.h.max()))/cosine
                rad=I(rad.l,np.minimum(rad.h,horizontal.sq().h))
                if np.any(rad.l>rad.h):raise ArithmeticError('The support polygon excludes an enclosed point')
                upper=(rad+zz.sq()).sqrt()
                clearance=((1-I(op['width']))/(1+I(op['width']))).sq()*(I(op['budget']).sq()-zz.sq())-rad
                state=sharp.physical.start_state(zz,H,t[1][0],t[1][1]);flow=sharp.physical.margins(state,r,theta)[-1]
                ok,idle=sharp.project(zz,H,t,theta,op,upper)
                ok&=(H[0].l>0)&(H[5].l>0)&(clearance.l>0)&((~idle)|(flow.l>0))
                uncertain=np.flatnonzero(clearance.l<=0)
                if len(uncertain):
                    X,P,NN,II=state
                    raw=X[uncertain],[t0[uncertain] for t0 in P],NN[uncertain],[f[uncertain] for f in II]
                    # The old horizontal size map may act on these boxes. It precedes the radial size map.
                    clipped=sharp.physical.horizontal(raw,I(op['budget']),I(op['width']))
                    clipped=sharp.physical.radial(clipped,I(op['radial_identity']),I(op['radial_width']),I(op['outer_slope']))
                    checks=sharp.physical.margins(clipped,r,theta)
                    ok[uncertain]=(H[0].l[uncertain]>0)&(H[5].l[uncertain]>0)&np.logical_and.reduce([v.l>0 for v in checks])
                fail=ids[~ok];total+=len(ids);remaining+=len(fail)
            else:l,u=a,b;fail=jj
            records.append(dict(z=[str(l),str(u)],failed=fail.tolist()))
            if not len(fail):
                if strips and strips[-1][1]==str(l):strips[-1][1]=str(u)
                else:strips.append([str(l),str(u)])
    if total!=Z*k*info['remaining']:raise ArithmeticError('Unmatched unresolved partition')
    (out/'centered-upper-remaining-boxes.json').write_text(json.dumps(records))
    stats=dict(seconds=time.perf_counter()-start,previous_failed=info['remaining'],newly_examined=total,
               inherited=(info['total']-info['remaining'])*Z*k,remaining=remaining,full_circle_height_strips=strips)
    (out/'summary.json').write_text(json.dumps(stats,allow_nan=False));print('REGISTERED_CENTERED_UPPER',json.dumps(stats),flush=True)


if __name__=='__main__':
    import json,sys
    from pathlib import Path
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
