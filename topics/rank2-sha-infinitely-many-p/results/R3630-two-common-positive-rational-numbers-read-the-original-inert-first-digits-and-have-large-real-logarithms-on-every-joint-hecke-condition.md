# R3630 — Two common positive rational numbers read the original inert first digits and have large real logarithms on every joint Hecke condition

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-two-common-positive-rational-numbers-read-the-original-inert-first-digits-and-have-large-real-logarithms-on-every-joint-hecke-condition.md)。以下保留全部证明正文。

# Two common positive rational numbers read the original inert first digits and have large real logarithms on every joint Hecke condition

Put $F_q:x^3+y^3=q$ for $q=19,37$. There is one fixed integral polynomial $A$ in finitely many good **old** Hecke operators and, for every sufficiently large good prime $s$, two explicit lists of rational coefficients and positive rational norm fractions on the definite algebra of discriminant $3$. Their products give positive rationals $S_{19}(s),S_{37}(s)$. The polynomial is chosen once and the lists use its ordinary Brandt correspondences and one $T_s$. They have the following simultaneous properties.

* Given any finite set of sufficiently large inert study primes $p$, a positive-density set of the same auxiliary primes $s$ gives the original two marked square roots $U_{q,p}$ to their first possible digits:
$$
       \frac{U_{q,p}}p
          \equiv\frac{1}{3c_A D_q(s)}\frac{\log_p S_q(s)}p\pmod p ,
          \qquad q=19,37.                                                        \tag{1}
$$
Here $D_q(s)>0$ clears the finite rational exponents and is a unit at all the chosen $p$; $c_A\in\mathbf Q^\times$ is fixed and a unit away from finitely many primes. The logarithm is the usual branch with $\log_p p=0$.
* On a positive-density subset of each such joint Chebotarev condition one has for **both** products
$$
             |\log S_q(s)|\ \gg\ D_q(s)\sqrt{s}.                                  \tag{2}
$$
Here $\log$ is real and the implied constant is independent of the study primes. The high real mass lies on a fixed classical CM Hecke eigensystem whose passive and both active toric periods are nonzero. No inserted powers of rationals prescribed to be local $p$-th powers are used.
* Nonvanishing of the residue on the right of (1) for a fixed $p,q$ implies finiteness of the whole usual $\Sha(F_q/\mathbf Q)[p^\infty]$. A real logarithm in (2) can be large while its $p$-adic logarithm is divisible by $p^2$. The estimates distinguish these two conclusions.

## From the old norm fractions to the actual marked residue

Write $B=K+KJ$, $K=\mathbf Q(\sqrt{-3})$, $J^2=-1$, $Jz=\bar zJ$. Use the fixed old $3$-projector and the $\mathrm{GL}_2(\mathbf F_p)$ depth-zero type $\tau$ of the [linear simultaneous Hecke projection](../notes/2026-12-14-one-order-three-inertia-element-isolates-the-marked-first-orbit-definite-line-by-a-single-hecke-operator-at-all-precisions.md). Write $\kappa_p(g)=\operatorname{Tr}(P_T\tau(g))$, where $P_T$ averages the norm-one nonsplit torus in the marked frame. In the definite module take as initial vector the Poincaré vector of the passive point with local toric vector $v$. More explicitly, before the fixed old $3$-projection take the vector supported at its old class, averaged over its finite stabilizer; multiply by its stabilizer factor if using the usual $1/|\Gamma_i|$ inner product. This is the vector representing evaluation at the passive class in each unitary coefficient space. The old $3$-operator can be taken orthogonal (isotypic projection followed by averaging the compact torus). Its reduction to the scalar old space has nonzero projection on $F_1$ since the passive period there is nonzero; the scalar space with this test is the one rational line of level $27$. Thus the scalar passive value of the initial vector is a fixed nonzero rational. These prescriptions specify the same old data for all $p$.

Apply the fixed old operator $A$ to this initial vector, writing the resulting seed as $\Phi_p^A$. We will choose $A$ such that its eigenvalue on $F_1$ is nonzero. Denote by $c_A\ne0$ the scalar passive evaluation of this old seed in the trivial coefficient space; its active evaluations are zero since $L(D\nu_q,1)=0$. Use the same real color functional as for the marked square root: after the cyclic orientation in the definite comparison, one may take $C_0-(C_1+C_2)/2$. This equals $U_{q,p}$ times the passive value on the marked eigensystem. The measure has real rational weights, and the target's phase is thereby fixed.

Given a finite set of $p$, use a common $s$ projecting to the marked lines modulo $p^2$ by the linear Hecke projection. In the numerator of its formula (2), now applied to the seed $\Phi_p^A$, all operations have fixed rational coefficients. Expand the finite correspondences, all class stabilizer averages, and the old projector. The rationality of its coefficients can either be read from the scalar form's rational system at $3$, or from the multiplicity-one Jacquet–Langlands representation at $3$: its character is fixed by coefficient conjugation for the rational newform $F_1$, so its finite isotypic idempotent has rational coefficients. Obtain
$$
         2\mathcal P_q(\Phi_p^A)-\mathcal P_q(T_s\Phi_p^A)
                   =\sum_{j}c_j\kappa_p(g_j).
$$
The rational projective quaternion representatives $g_j=a_j+b_jJ$, their order of multiplication, and the $c_j\in\mathbf Q$ are common for all sufficiently large study primes for this joint correspondence. Use representatives integral and invertible at the study primes up to scalar (the fixed old representatives may be taken trivial there). The correspondences have level supported only on the fixed old choices, on $q,s$, and on the finite support of $A$. At the other primes the local matrix is in the maximal compact. The expansion in the trivial type is $(2-a_s(F_1))$ times the zero active old evaluation. Consequently $\sum_j c_j=0$ exactly. The analogous constant term for the passive denominator is $(2-a_s(F_1))c_A$, congruent to $3c_A$ modulo $p$ by the marked residual Frobenius condition.

For $d_j=N a_j+N b_j>0$, put $x_j=N a_j/d_j$. The actual cuspidal first-coefficient theorem gives
$$
      \kappa_p(g_j)=1+p\,\mathcal L_{1,p}(x_j)\pmod {p^2},\qquad
                   \mathcal L_{1,p}(x)=\sum_{i=1}^{p-1}x^i/i .
$$
This is [the original cuspidal torus calculation](R1082-actual-cuspidal-first-carry-finite-logarithm.md), not a substitution of a different characteristic-zero matrix coefficient. Its finite-group cocycle and its normalization by the entire $\mathrm{PGL}_2(\mathbf F_p)/T$ row depend only on the unramified quadratic local field and the physical parameter of exponent $1-p$ or its inverse. Its Hamilton application uses $p=3\bmod4$ to realize that unramified field by $\mathbf Q(i)$. Here $K_p$ is the same unramified quadratic field for $p=2\bmod3$. The algebra at $p$ is again $K_p+K_pJ$ with $J^2=-1$, using a Teichmüller unit of norm $-1$ for the matrix of $J$. Thus the quaternion input of the cited proof is precisely $Na/(Na+Nb)$ in the present marked frame.

The two endpoints contribute zero. For the interior fractions choose $D_q(s)$ clearing the denominators of all $c_j x_j,c_j(1-x_j)$ and take
$$
              S_q(s)=\prod_{0<x_j<1}
                 x_j^{D_q(s)c_jx_j}(1-x_j)^{D_q(s)c_j(1-x_j)} .                 \tag{3}
$$
Take the least positive common denominator, for example. Outside fixed exceptions all the $c_j$ are $p$-integral; the fractions are integral since each $g_j$ is projectively integral of unit determinant there. Hence $D_q(s)$ is prime to every chosen $p$, even if one of the norms in the numerator is divisible by $p$.

For rational $p$-units $x$ and $1-x$, the binomial formula for $(1-x)^p$ and the first logarithm digit give
$$
       \mathcal L_{1,p}(x)\equiv
          \frac{1-x^p-(1-x)^p}{p}
          \equiv\frac{x\log_p x+(1-x)\log_p(1-x)}p\pmod p .
$$
If either of the fractions is a nonunit, its valuation is at least two: it is the norm of an element of the unramified quadratic field divided by a unit. Then the finite logarithm and the right side are both zero modulo $p$, using $\log_p p=0$. This proves (1) directly, with every norm fraction from the actual finite sum in the exponent. The [square-root comparison](../notes/2026-12-14-the-true-first-inert-fermat-orbit-on-the-fixed-definite-algebra-its-real-square-root-and-two-or-four-old-points-per-color.md) identifies $2v_p U_{q,p}$ with the marked inverse Rubin valuation. Its central order is at least two, and a marked valuation two entails the asserted usual finiteness.

## A fixed nonzero spectral component of the real logarithm

Let $h(x)=x\log x+(1-x)\log(1-x)$, continuously extended to $[0,1]$. On the compact real projective quaternion group, with its CM circle on either side, the zonal spherical functions are the Legendre polynomials $P_l(2x-1)$ for $x=Na/(Na+Nb)$. Indeed the real group is $\mathrm{SO}_3$, and $2x-1$ is the scalar product of the CM axis with its image; these are the matrix coefficients of the unit zero-weight vectors in the degree-$l$ spherical harmonics. In particular this real place uses exactly the same rational fractions as (3). The expansion is
$$
 h(x)=c_0+\sum_{\substack{l\ge2\\2\mid l}}c_lP_l(2x-1),\qquad
 c_l=\frac{2(2l+1)(l-2)!}{(l+2)!}>0 .
$$
Odd coefficients vanish by $h(1-x)=h(x)$. For the even coefficients, integrate $x^tP_l(2x-1)$ on $[0,1]$ by Rodrigues' formula, obtaining $\Gamma(t+1)^2/(\Gamma(t-l+1)\Gamma(t+l+2))$, and differentiate at $t=1$. The endpoint singularities are integrable and continuation from $t>l$ gives the derivative. The coefficients are summable and $|P_l|\le1$, giving uniform convergence.

For each $l$ take the finite definite automorphic space with that real coefficient and the same finite old $3$-test, spherical elsewhere. The passive Poincaré vector is supported at the passive CM point with unit spherical vector there, averaged and projected as above. Likewise the signed active functional is represented by a finite real color sum of point vectors. Their norms in the definite inner product are bounded independently of $l$: the numbers of old points and stabilizers are fixed, the inserted weight vectors have norm one, and the old projections are contractions. The contribution of the real spherical kernel at this $l$ is exactly the pairing of these two vectors with $(2-T_s)A$ between them. This follows by expanding their finite sums; the matrix coefficient of the transported vectors is $P_l(2x_j-1)$ at each indicated quaternion. The $l=0$ contribution is zero.

Decompose under the commuting good Hecke operators. If $\sigma$ ranges over eigenpackets in all these real spaces, let $b_{q,\sigma}$ be $c_l$ times the pairing after projection of the two vectors to the $\sigma$ space. The $b_{q,\sigma}$ are real and $\sum_\sigma|b_{q,\sigma}|<\infty$ by orthogonality, Cauchy–Schwarz and summability of $c_l$. The unnormalized norm-$r$ operator has $|a_r(\sigma)|\le2\sqrt r$, by Jacquet–Langlands and the Ramanujan bound for holomorphic newforms, in this unitary archimedean coefficient convention. The fixed $3$-type excludes one-dimensional automorphic characters. We have the absolutely convergent equality
$$
 \frac{\log S_q(s)}{D_q(s)}
              =\sum_\sigma b_{q,\sigma}\big(2-a_s(\sigma)\big)A(\sigma).          \tag{4}
$$

Choose one sufficiently large positive multiple $m$ of $12$. The CM representation $\sigma_*=\operatorname{AI}(D^{2m+1})$ has real coefficient degree $m$, and the same finite $3$-type as the old curve: the finite units are unchanged and the anticyclotomic unramified multiplier on the prime over $3$ is one. Its finite test has multiplicity one. For each $q$ its passive toric period and its active cubic period on the zero-weight real line are nonzero. The passive central factors are the two conjugates of $L(D^{2m+1},m+1)$. The active factors are the two values with cubic marks $\nu_q,\bar\nu_q$, nonzero by the fixed-conductor high-weight theorem for large $m$. The precise toric comparison, and the reality of the cubic period after the cyclic color choice, are in the [rational definite-period theorem](../notes/2026-12-14-one-rational-definite-period-gives-the-global-square-class-of-the-two-conjugate-fermat-central-values-at-every-large-classical-weight.md). Equivalently, the global normalizer exchanges the two conjugate characters and fixes the passive test up to a sign. Its global sign is positive when the passive period is nonzero; the residual split-unit translation at $q$ gives the same fixed cubic phase as for the original even-degree zero-weight vector. Thus the real color functional used here has nonzero value. Since $c_m>0$, this proves $b_{q,\sigma_*}\ne0$ for **both** $q$.

## One fixed Hecke polynomial and auxiliary primes in every joint condition

For completeness, a single fixed polynomial can keep this atom and suppress the complement in (4). Put the spectral parameters in the product of the compact intervals $[-2\sqrt r,2\sqrt r]$ over good primes $r$ away from $3,19,37$. Strong multiplicity one separates the $\sigma$ by these coordinates, with the unitary normalization used throughout. The high weight of $\sigma_*$ also distinguishes its infinity type from that of the old $F_1$. For the two finite total-variation measures with masses $|b_{q,\sigma}|$, choose a neighborhood of the common point $\sigma_*$ such that the mass in the punctured neighborhood is arbitrarily small relative to $|b_{q,\sigma_*}|$. This follows also by excluding finitely many other atoms and bounding the remaining summable tails. A continuous cutoff equal to one at $\sigma_*$, supported in that neighborhood, can be uniformly approximated on the compact spectral closure by real polynomials in finitely many Hecke coordinates, by Stone–Weierstrass. Approximate their coefficients by rationals and add a sufficiently small rational constant if necessary to avoid zero at $F_1$. Clearing denominators gives an integral polynomial $A$ with $A(F_1)\ne0$ and
$$
  \sum_{\sigma\ne\sigma_*}|b_{q,\sigma}A(\sigma)|
                        < |b_{q,\sigma_*}A(\sigma_*)|/20
                         \qquad(q=19,37).                                      \tag{5}
$$
This fixes $A$ independently of every study prime and $s$. The argument gives existence without singling out a numerical polynomial. Its finite support and the primes dividing its nonzero old scalar are included in the fixed exclusions above.

For split $s$, the normalized eigenvalue $a_s(\sigma_*)/\sqrt{s}$ is the sum of a CM unitary angle and its inverse. Within any of the prescribed finite positive-density Chebotarev conditions of (1) one may also require $|a_s(\sigma_*)|\ge\sqrt{s}$ on a positive-density subset. The original inertia product fixes $K$, so the class consists of split primes. To justify the extra real condition for an arbitrary finite Galois image, work over $K$ and expand a finite conjugacy-class indicator into Artin characters. For a nonzero power of the CM angle, Brauer induction expresses its twisted Artin $L$-function as a quotient of finite products of Hecke $L$-functions over intermediate number fields. Each Hecke character there is a finite character times the pullback by norm of that angular power. Its nontrivial angular infinity type prevents it from being a power of the idelic absolute value. The Hecke prime ideal theorem therefore gives zero mean in each nonconstant angular mode (equivalently apply induction and the Hecke prime ideal theorem to the logarithmic derivatives). The constant mode gives the Chebotarev density. Prime ideals of degree above one have negligible density. This proves equidistribution of the angle on that finite class, and the absolute real-part condition is invariant under the two choices above $s$.

For these $s$, the distinguished term in (4) is bounded below in absolute value by $|b_{q,\sigma_*}A(\sigma_*)|(\sqrt{s}-2)$. The complement has absolute value at most $(2+2\sqrt{s})|b_{q,\sigma_*}A(\sigma_*)|/20$ by (5). This proves (2). It gives nontriviality of both genuine rational witnesses inside each finite joint original congruence test. The [earlier private exterior valuations](../notes/2026-12-14-private-exterior-prime-divisors-with-exact-exponent-576-for-both-native-norm-one-fermat-products-at-the-same-positive-proportion-of-study-primes.md) concern different norm-one products. Here the rational numbers have the direct native comparison (1) at the prescribed places. As the finite list varies, the available $s$ and the rationals (3) can vary. The real lower bound does not give a common native residue that is nonzero for infinitely many study primes.
