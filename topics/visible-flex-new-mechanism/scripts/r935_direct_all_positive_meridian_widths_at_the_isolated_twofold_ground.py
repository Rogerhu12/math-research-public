"""Outward enclosures of the exact twofold cubic polynomial across every positive meridian width."""
from fractions import Fraction as Q
from itertools import combinations
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import Box,D,T2,DEN,ZERO,ONE,Table,ground_error,F,basis,combine


def expressions(z,A,B,W,Wp,b,ell):
    S=1-z*z;zz=D(z,S);ss=1-zz*zz;R=ell*(b+(1-b)*zz*zz).sqrt()
    T=-zz*R+ell**2*(1-b)*ss*zz/R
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



def regular_values(z,tabs,b,ell,ea,eb,ordinary):
    aa,bb,ww=[f.values(z,n) for f,n in zip(tabs,(3,3,5))]
    if ordinary:
        zt=T2(z,ONE)
        at=T2(aa[0]+ea,aa[1],aa[2]);bt=T2(bb[0]+eb,bb[1],bb[2])
        wt=T2(*ww[:3]);wp=T2(*ww[1:4]);wpp=T2(*ww[2:5])
    else:
        zt=T2(z)
        at=T2(aa[0]+ea,ea);bt=T2(bb[0]+eb,eb)
        wt=T2(ww[0]);wp=T2(ww[1]);wpp=T2(ww[2])
    return expressions(zt,at,bt,wt,D(wp,(1-zt*zt)*wpp),b,ell)


def enclose_cell(l,r,tabs,b,ell,ea,eb):
    h=(r-l)/2;center=Box.exact((l+r)/2);zr=Box.bounds(l,r)
    cm=regular_values(center,tabs,b,ell,ea,eb,True)
    full=regular_values(zr,tabs,b,ell,ea,eb,True)
    bound=[v.x.meet(c.x+c.d*Box.bounds(-h,h)+v.dd*Box.bounds(0,h*h/2)) for c,v in zip(cm[:3],full[:3])]
    ct=regular_values(center,tabs,b,ell,ZERO,ZERO,True)[3]
    vt=regular_values(zr,tabs,b,ell,ZERO,ZERO,True)[3]
    nuisance=regular_values(zr,tabs,b,ell,ea,eb,False)[3].d.mag()
    avg=ct.x+vt.dd*(h*h/6)+Box(-nuisance,nuisance)
    return bound,avg


def coefficients(obs):
    estimates=[]
    for triple in combinations(obs,3):
        abc=[ZERO,ZERO,ZERO]
        for i,(wi,yi) in enumerate(triple):
            x=wi*wi;roots=[w*w for j,(w,y) in enumerate(triple) if j!=i]
            u,v=roots;c=yi*(x/((x-u)*(x-v)))
            for j,q in enumerate((u*v,-u-v,1)):abc[j]+=q*c
        estimates.append(abc)
    if not estimates:raise ValueError('three enclosed widths required')
    abc=estimates[0].copy()
    for a in estimates[1:]:abc=[u.meet(v) for u,v in zip(abc,a)]
    zero=abc[0].meet(ZERO)
    # Integrate with the proven zero coefficient. Each pair directly encloses slope and intercept.
    for (wi,y),(wj,z) in combinations(obs,2):
        x=wi**2;v=wj**2
        d=(z-y)/(v-x);c=(v*y-x*z)/(v-x)
        abc[1]=abc[1].meet(c);abc[2]=abc[2].meet(d)
    return [zero,abc[1],abc[2]]


def classify(abc,depth):
    a,c,d=abc
    def sgn(v):return 1 if v.a>0 else -1 if v.b<0 else 0
    def at(t):return a*(1-t)**2+c*t*(1-t)+d*t**2
    pending=[(Q(0),Q(1),(a,c/2,d),0)];leaves=[];unresolved=[]
    while pending:
        l,r,co,lev=pending.pop();sign=[sgn(v) for v in co]
        if all(v==1 for v in sign) or all(v==-1 for v in sign):
            leaves.append([str(l),str(r),sign[0]]);continue
        if lev>=depth:
            der=[(co[i+1]-co[i])*(Q(2)/(r-l)) for i in range(2)]
            unresolved.append([str(l),str(r),[v.serialized() for v in co],[v.serialized() for v in der]])
            continue
        u=(co[0]+co[1])/2;v=(co[1]+co[2])/2;h=(u+v)/2;m=(l+r)/2
        pending.extend([(m,r,(h,v,co[2]),lev+1),(l,m,(co[0],u,h),lev+1)])
    # Evaluate endpoints with the original coefficients to avoid repeated interval dependency.
    points=sorted(set(Q(x) for row in leaves+unresolved for x in row[:2]))
    signed=[(x,sgn(at(x))) for x in points if sgn(at(x))]
    roots=[]
    for (l,s),(r,t) in zip(signed,signed[1:]):
        if s*t>=0:continue
        slope0=c-2*a;slope1=2*d-c
        d0=slope0*(1-l)+slope1*l;d1=slope0*(1-r)+slope1*r
        roots.append(dict(compact=[str(l),str(r)],endpoint_signs=[s,t],
                     unique_in_interval=bool(min(d0.a,d1.a)>0 or max(d0.b,d1.b)<0)))
    allsign=set(x[-1] for x in leaves)
    origin=sgn(c);infinity=sgn(d);real_root=None
    if origin*infinity<0:
        real_root=((-c)/d).serialized()
    linear_excluded=bool(origin and origin==infinity)
    return dict(coefficients=[x.serialized() for x in abc],unique_positive_squared_width=real_root,
                exact_horizontal_zero=True,signed_leaves=leaves,unresolved=unresolved,
                positive_width_roots=roots,all_positive_widths_excluded=linear_excluded or (not unresolved and len(allsign)==1))


def run_certificate(h59,h61,h63,cfg,record):
    lo,hi=map(Q,h59['isolation']['bracket'])
    root_cert=h61['result']
    if not(root_cert['excludes_zero'] and h59['isolation']['m4_invertible_range']):
        raise ValueError('wrong exact-root material or width-one enclosure')
    origin=next(v for v in h59['tests'] if Q(v['b'])==lo and v['ground_sign']==-1)
    A,B,ea,eb,g=ground_error(lo,hi,list(map(Q,origin['A'])))
    N=cfg['base_bins'];b=Box.bounds(lo,hi)
    ground=[[Table(v,j,N) for v in (A,B)] for j in range(N)]
    minus=list(map(F,h63['aspect_stress']['split_minus']));plus=list(map(F,h63['aspect_stress']['split_plus']))
    if len(minus)!=len(plus):raise ValueError('asymmetric stored correction orders')
    L=basis(len(plus),'L')
    old=Box.bounds(*map(Q,root_cert['whole_cubic']));obs={Q(1):old}
    record(dict(ground=g,width_one_reused=old.serialized(),source_width_selected=h63['model']))
    widths=[Q(s) for s in cfg['certified_widths']]
    if 1 in widths or len(set(widths))!=len(widths):raise ValueError('overlap with the entered old measurement')
    all_tables={}
    for u in widths:
        W=combine([x/u+u*y for x,y in zip(minus,plus)],L)
        all_tables[u]=[ground[j]+[Table(W,j,N)] for j in range(N)]
    last=None
    for depth in cfg['depths']:
        n=N*2**depth
        for u,tabs in all_tables.items():
            peaks=[0,0,0];integral=ZERO
            for i in range(n):
                vals,mean=enclose_cell(Q(i,n),Q(i+1,n),tabs[i//2**depth],b,u,ea,eb)
                for j in range(3):peaks[j]=max(peaks[j],vals[j].mag())
                integral+=mean/n
            integral=2*integral
            delta=Q(16*peaks[0]*(peaks[1]+peaks[2]),DEN**2)
            final=integral+Box.bounds(-delta,delta)
            if u in obs:final=final.meet(obs[u])
            obs[u]=final
            record(dict(width=str(u),cells=n,integral=integral.serialized(),fourth_error=str(delta),true_cubic=final.serialized()))
        last=classify(coefficients(list(obs.items())),cfg['compact_depth'])
        root2=last['unique_positive_squared_width']
        if root2:
            wl,wr=map(Q,root2)
            # Square a positive comparison to avoid using a floating square root at the true b*.
            last['middle_equatorial_curvature_excludes_one_tenth_mid_diameter']=bool(wl>0 and
                 wl**2*(1-2*hi)**2>100*hi*(1-lo))
            last['sixth_mode_gap']=bool(h63.get('true_sixth_even_gap',{}).get('strict_even_sixth_gap'))
        last['radial_bins']=n;record(last)
        if last['all_positive_widths_excluded'] or (last['unique_positive_squared_width'] and
             last.get('middle_equatorial_curvature_excludes_one_tenth_mid_diameter')):break
    return last
