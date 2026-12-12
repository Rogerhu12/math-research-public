# A fixed rank-one isogeny denominator quotient at the joint three and eight marking

**Theorem (proved).** Assume the hypotheses of [the level-eight pole equations](R2119-a-dyadic-normalizer-at-eight-and-the-original-pole-equation.md) and also $J\in\mathbf Q^{\times3}$. Write $P$ for the product of all attained large powers there. Put
$$
            M:Y^2=X^3+8,\qquad M':Y^2=X^3-216.
$$
For a nonzero rational point $Q$ write $B(Q)>0$ for the square root of the reduced denominator of its first coordinate. The actual marking gives $Q\in M(\mathbf Q)$ of infinite order, where $M(\mathbf Q)$ has rank **exactly one**. For the rational three-isogeny $\phi:M\to M'$ with kernel $O,(0,\pm\sqrt8)$ one has
$$
          \frac{B(\phi Q)}{B(Q)}=|Z|^P,\qquad
          \operatorname{den}(J)=|Z|^{24P},\qquad
          h(J)=48\widehat h_M(Q)+O(1) .                            \tag{1}
$$
Here $Z$ is an odd integer with $|Z|>1$, and every prime divisor is $\pm1\bmod8$ and $\pm1\bmod s^{h_s}$ at each attained large prime power. For $q\ge5$ the extra denominator occurs precisely on reduction to one of the two nonidentity kernel points. Its order there is $v_q(X(Q))$.

## 1. The actual point and its isogenous image

Keep $a,b,D,w,e,z$ from the level-eight theorem. Since $-4(w+8)=-256a^3b/D^2$ is a cube, $4D/b^2$ is a cube as well: the quotient of the former by the latter is $(-4ab/D)^3$. Set
$$
              X^3=4D/b^2,\qquad Y=2(a+b)/b.
$$
Then $Y^2=X^3+8$. Since $(D,b)=1$ and $D=2^e z^P$ with $3\nmid P$, every valuation of $z$ at an odd prime is divisible by three. Thus $z=Z^3$. Similarly all valuations of $b$ away from two are multiples of three. Comparing at two gives exactly
$$
 \begin{array}{c|c|c|c}
 e & b & X & Y\\ \hline
 1 & y^3,\quad y\ {\rm odd} & 2Z^P/y^2 & 2(a+b)/y^3\\
 0 & 2y^3 & Z^P/y^2 & (a+b)/y^3 .
 \end{array}
$$
Indeed when $e=0$ the exponent of two in $b$ is $1\bmod3$. In both rows the first coordinate is reduced and $B(Q)=|y|$. Also $\operatorname{den}(J)=|z|^{8P}$ and $|z|>1$ by [the integral exclusion of the simultaneous eight and three conditions](R2119-the-integral-adelic-index-and-the-forced-ternary-row.md). The true-pole congruences at the large powers follow from the Tate semisimplification: an outer Frobenius has trace zero, and a Cartan multiplier having a primitive eigenvector is scalar.

The map
$$
        \phi(X,Y)=\left(\frac{X^3+32}{X^2},
                     \frac{Y(X^3-64)}{X^3}\right)
$$
takes values in $M'$ by substitution. It sends the origin to the origin and has precisely the stated simple kernel in characteristic zero, so is the indicated isogeny. For $X=A/B^2$ in lowest terms the new first coordinate is
$$
                    \frac{A^3+32B^6}{A^2B^2}.
$$
No odd prime cancels. If $A$ is odd the fraction is already reduced at two, and if $A=2Z^P$ the numerator has valuation three and cancels the entire factor four of the denominator. This proves the ratio in (1) and the primewise assertion since $M$ has good reduction at $q\ge5$.

Conversely the functions on $M$ giving this map to the invariant line are
$$
          w+8=128(Y-2)^3/X^6,\qquad J=-4w^3(w+8).
$$
The function $w+8$ has poles of order six at the two nonidentity kernel points and no others, being regular also at infinity. Hence $(J)_\infty=24((0,\sqrt8)+(0,-\sqrt8))$ is linearly equivalent to $48(O)$ by the divisor of $X$. Functoriality of Weil heights and the bounded difference from the canonical height prove (1) with the convention $h(X(Q))=2\widehat h_M(Q)+O(1)$. The pair of poles here is fixed, regardless of the original $K_s$.

## 2. A two-isogeny descent

After translation $u=X+2$ the first curve is $Y^2=u^3-6u^2+12u$. Its two-isogenous curve for the kernel at $u=0$ is $v^2=t^3+12t^2-12t$. Recall the elementary descent on $y^2=x^3+A x^2+B x$ by sending a point to $[x]$, with values $[1]$ at infinity and $[B]$ at $(0,0)$. This is the Kummer map for the dual two-isogeny by the divisor $2(0,0)-2(O)$ of $x$. An image class has a squarefree representative $b_1$ dividing $B$ and necessarily
$$
                 n^2=b_1 m^4+A m^2 e_0^2+(B/b_1)e_0^4,\qquad
                           (m,e_0)=1 .
$$
Indeed valuations away from $B$ are even, and substitution of $x=b_1m^2/e_0^2$ gives the equation. The special classes are already included. The product of the two image sizes is $2^{\operatorname{rank}+2}$: the composite is multiplication by two and the dual kernel contributes an extra factor two to the product of indices, since $M$ has only one rational nonzero two-torsion point and it maps to the origin.

On the first curve $u$ is nonnegative since $u^2-6u+12$ is positive. Classes $1,3$ occur. For class $2$ the equation gives $n^2=2m^4-6m^2e_0^2+6e_0^4$, forcing $3\mid m$ by reduction modulo three and then valuation one, impossible. This excludes $6$ as well by multiplication by $3$. On the second curve the classes $1,-3,-2,6$ occur by the point $(0,0)$ and $(-2,8)$, and the subgroup property. Class $2$ would give $n^2=2m^4+12m^2e_0^2-6e_0^4$ with the same contradiction at three. Multiplying by the four known classes excludes every remaining possibility. Thus the sizes are two and four, giving rank one.

For torsion, reduction at 5 and 11 gives orders 6 and 12 respectively since cubing is bijective at both primes. The prime-to-residue-characteristic injection at these primes bounds the torsion order by 6. The three-division polynomial $3X(X^3+32)$ has no root giving a rational point. Thus the only rational torsion is $O$ and $(-2,0)$. The latter has isogeny denominator ratio one, impossible in (1), so the actual point is nontorsion.

This identifies a perfect power in a quotient of two denominators on a single fixed isogeny. It does not require the original denominator $B(Q)$ itself to be a power.
