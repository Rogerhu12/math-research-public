"""Reduce the actual material tail to its two forced physical turn reactions."""
from fractions import Fraction as F
from math import isqrt
import json

from r633_all_untested_high_material_rows import GROUPS, ENERGIES, exp_minus
from r633_new_physical_harmonic_strong_change import dec, exp_upper
from r633_two_consecutive_material_cosines import physical_slots


def sqrt_hi(x):
    unit = 10**95
    return F(isqrt(x.numerator*unit**2//x.denominator)+1, unit)


def sixth_hi(value):
    unit = 10**80
    num = value.numerator*unit**6
    den = value.denominator
    lo, hi = 0, unit
    while hi**6*den < num:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**6*den >= num:
            hi = mid
        else:
            lo = mid
    return F(hi,unit)


def main():
    k = 20001
    strong = tuple(map(dec, ('1.442e-41','1.437e-43','2.279e-54','2.693e-58')))
    u = tuple(max(physical_slots(e,f,F(1),3*max(g))[1])
              for g,e,f in zip(GROUPS,ENERGIES,strong))
    assert u[3] < dec('4.158e-50')
    center = 10**6*exp_minus(dec('.012')*k)
    center += 50000*sum(v*exp_minus(dec('.012')*(k-j))
                        for g,v in zip(GROUPS,u) for j in g)
    def density(width):
        return 2*exp_upper(3*width*k,350)*center/(1-exp_minus(dec('.012')-3*width))
    s, middle_width, target = map(dec, ('.000363','.0000232','.000021'))
    a0, reserve = dec('.00053890'), dec('.000005')
    x = 3*s
    assert a0 < x*(1-(50*F(22,7)*x)**2/6)/(dec('1.977')*dec('1.017'))
    a = dec('.7654')*(a0-reserve)
    gap = a-3*dec('5.74')*middle_width
    assert gap > 0
    length = dec('1.561')
    impulse = dec('6.847')*length*density(s)
    canonical = 28_000_000*impulse
    eval_cost = sqrt_hi(1+2/gap)
    h = canonical*eval_cost*sqrt_hi(dec('1.593')*dec('7.278'))/dec('1.3')
    # Division by a lower-endpoint quantity uses its reciprocal upper root.
    p = canonical*eval_cost*dec('5.74')*sqrt_hi(1/(dec('1.0019')*dec('.612')))
    def jets(out):
        d, dc = middle_width-out, dec('.005')-out
        y1, y2 = h/d, 2*h/d**2
        t = dec('6.10')*y1+82*p
        mixed = (dec('6.10')*y2+dec('6.10')*y1/dc
                 +82*p/d+82*p/dc+dec('.390')*y1)
        ang = y2+dec('.390')*t
        radial = (dec('8.217')*ang+2*dec('1.476')*mixed
                  +(2+3*dec('.79')*20/dec('.612'))*(h+dec('1.6')*t+dec('.75')*y1)
                  +(20*dec('.79')/dec('.242'))*(y2+y1/dc))/dec('.242')
        return [h,t,y1,radial+83*density(out),mixed,ang,t,y1]
    # The whole real positive maps use physical normalized X=3*theta.
    # Their tensor tent constants dominate K_e/(1+n^2)^(1/3) on ALL n.
    constants = [(dec('1.719'),dec('1.09360'),dec('2.361861'),58,480),
                 (dec('1.399'),dec('1.004634968'),dec('.813586444'),49,175)]
    collar = dec('.00589998')
    # Use the narrower existing R634 source tube independently on the real
    # circle. All its prices are proportional to the same directed length.
    real_a = dec('.7654')*(dec('.000030')-dec('.000005'))
    real_strip = real_a/(6*dec('5.74'))
    real_hardy = (28_000_000*dec('6.847')*length*density(dec('.000021'))
                  *sqrt_hi(1+4/real_a))
    small_h = real_hardy*sqrt_hi(dec('1.593')*dec('7.278'))/dec('1.3')
    small_p = real_hardy*dec('5.74')*sqrt_hi(1/(dec('1.0019')*dec('.612')))
    height_l2 = dec('5649.542')*length*density(F(0))
    mom_neg1 = 3*dec('5891.217')*length*density(F(0))
    # Interpolate in normalized physical X. The endpoint pressure density
    # includes its mean, which the Wronskian estimate also retains.
    height_third = sixth_hi(height_l2**4*(height_l2**2+(small_h/(3*real_strip))**2))
    mom_negthird = sixth_hi(mom_neg1**2*small_p**4)
    wing = []
    for R,J,D,c,capnorm in constants:
        floor = R+J*(D/collar+100*collar)
        assert (capnorm-floor)**3 > (F(3,2)*J)**3*D**2*9*c/6
        wing.append((capnorm+R)*height_third+mom_negthird)
    # Sufficient coarse uniform embedding of the zero-turn energy into any
    # annular cross-section; support from the end under consideration.
    qmin = dec('.4723')/(103*sqrt_hi(dec('4.427')))
    adj_energy = dec('5.75')*dec('1.724')*dec('4.427')*exp_upper(dec('1.304'),50)
    assert adj_energy/(qmin*dec('.232')**2)<1300**2
    cap_residual = dec('2.394e-64')
    # Restrict a right-inverse of either unit H^1/2 trace to its own unit
    # wing collar; a (1-t)_+ cutoff costs less than twice the trace norm.
    zero_energy = 1300*dec('5.75')*density(F(0))+700*2*cap_residual
    wing_forced = [sqrt_hi(F(capnorm))*zero_energy+2*collar*density(F(0))
                   for _,_,_,_,capnorm in constants]
    # Use the same height and momentum launch at the original middle. The
    # propagated per-side estimates scale by the true directed lengths.
    total_reaction = max(wing)+sum(wing_forced)
    physical = jets(target)
    # A unit linear taper at either end extends the negative band field to
    # an admissible scalar H1 test of its original negative-only phase row.
    real_angular = small_h/real_strip
    real_time = dec('6.10')*real_angular+82*small_p
    phase_h1 = sqrt_hi(4*(4*small_h**2+real_time**2+real_angular**2))
    cut_gauges = 700*(sqrt_hi(F(480))*height_third+2*zero_energy)
    assert max(physical)<dec('6.247e-8') and zero_energy<dec('2.575e-39')
    assert total_reaction<dec('6.711e-32') and cut_gauges<dec('2.060e-30')
    assert 10**9*phase_h1<dec('9.734e-15') and canonical<dec('3.263e-25')
    return dict(cutoff=k, maxGroupPartials=list(map(float,u)), curvatureWidth=float(a),
                availableHardyGap=float(gap), realBody=float(density(F(0))),
                inputBody=float(density(s)), inputImpulse=float(impulse),
                canonicalEndSum=float(canonical), physicalHeightEndSum=float(h),
                physicalPressureEndSum=float(p), negativeEight=list(map(float,physical)),
                physicalTurnMismatchByEndBeforeLengthSplit=list(map(float,wing)),
                naturalWingZeroTurnEnergy=float(zero_energy),
                inhomogeneousWingTurns=list(map(float,wing_forced)),
                completeSumOfTwoPhysicalTurnMismatches=float(total_reaction),
                physicalHeightThird=float(height_third), physicalMomentumMinusThird=float(mom_negthird),
                cutMeanDifference=float(cut_gauges),
                realPhaseNormExtension=float(phase_h1), phasePrice=float(10**9*phase_h1))


if __name__ == '__main__':
    print(json.dumps(main(), sort_keys=True))
