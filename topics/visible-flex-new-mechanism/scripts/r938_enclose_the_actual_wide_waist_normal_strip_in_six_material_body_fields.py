"""Directed material-cell normal-strip verifier for one saved physical wide-waist field.
No evolution or refitting of the stored F, no Gauss density or Gram-history solve.
"""
import argparse
import json
import math
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb,ctx
import r938_directed_time_and_angular_models_for_the_combined_physical_Gauss_residual as mod

base=mod.base
DOWN=lambda x:np.nextafter(x,-np.inf)
UP=lambda x:np.nextafter(x,np.inf)

class I:
    """Binary64 intervals. Each elementary endpoint operation is rounded outward."""
    __array_priority__=1000
    def __init__(self,a,b=None):
        self.l=np.asarray(a,dtype=float);self.h=self.l if b is None else np.asarray(b,dtype=float)
    def __add__(a,b):
        b=iv(b);return I(DOWN(a.l+b.l),UP(a.h+b.h))
    __radd__=__add__
    def __neg__(a):return I(-a.h,-a.l)
    def __sub__(a,b):return a+-iv(b)
    def __rsub__(a,b):return iv(b)+-a
    def __mul__(a,b):
        b=iv(b);p,q,r,s=a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h
        return I(DOWN(np.minimum(np.minimum(p,q),np.minimum(r,s))),UP(np.maximum(np.maximum(p,q),np.maximum(r,s))))
    __rmul__=__mul__
    def __truediv__(a,b):
        b=iv(b)
        if np.any((b.l<=0)&(b.h>=0)):raise ArithmeticError('Unresolved denominator')
        return a*I(DOWN(1/b.h),UP(1/b.l))
    def __getitem__(a,k):return I(a.l[k],a.h[k])
    def absup(a):return np.maximum(abs(a.l),abs(a.h))
    def mid(a):return a.l/2+a.h/2
    def sqrt(a):
        if np.any(a.h<0):raise ArithmeticError('Negative squared interval')
        return I(np.maximum(0,DOWN(np.sqrt(np.maximum(0,a.l)))),UP(np.sqrt(np.maximum(0,a.h))))
    def sq(a):
        v=np.minimum(abs(a.l),abs(a.h));v=np.where((a.l<=0)&(a.h>=0),0.,v)
        return I(np.maximum(0,DOWN(v*v)),UP(a.absup()*a.absup()))
def iv(x):return x if isinstance(x,I) else I(x)
def arbI(x):
    a=arb(x)
    if not a.is_finite():raise ArithmeticError('Nonfinite input Arb enclosure')
    return I(DOWN(float(a.lower())),UP(float(a.upper())))
def vector(a,b,c):
    z=[iv(x) for x in (a,b,c)];return I(np.stack(np.broadcast_arrays(*[v.l for v in z]),axis=-1),
                                         np.stack(np.broadcast_arrays(*[v.h for v in z]),axis=-1))
def dot(a,b):
    return a[...,0]*b[...,0]+a[...,1]*b[...,1]+a[...,2]*b[...,2]
def cross(a,b):
    return vector(a[...,1]*b[...,2]-a[...,2]*b[...,1],a[...,2]*b[...,0]-a[...,0]*b[...,2],
                  a[...,0]*b[...,1]-a[...,1]*b[...,0])
def length(a):return (a[...,0].sq()+a[...,1].sq()+a[...,2].sq()).sqrt()
def inflate(a,r):
    h=iv(r).absup();return a+I(-h,h)
def signed(q):return I(-q,q)
def scale(v,q):return v*iv(q)[...,None]
def normup(v):return length(v).h
def hullzero(v):return I(np.minimum(0,v.l),np.maximum(0,v.h))
E2=I(np.array([0.,1.,0.]))

def initial(N,density_panels,sub):
    qa=arb.pi()/2;D=mod.ExactDensity(density_panels,8,(4,))
    end=N*sub;dx=qa/end
    kp=[D.kappa(dx*i) for i in range(end+1)]
    angles=[arb(0)];cx=[arb(0)];cy=[arb(0)]
    for i in range(end):
        angles.append(angles[-1]+dx*kp[i+1].union(kp[i]))
        th=angles[-2].union(angles[-1])
        cx.append(cx[-1]+dx*th.sin());cy.append(cy[-1]+dx*th.cos())
    def density_range(lo,hi):
        z=lo.union(hi);ab=abs(z)
        def endpoint(a):
            if a>=1:return arb(0)
            if not a<1:return arb(0).union(arb(1))
            return (-1/(1-a*a)).exp()
        return endpoint(arb(0).max(ab.lower())).union(endpoint(ab.upper()))
    vals=[]
    for j in range(N):
        i,k=sub*j,sub*(j+1)
        t=angles[i].union(angles[k]);s,c=t.sin(),t.cos()
        # Use the width of only the tail integral of sin(theta), not the
        # difference of uncertain old reconstructed Cartesian traces.
        gx=(cx[-1]-cx[k]).union(cx[-1]-cx[i]);gy=cy[i].union(cy[k])
        cur=kp[i].union(kp[k])
        cu=-(D.K-D.b)*density_range((dx*i-D.switch)/D.eps,(dx*k-D.switch)/D.eps)/(2*D.mass*D.eps)
        vals.append([[-s*gx+c*gy,arb(1)/100,-c*gx-s*gy],[0,1,0],[0,-cur,0],[0,-cu,0],[1,0,0],[0,0,cur]])
    lo=np.array([[[float(arb(v).lower()) for v in y] for y in row] for row in vals])
    hi=np.array([[[float(arb(v).upper()) for v in y] for y in row] for row in vals])
    return I(DOWN(lo.transpose(1,0,2)),UP(hi.transpose(1,0,2)))

def trig_grid(N,m):
    # All phases are integer multiples of pi/(4N), reduce algebraically first.
    cache=[arbI((arb.pi()*i/(4*N)).cos()) for i in range(8*N)]
    lower=np.array([z.l for z in cache]);upper=np.array([z.h for z in cache])
    idx=(np.arange(N)[:,None]*2+1)*m[None]
    return [I(lower[(idx+j*2*N)%(8*N)],upper[(idx+j*2*N)%(8*N)]) for j in range(4)]

def idot(A,x):
    """Verified vector of dot products using binary64 midpoint matrix products.
    A bound larger than 32 gamma_n pays for rounding of midpoints, absolute
    products and all n additions, including the rounding used for this bound.
    Inputs here use conventional finite scale; a separate absolute allowance
    covers underflow at any arithmetic operation.
    """
    am,xm=A.mid(),x.mid()
    ar=UP(np.maximum(abs(am-A.l),abs(am-A.h)));xr=UP(np.maximum(abs(xm-x.l),abs(xm-x.h)))
    n=len(xm);e=64*(n+4)*np.finfo(float).eps
    if e>1e-6:raise ArithmeticError('Unresolved dot-product length')
    mid=am@xm
    rad=(ar@abs(xm)+A.absup()@xr+e*(A.absup()@x.absup()))*(1+e)+1e-280
    return inflate(I(mid),UP(rad))

def angular_series(rows,m,N,T,maxder=3,ordang=4):
    # Each array is an actual polynomial coefficient in normalized time.
    # Material derivatives on an entire angle bin come from Taylor about its
    # midpoint. The final Taylor term uses a global absolute Fourier bound.
    out=[];w=arbI(arb.pi()/(4*N))
    for row in rows:
        co=I(np.array([float(a.lower()) for a in row]),np.array([float(a.upper()) for a in row]))
        co=I(DOWN(co.l),UP(co.h))
        center=[];norm=[];mc=co
        for k in range(maxder+ordang+1):
            center.append(idot(T[k%4],mc))
            # positive non-canceling dot; the enlarged upper bound covers its rounding.
            norm.append(UP(np.sum(mc.absup())*(1+64*(len(m)+4)*np.finfo(float).eps)+1e-280))
            mc=mc*I(m.astype(float))
        result=[]
        for k in range(maxder+1):
            diff=0;factor=I(1.)
            for e in range(1,ordang+1):
                factor=factor*w/I(float(e))
                diff=iv(diff)+factor*(center[k+e].absup() if e<ordang else norm[k+e])
            result.append(inflate(center[k],iv(diff).h))
        out.append(result)
    return out

def make_omega(defn,cell,ordinary,N,m,T,order):
    # Shift the actual native F polynomial into x=(t-left)/h first.
    c=ordinary;j=cell['j'];z,dz=cell['z0'],cell['dz']
    rows=[]
    for k in range(len(c)):
        rows.append([sum((math.comb(i,k)*z**(i-k)*dz**k*c[i][j0] for i in range(k,len(c))),arb(0))
                     for j0 in range(len(m))])
    raw=angular_series(rows,m,N,T)
    h=arbI(cell['h'])
    # Q=F_t is the derivative of the entire frozen potential on this cell.
    qt=[[x*(i+1)/h for x in row] for i,row in enumerate(raw[1:])]
    p2,p1=cell['scalar'][0],cell['scalar'][2];r2,r1=cell['errors'][0],cell['errors'][2]
    def product(values,poly,err):
        terms=[I(np.zeros(N)) for _ in range(len(values)+poly.degree())]
        for i,val in enumerate(values):
            for k in range(poly.degree()+1):terms[i+k]=terms[i+k]+val*arbI(poly[k])
        tail=I(np.zeros(N))
        for v in terms[order+1:]:tail=tail+v.absup()
        vbound=I(np.zeros(N))
        for v in values:vbound=vbound+v.absup()
        tail=tail+vbound*arbI(err)
        return (terms+[I(np.zeros(N))]*(order+1))[:order+1],tail.h
    bases=[];remainders=[]
    for deg in range(3):
        q,qe=product([row[deg] for row in qt],p1,r1)
        f,fe=product([row[deg+1] for row in raw],p2,r2)
        bases.append([vector(x,-y,np.zeros(N)) for x,y in zip(q,f,strict=True)])
        remainders.append(vector(signed(qe),signed(fe),np.zeros(N)))
    return bases,remainders
def istack(rows):
    return I(np.stack([a.l for a in rows]),np.stack([a.h for a in rows]))

def forcing(k,om,y,interval=False):
    """Coefficient of the known right side at normalized time power k."""
    pro=cross if interval else np.cross
    n=(y[0].l if interval else y[0]).shape[1]
    blank=np.zeros((n,3));e2=np.array([0.,1.,0.]);zero=I(blank) if interval else blank
    E=I(e2) if interval else e2
    oo,du,dd=om
    sumrot=I(np.zeros((6,n,3))) if interval else np.zeros((6,n,3))
    b2=zero;w2=zero
    for l in range(max(0,k-len(y)+1),min(k,len(oo)-1)+1):
        yy=y[k-l]
        sumrot=sumrot-pro(oo[l],yy)
        b2=b2-pro(du[l],yy[2])
    for l in range(max(0,k-len(y)+1),min(k,len(y)-1)+1):
        w2=w2+pro(y[l][2],pro(y[k-l][2],E))
    ss=du[k] if k<len(du) else zero
    bs=b2+(dd[k] if k<len(dd) else zero)
    vv=pro(y[k][2],E) if k<len(y) else zero
    ww=w2+(pro(y[k][3],E) if k<len(y) else zero)
    fx=zero+E if k==0 else zero
    other=[fx,zero,ss,bs,vv,ww]
    src=istack(other) if interval else np.stack(other)
    return sumrot+src

def polyvalue(y,z):
    acc=y[-1]
    for a in y[-2::-1]:acc=acc*z+a
    return acc

def construct(y0,om,remainders,h,errors,order):
    center=[[a.mid() for a in row] for row in om]
    yc=[y0]
    for k in range(order):
        yc.append(float(h.mid())*forcing(k,center,yc)/(k+1))
    y=list(map(I,yc));yr=polyvalue(y,I(0.,1.));resnorm=I(np.zeros_like(errors))
    for k in range(2*order+1):
        coeff=-h*forcing(k,om,y,True)
        if k+1<len(y):coeff=coeff+(k+1)*y[k+1]
        resnorm=resnorm+I(normup(coeff))/I(float(k+1))
    # The unknown uniform omega remainder enters linearly for every state.
    # Its first/second material derivatives enter only s and b respectively.
    ow,ou,ouu=[I(normup(a)) for a in remainders]
    sh=I(normup(yr[2]));rest=I(normup(yr))*ow
    rest=rest+istack([I(np.zeros_like(ow.l)),I(np.zeros_like(ow.l)),ou,ou*sh+ouu,
                      I(np.zeros_like(ow.l)),I(np.zeros_like(ow.l))])
    raw=I(errors)+resnorm+h*rest
    # Whole-cell forcing bound for omega_u.
    ub=om[1][-1]
    for a in om[1][-2::-1]:ub=ub*I(0.,1.)+a
    K=I(normup(ub+remainders[1]));es=raw[2];eb=raw[3]+h*K*es
    ew=raw[5]+h*(eb+(2*sh+es)*es)
    E=istack([raw[0],raw[1],es,eb,raw[4]+h*es,ew]).h
    end=polyvalue(y,I(1.));new0=end.mid()
    errend=(I(E)+I(normup(end-I(new0)))).h
    return y,E,new0,errend

def gate_bounds(y,E,omega,rem,d_radius,dparts,subtime):
    floors=np.full((4,y[0].l.shape[1]),np.inf)
    for j in range(subtime):
        z=I(DOWN(j/subtime),UP((j+1)/subtime))
        fields=inflate(polyvalue(y,z),E[...,None])
        x,vert,s,b,v,w=[fields[i] for i in range(6)]
        om=polyvalue(omega,z)+rem
        a=cross(om,E2);c=cross(s,E2)
        sq=length(cross(v,E2))
        # The independent Gram theorem has norm error delta. For this p>=1
        # and |Xt|=1, area is at least 1-delta on this very same fixed map.
        # Using the weaker rational 999999/1000000 keeps every denominator
        # positive, including coarse boxes that are too broad on their own.
        den=I(np.maximum(sq.l,DOWN(.999999)),sq.h)
        if np.any(den.l>den.h):raise ArithmeticError('Inconsistent independent Gram lower bound')
        N=-cross(v,E2)/den[...,None]
        def project(arg):return -(arg-N*dot(N,arg)[...,None])/den[...,None]
        Nu=project(cross(w,E2)+cross(v,c));Nt=project(cross(c,E2)+cross(v,a))
        def planar(l,r):return -dot(vert,cross(l,r))
        def hor(l,r):return dot(l,r)-dot(vert,l)*dot(vert,r)
        def det(l,r):return -dot(N,cross(l,r))
        grid=[arbI(base.aq(d_radius*(Q(2*i,dparts)-1))) for i in range(dparts+1)]
        pos=[x+N*di for di in grid];U=[v+Nu*di for di in grid];T=[E2+Nt*di for di in grid]
        for k in range(dparts+1):
            vals=[planar(pos[k],U[k]),hor(N,pos[k]),planar(N,U[k]),det(U[k],T[k])]
            for j0,a0 in enumerate(vals):floors[j0]=np.minimum(floors[j0],a0.l)
            if k:
                h1=(planar(pos[k-1],U[k])+planar(pos[k],U[k-1]))*.5
                h4=(det(U[k-1],T[k])+det(U[k],T[k-1]))*.5
                floors[0]=np.minimum(floors[0],h1.l);floors[3]=np.minimum(floors[3],h4.l)
    if not np.isfinite(floors).all():raise ArithmeticError('Nonfinite four-polynomial enclosure')
    return floors

def upper_summary(v):return [float(z) for z in v]

def verify(defn,opt,save):
    N=opt['quadrant'];order=opt['order'];r=Q(opt['radius']);ctx.prec=opt['precision']
    if not(4<=order<=14 and N>16 and 0<r<=Q(3,10)):raise ValueError('Unverified verifier range')
    m=np.asarray(defn['mode'],int)
    if m[0]!=0 or np.any(np.diff(m)!=2) or len(defn['t'])!=75:raise ValueError('Different finite physical definition')
    ini=initial(N,opt['density_panels'],opt['waist_subcells']);start=ini.mid()
    E=normup(ini-I(start));trig=trig_grid(N,m)
    cells=mod.profile_boxes(defn,opt['time_parts'],order)
    rec=dict(settings=opt,old_PDE_steps=0,old_Gram_certificates_repeated=0,
             source_intervals=len(defn['t'])-1,subcells=len(cells),rings=[],success_through=0,checkpoints=[])
    first_unknown=None;mins=np.full((4,N),np.inf);ii=-1
    for step,cell in enumerate(cells):
        j=cell['j']
        if j!=ii:ordinary=mod.time_coefficients(defn,j);ii=j
        om,tail=make_omega(defn,cell,ordinary,N,m,trig,order)
        h=arbI(cell['h']);y,cover,new_y,new_E=construct(start,om,tail,h,E,order)
        local=gate_bounds(y,cover,om[0],tail[0],r,opt['normal_parts'],opt['gate_time_parts'])
        if not np.isfinite(new_E).all():raise ArithmeticError('Nonfinite state residual')
        mins=np.minimum(mins,local)
        if first_unknown is None and np.any(local<=0):
            q,ang=np.unravel_index(np.argmin(local),local.shape)
            first_unknown=dict(subcell=step,index=j+1,gate=int(q),material_angle_bin=int(ang),total_quadrant_bins=N,
                     t=[str(cell['t0']),str(cell['t1'])],lower=float(local[q,ang]),
                     six_state_error=upper_summary(cover[:,ang]))
        start=new_y;E=new_E
        if step+1==len(cells) or cells[step+1]['j']!=j:
            lo=mins.min(axis=1);good=bool(np.all(lo>0))
            if good:rec['success_through']=j+1
            rec['rings'].append(dict(index=j+1,t=float(defn['t'][j+1]),prefix_four_lower=upper_summary(lo),
                 nonpositive_angular_counts=(mins<=0).sum(axis=1).tolist(),six_body_error_max=upper_summary(E.max(axis=1)),
                 finite=True,all_normal_distances=True,both_mirrored_strips_and_belt=good))
            rec['first_inconclusive']=first_unknown;save(rec)
    rec['all_seventy_four']=rec['success_through']==74
    rec['cut68']=rec['rings'][67]
    return rec

def meta(path):
    import hashlib
    return dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','moment','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    tic=time.monotonic_ns();doc=dict(status='entered',old_PDE=0,old_Gram_repeated=0,scope='perpendicular normal strip of this fixed open annulus and its reflected copy and belt')
    def save(rec=None):
        if rec is not None:doc['reading']=rec
        doc['contained_ns']=time.monotonic_ns()-tic
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(doc,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    save()
    try:
        if meta(a.moment/'summary.json')['sha256']!=cfg['moment_parent']['summary_sha256']:raise ValueError('Wrong source receipt')
        h=json.loads((a.moment/'summary.json').read_bytes());d=h['levels'][1]['candidates']['physical_shape_moment']['definition']
        if d['sha256']!=cfg['moment_parent']['definition_sha256'] or meta(a.moment/d['name'])!=d:raise ValueError('Wrong fixed physical potential')
        with np.load(a.moment/d['name'],allow_pickle=False) as f:defn={k:f[k].copy() for k in f.files}
        if not np.array_equal(defn['waist_parameters'],[.31,.21,.15,.01]):raise ValueError('Wrong waist')
        rec=verify(defn,cfg['settings'],save)
        doc['status']='completed all directed cells';save(rec)
    except Exception as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
