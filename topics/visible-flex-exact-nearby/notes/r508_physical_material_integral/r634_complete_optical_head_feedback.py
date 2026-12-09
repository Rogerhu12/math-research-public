"""Directed cap/body/cap arms for complete normalized optical input subspaces."""
from fractions import Fraction as F
from bisect import bisect_right
from pathlib import Path
import hashlib
import sys
from r634_whole_meridian_far_arms import q, rt, exp_bounds, expu

def pars(e,radial):
    m=(q('.8103879867'),q('.9015611125'))[e]
    M=(q('1.529222600'),q('1.139416560'))[e]
    B=(q('8.248127'),q('1.057009'))[e]
    rb=q('.0032'); ro=q('.000865'); z=q('1.031')
    b0=(q('5.75'),q('7.81'))[e]
    assert exp_bounds(b0)[0] > q('1.671')/(B*(q('.00384893')-rb))
    ls={q('.00075'):q('2.02'),q('.000744'):q('1.97'),q('.000336'):q('.50'),q('.000300'):q('.427')}[radial]
    assert exp_bounds(ls)[0]>ro/(ro-radial)
    dp=z*z*radial*B*expu(z*radial/rb*b0)+M*(expu(q('.0305')*ls)-1)
    return m-dp,M+dp


def sixth(K):
    # Integer ceiling for the sixth root of 1+K.
    v=1
    while v**6<K+1: v+=1
    assert v**6>=K+1
    return F(v)
def tent_ener(kt,amplitude,deriv):
    lengths=[q(x) for x in ('.005999','.003','.0015','.00075','.00038','.00019','.000095','.000047','.000024','.000012','.000006')]
    return rt(min((1/l+l/3)*amplitude**2+kt*l*l*deriv**2/12 for l in lengths))
def prior(side,K,shift,pressure,extra):
    kt=(25,60)[side];MU=(398,1034)[side]
    f=sixth(K)/q('.44')*expu(shift*K)
    amplitude=3*f
    deriv=f*(9*K+9/(q('.00079')-shift))
    gap=shift-pressure
    lift=tent_ener(kt,amplitude,deriv)
    test=tent_ener(kt,F(1),3/(q('2.71828')*gap))
    pz=rt(F(2))*MU*lift*test
    if extra=='real':
        # The original material norm uses the derivative 3 partial_X.
        h=sixth(K)/q('.44')*3
        dh=sixth(K)/q('.44')*(9*K+12000)
        assert 12000>=9/q('.00079')
        return rt(q('3.4')*h**2+(dh**2+pz**2)/q('.14'))
    inc=rt(q('1.529223'))*max(q('5.04')*pz,q('1.3')*amplitude/q('.78'),q('.024495')*deriv/(q('.68')*q('.78')))
    assert pars(side,q('.000744'))[0]>q('.68') and q('.78')**2<q('1.0019')*q('.612')
    return inc

def real_both(side,K,J):
    def norm(e,n):
        return min(prior(e,n,min(q('.00075'),F(1,k*(n+1))),0,'real') for k in (1,2,3,4))
    return q('5891.217')*norm(side,K)*norm(1-side,J-1)
def far(side,K,J):
    assert J>=524288
    tar=1-side; mu=(398,1034); kt=(25,60)
    bout=(q('.000335'),q('.000299'))[side]; alpha=bout-q('.000003')
    Ain=(q('.000512'),q('.000613'))[side]; rd=(q('.000336'),q('.000300'))[side]
    assert pars(side,q('.000744'))[0]*q('.000744')>Ain
    assert bout*pars(tar,rd)[1]<(Ain-q('.000005'))*q('.7654')
    assert rt(q('1.593')*q('7.278'))/pars(side,q('.000744'))[0]<q('5.04')
    assert 13000000*q('.85')/q('.4')<=28000000
    mid=28000000*prior(side,K,q('.00075'),q('.000744'),'incoming')
    assert pars(tar,rd)[1]/q('.781')/q('.899')<q('2.5')
    y=q('4.3')*mid;p=q('2.5')*mid;lf=q('.000085')
    ly=rt(F(2))*y*rt(1/lf+lf/3+kt[tar]*lf**2*(3*rt(F(2))/(q('2.71828')*(bout-alpha)))**2/12)
    l=q('.000035')
    Lh=3*rt(1/l+l/3+kt[tar]*(3*J)**2*l*l/12)+30000*l*rt(F(kt[tar],12))
    f=rt(F(2))*sixth(J)/q('.44')/exp_bounds(alpha*J)[0]
    return f*(mu[tar]*ly*Lh+3*rt(F(2))*p)

def main():
    ks=(354,8192,16384,20000,24576,32768,40000,45000,63999,74999)
    limits={
        524288:('2.160e-18','5.523e-15','6.172e-12','1.071e-10','3.998e-9',
                '2.552e-6','.000686','.03144','85100','3.819e8'),
        1048576:('2.419e-85','6.186e-82','6.913e-79','1.199e-77','4.478e-76',
                 '2.859e-73','7.681e-71','3.522e-69','9.531e-63','4.277e-59')}
    for J in limits:
        for K,cap in zip(ks,limits[J]):
            near=[real_both(s,K,J) for s in (0,1)]
            far_arm=[far(s,K,J) for s in (0,1)]
            v=50*(far_arm[0]*near[1]+near[0]*far_arm[1]+far_arm[0]*far_arm[1])
            assert v<q(cap)
            print(J,K,*(float(x) for x in near+far_arm+[v]))
    if len(sys.argv)>1:
        data=Path(sys.argv[1]).read_bytes()
        assert hashlib.sha256(data).hexdigest()=='5b9b81cdd577dd11607b4cf85e2d7077fbff2ccbf31f20f887b78839991a972d'
        modes=list(map(int,data.splitlines()))
        counts=[bisect_right(modes,k) for k in ks]
        assert len(modes)==61967 and counts==[355,8193,16385,20001,24577,32769,40001,45000,50064,51808]
        print('original retained counts',counts)
if __name__=='__main__':
    main()
