"""The original frozen design controls and three actual Gram rows on a canonical arc-length marking."""
from fractions import Fraction as Q
import numpy as np
from r857_complete_finite_shoulder_position_bounds import R,rng,rational,root,square
from r858_continuous_ordered_normal_ball_blocks import bounds,columns,dot,hull,interval,norm2
from r858_full_depth_trial_jets import PI,lit
from r858_outer_positive_material_graph import CUT,T0,exp_range
from r858_full_depth_trial_jets import log_range


def material_parameters(kind,mode):
    def q(value):
        return Q(str(value)) if mode=='published_decimal' else lit(value)
    if kind!='R851':raise ValueError('this exact frozen target is bound to completed R851')
    if mode not in ('published_decimal','binary_source_lift'):
        raise ValueError('unknown frozen-material interpretation')
    return q(.82),q(1.02),q(.22),q(.60),q(1.52),q(.30)


def freeze_coefficients(world):
    """Bounds for exact source expressions, with the actual ten frozen design coefficients.

    The published decimal constants and the literal source constants lifted from
    binary64 are tracked separately. Neither branch rounds compound structural
    controls to the original NumPy or SciPy intermediate values.
    """
    result={}
    for mode in ('published_decimal','binary_source_lift'):
        t0,rb,old,speed,length,alpha=material_parameters(world.tail.kind,mode)
        sim=rb/old;rate=sim*CUT/(1-t0);T=Q(3,4)
        w=CUT**4/2;wp=2*CUT**3;wpp=6*CUT**2
        norm=root(rational(1+w*w));r1=rng(1.)/norm
        r2=rational(w*wp/sim)/square(square(norm))
        mt=-rational(rate**2*w*wp/sim)/norm
        mtt=rational(rate**3/sim**2)*(rational(wp**2)/(norm*square(norm))+rational(w*wpp)/norm)
        def ctrl(v,d,h,y,e,b,L):
            return [v,v+rational(L/5)*d,v+rational(2*L/5)*d+rational(L*L/20)*h,
                    y-rational(2*L/5)*e+rational(L*L/20)*b,y-rational(L/5)*e,y]
        M=ctrl(rational(speed*(1+T*T)),rational(2*T*speed**2),rational(2*speed**3),
               rational(rate)*norm,mt,mtt,t0)
        rad=ctrl(rational(T*(1+T*T)),rational((1+3*T*T)/(1+T*T)),rational(4*T/(1+T*T)**3),
                 rational(rb-sim*CUT),r1,r2,length)
        anti=[rng(0.)]
        for v in M:anti.append(anti[-1]+rational(t0/6)*v)
        amp=140*(rational(length/t0)-sum(M,rng(0.))/rng(6.))
        result[mode]={'m':[bounds(v) for v in M],'ell':[bounds(v) for v in anti],
                      'R':[bounds(v) for v in rad],'amp':bounds(amp)}
    return result


def bernstein(c,t):
    p=[R(*v) for v in c]
    for _ in range(len(p)-1):p=[(1-t)*u+t*v for u,v in zip(p,p[1:])]
    return p[0]


def exact_w(lo,hi,old):
    if lo<0 or hi>CUT:raise ValueError('outside original material W')
    if lo!=hi:return interval(0,8*hi**3)
    if lo==0:return rng(0.)
    L=CUT
    while 2*lo<L:L/=2
    h=Q(1,2);x=L/old;d=lo
    for a,b,f in (((1+x)/2,x/2,Q(-1,2)),(Q(3,4)-x,2*x,Q(1)),(1-x,x/2,Q(-1,2))):
        y=max(Q(0),min(Q(1),(d/L-a)/b))
        h+=f*y**3*(10+y*(-15+6*y))
    if h==Q(1,2):return rational(d**4/2)
    if h==0:return rational(d**5/32)
    if h==1:return rational(8*d**3)
    ln=log_range(rational(d))
    return exp_range(5*ln-log_range(rng(32.))+rational(h)*(log_range(rng(256.))-2*ln))


def smooth_value(u):
    return square(u)*u*(10+u*(-15+6*u))


def one_metric(w,source,a,b,mode):
    t0,rb,old,speed,length,alpha=material_parameters(w.tail.kind,mode)
    sim=rb/old;rate=sim*CUT/(1-t0)
    if a>=t0:
        d0=CUT*(1-b)/(1-t0);d1=CUT*(1-a)/(1-t0)
        W=exact_w(d0,d1,old)
        mt=rational(rate)*root(1+square(W))
        D=rational(rb)-rational(rate)*interval(1-b,1-a)
        return mt,D
    if b>t0:
        low=one_metric(w,source,a,t0,mode);high=one_metric(w,source,t0,b,mode)
        return tuple(hull(row) for row in zip(low,high,strict=True))
    t=interval(a,b);u=interval(a/t0,b/t0);c=source[mode];amp=R(*c['amp'])
    pair=u*(1-u);bump=square(pair)*pair
    primitive=square(square(u))*(rational(Q(1,4))+u*(rational(Q(-3,5))+
                                  u*(rational(Q(1,2))-u*rational(Q(1,7)))))
    ell=bernstein(c['ell'],u)+amp*rational(t0)*primitive
    mt=bernstein(c['m'],u)+amp*bump
    D=bernstein(c['R'],ell/rational(length));sp=t*(1-t)
    window=rational(64*alpha)*square(sp)*sp*(1-smooth_value(u))
    y=2*t-1
    C=[rng(1.)]
    if w.design_degree:C.append(y)
    while len(C)<=w.design_degree:C.append(2*y*C[-1]-C[-2])
    coef=w.q[-2*(w.design_degree+1):].reshape(2,-1)
    B=[window*sum((float(v)*z for v,z in zip(row,C,strict=True)),rng(0.)) for row in coef]
    return mt*exp_range(B[0]),D*exp_range(B[1])


def metric_range(w,coef,a,b):
    rows=[one_metric(w,coef,a,b,k) for k in ('published_decimal','binary_source_lift')]
    return tuple(hull(row) for row in zip(*rows,strict=True))


def gram_circle(atlas,source,a,b,angular):
    """All marked material angles and radial positions in [a,b]; for each cap raw point reuse its true jets."""
    if not 0<=a<=b<=1:raise ValueError('outside active annulus')
    tau=interval(*[2*z for z in PI])
    rows=[];total=rng(0.);der=rng(0.);der2=rng(0.)
    for i in range(4*angular):
        l=Q(i,angular);r=Q(i+1,angular);q=i//angular
        lo=l-q;hi=r-q
        # d sigma /du = 2/(1+u^2) on this true chart.
        arc=rational(r-l)*2/(1+square(interval(lo,hi)))
        field=atlas.box(a,b,l,r)
        x,xt,xs,xtt,xts,xss=columns(field)
        xtts=tuple(w[6] for w in field)
        v=root(norm2(xs))
        if v.lo<=0:return dict(complete=False,reason='unresolved angular regularity')
        vt=dot(xs,xts)/v;vs=dot(xs,xss)/v
        vtt=(norm2(xts)+dot(xs,xtts)-square(vt))/v
        d=v*arc;dt=vt*arc;dtt=vtt*arc
        rows.append((x,xt,xs,xtt,xts,xss,v,vt,vs,d,dt,dtt,total,der,der2))
        total=total+d;der=der+dt;der2=der2+dtt
    m,Rtarget=metric_range(atlas.w,source,a,b)
    if min(m.lo,Rtarget.lo,total.lo)<=0:return dict(complete=False,reason='unresolved source denominator')
    result=[]
    six=[];marks=[]
    for x,xt,xs,xtt,xts,xss,v,vt,vs,d,dt,dtt,prev,prev_t,prev_tt in rows:
        I=prev+R(0.,d.hi)
        It=prev_t+R(min(0.,float(dt.lo)),max(0.,float(dt.hi)))
        beta_s=tau*v/total
        beta_t=tau*(It-I*der/total)/total
        Itt=prev_tt+R(min(0.,float(dtt.lo)),max(0.,float(dtt.hi)))
        beta=tau*I/total
        beta_tt=tau*(Itt-I*der2/total)/total-2*(der/total)*beta_t
        beta_ts=tau*(vt-v*der/total)/total;beta_ss=tau*vs/total
        st=-beta_t/beta_s;sp=rng(1.)/beta_s
        stt=-(beta_tt+2*beta_ts*st+beta_ss*square(st))/beta_s
        stp=-(beta_ts+beta_ss*st)*sp/beta_s;spp=-beta_ss*square(sp)/beta_s
        U=tuple(t+st*s for t,s in zip(xt,xs,strict=True))
        V=tuple(s*sp for s in xs)
        UU=tuple(rr+2*st*rs+square(st)*ss+stt*v0 for rr,rs,ss,v0 in zip(xtt,xts,xss,xs,strict=True))
        UV=tuple(sp*(rs+st*ss)+stp*v0 for rs,ss,v0 in zip(xts,xss,xs,strict=True))
        VV=tuple(square(sp)*ss+spp*v0 for ss,v0 in zip(xss,xs,strict=True))
        six.append([[bounds(z) for z in line] for line in (x,U,V,UU,UV,VV)])
        marks.append([bounds(z) for z in (beta,beta_t,beta_s,beta_tt,beta_ts,beta_ss)])
        a0=norm2(U)/square(m)-1;mix=dot(U,V)/(m*Rtarget);g0=norm2(V)/square(Rtarget)-1
        half=(a0+g0)*.5;abs_half=root(square(half))
        err=abs_half+root(square((a0-g0)*.5)+square(mix))
        result.append([bounds(a0),bounds(mix),bounds(g0),bounds(err)])
    return dict(complete=True,angular_rows=result,material_six=six,angular_mark_six=marks,worst_upper=max(r[-1][1] for r in result),
                material_identity='R858 fully specified real continuation of the R851 frozen design and literal root constants',
                parameterization='continuous spatial arc length on each full true ring')
