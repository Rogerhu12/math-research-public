"""Price every untested angular row of the actual 360-cosine linear Gauss step above a cutoff."""
import json
from fractions import Fraction as F
from r633_new_physical_harmonic_strong_change import dec, exp_sum, exp_upper

GROUPS=((9103,9104),(12500,),(17001,),(20000,))
ENERGIES=tuple(map(dec,('5.248e-41','6.518e-46','8.676e-58','1.354e-60')))
PARTIALS=tuple(map(dec,('1e-30','2e-35','1e-46','1e-49')))
W=dec('1.014')


def exp_minus(x):
    if x < 0:
        raise ValueError('nonnegative decay distance required')
    return 1/exp_sum(x,750)[0]


def weak_tail(K):
    if K <= 354:
        raise ValueError('cutoff must exclude all original angles')
    # Actual low coordinate estimates, including the compact and two metric
    # coordinates and every change induced by the five new radial fields.
    feedback_energy=sum(ENERGIES)
    low=dec('1.77e-9')+dec('1.415')*(dec('6.353e9')+dec('1.826e11'))*feedback_energy
    held=(dec('2.575546e-10')+dec('.0036')*dec('1.503783e-9')
          +dec('1.415')*(dec('6.353e9')+dec('.0036')*dec('1.826e11'))*feedback_energy)
    # Use the larger held/unheld allowance in both strong and weak forms.
    low+=dec('.0036')*(dec('1.503783e-9')+dec('1.415')*dec('1.826e11')*feedback_energy)
    cm=(dec('.000090')+dec('.000017'))*dec('1.26')**2
    assert 49*(1-exp_minus(dec('.030')))>1 and 49*(1-1/W**2)>1
    volume=low*7*(10000*exp_minus(dec('.015')*(K-354))+20000*exp_minus(dec('.015')*K))
    volume+=28*exp_minus(dec('.015')*K)
    caps=min(cm,7*F(10**14)/W**(K-354))*held+7/W**K*low
    for group,h in zip(GROUPS,ENERGIES):
        for j in group:
            d=max(0,K-j)
            volume+=min(F(120),3500*exp_minus(dec('.015')*d))*h
            caps+=min(cm,14*F(10**9)/W**d)*h
    return volume,caps


def strong_tail(K,strip):
    if K<=20000 or not 0<=strip<dec('.004'):
        raise ValueError('outside the one-sided spectral summation range')
    center=10**6*exp_minus(dec('.012')*K)
    center+=50000*sum(u*exp_minus(dec('.012')*(K-j))
                      for g,u in zip(GROUPS,PARTIALS) for j in g)
    return 2*exp_upper(3*strip*K,300)*center/(1-exp_minus(dec('.012')-3*strip))


if __name__=='__main__':
    from r633_two_consecutive_material_cosines import joint_five, physical_slots
    data=joint_five()
    for k,group in enumerate(GROUPS):
        # The published rational prices are strictly below these rounded
        # rational inputs; the check avoids treating output floats as intervals.
        s=tuple(map(dec,('1.442e-41','1.437e-43','2.279e-54','2.693e-58')))[k]
        assert float(ENERGIES[k])>data['actualGroupEnergies'][k]
        assert float(s)>data['bodyGroupSources'][k]
        _,partials=physical_slots(ENERGIES[k],s,F(1),3*max(group))
        assert max(partials)<PARTIALS[k]
    vtable={}
    for cutoff in (4096,8192,12000,17002,20001,21000,25000):
        v,c=weak_tail(cutoff)
        vtable[cutoff]=[float(v),float(c),float(v+c)]
    v,c=weak_tail(20001)
    t=strong_tail(20001,dec('.0009'))
    assert v<dec('1.625e-58') and c<dec('2.394e-64') and t<dec('3.031e-19')
    assert sum(weak_tail(4096))<dec('4.70e-18')
    print(json.dumps(dict(weakVolumeAndCaps=vtable,completeBodyOnStrip=float(t)),sort_keys=True))
