"""Rational arithmetic for the R472 two angular ranges and margin."""
from fractions import Fraction as F

mlo,mhi=F("9.30"),F("9.31")
qlo,qhi=F(".179"),F("8.925")
split=F("3.5")
f=lambda q:q-F(".923")**2*q*q/(mlo-q)
lo=min(f(qlo),f(split))*mlo
hi=mlo*(F(".17")*F("1.879")*split-F(".0056"))/(mhi-split)
assert lo>F("1.6275") and hi>F("1.77")
det=(mlo-qhi)/qhi*F(".0275")
gap=F(".00115")/(2*mhi)
assert det>F(".00115") and gap>F(".0000617")
assert gap/F("1.8801")>F(".000032")
assert F("4.95")*F(".03")*F("6.70")<1
print("small-Q threshold >",float(lo),"large-Q threshold >",float(hi))
print("scaled determinant >",float(det),"physical margin >",float(gap/F("1.8801")))
