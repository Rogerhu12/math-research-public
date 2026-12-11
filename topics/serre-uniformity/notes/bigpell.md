# A common Pell modulus for every aligned three and four row and every aligned eight row

Use either [the five rows with integral three and four markings](R2119-five-residue-classes-in-the-pell-sequence-for-the-aligned-integral-three-and-four-markings.md) or [the eight rows with an integral eight marking](R2119-two-pell-sequences-and-eight-residue-classes-for-integral-invariants-with-a-nonsplit-marking-at-eight.md). In each case assume all hypotheses for the residue table there, in particular the stated sign equalities and an actual exceptional prime $p>30319$. Use $n_0$ for the small signed representative in that table, and set
$$
                 U=163\prod_{3\le q\le89,\ q\ \mathrm{prime}}q .
$$

**Theorem.** On all thirteen rows,
$$
           4U\mid n-n_0\quad\text{at three and four},\qquad
           8U\mid n-n_0\quad\text{at eight}.
$$
Here $U$ has $24$ distinct prime factors. In particular for any set of at most four prime exclusions there are at least $2^{20}$ divisors of $U$ avoiding those primes.

Write $L$ for the modulus of the corresponding earlier result and $n=n_0+Lj$. We verify separately $j\equiv0\bmod\ell$ at the ten primes from $47$ through $89$ and at $163$. For each such $\ell$ use only primes $q$ for which $N=q-(D/q)$ is divisible by $\ell$ and divides $L\ell$. Here $D=2$ for the eight marking and $D=3$ for three and four. In the former case $N$ is a period of the projective pair $A:B$ since the ratio of the two conjugates of $1+\sqrt2$ has norm one. A scalar change preserving the norm up to sign has fourth power one and leaves the formula for the four-level parameter unchanged. In the latter case $N$ is a period of the pair itself by the norm-one property of $2+\sqrt3$.

At nonelliptic residues with $J-1728$ a nonsquare modulo $q$, the prime is inert in the actual rotation field by the sign hypothesis. Thus the degree-one trace must be zero modulo $p$ and hence zero since $2\sqrt q<p$, exactly as in the two cited calculations. The code uses Euler's criterion on the same good model and needs no test at the omitted residues.

```python
from math import isqrt
from functools import cache

Q=[q for q in range(47,90,2)
   if all(q%a for a in range(2,isqrt(q)+1))]+[163]

@cache
def bad(q,j):
    if j*(j-1728)%q==0 or pow(j-1728,(q-1)//2,q)!=q-1:
        return False
    z=j*pow(j-1728,-1,q)%q
    return sum(pow((x**3-3*z*x-2*z)%q,(q-1)//2,q)
               for x in range(q))%q!=0

def test(D,L,rows):
    for l in Q:
        T=[list(range(l)) for h in rows]
        for q in range(5,30320,2):
            sign=(q%8 in (1,7)) if D==2 else (q%12 in (1,11))
            N=q-1 if sign else q+1
            if N%l or L%(N//l):
                continue
            if any(q%i==0 for i in range(3,isqrt(q)+1,2)):
                continue
            R={}
            for e in {h[0] for h in rows}:
                x,y=(1-e,e) if D==2 else (1,1)
                R[e]=[]
                for _ in range(N):
                    if D==2:
                        a=(3+2**(5-2*e)*y**3*(x-y))%q
                        R[e].append((-64*(a-3)*(a+1)**3)%q)
                        x,y=(x+2*y)%q,(x+y)%q
                    else:
                        s=x-1
                        R[e].append(pow(4*s*(4-s**3),3,q))
                        x,y=(2*x+3*y)%q,(x+2*y)%q
            for h,(e,n) in enumerate(rows):
                T[h]=[t for t in T[h] if not bad(q,R[e][(n+L*t)%N])]
            if all(S==[0] for S in T):
                print(l,q)
                break
        assert all(S==[0] for S in T)

test(2,156993135980040360,
     [(0,-1),(0,0),(0,1),(0,3),(1,-1),(1,0),(1,1),(1,2)])
test(3,26165522663340060,
     [(0,-1),(0,0),(0,1),(0,-2),(0,-3)])
```

In increasing order of $\ell$ the final primes used are respectively
$$
\begin{aligned}
 &3947,4133,12391,7321,5897,8093,8467,10271,9463,13171,30319,\\
 &5827,4027,6491,14519,15277,12211,13577,18803,15107,13171,21191 .
\end{aligned}
$$
Thus all additional primes divide $j$. Factoring the original two moduli gives the assertion.

