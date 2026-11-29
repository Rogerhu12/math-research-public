"""Directed six-jets and the frozen tensor of the two R937 collars, with true patch-local spatial columns."""
from fractions import Fraction as Q
from r932_enclose_the_actual_r925_cartesian_six_on_a_material_cell import (
    I,PI,hull,interval,wave,zero,one,Jet,J,cut,union_jet,T,END,R,D0,DELAY,qreal)
from r932_enclose_the_extended_actual_ports_and_cartesian_shell import source as parent,angle,bend
from r934_fixed_registered_orbit_metric_and_boundary_scattering import dot,norm2,cross,exact_angular_rule
from r934_continuous_same_target_and_closed_geometry import tensor

A=Q(1,1024);START=Q(1,25);SPAN=Q(39,50);TOP=Q(47,40)


def window(x):
    z=x.d[0];pieces=[];q=cut(z,0,1)
    if z.lo<=0:pieces.append(J(0))
    if q is not None:
        b=one-q
        # Monotonicity gives a sharp value range even on an entire transition.
        def f(y):return y**4*(35+y*(-84+y*(70-20*y)))
        value=hull(f(q.lo),f(q.hi))
        pieces.append(x.chain(value,140*q.sq()*q*b.sq()*b,
                              420*q.sq()*b.sq()*(1-2*q)))
    if z.hi>=1:pieces.append(J(1))
    return union_jet(pieces)


def meridian(t):
    w=(END-t)/(END-T);g=2-w;c=g.cube_root()
    f=1-w**3*g
    fw=-3*w**2*g+w**3
    z=1-w*c;zw=-c+w/(3*c**2)
    r=Q(41,50)-f**3*z/50;rw=-(3*f**2*fw*z+f**3*zw)/50
    zw0=fw/100;vel=(rw**2+zw0**2).sqrt()
    return r-R*zw0/vel,Q(53,50)+f/100+R*rw/vel,w


def local(label,patch,t,p):
    _,region,n,i,j,k=label
    if region!=patch:return J(0)
    if region not in ('return','bridge') or n<1 or not 0<=i<=n or k not in range(3):raise ValueError('bad patch mode')
    start,end=(START,T) if region=='bridge' else (T,END)
    v=(t-start)/(end-start);u=n*v-i
    q=cut(u.d[0],-1,1);parts=[]
    if u.d[0].lo<=-1 or u.d[0].hi>=1:parts.append(J(0))
    if q is not None:
        s=one-q.sq()
        parts.append(u.chain(s.sq()*s,-6*q*s.sq(),-6*s.sq()+24*q.sq()*s))
    sn,cs=(abs(j)*p).sincos()
    return Q(7,100)*64*(v*(1-v))**3*union_jet(parts)*(sn if j<0 else cs)


def interval_jets(box):
    a,b,p,q=box
    return (Jet([hull(a,b),one,zero,zero,zero,zero]),
            Jet([2*PI*hull(p,q),zero,one,zero,zero,zero]))


def make_array(Y):
    return [list(row) for row in zip(*(v.d for v in Y),strict=True)]


def source(patch,box,labels,params,port):
    t,p=interval_jets(box);eta,bp,bm=map(Q,port)
    gs=[(k,q) for k,q in zip(labels,params,strict=True) if k[0]=='world']
    if any(k[0] not in ('world','local') for k in labels):raise ValueError('unknown R937 shape')
    old=parent(patch,box,[k for k,q in gs],[q for k,q in gs],port)
    Y=[Jet(z) for z in zip(*old,strict=True)]
    x=(t-START)/SPAN;w=(END-t)/(END-T)
    u=x if patch=='bridge' else w
    chi=window((u-A)/A)
    if u.d[0].lo<2*A:
        if patch=='bridge':
            theta=angle(box[2],box[3],eta);sn,cs=theta.sincos()
            s2,c2=(2*theta).sincos();s3,c3=(3*theta).sincos()
            h=c2/2+(c3+s3)/4;hp=-s2+Q(3,4)*(c3-s3)
            a=D0+Q(11,20)*cs+eta*h;b=-Q(11,20)*sn+eta*hp
            side=[a*cs-b*sn,a*sn+b*cs,Q(13,50)+t]
        else:
            rho,_,_=meridian(t);sn,cs=p.sincos();side=bend(rho*cs,rho*sn,J(TOP),bp,bm)
        Y=[j+chi*(k-j) for j,k in zip(side,Y,strict=True)]
    for k,q in zip(labels,params,strict=True):
        if k[0]=='local' and q:Y[k[-1]]+=qreal(q)*chi*local(k,patch,t,p)
    return make_array(Y)


def tensor_data(frozen,patch,a,b):
    E,B,C,Et,Bt,Ct=(zero,)*6
    floor=zero
    for p,q in exact_angular_rule(frozen):
        y=source(patch,(a,b,p,p),[],[],frozen['port'])
        vals,ds,_=tensor(y);ee,ff,gg=vals
        if gg.lo<=0:raise ArithmeticError('target angular tangent unresolved')
        E+=q*ee;B+=q*ff;C+=q*gg
        Et+=q*ds[0];Bt+=q*ds[1];Ct+=q*ds[2]
        floor+=q*norm2(cross(y[1],y[2]))/gg
    if patch=='return' and b>=END-3*A*(END-T):
        t,_=interval_jets((a,b,Q(0),Q(0)))
        rho,z,w=meridian(t);height=TOP+window((w-A)/A)*(z-TOP)
        er=rho.d[1].sq()+height.d[1].sq();cr=rho.d[0].sq()
        ert=2*(rho.d[1]*rho.d[3]+height.d[1]*height.d[3]);crt=2*rho.d[0]*rho.d[1]
        mix=window((w-2*A)/A);h,ht=mix.d[:2];hc=one-h
        Et,Bt,Ct=(hc*ert+h*Et+ht*(E-er),h*Bt+ht*B,hc*crt+h*Ct+ht*(C-cr))
        E,B,C=hc*er+h*E,h*B,hc*cr+h*C
        floor=hc*er+h*floor
    if C.lo<=0:raise ArithmeticError('target circumference unresolved')
    rad=E-B.sq()/C;lower=max(rad.lo,floor.lo,0)
    if lower<=0 or lower>rad.hi:raise ArithmeticError('positive radial target unresolved')
    return [E,B,C],[Et,Bt,Ct],hull(lower,rad.hi).sqrt()
