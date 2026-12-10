"""Combine the three separated physical harmonics with their genuine polar and phase rows."""
import json
from fractions import Fraction as F

from r633_new_physical_harmonic_strong_change import dec, exp_sum, exp_upper


def inverse_and_strong_change():
    indices = (12500, 17001, 20000)
    nmax, nmin = 60000, 37500
    weight = dec('1.014')
    q = weight / exp_sum(dec('.015'), 8)[0]
    assert q<1 and (1+q)/(1-q)<45**2
    assert 45*dec('25.61')<1300 and 45*dec('3.09')<160
    assert dec('1.26')**2*(1300*dec('.529')*nmax**2+160*nmax)/nmin<2*10**9
    def native_low(j):
        return dec('1e14')/weight**(j-354)+10000/exp_sum(dec('.015')*(j-354),600)[0]
    # Includes both cap scales and both source coordinates; add a full extra
    # unweighted contour allowance for each of the three unit columns.
    def control(j):
        return 20000/exp_sum(dec('.015')*j,600)[0]+1/weight**j
    eps=sum(native_low(j)+control(j) for j in indices)
    assert eps<dec('6e-60')
    def interaction(a,b):
        gap=abs(a-b)
        return 2*10**9/weight**gap+500/exp_sum(dec('.015')*gap,400)[0]
    sums=[sum(interaction(a,b) for b in indices if b!=a) for a in indices]
    oldfield, oldphase = dec('6.353e9'),dec('1.826e11')
    feedback=10**6*(max(sums)+eps*(oldfield+oldphase))
    assert feedback<dec('.001562')
    inverse=F(10**6)/(1-feedback)
    assert inverse<1001565
    # Original specified physical source: Euclidean coordinates are bounded
    # by the sum, and the physical held profile is separated from h0 once.
    original=(dec('2.575546e-10')+dec('.0036')*dec('1.503783e-9')+
              dec('9.8833344e-14')+dec('1.155323e-15')+dec('1.503783e-9'))
    assert original<dec('1.77e-9')
    g=sum(4/exp_sum(dec('.015')*j,600)[0] for j in indices)
    high=inverse*(g+eps*original)
    assert high<dec('8.3e-63')
    E=high*(oldfield+dec('.0036')*oldphase+1)
    S=high*((444+5)*oldfield+oldphase)
    S+=sum(2*10**6/exp_sum(dec('.012')*j,500)[0] for j in indices)
    assert E<dec('6e-53') and S<dec('2.6e-50')
    # Real H1-to-trace and transport use only nmax. The exact single-harmonic
    # reference calculation uses energies larger than these two denominators.
    ratio=max(E/dec('3e-60'),S/dec('1e-57'))
    exponential=exp_upper(F(54),200)
    assert (3*(exponential+1)**2/2+32**2)<(4*10**23)**2
    strong=F(4,3)*ratio*dec('3.212e-22')
    assert strong<dec('1.2e-14')
    return dict(physicalIndices=indices,radialDiagonalNegativeIndices=[8786,11950,14058],
                originalProjectedAngles=355,totalProjectedCosines=358,
                minimumSeparation=2999,projectionRemainder=1.2e-14,
                originalToNew=float(eps),otherNewColumnMax=float(max(sums)),
                newDiagonalFeedback=float(feedback),newRadialInverse=float(inverse),
                actualNewNormSum=float(high),actualMaterialDifference=float(E),
                actualStrongDifferenceSource=float(S),actualStrongMaximum=float(strong))


if __name__=='__main__':
    print(json.dumps(inverse_and_strong_change(),sort_keys=True))
