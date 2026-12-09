# Exact checks of the shifted division-logarithm gauge, no Sha calculation.
from functools import lru_cache
from math import comb
from fractions import Fraction
import sympy as s
x=s.Symbol('x')
checks=0
for p in [7,11,19,23,31]:
 for D in [1,137**2,219**2]:
  if D%p==0: continue
  mod=p**3
  P=lambda a:s.Poly(a,x,modulus=mod)
  f=P(x**3-D*x)
  def mul(a,b):
   a0,a1=a;b0,b1=b
   return a0*b0+f*a1*b1,a0*b1+a1*b0
  def sub(a,b):return a[0]-b[0],a[1]-b[1]
  def power(a,n):
   r=(P(1),P(0))
   for _ in range(n):r=mul(r,a)
   return r
  def monic_div(a,b):
   q=P(0)
   while not a.is_zero and a.degree()>=b.degree():
    t=P(a.LC()*x**(a.degree()-b.degree()));q+=t;a-=t*b
   assert a.is_zero
   return q
  @lru_cache(None)
  def psi(n):
   if n==0:return P(0),P(0)
   if n==1:return P(1),P(0)
   if n==2:return P(0),P(2)
   if n==3:return P(3*x**4-6*D*x**2-D**2),P(0)
   if n==4:return P(0),P(4*(x**6-5*D*x**4-5*D**2*x**2+D**3))
   m=n//2
   if n%2:return sub(mul(psi(m+2),power(psi(m),3)),mul(psi(m-1),power(psi(m+1),3)))
   v=mul(psi(m),sub(mul(psi(m+2),power(psi(m-1),2)),mul(psi(m-2),power(psi(m+1),2))))
   return pow(2,-1,mod)*v[1],pow(2,-1,mod)*monic_div(v[0],f)
  a,b=psi(p);assert b.is_zero
  c=int(a.nth(0))%p
  assert c and all(int(v)%p==0 for (i,),v in a.terms() if i>0);checks+=1
  deriv=a.diff();assert all(int(v)%p==0 for v in deriv.coeffs())
  F=lambda expr:s.Poly(expr,x,modulus=p)
  lhs=F(sum((int(v)//p)*x**i for (i,),v in deriv.terms()))*(2*pow(c,-1,p))
  k=(p-3)//4
  g=F(sum(comb(2*k+1,j)*(-D)**j*x**(2*k-2*j) for j in range(k+1)))
  rhs=F(x**3-D*x)**((p-1)//2)*g**p
  assert lhs==rhs;checks+=1
  # Evaluate the actual rational function on the translated integral w-jet.
  N=(p-2)*p; M=p*p
  def val(q,m=M):
   q=Fraction(q);assert q.denominator%p
   return q.numerator*pow(q.denominator,-1,m)%m
  def series_mul(a,b):
   out=[0]*(N+1)
   for i,v in enumerate(a):
    if v:
     for j,w in enumerate(b[:N+1-i]):
      if w:out[i+j]=(out[i+j]+v*w)%M
   return out
  def series_pow(a,n):
   r=[1]+[0]*N
   while n:
    if n%2:r=series_mul(r,a)
    n//=2
    if n:a=series_mul(a,a)
   return r
  def translated(poly,divide_p=False):
   out=[0]*(N+1)
   for (i,),v in poly.terms():
    if 2*i<=N:
     v=int(v)
     if divide_p: assert v%p==0;v//=p
     out[2*i]=v*pow(-D,i,M)%M
   return out
  yT=[0]*(N+1)
  h=Fraction(1)
  for m in range((N-1)//4+1):
   yT[4*m+1]=val(-D*h*(-D)**m)
   h*=Fraction(1,2)-m;h/=m+1
  den=translated(a);inv0=pow(den[0],-1,M)
  # den-constant is p-divisible, so its square vanishes modulo p².
  inv=[inv0]+[(-v*inv0*inv0)%M for v in den[1:]]
  rho=series_mul(series_mul(translated(deriv,True),yT),inv)
  rho=[2*v%M for v in rho]
  n0=k+1
  u=Fraction(-(-1)**n0*comb(2*n0,n0)*D**n0,2*(p+1))
  P_lift=P(sum(comb(2*k+1,j)*(-D)**j*x**(2*k-2*j) for j in range(k+1)))
  r=[(-v*pow(val(u),-1,M))%M for v in series_mul(translated(P_lift),yT)]
  rp=series_pow(r,p)
  X=[0]*(N+1);pS=[0]*(N+1)
  for m in range(N//4+1):
   h=Fraction(comb(2*m,m)*D**m,4**m)
   if 4*m+1<=N:X[4*m+1]=val(h/Fraction(4*m+1))
   if 4*m+3<=N:pS[4*m+3]=val(p*D*h/Fraction(4*m+3))
  xp=series_pow(X,p)
  # S(pX)/p disappears in this window.  Test full divided-lift identity.
  for i in range(N+1):
   assert (rho[i]+pS[i])%M==0,(p,D,i,'rho')
   num=(-rho[i]-val(u)*rp[i])%M
   actual=(pS[i]-val(u)*xp[i])%M
   carry=val(u)*(rp[i]-xp[i])%M
   assert num%p==actual%p==carry%p==0,(p,D,i)
   assert (actual-num-carry)%M==0
   if i<=3*p:assert carry==0,(p,D,i,'carry')
   checks+=1
  print('OK',p,D,N)
print('total exact assertions (counted checks):',checks)
