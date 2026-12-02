"""Exact dyadic checks of the fixed, SHA-identified finite control field."""
from fractions import Fraction as F
from hashlib import sha256

from finite_twojet import splines

sp = splines(256)
digest = sha256(sp.c.astype('<f8').tobytes()).hexdigest()
assert digest == 'bf907effff343d74276e74c146cfea325de240a675f7303fdaa92d027fbe6411'
maxima = [max(abs(F(float(v))) for v in column) for column in sp.c.T]
q = F(9, 20000)
s1, s2 = F(7814, 100), F(22063)
assert s1**2 > max(maxima[:2])**2 + maxima[2]**2
assert s2**2 > max(maxima[3:5])**2 + maxima[5]**2
shift = q*s1+q**2*s2
assert shift < F(3964,100000)
delta = 2*q*abs(F(float(sp.c[-1,0])))
assert delta > F(6910,100000)
D = F(1251,1000) + 2*shift
assert D < F(13303,10000) and delta/D > F(519,10000)
print(digest)
print('s1,s2', s1,s2, 'shift upper',shift,'delta lower',delta,'D upper',D)
