"""Exact rational prices for the R564 complete Volterra remainder."""
from fractions import Fraction as F

D, A, H = F('1.89'), F('1847.842'), F(9350)
X = D**2*A
threshold = lambda j: 31*j//100 - 2**21
upper = lambda y, digits: ((y*10**digits).__ceil__())/10**digits

for n in range(25,31):
    k1 = threshold(2**n)
    k2 = threshold(k1)
    one, two = F(1,3*k1), F(1,3*k2)
    sixth = 130*(X**2*one*two*D*H/2)**2
    ordered = (X**2*one/2 + X**3*one**2/6 + X**4*one**2*two/24
               + X**5*one**2*two**2/120 + sixth + F(1,10**74))
    row = F(2,3)*F('1.000001')**2*ordered
    print(n,k1,k2,upper(ordered,8),upper(row,8),upper(sixth,12))
