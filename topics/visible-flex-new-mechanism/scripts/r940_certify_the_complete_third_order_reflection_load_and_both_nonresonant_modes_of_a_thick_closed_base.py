"""Enclose the two reflection loads of one complete positive-disk meridian.

The polar integral is evaluated after symbolic factorization at the regular
pole. The physical meridian uses a Taylor method with a Picard tube for its
last coefficient. Runs with a wide parameter box may report an inconclusive
enclosure. All successful signs are stored separately from numerical hints.
"""
import json
import sys
from pathlib import Path
from flint import arb, arb_series, ctx

ctx.prec=150
ctx.cap=10
Q=arb
R=Q('2.6801314693134652')
a=Q(11)/20
V=Q(13)/10
B=2*a*(1-a*a)/R
theta0=-((1-3*a*a)/(1-a*a)).asin()
c1=theta0+V*B**2*R/(4*theta0.cos()*(1-a*a)**4)

def box(lo,hi):
    lo,hi=Q(lo),Q(hi)
    return (lo+hi)/2+Q(0,(hi-lo).abs_upper()/2)

def factor(r,n):
    x=2*r*r
    h=Q(1)
    hp=Q(0)
    coef=Q(1)
    power=Q(1)
    for j in range(1,96):
        coef=coef*(Q(n+1)/2+j-1)*(Q(n-2)/2+j-1)/((n+j)*j)
        hp+=j*coef*power
        power*=x
        h+=coef*power
    # The next ratio in the differentiated series is also bounded by .7:
    # for n=4,6, j>=96, (j+n/2+1)(j+n/2-1)/((j+n+1)j)<1.1.
    if not x.abs_upper()<Q('.61'):
        raise ArithmeticError("positive disk leaves series domain")
    nxt=coef*(Q(n+1)/2+95)*(Q(n-2)/2+95)/((n+96)*96)
    h+=Q(0,(nxt*power*x).abs_upper()/Q('.3'))
    hp+=Q(0,(96*nxt*power).abs_upper()/Q('.3'))
    return h,hp

def polar(r):
    t=r*r
    g=(1-2*t).sqrt()
    fb=2*(1-t)/B
    fd=(1-3*t)/(2*g)
    fdd=-B*(1-t)/(8*g**4)
    dr=4*g/B
    first=-8/(3*B)
    up=-2/g
    ww=-(3*fd*first+fb*up)/4
    ax=(Q(9)/4*t*first**2+4*ww**2)/(4*fb)
    axd=(Q(9)/2*t*first*up-8*ww*fd*up)/(4*fb)-ax*fd/fb
    c0=up**2*(Q(5)/4*t+fd**2)/2
    ub=-2/(3*B)
    vb=-ub
    wb=-1/(2*B*g)
    udb=3*ub/dr
    vdb=-udb
    wd=-t*(4/g+2*t/g**3)/(2*B*dr)
    h,hp=factor(r,4)
    gh=5*h+4*t*hp
    uh=t*h
    udh=t*gh/dr
    wh=-(15*fd*h+fb*gh/dr)/16
    def integrand(u,v,w,ud,vd,w_d,hom):
        u0=Q(0) if hom else -ax
        u0d=Q(0) if hom else -axd
        w0d=Q(0) if hom else -fd*u0d-c0/2
        rt=-Q(3)/2*first
        zt=-2*ww
        rt4=-4*u-v
        zt4=-4*w
        aq=rt*rt4+zt*zt4
        cq=2*up*(t*(u0d+ud/2-vd/4)-fd*(w0d+w_d/2))
        bq=t*(up*(rt4-u0+(u+4*v)/2-fd*zt4)/2+rt*(u0d-ud/2))+zt*(w0d-w_d/2)
        return r**3*dr*(2*first/fb*(cq+t*fdd*aq/fb)-2*(up/fb-first*fd/fb**2)*bq)
    ib=integrand(ub,vb,wb,udb,vdb,wd,False)
    ih=integrand(uh,-uh/4,wh,udh,-udh/4,-fd*udh,True)
    n=6
    h6,hp6=factor(r,n)
    u6=r**7*h6
    ud6=r**5*(7*h6+4*t*hp6)/dr
    p6=(r**6*fd*h6-r*fb*ud6)/36
    return [r**3*first,r*up,r**3*(ub-ax),r**4*wb+t*fd*ub,
            r**5*h,r**4*wh+r**4*fd*h,ib,ih,u6,p6]

def exact_polar_integrals(r):
    t=r*r
    g=(1-2*t).sqrt()
    f=2*r*(1-t)/B
    dr=4*r*g/B
    fd=(1-3*t)/(2*r*g)
    A=-8*r**3/(3*B)
    U=-2*r/g
    W=-(3*fd*A+f*U)/4
    a0=(Q(9)/4*A**2+4*W**2)/(4*f)
    ad=(Q(9)/2*A*U-8*W*fd*U)/(4*f)-a0*fd/f
    c0=U**2*(Q(5)/4+fd**2)/2
    u0=-a0
    ud0=-ad
    wd0=-fd*ud0-c0/2
    u4=-2*r**3/(3*B)
    ud4=-2*t/(B*dr)
    v4=-u4
    vd4=-ud4
    w4=-t*t/(2*B*g)
    wd4=-(4*r**3/g+2*r**5/g**3)/(2*B*dr)
    rt=-Q(3)/2*A
    zt=-2*W
    rt4=-4*u4-v4
    zt4=-4*w4
    aq=rt*rt4+zt*zt4
    aqd=-Q(3)/2*U*rt4+rt*(-4*ud4-vd4)+2*fd*U*zt4-4*zt*wd4
    bq=U*(rt4-u0+(u4+4*v4)/2-fd*zt4)/2+rt*(ud0-ud4/2)+zt*(wd0-wd4/2)
    # The explicit donor has u3=(2/3)A, so its Wronskian with A vanishes.
    particular=-2*A*bq/f+A*(aqd/(2*f)-aq*fd/(2*f**2))-U*aq/(2*f)
    # The coefficients of both u4 and u4' in the polar integrand vanish
    # identically for a homogeneous fourth mode (see the calculation note).
    return particular,Q(0)

def mer(t,x,y,z):
    f,A,U,bb,pb,bh,ph,Ib,Ih,b6,p6=x
    v=t/V
    w=1-v
    theta=theta0*w**4+4*c1*v*w**3+6*y*v*v*w*w+4*z*v**3*w
    k=4*((c1-theta0)*w**3+3*(y-c1)*v*w*w+3*(z-y)*v*v*w-z*v**3)/V
    cs=theta.cos()
    sn=theta.sin()
    fd=-sn/cs
    fdd=-k/(cs**3)
    W=-(3*fd*A+f*U)/4
    aa=(Q(9)/4*A*A+4*W*W)/(4*f)
    ad=(Q(9)/2*A*U-8*W*fd*U)/(4*f)-aa*fd/f
    c0=U**2*(Q(5)/4+fd**2)/2
    c4=U**2*(Q(3)/4+fd**2)/2
    b4=U*(-Q(3)/2*A+2*fd*W)/2
    def lower(b,p,hom):
        u0=0 if hom else -aa
        u0d=0 if hom else -ad
        w0d=0 if hom else -fd*u0d-c0/2
        u4=b if hom else b+aa
        v4=-b/4
        w4=p-fd*u4
        bd=(fd*b-16*p+(0 if hom else 4*b4))/f
        pd=fdd*u4-(0 if hom else c4/2)
        ud=bd if hom else bd+ad
        vd=-bd/4
        wd=-fd*ud-(0 if hom else c4/2)
        rt=-Q(3)/2*A
        zt=-2*W
        rt4=-4*u4-v4
        zt4=-4*w4
        aq=rt*rt4+zt*zt4
        cq=2*U*(u0d+ud/2-vd/4-fd*(w0d+wd/2))
        bq=U*(rt4-u0+(u4+4*v4)/2-fd*zt4)/2+rt*(u0d-ud/2)+zt*(w0d-wd/2)
        di=2*A/f*(cq+fdd*aq/f)-2*(U/f-A*fd/f**2)*bq
        return cs*bd,cs*pd,cs*di
    db,dp,di=lower(bb,pb,False)
    dh,dq,dj=lower(bh,ph,True)
    return [-sn,cs*U,3*k*A/(f*cs**2),db,dp,dh,dq,di,dj,
            cs*(fd*b6-36*p6)/f,cs*fdd*b6]

def coefficients(fn,t,x,y,z,order):
    values=[[v] for v in x]
    ta=arb_series([t,1],prec=order+1)
    for j in range(order):
        state=[arb_series(v,prec=order+1) for v in values]
        rhs=fn(ta,state,y,z)
        for v,d in zip(values,rhs):
            v.append(d[j]/(j+1))
    return values

def step(fn,t,x,y,z,h,order):
    domain=box(t,t+h)
    short=box(0,h)
    first=fn(t,x,y,z)
    radii=[2*h*(1+d.abs_upper()) for d in first]
    for _ in range(16):
        guard=[v+Q(0,rad) for v,rad in zip(x,radii)]
        test=fn(domain,guard,y,z)
        if not all(v.is_finite() for v in test):
            raise ArithmeticError("Picard tube has left the coefficient domain")
        if all(rad>h*d.abs_upper() for rad,d in zip(radii,test)):
            break
        radii=[2*h*(1+d.abs_upper()) for d in test]
    else:
        raise ArithmeticError("Picard iteration tube failed")
    guard=[v+short*d for v,d in zip(x,test)]
    center=coefficients(fn,t,x,y,z,order-1)
    remainder=coefficients(fn,domain,guard,y,z,order)
    result=[]
    for ci,ri in zip(center,remainder):
        v=ri[-1]
        for c in reversed(ci):
            v=c+h*v
        result.append(v)
    return result

def shoot(fn,x,y,z,steps,order):
    h=V/steps
    for i in range(steps):
        x=step(fn,h*i,x,y,z,h,order)
    return x

def profile(t,y,z):
    v=t/V
    w=1-v
    theta=theta0*w**4+4*c1*v*w**3+6*y*v*v*w*w+4*z*v**3*w
    k=4*((c1-theta0)*w**3+3*(y-c1)*v*w*w+3*(z-y)*v*v*w-z*v**3)/V
    return theta,k,v,w

def first_only(t,x,y,z):
    f,A,U=x
    theta,k,v,w=profile(t,y,z)
    c=theta.cos()
    return [-theta.sin(),c*U,3*k*A/(f*c**2)]

def variational(t,x,y,z):
    f,A,U,fY,AY,UY,fZ,AZ,UZ=x[:9]
    b4,p4,b6,p6=x[9:]
    theta,k,v,w=profile(t,y,z)
    c=theta.cos()
    s=theta.sin()
    fd=-s/c
    fdd=-k/c**3
    invf=1/f
    invc=1/c
    def response(df,dA,dU,dt,dk):
        # python-flint 0.8.0 cannot divide an identically zero power series
        # by another series. Form the nonzero coefficient reciprocals once.
        return [-c*dt,c*dU-s*dt*U,3*(dk*A+k*dA-k*A*df*invf+2*k*A*s*dt*invc)*invf*invc**2]
    return [-s,c*U,3*k*A/(f*c**2),
            *response(fY,AY,UY,6*v*v*w*w,12*v*w*(1-2*v)/V),
            *response(fZ,AZ,UZ,4*v**3*w,4*v*v*(3-4*v)/V),
            c*(fd*b4-16*p4)/f,c*fdd*b4,c*(fd*b6-36*p6)/f,c*fdd*b6]

def maxmin(bounds,record):
    for k,x in record.items():
        bounds[k]=x if k not in bounds else bounds[k].union(x)

def report(label,values):
    print(label,json.dumps({k:str(v) for k,v in values.items()}),flush=True)

def geometry(y,z,N):
    dv=V/N
    zero=Q(0)
    f=R
    desc=zero
    rings=[]
    bounds={}
    for j in range(N):
        th,k,_,_=profile(box(j*dv,(j+1)*dv),y,z)
        c,w=th.cos(),th.sin()
        ff=f-box(0,dv)*w
        dd=desc+box(0,dv)*c
        rings.append((ff,dd,c,-w))
        maxmin(bounds,{'abs_curvature':k.abs_upper().union((c/ff).abs_upper())})
        f-=dv*w
        desc+=dv*c
    height=desc
    for f,d,nr,nz in rings:
        h=height-d
        maxmin(bounds,{'norm':(f*f+h*h).sqrt(),'support':nr*f+nz*h})
    pole_height=2*(1-(1-2*a*a)**Q('1.5'))/(3*B)
    for j in range(N):
        r=box(j*a/N,(j+1)*a/N)
        t=r*r
        dd=(1-2*t).sqrt()
        f=2*r*(1-t)/B
        h=height+pole_height-2*(1-dd**3)/(3*B)
        nr=2*r*dd/(1-t)
        nz=(1-3*t)/(1-t)
        maxmin(bounds,{'norm':(f*f+h*h).sqrt(),'support':nr*f+nz*h,
                       'abs_curvature':(B/((1-t)**2*dd)).abs_upper()})
    return bounds

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    output=Path(cfg.get('output','reflection-cubic-certificate.json'))
    records={}
    def save():
        output.write_text(json.dumps(records,indent=2))
    edge=polar(a)
    if cfg.get('new_eighth_mode_only'):
        return eighth_mode(cfg,output)
    prior=Path('prior/reflection-cubic-certificate.json')
    if cfg.get('resume_certificate'):
        return resume_rectangle(cfg,edge,output,prior)
    IB,IH=exact_polar_integrals(a)
    report('CERTIFIED_POLAR_CUBIC_INTEGRALS',{'particular':IB,'unit_fourth':IH})
    records['polar']=[str(IB),str(IH)]
    save()
    xfull=[R,*edge[:6],IB,IH,*edge[8:]]
    xmode=[R,edge[0],edge[1]]
    xvar=[*xmode,*([Q(0)]*6),edge[4],edge[5],edge[8],edge[9]]
    ns,order=cfg['steps'],cfg['order']
    y0,y1=map(Q,cfg['Y_bounds'])
    z0,z1=map(Q,cfg['Z_bounds'])
    geo=geometry(box(y0,y1),box(z0,z1),cfg['geometry_cells'])
    report('CERTIFIED_WHOLE_BASE_GEOMETRY',geo)
    r=Q('.62')
    geo_pass=bool(geo['norm']<5*r and r*geo['abs_curvature']<1 and geo['support']>r)
    records['whole_geometry']={k:str(v) for k,v in geo.items()}
    records['whole_geometry']['passed']=geo_pass
    save()
    # At each fixed endpoint certify a focused second harmonic in the narrow
    # listed Z box, then evaluate the cubic on that entire box.
    endpoints=[]
    for y,zlo,zhi in cfg['endpoint_foci']:
        y,lo,hi=Q(y),Q(zlo),Q(zhi)
        ul=shoot(first_only,xmode,y,lo,ns,order)[2]
        ur=shoot(first_only,xmode,y,hi,ns,order)[2]
        final=shoot(mer,xfull,y,box(lo,hi),ns,order)
        cub=final[7]-final[4]*final[8]/final[6]
        result={'left_U':ul,'right_U':ur,'I3':cub,'p4':final[6],'p6':final[10]}
        report('CERTIFIED_ENDPOINT_REFLECTION',result)
        endpoints.append((ul,ur,cub))
        records.setdefault('endpoints',[]).append({k:str(v) for k,v in result.items()})
        save()
    y0,y1=map(Q,cfg['Y_bounds'])
    z0,z1=map(Q,cfg['Z_bounds'])
    ul=shoot(first_only,xmode,y1,z0,ns,order)[2]
    ur=shoot(first_only,xmode,y0,z1,ns,order)[2]
    report('CERTIFIED_MONOTONE_CORNER_SIGNS',{'left_U':ul,'right_U':ur})
    certify_rectangle(cfg,records,save,xvar,y0,y1,z0,z1,ul,ur,endpoints)

def certify_rectangle(cfg,records,save,xvar,y0,y1,z0,z1,ul,ur,endpoints):
    # A monotone connected focus branch suffices. Verify positive U_Y and U_Z
    # and fourth/sixth nonresonance on the whole box by adaptive subdivision.
    pending=[(y0,y1,z0,z1,0)]
    accepted=0
    bounds={}
    unresolved=[]
    while pending:
        l,h,b,t,depth=pending.pop()
        try:
            f=shoot(variational,xvar,box(l,h),box(b,t),cfg['variational_steps'],cfg['variational_order'])
            positive=all(f[i]>0 for i in (5,8,10,12))
        except ArithmeticError:
            positive=False
        if positive:
            accepted+=1
            maxmin(bounds,{'U_Y':f[5],'U_Z':f[8],'p4':f[10],'p6':f[12]})
        elif depth>=cfg['parameter_depth']:
            unresolved.append([str(l),str(h),str(b),str(t)])
        elif depth%2==0:
            m=(l+h)/2
            pending.extend([(l,m,b,t,depth+1),(m,h,b,t,depth+1)])
        else:
            m=(b+t)/2
            pending.extend([(l,h,b,m,depth+1),(l,h,m,t,depth+1)])
    proof=bool(not unresolved and ul<0 and ur>0 and
               all(l<0 and h>0 for l,h,c in endpoints) and
               endpoints[0][2]>0 and endpoints[1][2]<0)
    records.update(positive_boxes=accepted,unresolved=unresolved,zero_exists=proof,
                   positive_jet_bounds={k:str(v) for k,v in bounds.items()})
    save()
    print('CUBIC_AND_LINEAR_COMPLETE_REFLECTION_ZERO',proof,'boxes',accepted,'unresolved',len(unresolved),flush=True)

def resume_rectangle(cfg,edge,output,prior):
    records=json.loads(prior.read_text())
    if 'endpoints' not in records or len(records['endpoints'])!=2:
        raise ValueError('incomplete source certificate')
    def save():
        output.write_text(json.dumps(records,indent=2))
    ends=[(Q(r['left_U']),Q(r['right_U']),Q(r['I3'])) for r in records['endpoints']]
    if not all(l<0 and h>0 for l,h,I in ends):
        raise ValueError('the restored second-mode intervals do not bracket a root')
    y0,y1=map(Q,cfg['Y_bounds'])
    z0,z1=map(Q,cfg['Z_bounds'])
    ul,ur=map(Q,cfg['directed_corner_log'])
    xvar=[R,edge[0],edge[1],*([Q(0)]*6),edge[4],edge[5],edge[8],edge[9]]
    if not records['whole_geometry']['passed']:
        G={}
        for i in range(4):
            for j in range(4):
                yy=box(y0+(y1-y0)*i/4,y0+(y1-y0)*(i+1)/4)
                zz=box(z0+(z1-z0)*j/4,z0+(z1-z0)*(j+1)/4)
                maxmin(G,geometry(yy,zz,cfg['geometry_cells']))
        r=Q('.62')
        passed=bool(G['norm']<5*r and r*G['abs_curvature']<1 and G['support']>r)
        records['whole_geometry']={k:[str(v.lower()),str(v.upper())] for k,v in G.items()}
        records['whole_geometry']['passed']=passed
    print('RESTORED_DIRECTED_CUBIC_ENDPOINTS_AND_BASE_GEOMETRY',records['endpoints'],records['whole_geometry'],flush=True)
    save()
    certify_rectangle(cfg,records,save,xvar,y0,y1,z0,z1,ul,ur,ends)

def eighth_mode(cfg,output):
    n=8
    h,hp=factor(a,n)
    u=a**(n+1)*h
    d_r=4*a*(1-2*a*a).sqrt()/B
    ud=a**n*((n+1)*h+4*a*a*hp)/d_r
    fd=(1-3*a*a)/(2*a*(1-2*a*a).sqrt())
    x=[R,u,(fd*u-R*ud)/(n*n)]
    def derivative(t,x,y,z):
        f,b,p=x
        ph,k,_,_=profile(t,y,z)
        c=ph.cos()
        invf=1/f
        invc=1/c
        return [-ph.sin(),(-ph.sin()*b-n*n*c*p)*invf,-k*b*invc**2]
    y0,y1=map(Q,cfg['Y_bounds'])
    z0,z1=map(Q,cfg['Z_bounds'])
    pending=[(y0,y1,z0,z1,0)]
    bins=0
    combined=None
    unresolved=0
    while pending:
        yl,yh,zl,zh,depth=pending.pop()
        try:
            final=shoot(derivative,x,box(yl,yh),box(zl,zh),cfg['variational_steps'],cfg['variational_order'])
            positive=final[2]>0
        except ArithmeticError:
            positive=False
        if positive:
            combined=final[2] if combined is None else combined.union(final[2])
            bins+=1
        elif depth>=cfg['parameter_depth']:
            unresolved+=1
        elif depth%2==0:
            m=(yl+yh)/2
            pending.extend([(yl,m,zl,zh,depth+1),(m,yh,zl,zh,depth+1)])
        else:
            m=(zl+zh)/2
            pending.extend([(yl,yh,zl,m,depth+1),(yl,yh,m,zh,depth+1)])
    result={'parameter_cells_proved':bins,'unresolved':unresolved,'p8_bound':None if combined is None else [str(combined.lower()),str(combined.upper())]}
    output.write_text(json.dumps(result,indent=2))
    print('DIRECTED_NEW_EIGHTH_MODE_ONLY',json.dumps(result),flush=True)

if __name__=='__main__':
    main()
