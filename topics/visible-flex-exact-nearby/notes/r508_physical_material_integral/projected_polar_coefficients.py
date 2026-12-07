"""Physical coefficient differences on a positive collar of the R556 nonlinear solution."""
from r508_material_scalar import Ball
from material_positive_poisson import hi
from strong_polar_conormal import Size,top,sup


def coefficient_fees(u,k,w,W,S,C,M,p,a,ca,ma,ct,mt,domain,l,r):
    ids=[i for i in range(len(domain['bounds'])) if domain['cuts'][i]<=r and l<=domain['cuts'][i+1]]
    if not ids or min(l,r)<domain['cuts'][0] or max(l,r)>domain['cuts'][-1]:raise ValueError('R539 radial jet domain')
    e=[Ball(max(domain['bounds'][i][j] for i in ids))*2.2400000000001 for j in range(6)]
    J=w*w;wm=top(w.rng());ji=top(J.rng().recip());ui=top(u.rng());km=top(k.rng())
    dw=Ball(1.67e-10 if r>=4.647 else 0.);dj=2.001*dw
    active=r>=4.647 and l<=6.757
    du=Ball(1.88e-9 if active else 0.);dk=Ball(3.34e-7 if active else 0.)
    P=sup(p,96);A=sup(a,97)
    dp=wm*(e[1]+2.048e-11);da=wm*(e[2]+2.437e-12);dv=e[0]+2.85e-12
    b0=Ball(7.526);m0=Ball(1.143);s0=Ball(8.153)
    dS=(e[3]+1.0061e-9)*(1+dj)+dj*(s0+1)+ji*(1+dj)*du*(P+dp)
    db=(e[5]+1.0061e-9)*(1+dj)+dj*(b0+1)+ji*(1+dj)*du*(P+dp)
    dm=(e[4]+1.0061e-9)*(1+dj)+dj*m0+ji*(1+dj)*du*(A+da)
    dq=(e[3]+1.0061e-9)*wm*wm+ui*dp
    pa0=wm*wm*m0+ui*A
    ct0=sup(ct,99);mt0=sup(mt,99);ca0=sup(ca,99);ma0=sup(ma,99)
    # The entire scalar addition has true physical degree nine; the zero-shell
    # quintic used here is the m=3 column. Subscript t is material conformal time.
    inv=ji*(1+dj)
    dba=inv*(81*da+9*(ui+du)*dp+du*pa0)+dj*ca0
    dma=inv*(81*dp+9*(ui+du)*da+du*(wm*wm*(b0+1)+ui*P))+dj*ma0
    dbt=inv*(81*dp+(km+dk)*dp+dk*P+(ui+du)*dq+du*(wm*wm*(s0+1)+ui*P))
    dbt+=dj*(ct0+2*ui*(b0+1))+2*(ui+du)*db+2*du*(b0+1)
    dmt=inv*(9*dq+(km+dk)*da+dk*A+9*(ui+du)*dp+du*pa0)
    dmt+=dj*(mt0+2*ui*m0)+2*(ui+du)*dm+2*du*m0
    b=b0+db;ms=m0+dm;ss=s0+dS
    B=Size(b,ct0+dbt,ca0+dba,db,dbt,dba)
    Y=Size(ms,mt0+dmt,ma0+dma,dm,dmt,dma)
    dW=2*dv+inv*((2*P+dp)*dp+(2*A+da)*da)+dj*ji*(P*P+A*A)
    dWt=2*(dp*ss+P*dS+da*ms+A*dm);dWa=2*(dp*ms+P*dm+da*b+A*db)
    Z=Size(4.426,2*((P+dp)*ss+(A+da)*ms),2*((P+dp)*ms+(A+da)*b),dW,dWt,dWa)
    wi=Ball(.630).recip();wi12=wi.sqrt();wi32=wi*wi12
    bi=Ball(.386).recip();bid=B.reciprocal_power(bi,1.,bi)
    ai=Z.reciprocal_power(wi,1.5,wi32)
    dK=inv*dk+dj*ji*km
    AX=B*ai;BX=Y*ai
    EX=Y*Y*bid*ai+Size(km*ji+dK,d=dK)*bid*Z.reciprocal_power(wi,.5,wi12)
    df=b*dS+s0*db+(ms+m0)*dm+4.426*dK+km*ji*dW
    dfmax=Ball(.0006);jm=wm*wm*(1+dj)
    dV=(2*dk+3*jm*wi*df+3*wm*wm*dj*wi*dfmax)*wi32
    dV+=(3*(km+dk)+7.5*jm*wi*dfmax)*wi32*wi*dW
    V=(2*(km+dk)+3*jm*wi*dfmax)*wi32
    return ([AX.d,2*BX.d,EX.d,AX.dt+BX.da,BX.dt+EX.da,dV],
            [AX.v,BX.v,EX.v,AX.t+BX.a,BX.t+EX.a,V],
            (dW,dj,db,dm,wi32))
