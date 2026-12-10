"""Exterior arms of the original R607 controls, gauges and scalar phase."""
from fractions import Fraction as F
from decimal import Decimal, localcontext

from r634_whole_meridian_far_arms import q, rt, exp_bounds, expu
from r634_complete_optical_head_feedback import far, real_both, sixth

J0=114688
def display(x):
    with localcontext() as ctx:
        ctx.prec=12
        return str(Decimal(x.numerator)/Decimal(x.denominator))
def fourhead(side,radius,logb):
    # Exact upper bounds from the same R607 four-head comparison.
    b=(q('8.248127'),q('1.057009'))[side]
    m=(q('.8103879867'),q('.9015611125'))[side]
    M=(q('1.529222600'),q('1.139416560'))[side]
    a=(q('5.75'),q('7.81'))[side]
    assert exp_bounds(a)[0]>q('1.671')/(b*(q('.00384893')-q('.0032')))
    assert exp_bounds(logb)[0]>q('.000865')/(q('.000865')-radius)
    z=q('1.031')
    d=z*z*radius*b*expu(z*radius/q('.0032')*a)+M*(expu(q('.0305')*logb)-1)
    return m-d,M+d
# Physical shooting outputs, south/north observing end, in original units.
BASE=((q('8.316e-13'),q('1.056e-13')),
      (q('2.064e-15'),q('3.504e-16')),
      (q('9.137e-25'),q('1.395e-23')),
      (rt(F(2))*q('1.407e-17'),rt(F(2))*q('2.616e-18')),
      (q('2.064e-15')*6/(66*q('1.561')),q('3.504e-16')*6/(66*q('1.561'))))
def old_price(slot,side,J):
    a=3*(q('.000284'),q('.000281'))[side]
    if J<=J0:
        return 2*BASE[slot][side]*(F(J0,J)**2)*expu(a*(J0-J))
    return 2*BASE[slot][side]*rt(F(J,J0))/exp_bounds(a*(J-J0))[0]

def phase_state():
    assert expu(q('.267335668'))<q('1.307')
    assert q('.00044')*q('1.307')<q('.000585')
    northern=fourhead(1,q('.00070'),q('1.66'))[0]
    assert northern*q('.00070')>q('.000585') and northern>q('.80')
    # Covers the 0.43 rational and the original nearest binary float.
    r=q('.431'); eg=expu(q('.015'))
    assert 2*(1-q('.429')**2)*eg/(1-r*eg)**2<6
    t=q('5.74')
    assert q('5.227')/q('.9109')<t
    assert t*q('1.307')/q('.80')<q('9.38')
    jac=F(256)
    assert 2*q('9.38')**2<jac
    # c is either characteristic speed, c0 is the physical material drift.
    c=(q('1.476')+q('.961')*rt(q('7.278'))/q('1.0019'))/q('.242')
    assert c<17
    gross=20000
    assert jac/q('.242')*max(1,c,c*q('.390')+q('1.6')/q('.78'),
                             q('.390')+q('.75')/q('.78'),1/q('.78'))<gross
    diff=3*t/q('.000020')
    first=gross*(1+diff)
    assert q('1.476')/q('.242')<q('6.10')
    c0=q('6.10')
    pp=gross+diff*first*(1+c0)
    y=(q('7.278')*rt(q('7.278'))/q('.242'))*first
    P=rt(q('1.593')*q('7.278'))*q('2.011')*pp
    Y=3*y/(q('.000020')*q('.78'))
    return max(P,Y,q('1.3')*y/q('.78'))

def terminal(side,J,U,b,alpha):
    e=q('2.71828'); kt=(25,60)[side]; mu=(398,1034)[side]
    l=q('.000085'); y=q('4.3')*U;p=q('2.5')*U
    ly=rt(F(2))*y*rt(1/l+l/3+kt*l*l*(3*rt(F(2))/(e*(b-alpha)))**2/12)
    l=q('.000035')
    Lh=3*rt(1/l+l/3+kt*(3*J)**2*l*l/12)+30000*l*rt(F(kt,12))
    assert alpha*J>F(7,6)
    return rt(F(2))*sixth(J)/q('.44')/exp_bounds(alpha*J)[0]*(mu*ly*Lh+3*rt(F(2))*p)
def main():
    assert expu(q('8.956332'))*703*2/(1-q('.600'))<28000000
    U=phase_state()*28000000*q('1.561')
    print('full phase state',float(phase_state()),float(U))
    # Uniform northern and southern |psi'| up to the appropriate output strip.
    def phase(side,J):
        b=(q('.000192'),q('.000257'))[side]
        a=b-q('.000003')
        assert fourhead(side,b,(q('.26'),q('.36'))[side])[1]<(q('1.57'),q('1.17'))[side]
        assert b*(q('1.57'),q('1.17'))[side]<(q('.00040')-q('.000005'))*q('.7654')
        return terminal(side,J,U,b,a)
    for J,K in [(524288,32768),(1048576,74999)]:
        RS,RN=(far(side,K,J) for side in (0,1))
        NS,NN=(real_both(side,K,J) for side in (0,1))
        # Northern jump caused by the three physical inputs; southern reads of the two gauges and scalar phase.
        rc=[old_price(k,1,J) for k in range(3)]
        nc=[old_price(k,1,45000) for k in range(3)]
        rg=[old_price(k,0,J) for k in (3,4)]+[phase(0,J)]
        ng=[old_price(k,0,45000) for k in (3,4)]+[phase(0,45000)]
        for name,arr in [('far control',rc),('near control',nc),('far gauge/phase',rg),('near gauge/phase',ng)]:
            print(J,name,[display(x) for x in arr])
        def hyp(items):
            scale=max(items)
            return scale*rt(sum((i/scale)**2 for i in items))
        # Joint Euclidean operator on (retained optical coordinates, three active variables).
        # The upward square root in hyp must preserve very small quantities.
        a=hyp([RS]+rc); b=hyp([NS]+nc)
        c=hyp([RN]+rg); d=hyp([NN]+ng)
        price=50*(a*d+b*c+a*c)
        assert price<(q('3.424e16') if J==524288 else q('1.707e-26'))
        print(J,'joint full price',display(price))
if __name__=='__main__':
    main()
