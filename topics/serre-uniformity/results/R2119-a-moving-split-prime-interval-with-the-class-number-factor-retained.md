# A moving prime interval and a second use of the ideal count

**Theorem (proved).** Use (1) and (3) of [the two-factor-scale theorem](R2119-two-largest-prime-factors-of-the-actual-discriminant-and-the-quarter-power-bound.md), so $Z=\log D$, $\chi=\chi_{-D}$, $10^5/\log Z\le u\le a/4$, $Q_1\le D^{2a-u}$ and $Q_2\le D^{a-u}$.

Assume the hypotheses of (1) with $a\to0$. Write $H_K=L(1,\chi)$, $A(v)=\sum_{n\le v} a_K(n)$, $a_K=1*\chi$. Put

$$
 Y=\sqrt D\,D^a,\qquad X_1=\sqrt D\,D^{3a},\qquad
 X_2=\sqrt D\,D^{4a}.
$$

There is a dyadic interval $(T,2T]$ meeting $(Y,X_2]$ with

$$
     \#\{T<q\le2T:q\text{ split prime}\}
                 \gg H_K T/Z^2.                                    \tag{4}
$$

In particular the full interval lies inside $[\sqrt D\,D^{a/2},\sqrt D\,D^{5a}]$ for large $D$. When $Q_1\le D^{C_0/\log Z}$ for fixed $C_0$, take $u=10^5/\log Z$ and $a=(4\cdot10^5+2C_0)/\log Z$.

First, for $v\ge D^{2a}$, (1) and the hyperbola proof of (3) give

$$
      A(v)/v=H_K+O\big(\exp(-Z^{0.99})\big).                         \tag{5}
$$

Indeed $u\ge10^5/\log Z$, $a\ge4u$ imply $cZ\ge 3 Z^{0.99}$ eventually, and $D^a/v\le D^{-a}$. Independently, applying (1) with fixed parameters $a_*=1/20$, $u_*=1/80$, which are admissible eventually since $Q_1=D^{o(1)}$, gives some fixed $\kappa>0$ with

$$
      A(v)/v=H_K+O(D^{-\kappa})\qquad(v\ge D^{1/10}).                 \tag{6}
$$

Use $H_K=D^{o(1)}$ in the two-sided sense from Siegel. Write $\nu(n)=\Lambda(n)(1+\chi(n))$. The key point is the elementary domination

$$
             0\le\nu(n)\le a_K(n)\log n.
$$

It follows from $a_K\log=a_K*\nu$, $a_K\ge0$ and $a_K(1)=1$. Consequently (6) and dyadic summation give

$$
               \sum_{D^{1/5}<n\le Y}\frac{\nu(n)}n\ll H_K Z^2.      \tag{7}
$$

At $X=X_1,X_2$, partial summation of (6) gives, for a fixed $\kappa'>0$,

$$
 \begin{aligned}
 \frac1X\sum_{n\le X}a_K(n)\log n
   &=H_K(\log X-1)+O(D^{-\kappa'})\\
   &=\sum_{d\le X}\frac{\nu(d)}{d}\frac{A(X/d)}{X/d}.
 \end{aligned}
$$

For the integral below $D^{1/10}$ use $A(v)\le v(1+\log v)$. Subtract the two identities. The terms with $d\le D^{1/5}$ cancel up to $O(D^{-\kappa}Z^2)$ by (6). For $D^{1/5}<d\le Y$ use (5) at both ends, since $X_1/Y=D^{2a}$. By (7) their total error is

$$
                O\big(H_K Z^2\exp(-Z^{0.99})\big).
$$

This is where the second use of the ideal count matters. No comparison between $\exp(-Z^{0.99})$ and $H_K$ is needed. By positivity the remaining terms at $X_2$ alone give

$$
          \sum_{Y<d\le X_2}\frac{\nu(d)}d\frac{A(X_2/d)}{X_2/d}
                            \gg H_K a Z.
$$

Higher prime powers contribute $O(Z^3Y^{-1/2})$ by summing the reciprocal powers over integer bases, and ramified primes contribute $O(Z^3/Y)$. The other terms are split primes, each bounded by $O(Z^2/q)$. Thus their reciprocal sum is $\gg H_K a/Z$. There are $O(aZ)$ dyadic intervals meeting the range, giving (4).

The count (4) also has the correct scale for the ordinary classes. Indeed the class number is $h=H_K\sqrt D/\pi$ for large $D$. The average number of the sampled primes per class, after choosing one orientation per prime, is $\gg T/(\sqrt D\,Z^2)$, independently of $H_K$. In the actual setting with $\log P/\log D\to\theta>1/4$, deleting the split true poles costs $O(1+T/P_0)$ by [the dual ideal construction](R2119-many-small-dual-ideals-sharing-one-enhanced-artin-value.md), where $P_0\ge\sqrt P$, so the same average survives. Individual classes have $O(T/\sqrt D)$ sampled primes by the angular spacing argument of [the dual ideal construction](R2119-many-small-dual-ideals-sharing-one-enhanced-artin-value.md). Hence $\gg h/Z^2$ classes have at least $c_1 T/(\sqrt D\,Z^2)$ sampled primes for an absolute $c_1>0$.

For clarity, [the sharp common-value theorem](R2119-the-sharp-quarter-power-bound-for-the-entire-common-ideal-fibre.md) §8 as stated uses a fixed positive lower margin in the norm exponent. At the moving scale in (4) one may repeat the argument of [the dual ideal construction](R2119-many-small-dual-ideals-sharing-one-enhanced-artin-value.md) §§2–3 directly. From the earlier bound $P\le D^{1/2+o(1)}$, the elementary estimate $\omega(P)\le 3Z/\log Z$ holds for large $D$ by separating primes below $Z^{1/2}$. Passing to one twelfth root costs at most $12^{\omega(P)}$ per class, leaving

$$
          t'\gg\frac{T}{\sqrt D\, Z^2\,12^{\omega(P)}}\longrightarrow\infty
$$

because $T/\sqrt D\ge D^{a/2}$ and $a\ge4\cdot10^5/\log Z$. Three-dimensional packing gives $P\ll\sqrt T\,Z^2\,12^{\omega(P)}=D^{1/4+o(1)}$, impossible. In the plane case the index and the norm of the linear form cost at most $O(Z^2\,12^{\omega(P)})=D^{o(1)}$. One can retain a common index $r$ by pigeonholing over $D^{o(1)}$ possibilities. As in §3 of the dual ideal construction the trace functional is nonzero since $P>r$, and multiplying by $r\sqrt{-D}$ gives integral ideals of norm at most $D^{1+o(1)}$. Thus the same construction supplies the common reading in $D^{1/2-o(1)}$ classes, contradicting [the sharp common-value theorem](R2119-the-sharp-quarter-power-bound-for-the-entire-common-ideal-fibre.md). The convergence of $a$ to zero has not been used as a quantitative rate for the final determinant argument.
