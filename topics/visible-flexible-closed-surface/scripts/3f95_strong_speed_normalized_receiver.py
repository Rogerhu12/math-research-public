"""Enclose a speed-normalized circular R327 receiver on the actual frozen 181-angle target."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np
from mpmath import iv


HERE=Path(__file__).resolve().parent


def mod(name):
    p=HERE/(name+".py")
    m=importlib.util.spec_from_file_location(name,p)
    obj=importlib.util.module_from_spec(m);m.loader.exec_module(obj)
    return obj


outer=mod("3f95_strong_outer_bridge_geometry")
I=outer.I
P=I.pt
add,sub,mul,div,sq,neg=I.add,I.sub,I.mult,I.div,I.square,I.neg
zero=P(0.);one=P(1.);two=P(2.)
# All these cuts are exact rational normalized meridian parameters.
START=Q(18,25)
A=Q(998,1000);B=Q(99975,100000)
OLD_BEFORE=Q(99989,100000);OLD_AFTER=Q(99997,100000)
C=1-Q(1,40000);D=1-Q(1,80000)
HALF=Q(1,2);RIM=Q(27,40);AMPL=Q(55,1000000)
iv.dps=45


def digest(p):
    with Path(p).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()


def rb(x):
    x=Q(x);v=float(x)
    return (v if Q(v)<=x else I.lo(v),v if Q(v)>=x else I.hi(v))


def qrange(a,b):return rb(a)[0],rb(b)[1]
def rnd(q):return max(abs(float(q[0])),abs(float(q[1])))
def hull(a,b):return I.union(a,b)
def at(z,k):return z[0][...,k],z[1][...,k]
def cube(q):return mul(sq(q),q)
def lowerroot(z):
    if np.any(z[0]<=0):raise ArithmeticError("A required squared velocity has no proven positive lower bound")
    return I.iroot(z)


def smooth(t0,t1,l,h,L):
    """Enclose the value and physical first derivative of clamped S5."""
    if t1<=l:return zero,zero
    if t0>=h:return one,zero
    if t0<l or t1>h:raise ValueError("Split both boundary points of the smooth switch")
    v=qrange((t0-l)/(h-l),(t1-l)/(h-l));vbar=sub(one,v)
    def S(x):
        return x**3*(10-15*x+6*x*x)
    val=qrange(S((t0-l)/(h-l)),S((t1-l)/(h-l)))
    return val,div(mul(P(30.),mul(sq(v),sq(vbar))),rb(Q(L)*(h-l)))


def avgprod(a,b):
    """Half sum of component products for all nonconstant cosine/sine modes."""
    vals=add(add(mul(a[0],b[0]),mul(a[1],b[1])),mul(a[2],b[2]))
    return mul(P(.5),pair_sum(vals))


def pair_sum(z):
    l,h=z
    while l.shape[-1]>1:
        if l.shape[-1]%2:
            l=np.append(l,0.);h=np.append(h,0.)
        l=I.lo(l[::2]+l[1::2]);h=I.hi(h[::2]+h[1::2])
    return float(l[0]),float(h[0])


def exp_power(t,L):
    x=iv.mpf(t.numerator)/t.denominator
    # One source rate is the literal .68 times L times 3.
    base=I.iv_pair(iv.exp(-iv.mpf(float(.68))*iv.mpf(float(L))*3*x))
    values=[one,base]
    for j in range(2,81):values.append(mul(values[-1],base))
    return np.array([v[0] for v in values]),np.array([v[1] for v in values])


class Mean:
    """Only the registered smooth exponential/Hermite exterior is used."""
    def __init__(self,ends,state):
        self.L=state[0]
        desc,_=ends.incoming_modes(80)
        idx={tuple(d):i for i,d in enumerate(desc)}
        if len(idx)!=242 or (1,0) in idx or any((j,k) not in idx for k in range(3,241,3) for j in range(3)):
            raise ValueError("Different 80-mode rotating frame")
        self.take=[[idx[j,3*k] for k in range(1,81)] for j in range(3)]
        self.base=[idx[0,0],idx[2,0]]
        self.k=np.asarray([k//3 for j,k in desc]);self.freq=P(3.*np.arange(1,81))
        self.rows=[row for row in outer.build(ends,state,None) if row[0]+row[1]>=START]
        self.exp={}

    def ex(self,t):
        if t not in self.exp:self.exp[t]=exp_power(t,self.L)
        return self.exp[t]

    def cell(self,row,t0,t1):
        T,W,coeff=row;z=qrange((t0-T)/W,(t1-T)/W)
        ex=(self.ex(t1)[0][self.k],self.ex(t0)[1][self.k])
        radial=[];bands=[];angular=[]
        for order in range(3):
            p,q=coeff[order]
            allc=add(outer.horner(p,z),mul(outer.horner(q,z),ex))
            radial.append([at(allc,j) for j in self.base])
            a,b,c=(at(allc,i) for i in self.take)
            bands.append((a,b,c))
            angular.append((neg(add(mul(self.freq,a),b)),add(mul(self.freq,b),a),neg(mul(self.freq,c))))
        return quantities(radial,bands,angular)


def quantities(radial,v,u):
    # The D3 midpoint sum at the 181 exact arguments annihilates every
    # nonconstant cosine of frequency at most 160 in x=3u. Parseval is exact.
    r0=radial[0][0];rp,zp=radial[1];rpp,zpp=radial[2]
    tiny=P(2.**-60)
    a=add(avgprod(u[0],u[0]),tiny)
    ap=mul(two,avgprod(u[0],u[1]))
    app=mul(two,add(avgprod(u[1],u[1]),avgprod(u[0],u[2])))
    b=add(add(sq(zp),avgprod(v[1],v[1])),tiny)
    bp=mul(two,add(mul(zp,zpp),avgprod(v[1],v[2])))
    # Stable difference of the true angular radius and its zeroth
    # radial mode. This avoids subtracting two unit-size squared speeds.
    g=add(sq(r0),a);r=lowerroot(g)
    gap=div(a,add(r,r0))
    hp=div(sub(mul(P(.5),ap),mul(gap,rp)),r)
    rs=add(rp,hp)
    hs=div(sub(sub(mul(P(.5),app),mul(gap,rpp)),mul(hp,add(rp,rs))),r)
    rss=add(rpp,hs)
    disc=sub(b,mul(hp,add(mul(two,rp),hp)))
    dp=sub(sub(bp,mul(two,mul(rpp,hp))),mul(two,mul(rs,hs)))
    return NS(e=add(sq(rp),b),es=add(mul(two,mul(rp,rpp)),bp),g=g,r=r,rs=rs,rss=rss,
              disc=disc,dp=dp,r0=r0,r0p=rp,a=a)


def cap(t0,t1,L,physical):
    r=add(rb(RIM) if physical else P(.675),mul(P(L),qrange(1-t1,1-t0)))
    q=div(rb(HALF),r);p=q
    for k in range(4):p=sq(p)
    w=mul(rb(AMPL) if physical else P(.000055),mul(p,q))
    wp=div(mul(P(17.),w),r)
    return NS(r=r,w=w,wp=wp,e=add(one,sq(w)),es=mul(two,mul(w,wp)),g=sq(r))


def raw_blend(m,t0,t1,L):
    b=cap(t0,t1,L,False);p=cap(t0,t1,L,True)
    if t1<=OLD_BEFORE:e,es,g=m.e,m.es,m.g
    elif t0>=OLD_AFTER:e,es,g=b.e,b.es,b.g
    else:
        e,g=hull(m.e,b.e),hull(m.g,b.g)
        # H(x)=exp(-1/x)/(exp(-1/x)+exp(-1/(1-x))) on (0,1).
        # On [1/4,3/4], H'<=8. For x<1/4 use
        # exp(4/3-1/x)(1/x^2+16/9)<2, and reflect for x>3/4.
        upper=div(P(8.),mul(P(L),rb(Q(2,3)*Q(float(.0001)))))[1]
        # 16/(L*0.0001) has slack for binary 2*width/3 arithmetic.
        upper=max(upper,div(P(16.),mul(P(L),P(.0001)))[1])
        es=add(hull(m.es,b.es),mul((0.,upper),sub(b.e,m.e)))
    switch,swp=smooth(t0,t1,C,D,L)
    if t1<=C:
        speed,speedp=e,es;relative=0.
    elif t0>=D:
        speed,speedp=p.e,p.es
        relative=div(hull(sq(b.w),sq(p.w)),e)[1]
    else:
        # This entire transition is inside the original exact binary pure germ.
        change=sub(p.e,b.e)
        speed=add(b.e,mul(switch,change))
        speedp=add(hull(b.es,p.es),mul(swp,change))
        relative=div(hull(sq(b.w),sq(p.w)),e)[1]
    return p,e,es,g,speed,speedp,float(relative)


def state(m,t0,t1,L):
    c,e,es,g,speed,sp,err=raw_blend(m,t0,t1,L)
    a,ds=smooth(t0,t1,A,B,L)
    if t1<=B:
        y0=lowerroot(m.disc);dy0=div(m.dp,mul(two,y0))
    if t1<=A:
        x,xp=m.rs,m.rss;y,yp=y0,dy0
        drift=zero
    else:
        if t0>=B:y,yp=c.w,c.wp
        else:
            y=add(mul(sub(one,a),y0),mul(a,c.w))
            yp=add(add(mul(sub(one,a),dy0),mul(a,c.wp)),mul(ds,sub(c.w,y0)))
        root=lowerroot(sub(speed,sq(y)));x=neg(root)
        xp=neg(div(sub(sp,mul(two,mul(y,yp))),mul(two,root)))
        if t0>=B:
            # x+1, used to integrate against the native cap radius from its true endpoint.
            drift=div(add(sub(one,speed),sq(y)),add(one,root))
        else:
            if m.rs[1]>=0:raise ArithmeticError("Target radius is not strictly decreasing at the velocity switch")
            drift=div(sub(sq(y),m.disc),sub(root,m.rs))
    v=lowerroot(speed)
    km=div(sub(mul(x,yp),mul(y,xp)),cube(v))
    true_gap=getattr(m,"native_angular_squared_gap",None)
    if true_gap is None:true_gap=sub(g,c.g)
    return NS(x=x,xp=xp,y=y,yp=yp,speed=speed,v=v,km=km,drift=drift,cap=c,g=g,radial_error=err,
              native_radius_gap=div(true_gap,add(lowerroot(g),c.r)))


def reversed_interval(x,der,ds):
    return sub(x,mul(ds,der))


def cover(M,edges,elements,radial=7000):
    cuts={START,Q(1),A,B,OLD_BEFORE,OLD_AFTER,C,D}
    cuts.update(v for v in edges if START<=v<=1)
    divs=sorted(cuts)
    cells=[]
    for i,(l,r) in enumerate(zip(divs,divs[1:])):
        n=max(1,int(np.ceil(float(r-l)*radial)))
        # Resolve the narrow flattening without forcing the whole interval onto its grid.
        if l>=A:n=max(n,20)
        for j in range(n):cells.append((l+(r-l)*j/n,l+(r-l)*(j+1)/n))
    z=rb(Q(31,20));dr=zero
    worst=dict(relative_Gram=0.,curvature=0.,norm=0.,mixed=0.,support=np.inf,height=np.inf,
               radius=np.inf,area=np.inf)
    graph_hessian=0.;strict_graph=True;control_length=0.
    largest={};rejected=0;accepted=0;begin=None;end=None
    stack=[(l,r,0) for l,r in cells]
    while stack:
        l,r,dep=stack.pop();want=next(k for k in range(len(elements)) if elements[k][0]<=l and r<=elements[k][0]+elements[k][1])
        try:
            m=M(elements[want],l,r);st=state(m,l,r,M.L)
            ds=rb(Q(M.L)*(r-l))
            anl=hull(z,reversed_interval(z,st.y,ds))
            drleft=reversed_interval(dr,st.drift,ds)
            drcell=hull(dr,drleft)
            if l>=B:
                radius=add(st.cap.r,drcell)
                # Compare via r-sqrt(g), keeping the small signed radial shift separate.
                gap=sub(drcell,st.native_radius_gap)
            else:
                radius=add(m.r,drcell);gap=drcell
            ag=div(mul(gap,add(radius,lowerroot(st.g))),st.g)
            kap=max(rnd(st.km),rnd(div(st.y,mul(st.v,radius))))
            support=div(sub(mul(radius,st.y),mul(anl,st.x)),st.v)[0]
            norm=I.iroot(add(sq(anl),sq(radius)))[1]
            mixed=I.iroot(add(sq(add(anl,P(I.hi(.233)))),sq(add(radius,P(I.hi(2.197))))))[1]
            area=mul(st.v,radius)[0]
            local=dict(relative_Gram=max(rnd(ag),st.radial_error),curvature=kap,norm=norm,mixed=mixed,
                       support=support,height=anl[0],radius=radius[0],area=area)
            if (local["relative_Gram"]>=1e-6 or kap>=9.52 or norm>=1.737 or mixed>=3.590 or support<=.115 or
                anl[0]<=.348 or radius[0]<=.5 or area<=0.):
                raise ArithmeticError(("Undecided receiver cell",local))
        except ArithmeticError:
            if dep>=12:raise
            mid=(l+r)/2
            stack.extend(((l,mid,dep+1),(mid,r,dep+1)));rejected+=1
            continue
        if l>=A and r<=B:control_length=add(P(control_length),mul(ds,st.v))[1]
        if st.x[1]>=0.:
            strict_graph=False
        else:
            negx=neg(st.x)
            graph_hessian=max(graph_hessian,rnd(div(sub(mul(st.x,st.yp),mul(st.y,st.xp)),cube(negx))),
                               rnd(div(st.y,mul(negx,radius))))
        for k,val in local.items():
            if k in ("support","height","radius","area"):
                if val<worst[k]:worst[k]=float(val);largest[k]=[str(l),str(r)]
            elif val>worst[k]:worst[k]=float(val);largest[k]=[str(l),str(r)]
        if r==1:
            point=state(M(elements[want],r,r),r,r,M.L)
            end=dict(radius=rb(RIM),z=z,v_r=point.x,v_z=point.y,a_r=point.xp,a_z=point.yp)
        z=reversed_interval(z,st.y,ds);dr=drleft
        if l==B:
            atcut=M(elements[want],B,B)
            c=cap(B,B,M.L,True)
            dr=sub(dr,div(sub(atcut.g,c.g),add(atcut.r,c.r)))
        if l==START:
            m0=M(elements[want],l,l);st0=state(m0,l,l,M.L)
            begin=dict(radius=add(m0.r,dr),z=z,
                       v_r=st0.x,v_z=st0.y,a_r=st0.xp,a_z=st0.yp)
        accepted+=1
    return dict(start=str(START),end="1",area_elements=len(cells),accepted=accepted,bisected=rejected,
                full_cover=(accepted==len(cells)+rejected),bounds=worst,worst_cells=largest,left_meridian=begin,right_meridian=end,
                two_end_control_window_arclength_upper=control_length,
                any_speed_preserving_two_end_curvature_952_position_change_upper=mul(rb(Q(952,200)),sq(P(control_length)))[1],
                full_receiver_is_vertical_graph=strict_graph,graph_hessian_upper=max(6.356000000000002,graph_hessian) if strict_graph else None,
                disk_and_annulus_reach_lower=I.lo(1/max(6.356000000000002,graph_hessian)) if strict_graph else None)


def proof(paths,radial,manifest):
    common=mod("3f95_strong_terminal_mean_position");stream=mod("3f95_strong_streamed_inlet")
    roles=("collar","port","frozen","seed")
    f=common.setup([paths[k] for k in roles],paths["port"].parent/"d3fine.json",paths["port"].parent/"d3m15.npz",True)
    _,_,ends=stream.physical_ports(f.rp,paths["collar"],paths["port"],1.55)
    model=Mean(ends,f.ref)
    class Ref:
        L=f.L
        def __call__(self,row,l,r):
            m=model.cell(row,l,r)
            if l>=B:
                j=(l+r)/2
                p=cap(l,r,self.L,True);pm=cap(j,j,self.L,True)
                rc=add(sub(model.cell(row,j,j).r0,pm.r),mul(add(m.r0p,one),qrange(-Q(self.L)*(r-l)/2,Q(self.L)*(r-l)/2)))
                raw=add(mul(rc,add(m.r0,p.r)),m.a)
                germ=mul(rb(Q(float(.675))-RIM),add(p.r,cap(l,r,self.L,False).r))
                m.native_angular_squared_gap=raw if r<=OLD_BEFORE else germ if l>=OLD_AFTER else hull(raw,germ)
            return m
    ref=Ref()
    # Compare the exact coefficient average with the independent 181-angle original evaluator.
    check=np.unique(np.r_[.72,.79,.84,.90,.954,.992,.998,.9998,.99989])
    d=0.
    for t in check:
        q=Q(float(t));slot=next(row for row in model.rows if row[0]<=q<=row[0]+row[1])
        m=model.cell(slot,q,q);old=common.target(f.reference,f.ref,np.array([t]),f.L,f.transition)
        for a,idx in ((m.e,0),(m.g,1),(m.es,2),(mul(two,mul(m.r,m.rs)),3),(m.disc,5)):
            value=float(old[idx][0]);d=max(d,max(a[0]-value,value-a[1],0.))
    if d>2e-11:raise ArithmeticError(("The exact 181-angle reference or one of its physical derivatives changed",d))
    rotation=common.load("3f95_strong_terminal_revolution")
    if manifest is not None:
        shown=rotation.collect(NS(manifest=manifest,work=None,legacy_source=None))
    else:
        shown=f;shown.n=192;shown.mo=42;shown.active=[];shown.parent=f.ids[3]
    observed=sampled(shown,common,rotation)
    print(json.dumps(dict(stage="independent-real-circular-receiver-and-inlet-observer",**observed),allow_nan=False),flush=True)
    result=cover(ref,[x for row in model.rows for x in (row[0],row[0]+row[1])],model.rows,radial)
    result.update(stage="real-fixed-181-mean-speed-normalized-round-receiver",source=digest(__file__),
                  four_files=[digest(paths[k]) for k in roles],cap_radius="27/40",cap_height="31/20",
                  frozen_reference=f.ids[2],parseval_to_181_point_checks=len(check),floating_crosscheck_excess=d,
                  full_azimuth=True,physical_support="P dot outward normal",shared_closed_bridge_included=False)
    result["independent_sampled_and_inlet"]=observed
    return result


def sampled(f,common,rotation):
    # A separate direct material-angle evaluation and eight-Gauss-point physical integral.
    cuts=np.unique(np.r_[np.linspace(float(START),1.,1251),np.linspace(float(A),1.,251),
                         np.asarray([float(x) for x in (A,B,OLD_BEFORE,OLD_AFTER,C,D)],float)])
    nodes,weights=np.polynomial.legendre.leggauss(8)
    mid=(cuts[:-1,None]+cuts[1:,None])/2
    dt=np.diff(cuts)
    gauss=mid+dt[:,None]*nodes/2
    t=np.unique(np.r_[cuts,gauss.ravel()])
    rows=[]
    for i in range(0,len(t),12):
        rows.append(common.target(f.reference,f.ref,t[i:i+12],f.L,f.transition))
    e,g,es,gs,K,ds=(np.concatenate([q[i] for q in rows]) for i in range(6))
    rc=float(RIM)+f.L*(1-t)
    w=float(AMPL)*(.5/rc)**17
    wb=.000055*(.5/(.675+f.L*(1-t)))**17
    def step(l,r):
        h=np.clip((t-float(l))/float(r-l),0,1)
        return h**3*(10+h*(-15+6*h)),30*h*h*(1-h)**2/(float(r-l)*f.L)
    h,hp=step(A,B);switch,sp=step(C,D)
    use=t<float(B)
    if np.any(ds[use]<=0):raise ArithmeticError("Nonpositive sampled active square root")
    y=w.copy();dy=17*w/rc
    rr=gs/(2*np.sqrt(g))
    rss=es*rr/(2*e)-K*e*np.sqrt(g)
    root=np.sqrt(ds[use]);dt_disc=es[use]-2*rr[use]*rss[use]
    y[use]=(1-h[use])*root+h[use]*w[use]
    dy[use]=(1-h[use])*dt_disc/(2*root)+h[use]*17*w[use]/rc[use]+hp[use]*(w[use]-root)
    speed=e+switch*(w*w-wb*wb)
    ep=es+switch*(34*w*w/rc-34*wb*wb/(.675+f.L*(1-t)))+sp*(w*w-wb*wb)
    x=rr.copy();xp=rss.copy();right=t>float(A)
    x[right]=-np.sqrt(speed[right]-y[right]**2)
    xp[right]=(ep[right]-2*y[right]*dy[right])/(2*x[right])
    def backward(v,endpoint):
        integ=f.L*dt*(v[np.searchsorted(t,gauss)]@weights)/2
        return endpoint-np.r_[np.cumsum(integ[::-1])[::-1],0.]
    R=backward(x,float(RIM));Z=backward(y,1.55);ix=np.searchsorted(t,cuts)
    xall,yall=x,y
    x,y,xp,dy=(v[ix] for v in (x,y,xp,dy))
    E=x*x+y*y
    er,gr=abs(E/e[ix]-1),abs(R*R/g[ix]-1)
    kap=np.maximum(abs(x*dy-y*xp)/E**1.5,abs(y)/(np.sqrt(E)*R))
    u=np.unique(np.r_[0.,np.pi/3,2*np.pi*(np.arange(419)+.381)/419])
    true=rotation.Tensor(f,np.array([float(START)]),u,rotation.ALL,False)
    target=[(R[0],0.,Z[0]),(x[0],0.,y[0]),(0.,R[0],0.),(xp[0],0.,dy[0]),(0.,x[0],0.),(-R[0],0.,0.)]
    errors=[float(np.linalg.norm(true.X[key][0]-np.asarray(row),axis=1).max()) for key,row in zip(rotation.ALL,target,strict=True)]
    mean_ring=np.asarray([np.linalg.norm(true.X[(0,0)][0,:,:2],axis=-1).mean(),true.X[(0,0)][0,:,2].mean()])
    want=mean_ring-np.asarray([R[0],Z[0]])
    zeta=np.clip((gauss-float(A))/float(B-A),0,1)
    bump=64*zeta**3*(1-zeta)**3
    idx=np.searchsorted(t,gauss)
    signed=[]
    for shape in (bump,bump*(2*zeta-1)):
        signed.append([f.L*np.sum(dt*((shape*yall[idx])@weights))/2,-f.L*np.sum(dt*((shape*xall[idx])@weights))/2])
    jac=np.array(signed).T
    coef=np.linalg.lstsq(jac,want,rcond=None)[0]
    marc=dict(requested_mean_radius_height_shift=want.tolist(),rotation_control_moment_J=jac.tolist(),
              singular_values=np.linalg.svd(jac,compute_uv=False).tolist(),unconstrained_linear_weights=coef.tolist(),
              adjusted_position_accepted=False)
    return dict(method="full mean at 181 independent true angles, 8-point radial quadrature and a separate 421-angle inlet",
                two_ended_tangent_controls=marc,
                sampled_radial=len(cuts),all_quadrature_nodes=len(t),E=float(er.max()),F=0.,G=float(gr.max()),
                peak=float(np.maximum(er,gr).max()),curvature=float(kap.max()),peak_location=float(cuts[np.argmax(np.maximum(er,gr))]),
                receiver_left_six_jets=target,parent_at_left=f.parent,position_and_five_derivative_inlet_discrepancies=errors,
                sampled_right_six_meridian=[float(v[-1]) for v in (R,Z,x,y,xp,dy)],
                collar_and_complete_bridge_join_proven=False)


def fixture():
    # An exactly conical mean radius R0=.675+s_b-s, with small axial slope increasing
    # towards the inner ring. Both signed speeds and the true narrow-germ derivatives are exercised.
    class Fixture:
        L=1.23
        def __call__(self,row,l,r):
            cr=cap(l,r,self.L,True);z=P(.00006);zz=div(P(-4.5),P(self.L))
            slope=add(z,mul(zz,mul(P(self.L),qrange(l-1,r-1))))
            e=add(one,sq(slope))
            return NS(r=cr.r,rs=P(-1.),rss=zero,disc=sq(slope),dp=mul(two,mul(slope,zz)),
                      e=e,es=mul(two,mul(slope,zz)),g=cr.g)
    br=mod("3f95_short_bridge")
    modes=[(j,3*k) for k in range(81) for j in range(3) if j!=1 or k!=0]
    jdx={key:i for i,key in enumerate(modes)}
    k=np.arange(1,81)*3
    c=np.cos(.41*np.arange(3*len(modes))).reshape(3,-1)*.000032
    c[0,:2]=[.84,1.46];c[1,:2]=[-.68,.83];c[2,:2]=[1.2,-.47]
    vc=[];ac=[];rc=[]
    for row in c:
        a,b,z=(P(row[[jdx[j,int(i)] for i in k]]) for j in (0,1,2))
        vc.append((a,b,z));ac.append((neg(add(mul(P(k),a),b)),add(mul(P(k),b),a),neg(mul(P(k),z))))
        rc.append([P(row[0]),P(row[1])])
    m=quantities(rc,vc,ac)
    u=(np.arange(181)+.5)*np.pi/(3*181);J=[]
    for r,j in ((1,0),(2,0),(0,1),(1,1),(2,1)):
        J.append(np.einsum("uck,k->uc",br.angular(modes,u,j),c[r]))
    v,a,u0,b,d=J
    dot=lambda x,y:float(np.einsum("ij,ij->",x,y)/len(x))
    E=dot(v,v)+2.**-60;G=dot(u0,u0)+2.**-60;gs=2*dot(u0,b)
    gss=2*(dot(b,b)+dot(u0,d))
    err=0.
    for z,val in ((m.e,E),(m.g,G),(m.es,2*dot(v,a)),(m.rs,gs/(2*np.sqrt(G))),
                  (m.rss,gss/(2*np.sqrt(G))-gs**2/(4*G**1.5)),(m.disc,E-gs*gs/(4*G))):
        err=max(err,z[0]-val,val-z[1])
    if err>3e-12:raise ArithmeticError(("Full 80-mode Parseval and complete derivative fixture changed",err))
    ans=cover(Fixture(),[],[(START,1-START,None)],4500)
    ans["full_80_mode_true_midpoint_discrepancy"]=err
    if not ans["full_cover"] or ans["bounds"]["relative_Gram"]>=1e-6 or not ans["full_receiver_is_vertical_graph"]:
        raise ArithmeticError("Exact positive-speed fixture failed")
    return ans


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--fixture",action="store_true");ap.add_argument("--manifest",type=Path)
    ap.add_argument("--prefix",type=Path);ap.add_argument("--radial",type=int,default=7000);ap.add_argument("--output",type=Path)
    o=ap.parse_args()
    if o.fixture:ans=fixture()
    else:
        if bool(o.prefix)==bool(o.manifest) or o.radial<100:ap.error("Provide one bound prefix or one previously checked physical manifest")
        if o.prefix:
            row=json.loads(o.prefix.read_text());paths={k:Path(v["path"]) for k,v in row.items()}
            if any(digest(p)!=row[k]["sha256"] for k,p in paths.items()):raise ValueError("Different prefix files")
        else:
            row=json.loads(o.manifest.read_text())
            paths={k:Path(v) for k,v in mod("3f95_strong_99958_whole_manifest").checked(row).items()}
        ans=proof(paths,o.radial,o.manifest)
    data=json.dumps(ans,indent=2,allow_nan=False,default=lambda x:x.item() if isinstance(x,np.generic) else x)
    if o.output:o.output.write_text(data+"\n")
    print(data,flush=True)
