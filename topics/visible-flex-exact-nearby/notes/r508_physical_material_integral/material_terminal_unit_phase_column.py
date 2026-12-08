"""Exact rational comparison of the unit pulse load at the explicit lock."""
from fractions import Fraction as Q
def q(x):return Q(str(x))
def main():
    # Explicit geometry on the common 0.014166 support. All differences below
    # are material L2 on this support unless specified as pointwise.
    T,xi,eta=q('.11903'),q('1.699864e-7'),q('8.448e-13')
    e0,e1=q('1.943e-11'),q('1.346e-13')
    d,dp=q(7)**2/q(2048)**2,q(7)/2048
    ld,lp=q('8.45744e-7'),q('.000230740')
    A,Ad,Add=q('2.318'),q('.789'),q('2.8')
    w,iw2,u,pp,aa=q('1.5953'),q('.400'),q('.394'),q('2.101'),q('.183')
    W,iv,C,iC,M,U,K,v,J=q('4.43'),q('.880'),q('1.103'),q('2.125'),q('.183'),q('.044'),q('.041'),q('2.26'),q('.826')
    beta=eta*q('1.236')+xi*d
    lb=eta*q('1.236')*T+xi*ld
    ldb=eta*q('24.2')*T+xi*lp
    lk=eta*q('5.484')*T+xi*T
    dv=e0+e1+xi*ld*A
    pv=e0+e1+xi*lp*A
    av=e0+e1+xi*ld*Ad
    ppang=138*e0+1062*e1+xi*lp*Ad
    aaang=138*e0+1062*e1+xi*ld*Add
    # |e^{+/-2 beta}-1| <= 2.001|beta| at the two endpoints.
    invw=iw2*q('2.001')*lb
    dw2=w*w*q('2.001')*lb
    dC=iw2*(aaang+u*pv+pp*ldb)+q('2.001')*(C+1)*lb
    dM=iw2*(ppang+u*av+aa*ldb)+q('2.001')*M*lb
    dW=2*dv+iw2*(2*pp*pv+2*aa*av)+invw*(pp*pp+aa*aa)
    dJ=q('1.5')*J*iv*dW
    dZ=q('.5')*J*dW
    dK=iw2*lk+q('2.001')*K*lb
    dU=iC*(2*M*dM+W*dK+K*dW+U*dC)
    dD=J*dC+C*dJ
    dS=J*dM+M*dJ
    dG=J*dU+U*dJ
    dP=dp*dZ+dp*A*dD+d*Ad*dS
    dAng=dp*A*dS+d*Ad*dG
    dKJ=J*lk+w*w*K*dJ
    dT=J*(C*pv+pp*dC+M*av+aa*dM)+(pp*C+aa*M)*dJ
    dR=(J*dw2+w*w*dJ)*(U+C)+w*w*J*(dU+dC)+2*(v*dKJ+w*w*K*J*dv)
    dV=2*d*A*dKJ+dp*dT+2*d*dR
    orig=q('5.023091e-11')*(2*d*iC+d*Ad*iw2*iC)
    # The smooth compact multiplier W0 below multiplies the actual raw
    # residual directly, after its X-dependent pieces cancel.
    vtheta=aa
    vtau=pp
    Wt=2*(pp*q('8.3')+aa*M);Wa=2*(pp*M+aa*C)
    Ct=q(3)*q('1.48')/q('.015')+u*(q('8.3')+C)+K*pp
    Ca=q(3)*q('12.26')/q('.015')
    pa=w*w*M+u*aa
    pt=w*w*(q('8.3')+1)+u*pp
    H=d*(3+(6*v+3*A)*iv)+dp*pp*iw2*iC
    Ht=dp*(3+(6*v+3*A)*iv)+d*(6*vtau*iv+(6*v+3*A)*iv*iv*Wt)
    Ht+=pp*iw2*iC+dp*iw2*iC*(pt+2*u*pp+pp*Ct*iC)
    Ha=d*((6*vtheta+3*Ad)*iv+(6*v+3*A)*iv*iv*Wa)
    Ha+=dp*iw2*iC*(pa+pp*Ca*iC)
    actual=q('1.220e-15')*(H+q('1.00001')*T*(Ht+Ha))
    # The three dual slots are orthogonal before pullback to H1.
    regular=q('2.121e-11')
    assert dP*dP+dAng*dAng+dV*dV<regular**2
    total=regular+orig+actual
    assert total<q('2.122e-11')
    return {k:float(z) for k,z in dict(dC=dC,dM=dM,dW=dW,dU=dU,
        P=dP,angular=dAng,value=dV,original=orig,residual=actual,total=total).items()}
if __name__=='__main__':
    import json
    print(json.dumps(main()))
