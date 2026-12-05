# Ônishi's quartic Gauss coefficient and the actual original Mellin mode

## Sources and precise scope

The primary source used here is Yoshihiro Ônishi, *Congruence Relations Connecting Tate-Shafarevich Groups with Hurwitz Numbers*, Interdisciplinary Information Sciences **16** (2010), 71–86, [DOI 10.4036/iis.2010.71](https://doi.org/10.4036/iis.2010.71), [published PDF](https://www.jstage.jst.go.jp/article/iis/16/1/16_1_71/_pdf). Its Theorems 2.2 and 2.4 concern quartic elliptic Gauss sums and their leading coefficients. Proposition 3.9 makes a further BSD-dependent identification for varying curves over $\mathbf Q(i)$; it is not an unconditional statement about either fixed curve in this topic.

The author's [publication page](https://math-meijo-u.heteml.net/) and [preprint](https://math-meijo-u.heteml.net/research/pub/congr.pdf) were also checked. The later [Ônishi–Sairaiji manuscript](https://math-meijo-u.heteml.net/research/pub/os.pdf) is listed as “to appear” and the available PDF retains placeholder publication details. We do not use its numerical inequality as a published black box. The simpler asymptotic bound below suffices.

A second relevant published source is Álvaro Lozano-Robledo, *Bernoulli–Hurwitz numbers, Wieferich primes and Galois representations*, Journal of Number Theory **130** (2010), 539–558, [DOI 10.1016/j.jnt.2009.10.013](https://doi.org/10.1016/j.jnt.2009.10.013), [author PDF](https://production.wordpress.uconn.edu/alozano/wp-content/uploads/sites/490/2014/01/lozano_robledo_BH.pdf). Its standing assumptions exclude discriminants $-3,-4$. In particular it does not supply the required result for our Gaussian CM curve. Its varying prime-generator Wieferich condition is not a fixed-unit non-Wieferich theorem and its representation-theoretic conclusions are not the usual Sha assertion here.

## The unconditional coefficient input

Use Ônishi's square-lattice normalization on $y^2=x^3-x$ with invariant differential $dx/(2y)$ and positive real period $\beta$. Thus
\[
 \zeta^*(z)=\frac1z-\frac{\pi_{\mathbf R}\bar z}{\beta^2}
                  +\sum_{j\ge1} D_{4j-1}z^{4j-1},\qquad D_{4j-1}=-G_{4j}.
\]
Let $p=N\lambda\equiv5\pmod8$, with the primary Gaussian prime $\lambda$ and quartic character $\chi_\lambda$ as in the source. Write $\widetilde\lambda^4=-\lambda$. For $p\equiv5\pmod{16}$ the elliptic Gauss sum uses $Z(z)=\zeta^*(\beta z)$; for $p\equiv13\pmod{16}$ it uses $\varphi(z)=\operatorname{sl}((1-i)\beta z)$. In either case denote it by
\[
 {\cal G}_\lambda=\frac14\sum_{r\bmod\lambda}\chi_\lambda(r)F(r/\lambda).
\]
The zero term is omitted in the usual character-sum sense. Theorem 2.2 gives
\[
 {\cal G}_\lambda=A_\lambda\widetilde\lambda^3,
\]
where $A_\lambda$ is a Gaussian root of unity times an odd rational integer. In particular $A_\lambda\ne0$. Theorem 2.4 gives
\[
 A_\lambda\equiv-\frac{\chi_\lambda(1-i)}4D_{3(p-1)/4}\pmod\lambda
              \quad(p\equiv5\pmod{16}),
\]
and
\[
 A_\lambda\equiv-\frac14 C_{3(p-1)/4}\pmod p
              \quad(p\equiv13\pmod{16}),
 \qquad \operatorname{sl}(z)=\sum_r C_rz^r.
\]
These are used with their actual normalization and congruence modulus.

Here is a complete bound sufficient to show these coefficients are units for all sufficiently large primes in the indicated classes. On the fixed complex torus each $F$ has only finitely many simple poles. The $p$ division nodes have separation comparable to $p^{-1/2}$. A noncoincident pole of fixed torsion order has distance at least $c p^{-1/2}$ from them, with $c>0$ independent of $p$: writing the difference in the lattice of denominator $C\lambda$ gives this immediately. For the pole at the origin, the zero node is omitted. The number of nodes at distances between $k/\sqrt p$ and $(k+1)/\sqrt p$ from a pole is $O(k+1)$, by packing disjoint disks of radius $c'/\sqrt p$. The value of a simple-pole function there is $O(\sqrt p/(k+1))$; the first shell obeys the same bound by the minimum distance. There are $O(\sqrt p)$ shells, and the bounded part of the function contributes $O(p)$. Therefore
\[
 |{\cal G}_\lambda|\ll p,\qquad
 |A_\lambda|\ll p/|\widetilde\lambda|^3=p^{5/8}<p
\]
for sufficiently large $p$. The real analytic bounded correction in $\zeta^*$ does not affect this estimate. If $\lambda$ divided $A_\lambda$, its underlying nonzero rational integer would be divisible by $p$, contrary to $|A_\lambda|<p$. Thus $A_\lambda$ is a $\lambda$-unit. The two displayed congruences give the promised unit Hurwitz or lemniscatic coefficient. No BSD assumption enters this argument.

## Matching to the already registered original functions

For $p\equiv5\pmod{16}$ put $j=(3p+1)/16$. Then $4j-1=3(p-1)/4$ and, for sufficiently large $p$, $1\le j\le(p-1)/4-1$. Formula (1) in [our R36](../results/R36-the-complete-original-quadratic-cls-digit-from-taylor-coefficients.md) has the exact universal coefficient
\[
 [X^{(p-1)/4-j}]L=-(4j-1)!G_{4j}=(4j-1)!D_{4j-1}.
\]
The factorial is a $p$-unit. This is consequently a unit in the actual universal $L$ entering the full original constant term, rather than in an unrelated curve's expansion. If one instead uses the dyadic coordinate $q=y/x$ of [053b R19](../../Astra-ShaPair-053b0974-20261205/results/R19-complete-dyadic-polynomial-and-fixed-original-robert-residues.md), the multiplier is $2-(-4)^j$. The criterion there shows it is a unit when $4\mid\operatorname{ord}_p(2)$; in the present class $(2/p)=-1$, so the 2-primary part of $\operatorname{ord}_p(2)$ equals that of $p-1$, which is $4$. Thus this also gives the corresponding actual dyadic coefficient.

For $p\equiv13\pmod{16}$ the lemniscatic identity in Ônishi Lemma 1.4 reads
\[
 \operatorname{sl}((1-i)z)=(1-i)\frac{\operatorname{sl}(z)}
                                      {\operatorname{sl}'(z)}
                         =(1-i)\frac{-x(z)}{y(z)}.
\]
It follows that the coefficient of the actual algebraic parameter $t(z)=-x(z)/y(z)$ at $r=3(p-1)/4$ is $(1-i)^{r-1}C_r$, again a unit.

These statements control specified universal modes. The original complete first digit in R36 (5) is
\[
 -A\,\mathrm{CT}_\alpha(L^2H-2LH_1+H_2),
\]
with the two actual old signed orbits; neither the congruence nor the estimate above evaluates that whole constant term. Similarly [R40](../results/R40-shallow-quartic-sums-of-the-two-complete-original-robert-derivatives.md) bounds complete quartic sums, but their relevant Mellin branches have order $(p-1)/4$, not the original trivial branch. No horizontal usual Sha conclusion is claimed.
