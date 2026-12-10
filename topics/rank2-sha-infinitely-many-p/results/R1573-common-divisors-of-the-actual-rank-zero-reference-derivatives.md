# R1573 — Common divisors of the actual rank-zero reference derivatives

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-common-divisor-in-a-multiplicative-interval-of-the-actual-rank-zero-reference-derivatives.md)。以下保留全部证明正文。

# The common divisor in a multiplicative interval of the actual rank-zero reference derivatives

Keep $E_1:y^2=x^3+1$ with differential $dz=dx/(2y)$, $x=\wp(z)$, and $\sigma'(0)=1$. Let $V(z)=a_{5625}(z)/a_{5625}(0)$ be the **individual** reference in the scalar-five comparison with the curve $y^2=x^3+225$. Write $v_j=[z^j]V$ and $h_j=j!v_j$. This is the original finite vector for $E_{5625}$, with the opposite five-adic cubic and the high three-adic coefficient $\gamma(\omega)=\omega^2$. The degree-ninety chart is $F_{5625}(c_*\delta z/4)$. On the common degree-360 cover it is evaluated at $2z$ on both sides of the pair. The primitive central value of $E_{5625}$ at the center is nonzero and $V(0)=1$. The actual local tests and the reference center are given in [the two binary axes, (6)–(7)](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md) and [the scalar-five rows in every six-divisible weight](../notes/2026-12-08-the-same-scalar-five-theta-rows-in-all-angular-weights-divisible-by-six.md).

Take a fixed number field $F$ containing $K=\mathbf Q(\sqrt{-3})$, the coefficients of the old rational section and the fixed algebraic normalizations. There is a fixed finite set $S$ of rational primes, an integer $C>2$, and an integer $N_0$ with the following property. For $6\mid N$, $N\ge N_0$, form the integral ideal outside $S$
$$
          \mathfrak g_N=(h_j:\ N\le j\le CN,\ 6\mid j)
                                    \subset \mathcal O_F[1/S].       \tag{1}
$$
Use its integral representative with zero valuations above $S$. Every prime of $F$ in (1)'s support lies over a prime $q$ inert in $K$ with $q\le\sqrt{2N}+2$. With natural logarithms one has
$$
 \frac{\log \operatorname{Norm}_{F/\mathbf Q}\mathfrak g_N}{[F:\mathbf Q]}
   = N\sum_{\substack{q\notin S\\ q\ {\rm inert\ in}\ K}}
              \frac{\log q}{q^2-1}
      +O_{F,V,C}\big(\sqrt N\log(2N)\big).                           \tag{2}
$$
An explicit prime-by-prime inert factor below accounts for the main term. The proof uses the fixed reference at the original marking. No averaging over auxiliary old vectors is needed.

## The fixed elliptic function controlling primes above the window

The section $V$ is invariant under the six rotations, so $v_j=0$ unless $6\mid j$. Its multiplier is that of $\sigma^{90}$; the degree-ninety chart and the even pullbacks in the binary comparison give the symmetric line with trivial semicharacter. Indeed the ratio of its line with $\mathcal O(90[O])$ is a degree-zero class fixed by the six rotations. The endomorphism $\zeta_6-1$ is a unit of $\mathcal O_K$, as is its dual, so the class is trivial. In the reduced Néron frame used in the binary axes there is no residual quadratic exponential; the sixfold symmetry would also kill its coefficient. We use
$$
                         H(z)=V(2z)/V(z)^4\in F(E_1).
$$
Indeed $[2]^*\mathcal L\simeq\mathcal L^4$ for a symmetric rigidified line. The quadratic exponential factors cancel in the analytic expression. Its algebraicity also follows by expressing $V$ as $\sigma^{90}$ times its fixed elliptic rational function, and using the division function $\sigma(2z)/\sigma(z)^4$. Since $V(0)=1$, $H$ is regular at the origin. It is nonconstant: otherwise its finite nonempty zero support on the elliptic curve would satisfy $[2]^{-1}\operatorname{supp}\operatorname{div}_0 V=\operatorname{supp}\operatorname{div}_0 V$, whereas each point has four distinct preimages. Here the support equality would come from $[2]^*\operatorname{div}_0V=4\operatorname{div}_0V$.

Write $\partial=d/dz$ for the invariant derivation. Let $E'$ be the smooth projective normalization of the image of $(H,\partial H)$, and choose an algebraic equation $P(X,Y)=0$ for this image over $F$. It is geometrically integral. The differential $dX/Y$ on $E'$ pulls back to the nowhere vanishing $dz$ on $E_1$. It has no poles: in characteristic zero a pole of order $b\ge1$ pulls back at ramification index $e$ to a pole of order $e(b-1)+1$. Hence the genus of $E'$ is positive, and by Riemann–Hurwitz it is one. Enlarge $S$ so that $E'$ and the finite map have good reduction, the plane model has its same geometrically integral genus-one function field after reduction, and the first nonconstant Taylor coefficient of $H$ is a unit at all remaining places. For the plane equation this follows by spreading its birational inverse with the normalization over the complement of finitely many primes. These exclusions concern a single curve, function and polynomial throughout.

After enlarging $S$, all $h_j$ are integral outside $S$. In detail $V/(x\sigma^2)^{45}$ is the fixed elliptic rational function regular at the origin in the six-invariant algebraic theta model. Its only poles can occur over $x=0$, since $x\sigma^2$ is a nonzero theta section whose zero divisor lies there. It is a polynomial of degree at most fifteen in $x^{-3}$, by the sixfold invariance and the allowed pole degree. Thus $V$ is a sum of fixed algebraic multiples of $\sigma^{6j}(x\sigma^2)^{45-3j}$, $0\le j\le15$. Since $x\sigma^2=(\sigma')^2-\sigma\sigma''$, [Ônishi, *Universal elliptic functions*, Theorem 2.10](https://arxiv.org/pdf/1003.2927) gives the claimed integrality of the derivatives in the Néron parameter. Alternatively one can use the regular fixed algebraic quotient in the same Hurwitz-integral formal curve coordinate. The constant term equals one.

Let $C$ be an integer larger than $12(\deg P+1)$ and larger than two. Suppose a prime of residue characteristic $q>CN$ divides all the entries of (1). Write $T(z)$ for the truncation of $V(z)$ below degree $N$. In the residue field,
$$
 V(z)=T(z)+O(z^{CN+1}),\qquad
 H(z)=R(z)+O(z^{CN+1}),\qquad R(z)=T(2z)/T(z)^4 .                  \tag{3}
$$
Here factorials up to $CN$ are units, the omitted non-six weights are identically zero, and $T(0)=1$. Differentiating reduces the precision by at most one. These are truncated formal identities even though the additive parameter may later have denominators at higher degrees. In particular $P(R,R')$ vanishes to order at least $CN$ at zero. With a common denominator $T^8$ for $R,R'$, each numerator has degree at most $8N$; thus the numerator of the substituted polynomial after clearing $(T^8)^{\deg P}$ has degree at most $8N\deg P<CN$. It must vanish identically in the residue field.

It follows that $z\mapsto(R(z),R'(z))$ gives a rational map from the projective line into the reduction of the plane curve. If $R$ were nonconstant this would induce an inclusion of its genus-one function field into the rational function field, impossible by Lüroth's theorem even for an inseparable map. On the other hand $R$ cannot be constant in (3), since the first nonconstant coefficient of $H$ is a unit, in a fixed degree smaller than $N$ for all sufficiently large $N$. This proves the exclusion of every $q>CN$ from the actual common divisor.

## Finding an integral reference weight at each remaining prime

Enlarge $S$ once more by the fixed exceptional primes in the primitive comparisons and by the primes ramified in $F$. We write $v_q$ for the additive valuation at any chosen place of $F$ over $q$, with $v_q(q)=1$. For a split prime $q\notin S$ choose a positive $j$ divisible by $q-1$. The [absolute primitive formula, (1)](../notes/2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md) identifies $2v_q h_j$ with the valuation of the original algebraic $H_{5625}(j)$. The factor $2^j$ between the two charts and the fixed algebraic constants are units. The ordinary primitive Katz interpolation identifies this with the valuation of the rank-zero branch at the positive weight, up to units. In that interpolation both factors $1-\psi_j(\mathfrak q)/q$ and $1-\psi_j^{-1}(\bar{\mathfrak q})$ are used in the Néron marking. Each subtracted term has valuation $j>0$, hence each factor is a unit. At weight zero the two subtracted terms are the inverse ordinary unit root, up to exchange of the two places. They are different from one modulo $q$ for all sufficiently large such $q$: $E_{5625}$ has the rational point of order three $(0,75)$, so $a_q\equiv q+1\equiv2\bmod3$. If the ordinary root were one modulo $q$, then $a_q\equiv1\bmod q$, whence $a_q=1$ by the Hasse bound for sufficiently large $q$, a contradiction. The primitive central value at zero is fixed, nonzero algebraic, and a unit outside a fixed set. The formal CM period is a unit. Thus the integral Katz series has unit constant, and $v_q h_j=0$ for all positive $j$ divisible by $q-1$. This argument applies at either ordinary marking and under each coefficient embedding used in the algebraic primitive formula.

For an inert prime $q\notin S$ and all $m\ge1$, the same absolute formula and the [complete reference Newton transform, (2)](../notes/2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md) give instead the exact equality
$$
 v_q h_{(q+1)m}
     =v_q(((q+1)m)!)-m-v_q(m!)
     =\frac{m+s_q(m)-s_q((q+1)m)}{q-1}.                              \tag{4}
$$
Here $s_q$ denotes base-$q$ digit sum. Indeed in the degree-ninety normalization the angular correction $c=90[z^{q+1}]\log(\sigma/z)$ has $v_q c=-1$ and the corrected value $m!c^{-m}v_{(q+1)m}$ has constant-one reduction for the integral reference. The same conclusion follows in degree 360 with its actual curvature and dividing the coefficient by $2^{(q+1)m}$. The equality holds through all possible factorial carries. It is independent of coefficient place outside $S$.

For every $q\le CN$ in the complement of $S$, put $r=q-1$ in ordinary reduction or $r=q+1$ in supersingular reduction. Both are multiples of six. If $r\ge N$, then $r\le CN$ since $CN$ is divisible by six, and we take $j=r$. If $r<N$, take $j=r\lceil N/r\rceil<2N$. This supplies a weight in (1) at each such prime. In the ordinary case it is a unit. If $q$ is inert and $q>\sqrt{2N}+2$, then either $m=1$ or $j<2N<q^2$. In the latter case $m<q$, $j=(q+1)m=qm+m$ and $v_q(j!)=m$, $v_q(m!)=0$. Also (4) is zero for $m=1$. This proves the stated support assertion.

## The size of the remaining inert part

For any remaining inert $q$, the [corrected curvature estimate](../notes/2026-12-09-the-curvature-recurrences-of-the-original-unary-theta-section-and-all-multiples-of-its-supersingular-angle.md) in the same fixed symmetric line gives
$$
 v_q([z^b]e^{-c z^{q+1}}V(z))
                      \ \ge -\left\lfloor b/(5(q-1))\right\rfloor .
$$
The proof uses the integral old quotient in a frame nonzero at the origin and works for $V(0)=1$. Put $\gamma_q=q/(q^2-1)$. The coefficient of degree $a(q+1)$ in $\exp(cz^{q+1})$ has valuation $-a-v_q(a!)\ge-\gamma_q a(q+1)$. The corrected series has valuation in degree $b$ at least $-\gamma_q b$. Multiplication proves $v_q(v_j)\ge-\gamma_q j$ in every degree, including those outside the exact multiple progression of (4). Therefore
$$
      v_q h_j\ \ge\ \frac{j}{q^2-1}
                         -\frac{s_q(j)}{q-1}.                         \tag{5}
$$
Choose the explicit lower factor
$$
 B_N=\prod_{\substack{q\notin S\\ q\ {\rm inert}}}
 q^{\,\max(0,\lfloor N/(q^2-1)-1-\log_q(CN)\rfloor)} .
$$
Using $s_q(j)/(q-1)\le1+\log_q(CN)$ on the window, (5) shows that $B_N$ divides every member in (1). At the weight chosen for (4), $m\le N/(q+1)+1$ when $q< N$ and $m=1$ when $q\ge N$. Thus the valuation in (4) is at most $N/(q^2-1)+O(1+\log_q(CN))$. The valuations of the ideal after division by $(B_N)$ are nonnegative. They vanish outside $q\le\sqrt{2N}+2$ and are at most $O(1+\log_q(CN))$ over each remaining $q$. Summing the resulting logarithms proves
$$
   0\le\frac{\log\operatorname{Norm}(\mathfrak g_N/(B_N))}{[F:\mathbf Q]}
                       \ll_{V,C} \sqrt N\log(2N).                    \tag{6}
$$
The extension is unramified outside $S$, so the sum of residue degrees over each $q$ is $[F:\mathbf Q]$. The contribution of the omitted tail to $N\sum_{q\ {\rm inert}}\log q/(q^2-1)$ above $\sqrt{2N}+2$ is $O(\sqrt N\log(2N))$, by comparison with the sum over all positive integers. Errors in the exponents of $B_N$ below that cutoff satisfy the same estimate. This establishes (2).

Consequently the fixed physical reference denominators in ratios of Hermite derivatives cannot all acquire a large common prime through such a window; the common part of their known inert factorial scale is the main term in (2). The bound is for the ideal generated by the whole interval. It does not assert that a single nonzero $h_j$, or the subsequence with an additional growing congruence imposed on $j$, has only these prime factors. Passing from the block result to a nonzero residue for the original rank-two numerator still requires a relation on the same selected weights.
