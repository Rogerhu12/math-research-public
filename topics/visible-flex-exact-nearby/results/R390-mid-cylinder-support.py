from fractions import Fraction as F


def sine_lower(x):
    return x - x**3/6 + x**5/120 - x**7/5040


def cosine_lower(x):
    return 1 - x**2/2 + x**4/24 - x**6/720


alpha = F('.995')
beta = F('.5')
translation = 2 * F('1.36') * sine_lower(alpha / 2) * cosine_lower(beta)
harmonic_factor = F(2, 3) * sine_lower(alpha) * sine_lower(2 * beta)
tail = (2 * F('.871')/63 + F('.114')/3) / F('.943')
assert tail < F('.06962')
assert translation + F('1.129') * F('.9') * harmonic_factor - tail > F('1.54764')
assert 1 - F('.18') * (2 + F('.05') * F('1.14')) / F('.943') > F('.60')
# The following fractions bound the signed-measure estimates on 0 <= e <= .05.
j1 = 1 + F('1.129')/3 - F('.871')/63
j3 = 1 - 9 * F('1.14')/5 - 9 * F('.871')/55
assert j1 > F('1.3625') and j3 > F('-1.20')
assert F('1.36') * F('1.129') - (F('1.3625')+F('1.20'))/2 - F('1.5')*F('.05') > 0
coefficient = (F('1.129')-F('.6')/F('3.14'))/(1-F('.05')*F('1.129'))
bv_tail = (2 * F('.871')/63 + F('.6')/(3*F('3.14'))) / F('.943')
assert coefficient > F('.994') and bv_tail < F('.097')
assert translation + F('.994')*harmonic_factor - F('.097') > F('1.50')
for diameter, height, old, radius in [('4.10','.825','3.275','.123'), ('4.20','.845','3.355','.126'), ('4.30','.865','3.435','.129')]:
    diameter, height, old, radius = map(F, (diameter, height, old, radius))
    assert height + old == diameter
    assert height > diameter / 5 and F('1.50')*F('.15') > diameter / 20
    assert radius == diameter * F('.03')
assert 1-(F('1.18')**2-1)*(F('.26')**2/2)**2/F('.3')**2 > F('.997')**2
assert F('.820')**2 * F('.997')**2 > F(2,3)
assert F('.45') * F('.997') > F('.4486')
for lam, diameter, phase, radius_x, height, old in [('.15','4.16','.900','.145','.704','3.456'), ('.15','4.30','.920','.125','.750','3.550'), ('.16','4.30','.860','.180','.701','3.599'), ('.17','4.30','.805','.240','.648','3.652'), ('.18','4.30','.760','.255','.635','3.665')]:
    lam, diameter, phase, radius_x, height, old = map(F,(lam,diameter,phase,radius_x,height,old))
    held = 2*F('1.36')*sine_lower(phase/2)*cosine_lower(F('.5'))
    held += F(2,3)*F('1.129')*F('.9')*sine_lower(phase)*sine_lower(F(1))-F('.06962')
    assert F('1.64')**2 * radius_x**3 < (F('1.003')-phase)**2
    assert height + F('.8972')*radius_x > diameter/5
    assert min(lam*held,height/2) > diameter/20 and old + height == diameter
print('R390 signed waist support, BV bounds, and three diameter windows: all rational comparisons pass')
