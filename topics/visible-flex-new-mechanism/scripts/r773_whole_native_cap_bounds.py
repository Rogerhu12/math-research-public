"""Whole omitted R745 cells, all angles: native vertical fields and the actual cubic-Hermite horizontal velocity."""
from math import factorial
import numpy as np
from r734_true_dyadic_tail import I,D,ZERO,ONE,B,monotone_trans
from r735_paid_tail_beta_envelope import cap_mode
from r748_deep_height_sector import (
    hi,f64,vec,plus,times,pair,total,add,product,inverse,root,invnorm,qmax
)


def cost(profiles,s,depth,donor):
    answer={}
    rho=I(15)/44 if s==-1 else ONE
    for j in (2,3):
        c=cap_mode(j,s,profiles.native.original,donor)
        vals=[ZERO]*3;k=j*j;low=B-ONE/512
        for n in range(depth,max(c['N'],depth)+1):
            length=ONE/(512*2**n)
            q=c['cell'][n] if n<c['N'] else c['tail']/(32**(n-c['N']))
            f=2*q;offset=64*q/length;fr=(k*f/low+offset)/rho
            log=monotone_trans(1024/length**2,'ln')
            frr=(10/length+I(15)*B*log/(4*length**2))*offset/rho**2
            vals=[qmax(p,q) for p,q in zip(vals,(f,fr,frr))]
        fac=f64(abs(profiles.positive_cut[s,j]))*f64(1. if s==-1 else abs(profiles.ratios[j]))
        answer[str(j)]=[str((fac*t).hi) for t in vals]
    return answer


def one(s,sp,x,prep,depth,table,center):
    rho=I(15)/44 if s==-1 else ONE;r0=I('.0749');r1=I('.2201')
    nominal=ONE/(512*2**depth);width=rho*nominal+I('1e-16');short=rho*nominal-I('1e-16')
    # Adjacent dyadic cell covers circular conversion of an exact edge to binary.
    length=2*nominal;w=8*length**3
    wp=8*(5*length**2+I(15)/4*B*length*monotone_trans(1024/length**2,'ln'))/rho
    co=x[8:].reshape(len(sp.ids),2*sp.k+1)
    delta=min((f64(b)-f64(a)).lo for a,b in zip(sp.r,sp.r[1:]))
    waves=[0]+[u for j in range(1,sp.k+1) for u in (j,j)]
    max4=[1920*sum((f64(float(np.max(abs(co[:,i]))))*int(j)**k for i,j in enumerate(waves)),ZERO)/I(delta)**4
          for k in range(4)]
    amp={(d,k):hi(max4[k]*width**(4-d)/factorial(4-d)) for d in range(3) for k in range(4)}
    for m,j in enumerate((2,3)):
        p=sum((f64(q)*f64(y) for q,y in zip(prep.bc,co[:,2*j-1])),ZERO)
        am=(f64(x[6+m])-p/f64(prep.cut[m]))/f64(prep.peak[m])
        for d in range(3):
            for k in range(4):amp[d,k]+=I(am.norm())*I(table[str(j)][d])*j**k
    amp[0,0]+=width*w; amp[1,0]+=w; amp[2,0]+=wp
    # Upper angle bound applies only after the genuine full-pose admission in the reader.
    tilt=I('.281') if s==-1 else ZERO
    ur=pair((tilt,)*3,tuple(amp[1,k] for k in range(3)))
    urr=pair(vec(ZERO),tuple(amp[2,k] for k in range(3)))
    up=pair((tilt*r1,)*3,tuple(amp[0,k+1] for k in range(3)))
    E=pair(vec(ONE),vec(w*w));Ei=pair(vec(ONE),vec(w*w));Ep=pair(vec(ZERO),vec(2*w*wp))
    # Flat tilted base contributes sin(theta)^2 at every true angular label.
    dg=amp[1,0]+amp[0,1]/r0
    s2=(tilt+dg)**2
    if s2.hi>D('.19'):
        return dict(available=False,side=s,reason='True deep graph margin insufficient.')
    lo=I('.89');A2=add(E,product(ur,ur));Av=root(A2,lo)
    n2=add(pair(vec(ONE)),add(product(product(ur,ur),Ei),product(product(up,up),pair(vec(1/r0**2)))))
    nv=root(n2,lo);gamma=product(product(Ep,Ei),pair(vec(ONE/2)))
    hrr=add(urr,product(ur,gamma));sqe=root(E,ONE)
    Bp=product(product(product(product(sqe,up),hrr),pair(vec(ONE/r0))),
               product(inverse(A2,lo**2),inverse(nv,lo)))
    ar=product(add(Ep,product(pair(vec(I(2))),product(ur,urr))),inverse(product(pair(vec(I(2))),Av),2*lo))
    # Exact integral of linear B_h across the final single cell; B at the true rim is zero.
    d0,d1,d2=[width*z/2 for z in total(Bp)]
    p1,p2=I(2),I(3);q1=p1+d1;q2=p2+d2
    P=pair((ONE,p1,p2+p1*p1),(d0,d0*q1+d1,d0*(q2+q1*q1)+d2+(p1+q1)*d1))
    vv=product(Av,P)[1]
    acc=total(add(product(ar,P),product(product(Av,Bp),P)))
    speed=[x+I(4)*width*y/27 for x,y in zip(vv,acc)]
    pos=width*speed[0]+amp[0,0];dR=speed[0]+amp[1,0]
    dT=(width*speed[1]+amp[0,1])/r0;dRR=I('1.5')*vv[0]/short+acc[0]+amp[2,0]
    dRT=(speed[1]+amp[1,1])/r0;dTT=(width*speed[2]+amp[0,2])/r0**2
    dg=dR+dT;dn0=dg+dR*dT
    if max(dg.hi,dn0.hi)>=D('.4'):
        return dict(available=False,side=s,reason='Actual Hermite tangent bound too wide.')
    dn=2*dn0/(1-dn0);k=(qmax(dRR,dTT+dn/r0)+dRT+dn/r0)/(1-dg)**2
    eta=w*w+2*dg+dg*dg
    if s==-1:
        cx,cy,cz=(f64(z) for z in center);off=monotone_trans(cx**2+cy**2,'sqrt')
    else:off=cz=ZERO
    rad=(I('.075')+width if s==-1 else I('.22'))+off+pos
    height=(I('.075')+width)*tilt+pos;low=cz-height;high=cz+height;z=-low-I('.045')
    wall=rad+(I('2.914') if z.hi>=0 else I('2.9'))*z+I('.18492')
    ok=((3*k).hi<100 and dn.hi<D('.2') and (rad+I('.06')).hi<D('.28499') and wall.hi<D('.4215'))
    return dict(available=bool(ok),side=s,principal_curvature_upper=str(k.hi),
       normalized_metric_operator_upper=str(eta.hi),normal_displacement_upper=str(dn.hi),
       max_radius_upper=str(rad.hi),minimum_z_lower=str(low.lo),maximum_z_upper=str(high.hi),
       position_perturbation_upper=str(pos.hi),side_left_upper=str(wall.hi),
       true_vertical_and_hermite_two_jet_errors=[str(t.hi) for t in [dR,dT,dRR,dRT,dTT]],
       mathematical_field_only=True,literal_IEEE_and_remaining_primitive_error_included=False)
