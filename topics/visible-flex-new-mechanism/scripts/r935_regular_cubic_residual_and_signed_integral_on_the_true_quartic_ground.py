"""Directed integration of the regular cubic obstruction from the actual H59 and H60 scientific arrays."""
from fractions import Fraction as Q
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import Box,D,T2,DEN,ZERO,ONE,Table,ground_error,F,basis,combine


def expressions(z,A,B,W,Wp,b):
    S=1-z*z;zz=D(z,S);ss=1-zz*zz;R=(b+(1-b)*zz*zz).sqrt()
    T=-zz*R+(1-b)*ss*zz/R
    L=(T.d+z*T.x)/R.x
    a=D(A,B+3*z*A);bb=D(B,z*B-3*L*A)
    C=-(R*bb+3*T*a)/4;E=-T*bb
    f=(Q(9,16)*ss*a*a+C*C)/R
    g=(Q(9,8)*ss*a*bb+2*C*E-T*f)/R
    d1=Q(3,4)*ss*a*bb+C*E;b4=-(Q(3,4)*ss*bb*bb+E*E)/4
    w=D(W,S*Wp.x);j=-5*zz*w+ss*Wp
    kc=Q(4,3)*g-4*d1/R-ss*j
    U=-4*L*f.x+4*T.x*d1.x/(R.x*R.x)+16*b4.x/R.x+15*S*L*W+z*kc.x-kc.d
    r=R.x;t=T.x;c=C.x;e=E.x;F0=f.x;G=g.x;b40=b4.x
    fs=-F0/3+S*W;qs=(F0-fs)/4;f1=-G/3+S*j.x;q1=(G-f1)/4
    h1=(r*G-t*F0-4*d1.x-r*f1-15*t*fs)/16
    v4=b40-t*f1;v0=-(Q(5,4)*S*B*B+e*e)/4+t*G
    ee=2*(-S*B*G+e*v0)+S*B*f1+e*v4-S*B*q1/2
    ff=S*(-7*B*fs/4+B*qs/2+B*F0/2+3*A*G/2+3*A*f1/4)-2*e*h1-2*c*v0+c*v4
    gg=Q(3,2)*S*A*(4*fs+qs)+8*c*h1
    t1=2*(B/r-t*A/(r*r));val=S*(-2*A*ee/r+t1*ff-2*A*L*gg/r)
    Z=-9*S*A*B/(4*r)+2*A*e*t/r+t1*(e*r/8+3*S*A/4-c*t)+A*L*c
    Y=t1*(-15*S*B/8+15*e*t/8)-(2*A*L/r)*(45*S*A/8-15*c*t/2)
    return (U,Z,Y,val)


def boxed(z,A,B,W,b,ea,eb):
    s=1-z*z
    aa,bb,ww=A.values(z,3),B.values(z,3),W.values(z,5)
    # The two unknown pointwise errors are held constant for this interval extension in z.
    # Each actual z can select its own such constants independently.
    at=T2(aa[0]+ea,aa[1],aa[2]);bt=T2(bb[0]+eb,bb[1],bb[2]);wt=T2(*ww[:3])
    wp=T2(*ww[1:4]);wpp=T2(*ww[2:5]);zt=T2(z,ONE);st=1-zt*zt
    return expressions(zt,at,bt,wt,D(wp,st*wpp),b)


def on_cell(l,r,tables,b,ea,eb):
    center=(l+r)/2;h=(r-l)/2
    cm=boxed(Box.exact(center),*tables,b,ea,eb)
    full=boxed(Box.bounds(l,r),*tables,b,ea,eb)
    dx=Box.bounds(-h,h);d2=Box.bounds(0,h*h/2)
    return [v.x.meet(c.x+c.d*dx+v.dd*d2) for c,v in zip(cm,full)]


def certify(h59,h60,settings,record):
    iso=h59['isolation'];l,r=map(Q,iso['bracket'])
    if not iso['m4_invertible_range'] or not h59['initial_rolling']['whole_initial_reach']:raise ValueError('wrong root certificate')
    row=next(d for d in h59['tests'] if Q(d['b'])==l and d['ground_sign']==-1)
    A,B,ea,eb,info=ground_error(l,r,list(map(Q,row['A'])))
    part=h60['radial_fourth_particular'];co=[F(t) for t in part['fourth_angular_particular']]
    W=combine(co,basis(len(co),'L'))
    b=Box.bounds(l,r);N=settings['initial_bins'];record(dict(ground=info,trial_fourth_order=part['order'],true_parameter=iso['bracket']))
    tabs=[[Table(v,j,N) for v in (A,B,W)] for j in range(N)]
    last=None
    for depth in settings['refinement_depths']:
        n=N*(1<<depth);peaks=[0,0,0];integral=ZERO
        for i in range(n):
            cell=on_cell(Q(i,n),Q(i+1,n),tabs[i//(1<<depth)],b,ea,eb)
            for j in range(3):peaks[j]=max(peaks[j],cell[j].mag())
            integral+=cell[3]/n
        integral=2*integral
        remainder=Q(16*peaks[0]*(peaks[1]+peaks[2]),DEN*DEN)
        final=integral+Box.bounds(-remainder,remainder)
        last=dict(cells=n,U_upper=str(Q(peaks[0],DEN)),Z_upper=str(Q(peaks[1],DEN)),Y_upper=str(Q(peaks[2],DEN)),
                  polynomial_trial_integral=integral.serialized(),fourth_mode_absolute_error=str(remainder),
                  whole_cubic=final.serialized(),excludes_zero=final.a>0 or final.b<0)
        record(last)
        if last['excludes_zero']:break
    return last
