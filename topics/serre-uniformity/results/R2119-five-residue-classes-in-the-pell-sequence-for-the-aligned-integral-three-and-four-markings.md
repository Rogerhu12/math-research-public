# Five residue classes in the Pell sequence for the aligned integral three and four markings

Let $p\ge167$ be a nonsplit-normalizer prime of a non-CM $E/\mathbf Q$ with integral $J=j(E)$, rotation field $K$ and binary sign field $D=\mathbf Q(\sqrt{J-1728})$. Assume
$$
   J=t^3,\qquad K=D=K_3=\mathbf Q(\sqrt{-3(t^2+12t+144)}),\qquad
   \operatorname{im}\bar\rho_{E,4}^{\rm proj}\ \subseteq N_{\rm ns}(4).
$$
Here the last group is the projective normalizer of the unramified quadratic order modulo four. The same conclusion holds on replacing that last condition by $J=1728z^3(4-3z)$ for a rational $z$.

**Theorem.** There are integers $s,w,n$, with $w>0$, such that
$$
 t=4s(4-s^3),\qquad
 s+1+w\sqrt3=(1+\sqrt3)(2+\sqrt3)^n.
$$
Put $L=26165522663340060$. There is a row of the following table with
$$
                   n\equiv n_0\bmod L,\qquad (d_0/p)=-1.
$$

| $n_0$ | $s_{n_0}$ | $d_0$ | witness $q$ | $J\bmod q$ |
|---:|---:|---:|---:|---:|
| $0$ | $0$ | $-3$ | $13$ | $0$ |
| $1$ | $4$ | $-43$ | $11$ | $6$ |
| $-1$ | $-2$ | $-19$ | $5$ | $4$ |
| $-2$ | $-6$ | $-67$ | $19$ | $8$ |
| $-3$ | $-20$ | $-163$ | $43$ | $1$ |

In particular the entire family is excluded for $p$ splitting in all five indicated quadratic fields. If three is unramified in $K$, the first row is absent, so splitting in the last four fields suffices. The corresponding sets of primes have densities $1/32$ and $1/16$ by the independent quadratic classes. These exclusions concern the stated aligned family.

## 1. The small modular cover

The geometric projective group at four is $\mathrm{SL}_2(\mathbf Z/4)/\{\pm I\}\simeq S_4$. Indeed reduction gives $S_3$ with elementary abelian kernel of rank two, acting as the usual permutation group on the three nonzero kernel elements by conjugation. The kernel description comes from trace-zero first-order matrices modulo scalars. For a direct splitting take the order-three matrix
$$
              R=\begin{pmatrix}0&-1\\1&-1\end{pmatrix}
$$
and its determinant-one projective normalizer, which has order six and maps onto $S_3$. To see this, the Cartan of linear units of $(\mathbf Z/4)[R]$ has order twelve and surjective norm to $(\mathbf Z/4)^\times$ by the surjective residue trace on principal units. Adjoining quadratic conjugation doubles the order. The norm kernel reduces onto the order-three group, and conjugation can be adjusted by a Cartan multiplier to have determinant one. Division by $\{\pm I\}$ gives the assertion. The semidirect product is the affine group on four points.

Thus the normalizer marking has degree four over the invariant line. Geometrically the standard elliptic generators and parabolic have orders two, three and four, with the first of them a transposition since its reduction modulo two is nonidentity. The cover has a unique cusp of width four, ramification indices $(3,1)$ over zero and $(2,1,1)$ over $1728$. These are the cycle lengths in the natural four-point action. The determinant-surjective normalizer gives the curve over $\mathbf Q$ and the actual marking gives a rational point. Riemann–Hurwitz gives genus zero, and the unique cusp and the two ramification points away from it are rational. Put these three points at $\infty,0,1$ respectively. The degree-four polynomial with the indicated ramification and value at one is $1728z^3(4-3z)$.

It follows that $4-3z=s^3$ for some rational $s$, and $t=4s(4-s^3)$. Since $t$ is integral, so is $s$. A prime dividing the denominator with exponent $a>0$ would give valuation $v_q(4)-4a<0$ of $t$.

By the sign equality, $t-12$ has square class $-3$. Direct factorization gives
$$
 t-12=-4(s-1)^2((s+1)^2+2),\qquad
 t^2+12t+144=16(s^2+s+1)^2 Q(s)
$$
where $Q(s)=s^2(s-1)^2-6s+9$. Hence $(s+1)^2+2=3w^2$ with $w$ a positive integer, and $K=\mathbf Q(\sqrt{-3Q(s)})$. The integral pairs give exactly the displayed Pell parametrization. Indeed $s+1,w$ are both odd and the quotient of $s+1+w\sqrt3$ by $1+\sqrt3$ is a positive integral norm-one unit. The least such unit above one is $2+\sqrt3$.

As a further restriction, every prime $q>3$ ramifying in $K$ is $1$ or $19\bmod24$. The roots of $Q$ are the four numbers $\xi(-1\pm\sqrt{-2})$ for the two primitive cube roots $\xi$. They generate individually the biquadratic field $\mathbf Q(\sqrt{-2},\sqrt{-3})$. The four roots are distinct modulo $q>3$ since the discriminant of $Q$ is $2^6 3^4$. Thus a rational residue root forces both quadratic characters to be trivial.

## 2. Sifting the integer exponent

Write $s_n$ for the first coordinate in the Pell formula minus one. For each prime $5\le q<6000$, the reduction of $(s_n+1,w_n)$ is periodic starting at $(1,1)$, with invertible step $(x,y)\mapsto(2x+3y,x+2y)$. Use the period of the pair. For each residue of $n$ put $j=(4s_n(4-s_n^3))^3\bmod q$. Discard only if
$$
 j(j-1728)\ne0,\quad
             (-3Q(s_n)/q)=-1,\quad
       \sum_{a\in\mathbf F_q}(a^3-3za-2z)^{(q-1)/2}\ne0
                   \quad\text{in }\mathbf F_q,\qquad z=\frac{j}{j-1728}.
$$
The middle condition makes $q$ inert in the actual $K$. The indicated model is good of invariant $j$, and the original is a quadratic twist locally because the invariant is nonelliptic. Its degree-one trace would have to be zero modulo $p$ by the Cartan sign and hence zero as an integer since $2\sqrt q<p$. This contradicts the last test by Euler's criterion. No assertion at a deleted or ramified residue is needed.

Here is a complete finite verification in Python using integers. The final modulus before projection is $12L$. At each step only periods dividing the current modulus are used, so every permitted class necessarily survives all operations. Negative exponents are included by periodicity.

```python
from math import prod,isqrt
from functools import cache

steps = [2,3,2,5,7,2,3,11,13,2,17,19,23,29,31,37,41,43]
L = prod(steps)
def data():
    for q in range(5,6000):
        if any(q%a==0 for a in range(2,isqrt(q)+1)):
            continue
        x,y=1,1
        R=[]
        while True:
            R.append(x-1)
            x,y=(2*x+3*y)%q,(x+2*y)%q
            if (x,y)==(1,1):
                break
        if L%len(R)==0:
            yield q,R

@cache
def fails(q,s):
    j=pow(4*s*(4-s**3),3,q)
    if j*(j-1728)%q==0:
        return False
    d=-3*(s*s*(s-1)**2-6*s+9)
    if pow(d,(q-1)//2,q)!=q-1:
        return False
    z=j*pow(j-1728,-1,q)%q
    return sum(pow((x**3-3*z*x-2*z)%q,(q-1)//2,q)
               for x in range(q))%q!=0

tests=list(data())
M,S=1,[0]
for l in steps:
    S=[t+b*M for b in range(l) for t in S]
    M*=l
    for q,R in tests:
        if M%len(R)==0:
            S=[t for t in S if not fails(q,R[t%len(R)])]
    print(len(S),end=' ')
print(M)
print(M//12,{(x+3)%(M//12)-3 for x in S})
```

The successive counts are
$$
             2,6,12,22,18,22,28,20,16,19,19,19,19,19,19,19,19,19
$$
and the last set is $\{-3,-2,-1,0,1\}$. For the first row, the pair has period dividing six modulo three. Thus $s\equiv0$ and $w\equiv1\bmod3$. In $t=12-3v^2$ one has $v=2(s-1)w$ a unit at three. As $t^2+12t+144=9(v^4-12v^2+48)$, the field $K$ is ramified at three in this row.

## 3. The coefficient prime also distinguishes the five classes

The periods at the five witnesses in the displayed order are $12,10,3,5,11$, dividing $L$. This gives the recorded residues. In the last four rows the model of §2 has traces $-1,1,3,3$, respectively, by summing the quadratic character. Their Frobenius discriminants $a^2-4q$ are exactly $-43,-19,-67,-163$. These Frobenius matrices have nonzero trace modulo $p$, hence belong to the nonsplit Cartan, and are nonscalar since the discriminants are nonzero modulo $p$. Their discriminants must therefore be nonsquares there.

At the first row use the integral model argument of [the small nonpole trace test, §2](R2119-a-quadratic-class-extension-with-every-small-nonpole-split-for-arbitrary-rotation-field.md). After reaching good reduction with a totally ramified extension, the residue curve at $13$ has invariant zero. All such curves over $\mathbf F_{13}$ have models $y^2=x^3+b$ with $b\ne0$. Summing over the thirteen abscissas gives traces among $\pm2,\pm5,\pm7$. The discriminants are $-48,-27,-3$, all of square class $-3$. The same nonscalar argument proves the first row.
