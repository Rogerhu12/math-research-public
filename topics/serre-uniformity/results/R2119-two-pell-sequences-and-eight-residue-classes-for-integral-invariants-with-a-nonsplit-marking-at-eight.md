# Two Pell sequences and eight residue classes for integral invariants with a nonsplit marking at eight

Let $E/\mathbf Q$ be non-CM with integral invariant $J$. Suppose the projective image at eight lies in a nonsplit Cartan normalizer. Let $p\ge167$ be an actual nonsplit-normalizer prime, $K$ its rotation field, and $D=\mathbf Q(\sqrt{J-1728})$ the binary sign field. Put $\epsilon=1+\sqrt2$.

**Theorem.** Without any cube condition, there exist $e\in\{0,1\}$ and $n\in\mathbf Z$ such that
$$
 A+B\sqrt2=(\sqrt2)^e\epsilon^n,\qquad
 a=3+2^{5-2e}B^3(A-B),\qquad J=-64(a-3)(a+1)^3.                  \tag{1}
$$
With $H=\log|J|$ we have
$$
 H=4|4n-1|\log\epsilon+2\log2+O(e^{-H/8}).                          \tag{2}
$$
If $K=D$, reduce $n$ modulo $156993135980040360$. The only possibilities are in the table. At the prime $q$ the indicated residue of $J$ is forced, and the last column must be a nonsquare modulo $p$.

| $e$ | $n\bmod 156993135980040360$ | $q$ | $J\bmod q$ | required nonsquare |
|---|---|---|---|---|
| 0 | $-1$ | 11 | 6 | $-43$ |
| 0 | 0 | 13 | 0 | $-3$ |
| 0 | 1 | 13 | 0 | $-3$ |
| 0 | 3 | 41 | 10 | $-163$ |
| 1 | $-1$ | 7 | 3 | $-27$ |
| 1 | 0 | 5 | 2 | $-11$ |
| 1 | 1 | 5 | 4 | $-19$ |
| 1 | 2 | 17 | 3 | $-67$ |

## 1. The map from eight to four

At four take the parameter $a$ of [the integral four marking, §1](R2119-a-square-root-lower-bound-for-the-binary-sign-discriminant-at-every-integral-four-marking.md). Thus $a\in\mathbf Z$, the invariant is as in (1), the unique cusp is at infinity, and the elliptic points above zero and $1728$ respectively are
$$
                 a=3,\qquad a=-2\pm\sqrt{-2}.
$$
Write $H_4,H_8$ for the determinant-one nonsplit normalizers modulo four and eight, using compatible embeddings of the unramified quadratic order with an element $R$ of order three. The multiplier norm is onto, also from the principal units at four to the determinant kernel at four by the surjective residue trace. Thus $H_8$ maps onto $H_4$, whose order is twelve. The kernel in $H_8$ is $\{I,5I\}$, since a norm-one multiplier $1+4x$ has residue trace of $x$ zero and these residues are just the scalars. Consequently the map of marked curves has degree four, with geometric fiber over the unramified locus identified with
$$
          V=\mathfrak{sl}_2(\mathbf F_2)/\mathbf F_2 I .
$$
Indeed the kernel $I+4X$ at four in the full special linear group modulo eight acts on this fiber by translations, and the action of a lifted element of $H_4$ is affine with linear part induced by conjugation modulo two. Conjugation on $V$ is the natural faithful two-dimensional representation of $\mathrm{GL}_2(\mathbf F_2)$. In the coordinates given by the two off-diagonal entries, this follows by conjugating by the coordinate swap and by the upper elementary unipotent.

Above the cusp, the fourth power of a primitive parabolic is a nonzero translation. Thus the two cusp indices are $(2,2)$. Above the order-three point the linear part has order three. It has no nonzero fixed vector, so there is exactly one affine fixed point and the indices are $(3,1)$. At each order-two point the elliptic generator reduces to a transposition, as in [the four-cover computation, §1](R2119-five-residue-classes-in-the-pell-sequence-for-the-aligned-integral-three-and-four-markings.md). The affine permutation squares to the identity and has nontrivial linear part $T$ of order two. Its translation term is in $\ker(1+T)=\operatorname{im}(1-T)$, so it has two fixed points and indices $(2,1,1)$. There is no other ramification. Riemann–Hurwitz gives genus zero. The curve and map are over $\mathbf Q$ by determinant surjectivity, and the unique point of index three is rational.

Place that point at infinity on a rational coordinate $t$. By a rational translation the cusps have equation $t^2=d_0$ for a nonzero rational $d_0$. There is no splitting assumption on this pair. In the coordinate $z=t/\sqrt{d_0/2}$ the map is
$$
                 a-3=C(z-v)/(z^2-2)^2 ,
$$
where $C\ne0$, $v^2\in\mathbf Q$ and $v^2\ne2$. The two finite critical points away from the cusps have $3z^2-4vz+2=0$. Eliminating $z$ from this quadratic and $y(z^2-2)^2=C(z-v)$ by the resultant gives
$$
 (v^2-2)\big(1024(v^2-2)y^2+64Cv(4v^2-9)y-27C^2\big).
$$
Its roots must be $-5\pm\sqrt{-2}$. Comparing with $y^2+10y+27$ gives $C^2=-1024(v^2-2)$ and
$$
                     (v^2-1)(8v^4-28v^2+25)=0.
$$
Only $v^2=1$ is rational. The point at $z=v$ is rational in the $t$ coordinate, so $\sqrt{d_0/2}$ is rational. After possibly negating $z$, the map is
$$
                a=3+\frac{32(z-1)}{(z^2-2)^2}.                     \tag{3}
$$

## 2. Integral values

Write the actual rational point as $z=A/B$ with coprime integers. The point at infinity gives $J=0$, which is excluded. The number $A^2-2B^2$ is coprime both to $B$ and to $A-B$. By integrality of $a$ its square divides $32$. If it is even then $A$ is even and $B$ odd, giving valuation one. Thus $A^2-2B^2=\pm1,\pm2$. Up to a common sign, $A+B\sqrt2$ is a positive unit or $\sqrt2$ times a positive unit in $\mathbf Z[\sqrt2]$. The positive units are generated by $\epsilon$ (it has norm $-1$ and no unit is strictly between $1$ and $\epsilon$ by bounding the two conjugates). This proves (1).

For (2) put $y=A+B\sqrt2$, $\bar y=A-B\sqrt2$. Then
$$
      a-3=\frac{(y-\bar y)^3(\epsilon^{-1}y+\epsilon\bar y)}
                       {2\cdot4^e}.
$$
As $|n|$ grows this gives $|a-3|=\tfrac12\epsilon^{|4n-1|}(1+O(\epsilon^{-2|n|}))$. Substituting in $J$ gives (2).

## 3. The finite restrictions when $K=D$

Use primes $5\le q<6000$ with $J$ nonelliptic modulo $q$ and $J-1728$ nonsquare there. By $K=D$ such $q$ are inert in $K$, so the degree-one trace on a good model of this residual invariant must be zero. Indeed the original is locally a quadratic twist of the model of [the aligned Pell sieve, §2](R2119-five-residue-classes-in-the-pell-sequence-for-the-aligned-integral-three-and-four-markings.md), the Cartan test forces the trace to vanish modulo $p$, and $2\sqrt q<p$. Test the trace by Euler's criterion.

The step $(A,B)\mapsto(A+2B,A+B)$ is invertible modulo each $q$. Stop each orbit at its first projective return. Multiplication by the resulting scalar does not change $a$ modulo $q$, since the norm changes by a sign and the scalar therefore has fourth power one. Negative indices are included. The complete integer verification follows.

```python
from math import prod,isqrt
from functools import cache
steps=[2,2,2,3,5,7,3,11,13,2,17,19,23,29,31,37,41,43]
L=prod(steps)
def data(e):
  for q in range(5,6000):
    if any(q%a==0 for a in range(2,isqrt(q)+1)):
      continue
    x,y=(1,0) if e==0 else (0,1)
    R=[]
    while True:
      R.append(3+32*y**3*(x-y)*pow(4**e,-1,q))
      x,y=(x+2*y)%q,(x+y)%q
      if (x==0 if e else y==0):
        break
    if L%len(R)==0:
        yield q,R
@cache
def fails(q,a):
  j=(-64*(a-3)*(a+1)**3)%q
  if j*(j-1728)%q==0:
    return False
  d=j-1728
  if pow(d,(q-1)//2,q)!=q-1:
    return False
  z=j*pow(j-1728,-1,q)%q
  return sum(pow((x**3-3*z*x-2*z)%q,(q-1)//2,q)
             for x in range(q))%q!=0
for e in [0,1]:
 tests=list(data(e))
 M,S=1,[0]
 for l in steps:
    S=[t+b*M for b in range(l) for t in S]
    M*=l
    for q,R in tests:
        if M%len(R)==0:
            S=[t for t in S if not fails(q,R[t%len(R)])]
    print(len(S),end=' ',flush=True)
 print(M)
 print(M//2, sorted({(x+1)%(M//2)-1 for x in S}))
```

The first four counts are $2,4,8,14$ in each run. The fifth is $8$ or $10$ respectively, and all remaining counts are seven. Projection from the final modulus $313986271960080720$ to its half gives the two residue sets in the table.

For $q=11,13,41,7,5,17$ respectively the projective periods are $12,7,10,6,3,8$, all dividing the stated modulus. At the nonzero residues in the table, the same model has traces $-1,1,-1,-3,1,1$ in row order omitting the two zero residues. The discriminants of Frobenius are precisely the displayed nonsquares. The traces and discriminants are nonzero modulo $p$, so the Frobenius elements up to quadratic twist belong to the nonsplit Cartan and are nonscalar. This proves the tests. For the zero residues at $13$ use [the invariant-zero calculation, §3](R2119-five-residue-classes-in-the-pell-sequence-for-the-aligned-integral-three-and-four-markings.md), which uses only potential good reduction and the residue at $13$.
