from fractions import Fraction as F
from json import dumps
def q(x): return F(str(x))
def ceilq(x,grid=10**24):
 whole=-(-x.numerator*grid//x.denominator);return str(whole//grid)+'.'+str(whole%grid).zfill(24)
B=[q('5.833365e-9'),q('3.889043e-9')]
B_eta=[q('3.576717e-10'),q('2.367832e-10')]
M=[q('4690.576'),q('3091.614')]
nu=q('7.860204e-10')
turnW=q('1.59065983'); norm_const=q('3.100245e-10'); phase=q('2.266145')
def run():
 out=[]
 for i,m in enumerate((3,7)):
  # h_nu is a complete R517 response including its enclosed trial and error.
  Hnu=q(('6.629865','5.022889')[i])
  HnuEta=q(('0.3628333','0.2637453')[i])
  inv=M[i]; base=B[i]; fix=inv*(q('2.541980e-13')+q('5.694558e-7')*base)
  nshift=base+fix+nu*Hnu
  n_full=nshift+norm_const
  eta=B_eta[i]+fix/16+nu*HnuEta
  pivot=q(('.0098299358','.0102072440')[i])
  xi=phase*n_full/pivot
  e=q(('1.538362e-7','1.795445e-7')[i]); shift=xi*q(('.000781874','.000615376')[i])
  eta+=xi*inv*e/16
  curv=q('1833.044332')*eta+xi/turnW**2
  out.append(dict(m=m,base=ceilq(base),reverseDefect=ceilq(fix),shiftedOldBlock=ceilq(nshift),oldBlock=ceilq(n_full),absoluteXi=ceilq(xi),shiftedBordered=ceilq(nshift+shift),absoluteEta=ceilq(eta),curvatureJet=ceilq(curv)))
 return out
if __name__=='__main__': print(dumps(run(),indent=2))
