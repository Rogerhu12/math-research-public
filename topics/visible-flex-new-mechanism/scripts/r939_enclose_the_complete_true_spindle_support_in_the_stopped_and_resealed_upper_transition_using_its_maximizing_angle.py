"""Enclose normalized spindle cap sections through both true physical-height stopping transitions."""
import numpy as np
from fractions import Fraction as Q
import r939_enclose_the_full_spindle_support_polygon_and_the_signed_radial_curvature_pencils_on_the_remaining_initial_geometry as sharp
p=sharp.p
I=sharp.I
S=I(1.49);h=I(.944);H=I(1.771);b=S*h
one=I(1);zero=I(0)


def intersect(x,y):
    lo=np.maximum(x.l,y.l);hi=np.minimum(x.h,y.h)
    if np.any(lo>hi):raise ArithmeticError('Empty rigorous enclosure')
    return I(lo,hi)


class Jet:
    def __init__(self,v,d=zero,dd=zero):self.v,self.d,self.dd=v,d,dd
    def __add__(self,o):return Jet(self.v+o.v,self.d+o.d,self.dd+o.dd)
    def __sub__(self,o):return Jet(self.v-o.v,self.d-o.d,self.dd-o.dd)
    def __mul__(self,o):
        return Jet(self.v*o.v,self.d*o.v+self.v*o.d,self.dd*o.v+2*self.d*o.d+self.v*o.dd)
    def __truediv__(self,o):
        inv=one/o.v
        return self*Jet(inv,-o.d*inv.sq(),(2*o.d.sq()*inv-o.dd)*inv.sq())


def coefficients(n):
    q=Q(.944)**2
    # The logarithmic derivative has coefficients (1-q)/2 * sum(q^j).
    c=[Q(1)]
    for i in range(1,n+1):
        c.append(sum((c[j]*(1-q**(i-j)) for j in range(i)),Q(0))/(2*i))
    return [p.bound(v/(2*i+1)) for i,v in enumerate(c)]


SERIES=coefficients(34)


def primitive(x):
    t=x.sq();v=SERIES[-1]
    for c in reversed(SERIES[:-1]):v=c+t*v
    # Each positive coefficient of F'/S is at most the matching coefficient of (1-x²)^(-1/2), hence at most one.
    u=t
    for _ in range(len(SERIES)-1):u=u*t
    tail=(u/((2*len(SERIES)+1)*(one-t))).h
    return S*x*(v+I(np.zeros_like(tail),tail))


def speed(x):
    one_x=one-x.sq();hq=one-(h*x).sq()
    v=S*(hq/one_x).sqrt()
    return v,v*x*((one-h.sq())/(one_x*hq))


def radial(z):
    a=(z.v-H+b)/b
    g=(one-a.sq()).sqrt();g1=-a/(b*g);g2=-one/(b.sq()*g.sq()*g)
    return Jet(g,g1*z.d,g2*z.d.sq()+g1*z.dd)


def axes(z):
    g=radial(z);fp,fpp=speed(g.v)
    return [Jet(primitive(g.v),fp*g.d,fpp*g.d.sq()+fp*g.dd),Jet(b*g.v,b*g.d,b*g.dd)]


def rescale(z,a,baxis,tr):
    g=radial(z);den=axes(z);ax=a/den[0];ay=baxis/den[1]
    c,s=tr[1]
    v0=ax.v*c;v1=ay.v*s
    # The true outward normal of the oval is parallel to (b*cos(u), F'(g*cos(u))*sin(u)).
    fp=I(S.l,speed(g.v)[0].h)
    for _ in range(8):
        t0=v0/b;t1=v1/fp;norm=(t0.sq()+t1.sq()).sqrt()
        cu=t0/norm;su=t1/norm
        fp=intersect(fp,speed(g.v*cu)[0])
    t0=v0/b;t1=v1/fp;norm=(t0.sq()+t1.sq()).sqrt();cu=t0/norm;su=t1/norm
    cu=intersect(cu,I(-1,1));su=intersect(su,I(-1,1))
    A=g.v*cu;fp,fpp=speed(A)
    w=[primitive(A),b*g.v*su]
    wq=[fp*g.d*cu,b*g.d*su]
    wqq=[fpp*(g.d*cu).sq()+fp*g.dd*cu,b*g.dd*su]
    wu=[-fp*g.v*su,b*g.v*cu]
    wqu=[-fpp*cu*su*g.d*g.v-fp*g.d*su,b*g.d*cu]
    wuu=[fpp*(g.v*su).sq()-fp*g.v*cu,-b*g.v*su]
    dot=lambda a,b:a[0]*b[0]+a[1]*b[1]
    v=[v0,v1];vz=[ax.d*c,ay.d*s];vt=[-ax.v*s,ay.v*c]
    vzz=[ax.dd*c,ay.dd*s];vzt=[-ax.d*s,ay.d*c]
    Luu=dot(v,wuu);LuZ=dot(vz,wu)+dot(v,wqu);Lut=dot(vt,wu)
    if np.any(Luu.h>=0):raise ArithmeticError('The maximizing section direction has unresolved second derivative')
    Z=dot(v,w);Zz=dot(vz,w)+dot(v,wq)
    return [Z,Zz,dot(vzz,w)+2*dot(vz,wq)+dot(v,wqq)-LuZ.sq()/Luu,
            dot(vt,w),dot(vzt,w)+dot(vt,wq)-LuZ*Lut/Luu,-Lut.sq()/Luu]


def switch(t,slope):
    v=t.sq()*t*(10+t*(-15+6*t))
    d=30*t.sq()*(one-t).sq()
    dd=60*t*(one-t)*(one-2*t)
    return Jet(intersect(v,I(0,1)),slope*d,slope.sq()*dd)


def mix(native,frozen,w):
    a,b=w.v,one-w.v
    out=[b*v+a*u for v,u in zip(native,frozen)]
    out[1]+=w.d*(frozen[0]-native[0])
    out[2]+=2*w.d*(frozen[1]-native[1])+w.dd*(frozen[0]-native[0])
    out[4]+=w.d*(frozen[3]-native[3])
    return out


def station(left,right,hi,d):
    z=p.bound(left,right);dist=p.bound(hi-right,hi-left)
    if hi-left<=d:return Jet(z,one)
    if hi-right>=2*d:return Jet(p.bound(hi-3*d/2))
    if not d<=hi-right<=hi-left<=2*d:raise ArithmeticError('Stopping seam was not split')
    D=p.bound(d);t=(dist-D)/D;t=intersect(t,I(0,1))
    ip=t-t.sq().sq()*(I(5)/2+t*(-3+t));eta=switch(t,one/D)
    return Jet(p.bound(hi)-D*(1+ip),1-eta.v,eta.d)


def true_components(left,right,hi,d,fade,M,frozen,terms,tr):
    z=station(left,right,hi,d);a,bax=(Jet(*v) for v in M)
    nat=rescale(z,a,bax,tr)
    raw=p.components(M,frozen,terms,tr)
    dl,du=hi-right,hi-left
    if du<=2*d:raw[1]=nat
    elif dl>=2*d+fade:pass
    else:
        if not 2*d<=dl<=du<=2*d+fade:raise ArithmeticError('Upper blend seam was not split')
        t=intersect(p.bound((dl-2*d)/fade,(du-2*d)/fade),I(0,1))
        raw[1]=mix(nat,raw[1],switch(t,-one/p.bound(fade)))
    return raw

def data_at(z):
    return axes(Jet(z,one))


def mirror_bounds(left,right,mer):
    edge=mer[0].knots[-1];width=p.q(2e-4)
    if left>=edge:return [(x.v,x.d,x.dd) for x in data_at(p.bound(left,right))]
    base=[t.span(left,right) for t in mer]
    if right<=edge-width:return base
    if left<edge-width or right>edge:raise ArithmeticError('Resealing seam was not split')
    tru=data_at(p.bound(left,right));end=data_at(p.bound(edge))
    radius=p.bound(left-edge,right-edge);switcher=switch(intersect(-radius/p.bound(width),I(0,1)),-one/p.bound(width))
    answer=[]
    for i,t in enumerate(mer):
        # The discrepancy and its first derivative are enclosed from their actual endpoint values.
        whole=data_at(p.bound(left,edge))[i]
        cuts=[left]+[k for k in t.knots if left<k<edge]+[edge]
        raw_second=[t.span(l,u)[2] for l,u in zip(cuts,cuts[1:])]
        second=I(min(v.l for v in raw_second),max(v.h for v in raw_second))-whole.dd
        val_end=p.bound(t.polys[-1][-1])-end[i].v
        der_end=p.bound(p.coeff.cert.derivative(t.polys[-1],edge-t.knots[-2])[-1])-end[i].d
        difference=Jet(val_end+radius*der_end+radius.sq()*second/2,der_end+radius*second,base[i][2]-tru[i].dd)
        d=tru[i]+switcher*difference
        answer.append((d.v,d.d,d.dd))
    return answer


def combined(C,W,E):
    n=len(C)
    def component(k,d):return p.lookup_sum([v[k] for v in C],[s[d] for s in W[:n+1]])
    V=[component(i,0) for i in range(6)]
    V[1]+=component(0,1);V[2]+=2*component(1,1)+component(0,2);V[4]+=component(3,1)
    for i,(d,a) in enumerate(((0,0),(1,0),(2,0),(0,1),(1,1),(0,2))):
        V[i]+=sum((w[d]*g[a] for w,g in zip(W[n+1:],E)),I(0))
    return V


def main(cfg,src,out):
    import json,time
    from flint import ctx
    start=time.perf_counter();ctx.prec=120;op=cfg['support_belt']
    meta=json.loads((src/op['metadata']).read_text());lo,hi=p.q(meta['domain_lo']),p.q(meta['domain_hi'])
    d=p.q(meta['normalized_d']);fade=p.q(meta['normalized_fade'])
    if hi-2*d-fade<=p.q(meta['released_options']['end']):raise ArithmeticError('A released lower donor still acts here')
    doc=json.loads((src/'rational-shared-hermite-spindle-input.json').read_text())
    with np.load(src/op['metadata'].replace('.json','.npz')) as z:terms=p.profiles(z,meta);wt=p.controls(z,lo,hi)
    with np.load(src/'inner-physical-flow-0-quadratic.npz') as n:theta=n['theta']
    mer=[p.Table.hermite(m) for m in doc['meridians']]
    fr=[sharp.FineFrozen(doc[f'angular_{j}'][0],op['frozen_subdivision']) for j in (0,1)]
    edge=mer[0].knots[-1];width=p.q(2e-4)
    first=hi-2*d-fade;breaks=sorted({first,hi-d,hi-2*d,hi,edge,edge-width,*[k for t in mer+[wt[0]] for k in t.knots if first<k<hi]})
    N=op['sectors'];tr=p.trigonometry(N);ex=p.angular_corrections(tr)
    total=passed=0;records=[];complete=[];r=I(356055)/I(1000000);worst=[np.inf]*4
    for a,b1 in zip(breaks,breaks[1:]):
        num=max(1,int(np.ceil(float(b1-a)*op['z_parts_per_unit'])))
        for k in range(num):
            l,u=a+(b1-a)*k/num,a+(b1-a)*(k+1)/num
            MM=mirror_bounds(l,u,mer);W=[w.span(l,u) for w in wt]
            J=true_components(l,u,hi,d,fade,MM,fr,terms,tr);V=combined(J,W,ex)
            radial=V[0].sq()+V[3].sq();zz=p.bound(l,u);outer=(radial+zz.sq()).sqrt()
            clearance=((one-I(op['width']))/(one+I(op['width']))).sq()*(I(op['budget']).sq()-zz.sq())-radial
            inside=(outer.h<=op['radial_identity']);good=(V[0].l>0)&(V[5].l>0)&(clearance.l>0)
            state=sharp.physical.start_state(zz,V,tr[1][0],tr[1][1]);flow=sharp.physical.margins(state,r,theta)[-1]
            ok,_=sharp.project(zz,V,tr,theta,op,outer)
            ok&=good&((~inside)|(flow.l>0))
            ids=np.flatnonzero(~ok);total+=len(ok);passed+=int(ok.sum())
            mins=[float(v.l.min()) for v in (V[0],V[5],clearance,flow)];worst=np.minimum(worst,mins).tolist()
            records.append(dict(z=[str(l),str(u)],failed=ids.tolist(),minima=mins))
            if not len(ids):
                if complete and complete[-1][1]==str(l):complete[-1][1]=str(u)
                else:complete.append([str(l),str(u)])
        (out/'polar-transition-records.json').write_text(json.dumps(records,allow_nan=False))
    report=dict(seconds=time.perf_counter()-start,domain=[str(first),str(hi)],remaining=total-passed,passed=passed,total=total,
                full_circle_height_strips=complete,minimum_support_radius_gauge_flow=worst)
    (out/'summary.json').write_text(json.dumps(report,allow_nan=False));print('REGISTERED_EXACT_POLAR_TRANSITION',json.dumps(report),flush=True)


if __name__=='__main__':
    import sys,json
    from pathlib import Path
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
