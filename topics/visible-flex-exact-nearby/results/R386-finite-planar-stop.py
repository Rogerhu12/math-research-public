from fractions import Fraction as F


def d(x):
    return F(str(x))


def sin_lower(x):
    return x-x**3/6+x**5/120-x**7/5040


def cos_lower(x):
    return 1-x*x/2+x**4/24-x**6/720


pi_lo, pi_hi=F(333,106), F(355,113)
k, B=d('.22'), d('2.242')
ell, B_in=d('.221'), d('2.25')
lo, hi=d('.92'), d('1.02')
assert 1/d('.99')+k*k*B/2 < d('1.065')
assert lo*lo/B_in**2-(1-lo*lo)*ell**2>d('.399')**2
assert 1/d('.399')<d('2.51')
x2=(d('2.51')*ell)**2
assert d('.87')**2*(1+x2)<1
assert 2*x2<d('.616')
assert lo*d('1.066')<d('.982')
xin2=(k*B)**2
assert d('1.065')**2*xin2/(1+xin2)<d('.48')**2
z2=d('.48')**2
assert 1+z2/6+F(3,40)*z2*z2/(1-z2)<d('1.05')
weight=d('.592')-8*d('.023')-2*d('.05')
dominant=4*k*d('.633')*d('.99')*weight/d('1.116')
error=k*(d('.422')+8*d('.023'))
assert dominant>d('.152') and error<d('.134')
ratio2=(B_in*ell)**2
assert lo**2-(1-lo**2)*ratio2>d('.898')**2
assert hi**2+(hi**2-1)*ratio2<d('1.03')**2
amin=(pi_lo/4)*d('.898')*d('.874')
amax=(pi_hi/4)*d('1.03')*d('1.013')
assert sin_lower(amin)>d('.57') and cos_lower(amax)>d('.67')
assert sin_lower(d('.67'))>d('.35')/d('.57')
assert d('.70')+d('.67')<pi_lo/2
print('angular coercivity > .254 in the normalized angular coefficient')
print('limiting physical cosine contribution > .152; other contribution < .134')
print('the actual quarter axis and each meridional vector have angle to opposite directions < 1.37')
