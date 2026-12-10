# A single explicit pair for a relative 87/88 of split primes

R57 Supplement 359. Joint work with global_review. Keep the conventions and proofs of R350–352 and R356. In particular \(d=137,219\), \(K=\mathbf Q(i)\), \(p=\pi\bar\pi\) is a sufficiently large rational split prime, \(c\) denotes conjugation, \(\xi_{89}\) is the one-sided quadratic character of R356, and \(\alpha=\pm2a\bmod p\) with \(2a\) the trace for \(E_1\) up to sign. The density here is for the hypotheses on the two auxiliary factors and all their companions. It does not give a density for the original Sha problem.

## One fixed weight-two form and seven explicit fixed pairs

For each \(d\) take the single weight-two form \(\theta(\psi_d(\xi_{89}^c)^{-1})\) at every study prime. Fix the primes above 5 and 89 where \(i\) reduces to \(3\) and \(55\), respectively. The element 13 generates \(\mathbf F_{89}^\times\) and \(13^{22}=55\bmod89\). Map 13 to \(\exp(2\pi i/88)\), and divide this one-sided character by the character sending \(3\bmod5\) to \(i\). This gives a ray character \(\eta\) with \(\eta^{44}=\xi_{89}\). Put \(\gamma=\eta/\eta^c\); its exact order is 88 by looking at the full split residue group at 89. Its 44-th power is \(\epsilon_{89}=\chi_{89}\circ N\).

To see that a finite list suffices over a specified large set of primes, fix
\[
             \lambda_{1,k}=\eta^k,\qquad
             \lambda_{2,k}=\xi_{89}\eta^{-k},\qquad 1\le k\le7.
\]
These are seven explicit pairs, independent of \(p\) and shared by the two curves. Their four characters in the triple are \(\psi_d,\psi_d\gamma^k,\psi_d\gamma^{44-k},\psi_{89d}\). At 5 and 89 the finite conductors are one-sided of exponent at most one. The weight-two slot is ramified at the conjugate prime over 89, and the common rational exponent there is only one. The two finite slots are unramified at 2. All orders and levels are now fixed. We verify every needed complex nonvanishing by a finite calculation below.

At a split study prime write \(v=\gamma((\pi))\), \(h=\operatorname{ord}(v)\). In the case \(v^{44}=-1\), \(8\mid h\). The seven roots \(Y=v^k,\ 1\le k\le7\), are distinct, so at least one avoids \(\{1,-1,\alpha,-\alpha,\alpha^{-1},-\alpha^{-1}\}\). The local finite ratios are \(Y,-Y^{-1}\), giving the two distinguished slots and both nonanomaly tests. If \(v^{44}=1\), \(h\mid44\). At \(h=2,4\) take \(k=h/2\), giving two ratios \(-1\). At \(h=11,22,44\) or any other divisor of 44 at least seven, among the first five distinct nonidentity powers at least one avoids all four possible forbidden values including inverses, for some \(k\). Thus every split \(p\) with \(v\ne1\) has an admissible pair from the fixed seven. By Chebotarev the relative density of these primes among split primes is precisely \(87/88\), since \(\gamma\) cuts out a cyclic extension of \(K\) of order 88, conjugation acts by inversion, and degree-two primes of \(K\) have density zero. When \(v=1\), \(\chi_{89}(p)=+1\), so the moving construction of R356 applies with \(t=89\), keeping exactly this same first factor, with \(q\le(1+o(1))\log p\).

## A finite certificate for every central value on the seven pairs

Here are all the indices required on each original curve:
\[
             j=1,2,3,4,5,6,7,37,38,39,40,41,42,43 .
\]
The conductor of \(\psi_d\gamma^j\) is obtained from its original conductor by multiplying by the integer \(Q_j\), where \(Q_j=89\) if \(4\mid j\) and \(Q_j=445\) otherwise. The character stays ramified at 89 for every listed \(j\). Its primitive rational modular level is \(32d^2 Q_j^2\). The split local epsilon calculation in R350 applies directly with the faithful 89-character in place of \(\lambda_q\): the Gauss factors at 89 and 5 multiply to one, also when \(4\mid j\), and the correction at \(1+i\) is trivial since \(\eta\) is trivial on \(i\). Thus its central sign is positive. Denote
\[
                    a_j=\frac{2\pi}{\sqrt{32}\,dQ_j}.
\]
The center-split Mellin identity for this primitive weight-two form consequently gives the exact real value
\[
 L(\psi_d\gamma^j,1)=2\operatorname{Re}
 \sum_{\substack{z=A+Bi,\ A\text{ odd},\ B\text{ even},\ A+B=1\bmod4\\
        (n,89d)=1,\ (n,5)=1\ \mathrm{if}\ 4\nmid j}}
 \left(\frac{n}{d}\right)\frac{z}{n}\gamma((z))^j e^{-a_j n},
                   \qquad n=A^2+B^2 .
\]
The congruences select the unique primary Gaussian generator of each odd ideal. The finite old quadratic factor is the Jacobi symbol for both curves: the twist discriminants are \(137,-219\), respectively. The symbol \(\gamma((z))^j\) here means its primitive extension at 5 if \(4\mid j\); the 5-factor is then omitted. In computations take its root-of-unity exponent modulo 88 as \(j\) times the discrete logarithm of \((A+55B)/(A-55B)\bmod89\) to base 13, minus \(22j\) times the logarithm of \((A+3B)/(A-3B)\bmod5\) to base 3. For \(4\mid j\) the latter term is zero modulo 88.

The accompanying script \(\texttt{verify_fixed89_ordinary_central_values.py}\) computes an integer tag \(I_{d,j}\) for each input. In the listed order of \(j\) they are
\[
\begin{array}{c|rrrrrrrrrrrrrr}
137&788&2195&815&3108&965&3020&1967&162&5540&3174&2290&346&404&21\\
219&3542&2254&126&1170&1392&377&1057&3871&251&301&3542&61&192&79 .
\end{array}
\]
For every entry the genuine central value lies in
\[
                I_{d,j}/1000-0.0002
                     < L(\psi_d\gamma^j,1)
                     < (I_{d,j}+1)/1000+0.0002 .
\]
We give the error bounds so that these assertions can be verified without a transcendental arithmetic package. Truncate at \(H=2^{22}\). For each \(n\) the number of signed integer representations is at most \(2(2\sqrt n+1)\), and the norm of each summand including the outer factor is at most \(2e^{-a_j n}/\sqrt n\). As \(a_j>1/90000\), the discarded absolute tail is at most \(12e^{-H/90000}/(1-e^{-1/90000})<10^{-12}\).

Let \(B_0=2^{60}\) be the exponential scale, \(D_0=2^{40}\) the trigonometric scale. The script computes rational bounds for its constants: use Machin's identity and 25 alternating terms for each arctangent, square root by integer square root, and truncate both \(\pi,\sqrt{32}\) to 27 decimal places. Both rational approximations have error \(<2\cdot10^{-27}\). For each of the 88 angles, the sine/cosine polynomials through degree 65 at the resulting rational angle, followed by rounding down at scale \(D_0\), introduce error \(<2/D_0\) against the exact value; the Taylor remainder is at most \(6.284^{65}/65!\). For the exponential first step use the Taylor polynomial of degree six at the rational approximation of \(-a_j\), rounded down at scale \(B_0\); its error against \(e^{-a_j}\) is \(<2/B_0\), since \(a_j<10^{-4}\). With \(E_0=B_0,\ E_{n+1}=\lfloor E_n\,\text{step}/B_0\rfloor\), all \(E_n/B_0\) lie between zero and one and their error is at most \(3n/B_0\) by induction. All main-loop integer divisions are rounded toward zero, at cost at most \(1/(B_0D_0)\) per summand. Thus the absolute error on each summand is at most \(6\sqrt H/B_0+4\sqrt2/D_0+1/(B_0D_0)\). Even counting all \(4097^2\) coordinate pairs, their total error is less than \(0.0002\). The accumulated scaled sum lies in a signed 128-bit integer: each summand has absolute value \(<3B_0D_0\), and the same bound times \(4097^2\) is \(<2^{127}\). The final multiplication by 1000 is also safe: summing \(2/\sqrt n\) over square annuli \(\max(|A|,|B|)=k\le2048\) gives at most \(16\cdot2048\), and the total rounding error is less than \(0.0002\). Dividing by \(B_0D_0\) then gives the tabulated integer thousandths. The least certified lower bound exceeds \(0.020\).

All 28 primitive normalizations are therefore nonzero. Using the complete primitive Robert sum of R350 on \(E_d\) with \(Q=Q_j\) gives a nonzero algebraic normalization; the 28 fixed algebraic numbers are units at every prime over all sufficiently large rational \(p\). Together with the previously certified fixed \(E_{89d}\), Kato's fixed-form Theorem 14.2(2) applies to their entire discrete groups at all sufficiently large \(p\). This proves the claimed whole auxiliary vanishing for the seven fixed pairs while leaving the original usual summand unchanged.

For Castella's two distinct-root hypotheses and the full auxiliary Selmer vanishing, the single pair \(k=1\) suffices on this entire subfamily. Indeed the two projective characters are \(\gamma,\gamma^{43}\), which have the same kernel since \((43,88)=1\). Their values are simultaneously different from one exactly when \(\gamma((\pi))\ne1\). The three auxiliary groups vanish by the preceding fixed-form application of Kato, regardless of whether a particular study residual local cohomology space has dimension one. The cyclic extension of \(K\) cut out by \(\gamma\) has degree 88, and conjugation over \(\mathbf Q\) acts by inversion. Chebotarev gives density \(87/88\) relative to split primes for this one fixed pair. The seven listed pairs additionally permit both residual local nonanomaly conditions at each such sufficiently large \(p\). Even for the single pair their failures in \(X<p\le2X\) number \(O(\sqrt X)\): if \(p=a^2+b^2\) with the original primary generator and an exceptional study equality holds, the ordinary trace, up to sign \(2a\), must satisfy \((2a)^{88}=1\bmod p\). There are \(O(\sqrt X)\) possible integers \(a\); each nonzero integer \((2a)^{88}-1\) of size \(O(X^{44})\) has \(O(1)\) divisors prime and greater than \(X\). Each such divisor determines at most one rational study prime for that integer.

## Reproduction

The following complete file `verify_fixed89_ordinary_central_values.py` was rerun independently and returned the 28 displayed integers. Run with Python 3 and a C++17 compiler supporting signed 128-bit integers.

```python
"""Certify the 28 primitive central values for the 5, 89 anchored characters."""
from fractions import Fraction as F
from math import factorial, isqrt
from pathlib import Path
import subprocess
import tempfile

U, B, D = 2**22, 2**60, 2**40

def atan25(x):
    return sum((-1)**j * x**(2*j+1)/(2*j+1) for j in range(25))

# Alternating remainder is < 16/(51*5**51)+4/(51*239**51) < 10**-35.
pi0 = 16*atan25(F(1,5))-4*atan25(F(1,239))
den = 10**35
rt32 = F(isqrt(32*den**2), den)
# Rounding the two transcendental constants to 27 decimals is enough below.
pi0 = F((pi0*10**27).__floor__(), 10**27)
rt32 = F((rt32*10**27).__floor__(), 10**27)

def trigs(h):
    u=2*pi0*h/88
    c=sum((-1)**j*u**(2*j)/factorial(2*j) for j in range(33))
    s=sum((-1)**j*u**(2*j+1)/factorial(2*j+1) for j in range(33))
    return (int((D*c).__floor__()),int((D*s).__floor__()))

def expstep(d, Q):
    s=2*pi0/(rt32*d*Q)
    return int((B*sum((-s)**j/factorial(j) for j in range(7))).__floor__())

CS=[trigs(i) for i in range(88)]
ST=[[expstep(d,89),expstep(d,445)] for d in (137,219)]
header = ('const ll cs[88][2]={'+','.join('{%d,%d}'%v for v in CS)+'};\n'
          +'const ll steps[2][2]={'+','.join('{%d,%d}'%tuple(v) for v in ST)+'};\n')
cpp = r'''
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <vector>
using ll=long long;
using big=__int128_t;
const ll B=1LL<<60, D=1LL<<40;
const int U=1<<22;
''' +header+ r'''
int red(int a,int q){return (a%q+q)%q;}
int power(int a,int e,int q){
 int z=1;
 for(a=red(a,q);e;e>>=1,a=a*a%q)if(e&1)z=z*a%q;
 return z;
}
int main(){
 const int ex[]={1,2,3,4,5,6,7,37,38,39,40,41,42,43};
 int log89[89]={},log5[5]={};
 for(int i=0;i<88;i++)log89[power(13,i,89)]=i;
 for(int i=0;i<4;i++)log5[power(3,i,5)]=i;
 if(power(13,22,89)!=55||power(13,44,89)==1||power(13,8,89)==1)return 1;
 for(int row=0;row<2;row++){
  const int d=row?219:137;
  std::array<std::vector<ll>,2> E{std::vector<ll>(U+1),std::vector<ll>(U+1)};
  for(int v=0;v<2;v++){
   E[v][0]=B;
   for(int n=1;n<=U;n++)E[v][n]=big(E[v][n-1])*steps[row][v]/B;
  }
  int chi[220];
  for(int t=0;t<d;t++){
   if(d==137){int x=power(t,68,137);chi[t]=x==136?-1:x;}
   else{int x=red(t,3),y=power(t,36,73);chi[t]=(x==2?-1:x)*(y==72?-1:y);}
  }
  big sums[14]={};
  for(int a=-2047;a<=2047;a+=2)for(int b=-2048;b<=2048;b+=2){
    int n=a*a+b*b;
    if(n>U||(a+b-1)%4||n%89==0||chi[n%d]==0)continue;
    int tag=red(log89[red(a+55*b,89)]-log89[red(a-55*b,89)],88);
    if(n%5)tag=red(tag-22*(log5[red(a+3*b,5)]-log5[red(a-3*b,5)]),88);
    for(int i=0;i<14;i++){
     int v=ex[i]%4!=0;
     if(v&&n%5==0)continue;
     const ll* pair=cs[ex[i]*tag%88];
     sums[i]+=big(2*chi[n%d])*E[v][n]*(a*pair[0]-b*pair[1])/n;
    }
  }
  for(int i=0;i<14;i++){
   if(sums[i]<0)return 2;
   ll tag=sums[i]*1000/(big(B)*D);
   std::cout<<d<<" "<<ex[i]<<" "<<tag<<"\n";
   if(tag<20)return 3;
  }
 }
}
'''
with tempfile.TemporaryDirectory() as td:
    src=Path(td)/'check.cpp'
    exe=Path(td)/'check'
    src.write_text(cpp)
    subprocess.run(['g++','-std=c++17','-O2',str(src),'-o',str(exe)],check=True)
    subprocess.run([str(exe)],check=True)

```
