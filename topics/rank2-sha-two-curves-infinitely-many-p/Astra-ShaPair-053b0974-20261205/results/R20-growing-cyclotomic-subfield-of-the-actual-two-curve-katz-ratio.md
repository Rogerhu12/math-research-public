# R20. A growing cyclotomic subfield of the actual two-curve Katz cross ratio

Let \(I=\mathbf Q(i)\). At each sufficiently large good split study prime \(p\), use the common Teichmüller character \(\omega\), the matched Gaussian place, and the two original Katz rows \(B_{j,d}\) of [R39](../../Astra-ShaPair-c9c9d1e4-20261205/results/R39-a-nonzero-two-character-katz-determinant-and-three-local-orders.md), commit 34145998c64849bf2f214b2e84f8de1f5e352b0d. Put
\[
 m=p-1,\quad K=I(\mu_{m/2}),\quad
 R=\frac{B_{2,137}B_{4,219}}{B_{4,137}B_{2,219}},\quad
 a=137/219,\quad r=\operatorname{ord}_{\mathbf F_p^\times}(a).
\]
All four entries are nonzero by R39. The fixed curves give the following inclusions for the actual value:
\[
 I\bigl(\omega(a)^{24}\bigr)\ \subseteq\ I(R)\ \subseteq\ K.               \tag{1}
\]
In particular, with \(s=r/\gcd(r,24)\),
\[
 [I(R):I]\ \ge\ \tfrac12\varphi(s)\ \gg\ \sqrt{\log p}.                  \tag{2}
\]
For a set of relative density one among split primes the stronger bound is \( [I(R):I]\ge p^{1/2-o(1)}\). These lower bounds concern the exact number \(R\).

## A sector bound at every embedding

By the Euler formula of R39, \(R=(219/137)^2 t W\), where
\[
 t=\omega(a)^2,\qquad
 W=\frac{L_{2,137}L_{4,219}}{L_{4,137}L_{2,219}} .
\]
For every complex embedding of \(K\) fixing \(I\), the corresponding four Euler products retain the bounds of R39. In an individual Euler factor \((1-z)^{-1}\) of \(L_{j,d}\) one has \(|z|\le (N\mathfrak q)^{-(j+1)/2}\). Its convergent logarithm has magnitude at most \(-\log(1-|z|)\). Summing over the Gaussian primes away from \(2\) bounds the magnitude of this particular logarithm of \(L_{j,d}\) by \(\log U_j\), where \(U_j\) is R39's dyadically depleted Gaussian zeta majorant. Omitted factors contribute zero to the logarithm. Consequently every \(\sigma W\) has an argument of absolute value at most \(2\log(U_2U_4)\). R39 certifies \(U_2U_4<159/100\), and
\[
             4\log(159/100)<1.88<3\pi/5.                                   \tag{3}
\]
For the first strict inequality, the first four terms of the exponential series at \(47/100\) already sum to more than \(159/100\).

Let \(g\in\mathrm{Gal}(K/I)\) fix \(R\), write \(g(t)=t^b\), and set \(u=t^{b-1}\). For each \(c\in\mathrm{Gal}(K/I)\) the equality \(cg(R)=c(R)\) implies \(c(u)=c(W)/cg(W)\). By (3) its principal argument has absolute value strictly less than \(3\pi/5\). If \(d=\operatorname{ord}(u)\), this bounds the absolute arguments of **all** primitive \(d\)-th roots. Indeed each embedding of \(\mathbf Q(u)\) extends to the normal extension \(K/\mathbf Q\). If that extension conjugates \(i\), compose it with complex conjugation. The resulting automorphism fixes \(I\), and conjugating a root preserves the absolute value of its principal argument.

For odd \(d\ge3\), the exponent \((d-1)/2\) gives a primitive root of argument \(\pi(1-1/d)\). For \(4\mid d\) and \(d\ge8\), take \(d/2-1\), which gives \(\pi(1-2/d)\). For \(d\equiv2\bmod4\) and \(d\ge10\), the odd number \(d/2-2\) is coprime to \(d\), since any common divisor divides four. Its argument is \(\pi(1-4/d)\). Each displayed angle is at least \(3\pi/5\). The order \(d=2\) also violates (3). Thus \(d\in\{1,4,6\}\), and \(g(t^{12})=t^{12}\). Every automorphism fixing \(R\) fixes \(t^{12}\), proving (1) by Galois correspondence.

## Degree on all primes and in dyadic intervals

The root \(\omega(a)^{24}\) has exact order \(s\). Its field over \(\mathbf Q\) has degree \(\varphi(s)\), and intersecting with \(I\) loses at most a factor two. Since \(p\mid 219^r-137^r\), one has \(r\ge\log p/\log219\). The elementary inequality \(\varphi(s)\ge\sqrt{s/2}\) follows by multiplying the inequalities on prime powers, with a possible factor \(1/\sqrt2\) at \(2\). This proves (2).

For \(X<p\le2X\), every prime with \(r\le Y\) divides
\(\prod_{1\le j\le Y}(219^j-137^j)\). The logarithm of this product is \(O(Y^2)\), so at most \(O(Y^2/\log X)\) such primes occur. Taking \(Y=\sqrt{X/\log X}\) yields \(O(X/\log^2 X)\) exceptions even among all rational primes. By the prime number theorem for \(1\bmod4\), their relative proportion among split primes in the interval tends to zero, and the same holds after summing dyadic intervals. Outside the exceptions, \(s\ge Y/24\). If \(k\) is the number of distinct prime factors of \(s\), then \(s\ge k!\), whence \(k=O(\log s/\log\log s)\) by multiplying the last half of the factors in \(k!\). Thus \(\varphi(s)\ge s\,2^{-k}=s^{1-o(1)}\), proving the density-one bound.

## Local scope

The valuations \(5,7,9\) of R39 are lower bounds for the **cross determinant**
\(D=B_{2,137}B_{4,219}-B_{4,137}B_{2,219}\) at the matched place. Their hypotheses are respectively the unconditional rank-two setting, failure of both original two-digit tests, and infinitude of both usual \(p\)-primary groups. Passing from \(D\) to \(R-1\) divides by the actual product \(B_{4,137}B_{2,219}\), whose valuation can increase. Formula (1) neither asserts these bounds for \(R-1\) nor rules out a representative in a smaller field that only matches the selected congruence to finite precision. No new prime with a finite usual primary group follows from (1).
