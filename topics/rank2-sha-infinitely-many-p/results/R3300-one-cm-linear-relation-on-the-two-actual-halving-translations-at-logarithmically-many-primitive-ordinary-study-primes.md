# R3300 — One CM linear relation on the two actual halving translations at logarithmically many primitive ordinary study primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-cm-linear-relation-on-the-two-actual-halving-translations-at-logarithmically-many-primitive-ordinary-study-primes.md)。以下保留全部证明正文。

# One CM linear relation on the two actual halving translations at logarithmically many primitive ordinary study primes

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $\mathcal O=\mathbf Z[\omega]$ with $\omega$ a primitive cube root of unity. Fix the two rational basis points $P,Q$ used in the [two-descent study condition](../notes/2026-12-13-simultaneous-central-units-for-the-original-quadratic-twist-and-the-weight-four-cm-companion-on-a-chebotarev-set-of-density-one-sixty-fourth.md). The argument works for any two independent rational points. Fix any finite abelian $H/K$ of odd conductor. For each sufficiently large $X$ there are $\gg_{H,P,Q}\log X$ rational primes $p\le X$ at which the following hold simultaneously.

* The prime is good ordinary, splits completely in the normal closure of $H/\mathbf Q$, and splits completely on $A[2]$.
* The original rational logarithm on $\mathbf ZP+\mathbf ZQ$ is primitive, so $e_p=0$ for the basis points.
* At one of the marked primes of $K$ above $p$, the actual halving translations $a,b\in A[2]\simeq\mathbf F_4$ of $P,Q$ satisfy $a+\omega b=0$.

Here the translations are the actions of arithmetic Frobenius on any halves, measured by subtracting the original half. They are independent of the choice of the half once $A[2]$ is split. Thus among the four remaining ordered pairs exactly one is zero, and each of the other three consists of two $\mathbf F_2$-independent translations. One may start with $\omega^2$ instead of $\omega$. Complex conjugation interchanges the marks. The quantitative assertion includes the zero pair; no distribution among those four pairs is asserted.

## A rational logarithm detected by a CM point

Choose a fixed odd ideal $\mathfrak d$ whose ray class field contains $H$, its conjugate and $K(A[2])$. Such an ideal exists for the last field because $K(A[2])=K(\sqrt[3]{225})$ and $X^3-225$ has discriminant supported on $3,5$. Write $D=N\mathfrak d$ and omit finitely many bad primes, including the primes dividing $30D$.

For a large odd integer $u$ to be fixed below, use the two $K$-points
$$
 R_1=[u]P+[\omega]Q,\qquad R_2=[u+2]P+[\omega]Q.
$$
They are independent over $\mathbf Z$: a relation with a nonzero coefficient on $[\omega]Q$ can be subtracted from its complex conjugate, giving a nontorsion multiple of $(\omega-\bar\omega)Q$ equal to zero. The remaining rational relation then vanishes only with both original coefficients zero.

Use $R=[m]R_1+[n]R_2$, $T/2\le m,n\le T$, $m$ odd, $n$ even. Its coefficient on $P$ is $u(m+n)+2n$, and its coefficient on $Q$ is $\omega(m+n)$. Its height is at least $c u^2(m+n)^2\widehat h(P)$ for all sufficiently large $u$, with absolute $c>0$ once $P,Q$ are fixed. This follows by the reverse triangle inequality for the height norm, since $[\omega]$ is an isometry.

The [exact ideal sieve and two-dimensional counting argument](../notes/2026-12-13-a-two-dimensional-rational-point-sieve-gives-logarithmically-many-ordinary-primes-with-primitive-original-localization-in-any-fixed-split-ray.md) applies to these points over $K$. In more detail, take the compact closure of the even sublattice at the archimedean and excluded places, using the coset through $R_1$. A fixed neighborhood of $R_1$ keeps the local denominator contributions of all $[\alpha_{\mathfrak a}]R$, $\mathfrak a\mid\mathfrak d$, bounded, where $(\alpha_{\mathfrak a})=\mathfrak a$. Compactness gives $\gg T^2$ returns in the indicated square and parity classes. At each return the sum of denominator weights at the prime ideals where $\operatorname{Ann}_{\mathcal O}\bar R=\mathfrak d$ is
$$
                        2\varphi_K(\mathfrak d)\widehat h(R)+O(1).       \tag{1}
$$
Here weights are $\log N\mathfrak p$ times the formal depth of $[D]R$; all retained primes are outside the fixed exclusions. Indeed weighted Möbius inversion over $\mathfrak a\mid\mathfrak d$ picks out precisely this annihilator. A local endomorphism of degree prime to the residue characteristic preserves positive formal depth. The global identity follows from $h(x(B))=2\widehat h(B)+O_A(1)$ for each point $B$.

The repeated-prime estimate here needs $abc$ over the fixed field $K$, since $R$ is a $K$-point. It follows from the precisely stated and independently checked [three-coordinate specialization of SharpHigherABC](../notes/2026-12-13-almost-all-height-in-each-primitive-miller-shift-is-squarefree-and-its-rational-primes-read-the-original-cyclotomic-frobenius-digit.md). For completeness apply it to $(x(B)^3,-y(B)^2,225)$. The projective height is $6\widehat h(B)+O(1)$. Outside the fixed bad places the positive-valuation supports of $x(B),y(B)$ contribute to the normalized radical at most $h(x(B))+h(y(B))\le5\widehat h(B)+O(1)$. The remaining primes are the denominators, whose untruncated normalized sum of formal depths is at most $\widehat h(B)+O(1)$. Thus the sum over denominator depths at least two, with their full multiplicity, is at most $12\epsilon\widehat h(B)/(1+\epsilon)+O_{\epsilon,A,K}(1)$ in normalized weights: subtract the truncated sum from the full sum and use $v\le2(v-1)$ for $v\ge2$. At $B=[D]R$, after multiplying by $[K:\mathbf Q]=2$ this loss is less than $\frac12\varphi_K(\mathfrak d)\widehat h(R)+O(1)$ once $\epsilon$ is fixed sufficiently small in terms of $\mathfrak d$.

At an inert rational prime the two points $[D]R$ and $[D]\bar R$ have the same formal depth. When this depth is positive their difference has depth at least as large. But their difference is $[D(m+n)(\omega-\bar\omega)]Q$. Multiplication by the conjugate of $\omega-\bar\omega$ preserves or increases formal depth and gives the rational point $[3D(m+n)]Q$. Consequently the total inert contribution to (1) is at most
$$
                   18D^2(m+n)^2\widehat h(Q)+O(1).
$$
The factor two is the degree of the inert residue field. Now choose the fixed odd $u$ so large that this bound, apart from its additive constant, is less than $\frac12\varphi_K(\mathfrak d)\widehat h(R)$ throughout the square. What remains in (1) is a sum $\gg T^2$ at split prime ideals, with denominator exponent exactly one. This removal of the inert primes works for the genuinely nonrational CM coefficients used here.

## The mod-two translation

Choose one of the retained primes $\mathfrak p\mid p$. Its CM Frobenius fixes $\bar R$, so that $\psi(\mathfrak p)-1\in\mathfrak d$. This gives the asserted splitting. Since the $\mathcal O$-annihilator has odd norm, $\bar R$ has odd order. Therefore it is divisible by two in $A(\mathbf F_p)$. The Kummer map for multiplication by two is additive and commutes with CM at the marked prime. Applying it to $R$ gives $a+\omega b=0$, as $u,m$ are odd and $n$ even.

Also $[D]R$ has formal depth one. The group order $\#A(\mathbf F_p)$ is a $p$-unit for all sufficiently large good primes: $(0,15)$ is rational 3-torsion and the Hasse bound eventually leaves $p$ as the only possible positive multiple of $p$ in the Hasse interval. It follows that
$$
  p^{-1}\log_A([\#A(\mathbf F_p)]R)\not\equiv0\pmod p .
$$
One can verify this by first multiplying by the reduction order of $R$, which divides $D$, and comparing the two multipliers. In the chosen embedding $K_{\mathfrak p}=\mathbf Q_p$ the displayed functional is the corresponding linear combination of the rational readings of $P,Q$ with coefficients in $\mathbf Z_p$. At least one rational reading is nonzero.

Summing over the returns yields weight $\gg T^4$. For any rational $p$ that occurs, use the lattice of pairs $(s,t)$ with $[D]([s]R_1+[t]R_2)$ reducing to zero at the given prime above $p$. Every nonzero such vector satisfies $\log p\ll s^2+t^2$, by independence and the height bound on the denominator ideal over $K$. Disjoint disks of radius a constant times $\sqrt{\log p}$ again give total weighted contribution $\ll T^2$ per prime, since $\log p\ll T^2$ whenever it occurs. There are at most two primes above $p$. This yields $\gg T^2$ different rational primes and proves the assertion on taking $T$ a sufficiently small constant times $\sqrt{\log X}$.

The affine line here contains zero because the imposed condition is divisibility of an actual CM combination by two after reduction. Excluding its zero translation, and imposing the nonidentity Gaussian central class used for the weight-four companion, require further information. The primitive rational logarithm alone gives neither conclusion.
