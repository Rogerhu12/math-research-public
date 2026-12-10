"""Enclose the complete one-way physical shooting row of the actual index-20001 tail."""
from fractions import Fraction as F
import json

from r633_all_untested_high_material_rows import ENERGIES, GROUPS, exp_minus
from r633_new_physical_harmonic_strong_change import dec, exp_upper
from r633_two_consecutive_material_cosines import physical_slots
from r633_actual_tail_at_both_true_turns import sqrt_hi, sixth_hi


def prices():
    k=20001
    f=tuple(map(dec,('1.442e-41','1.437e-43','2.279e-54','2.693e-58')))
    u=[max(physical_slots(e,r,F(1),3*max(g))[1]) for g,e,r in zip(GROUPS,ENERGIES,f)]
    center=10**6*exp_minus(dec('.012')*k)+50000*sum(
        v*exp_minus(dec('.012')*(k-j)) for g,v in zip(GROUPS,u) for j in g)
    def density(s):
        return 2*center*exp_upper(3*s*k,350)/(1-exp_minus(dec('.012')-3*s))
    real=density(F(0))
    T=dec('1.561')
    A=dec('.00053890'); delta=dec('.000020')
    cutoff=10**6; original=114688
    # The high port certificate is evaluated at the original cutoff. Only
    # its displayed positive J multipliers and its exponential are advanced.
    large_tail=(F(cutoff,original)*exp_minus(3*dec('.000281')*(cutoff-original))
                *(dec('2.064e-15')*density(dec('.0037'))/66
                  +dec('1.407e-17')*4*dec('2.394e-64')))
    low_multiplier=F(20000)
    # Unit standardized slow TEST supported on 1..cutoff, before row phases.
    d6=(1+cutoff)/dec('.44')**6
    assert dec('3.2')**3*16*(4+(dec('7.2')*(4000+2*cutoff))**2)*d6<low_multiplier**6
    results=[]
    # Direction 0 launches south, 1 north, with the complete forced pressure.
    for side,(dist,J,K0,beta,coerc,l,kt,loss,gain,gin,gout,krec) in enumerate([
        ('.000461','2.59','1.75','5.15','.887','.005999',25,'.168',306306,'5.640e-38','3.406e-38',175),
        ('.000391','2.17','4.24','8.40','.496','.014999',60,'.100',932178,'3.406e-38','5.640e-38',480)]):
        dist,J,K0,beta,coerc,l,loss,gin,gout=map(dec,(dist,J,K0,beta,coerc,l,loss,gin,gout))
        direct=l*sqrt_hi(l)*J*density(dist)
        zero=1300*dec('5.75')*real+sqrt_hi(K0)*direct+1400*dec('2.394e-64')
        B=direct+beta*sqrt_hi(K0)*zero/coerc
        eps=3*dec('.000183')-A
        # K_{3j} <= 1.5/l+l/3 + 1.5(kt/6)^(1/3)(3|j|)^(2/3).
        # j^(2/3) exp(-2 eps j) <= [1/(3e eps)]^(2/3).
        weight=F(3,2)/l+l/3+F(3,2)*sixth_hi((F(kt,6)/(dec('2.71828')*eps)**2)**2)
        input_pressure=sqrt_hi(2*weight)*B
        canonical=2*input_pressure # sqrt(w W) < 2 on the actual root contour
        a=(A-delta)/exp_upper(loss,30)
        s0=dec('.0000232'); s=dec('.000021'); d=s0-s; dc=dec('.005')-s
        eg=sqrt_hi(1+2/(a-3*dec('5.74')*s0))*gain*canonical
        h=eg*sqrt_hi(dec('1.593')*dec('7.278'))/dec('1.3')
        p=eg*dec('5.74')*sqrt_hi(1/(dec('1.0019')*dec('.612')))
        ya=h/d; yaa=2*h/d**2; yt=dec('6.10')*ya+82*p
        st=dec('6.10')*yaa+dec('6.10')*ya/dc+82*p/d+82*p/dc+dec('.390')*ya
        ang=yaa+dec('.390')*yt
        ss=(dec('8.217')*ang+2*dec('1.476')*st+
            (2+3*dec('.79')*20/dec('.612'))*(h+dec('1.6')*yt+dec('.75')*ya)
            +20*dec('.79')/dec('.242')*(yaa+ya/dc))/dec('.242')
        add=[h,yt,ya,ss,st,ang,yt,ya]
        earlier=list(map(dec,('3.997e-22','1.109e-15','1.817e-16','6.247e-8',
                        '1.008e-9','1.652e-10','1.109e-15','1.817e-16')))
        full=[x+y for x,y in zip(add,earlier)]
        hp=h+earlier[0]; pp=p+dec('1.119e-21')
        # The forced cap reaction gin is a physical H^{-1/3}_X observable.
        # Composition of a curvature test with Phi costs 1.69. Density
        # conversion multiplies its L2 norm by at most sqrt(max Phi_X)<2.4.
        mc=200000
        assert 59**6>1+mc**2
        input_l2=dec('2.4')*(59*dec('1.69')*gin+2*exp_minus(A*mc)*input_pressure)
        launch=input_l2+T*real
        y2=dec('5649.542')*launch; pm1=3*dec('5891.217')*launch
        m=2000000
        assert 127**6>1+m**2 and 16000**3>1+m**2
        hf=2*exp_minus(3*s0*m)
        ythird=127*(y2+hf*hp)
        pnegthird=16000*pm1+hf*pp
        residual=(dec(krec)+2)*ythird+pnegthird+gout
        raw=low_multiplier*residual+large_tail
        # Unit physical degree-2 or degree-3 test has H^{1/3}_X < 1.5.
        physical=sqrt_hi(F(2))*dec('1.5')*residual
        product=sqrt_hi(raw**2+physical**2)
        assert max(full)<dec(('8.574e-8','8.134e-8')[side])
        assert raw<dec(('1.107e-22','1.025e-22')[side]) and large_tail<dec('1e-240')
        results.append(dict(launch=('south','north')[side],
                     launchScalarPressureHardy=float(input_pressure),
                     canonicalLaunch=float(canonical), fullEight=list(map(float,full)),
                     incomingRealL2=float(input_l2), completePhysicalMismatch=float(residual),
                     allPositiveSlowOrders=float(raw), farBeyondMillion=float(large_tail),
                     polarizedBlockInput=float(product),knownForwardBlockSolution=(float(16773000*product) if side==0 else None)))
    return results


if __name__=='__main__':
    print(json.dumps(prices(),sort_keys=True))
