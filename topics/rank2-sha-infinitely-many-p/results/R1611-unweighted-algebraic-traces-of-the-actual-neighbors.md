# R1611 — Unweighted algebraic traces of the actual neighbors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-unweighted-frobenius-traces-of-the-actual-neighbors-and-linear-length-polynomials-for-every-local-digit.md)。以下保留全部证明正文。

# Unweighted Frobenius traces of the actual neighbors and linear-length polynomials for every local digit

**Proved.** Keep the actual first Hecke orbit of the [all-prime point comparison](../notes/2026-12-10-the-full-inert-and-split-conductor-one-field-in-one-elliptic-coordinate-and-its-integral-index.md) on the old Shimura curve of discriminant ten. Set $\chi=\chi_{-3}(p)$, $e=p-\chi$ and take $p$ sufficiently large. Use the transported old labels at the common reduction, the $e$ non-axis neighbors $y$ at split primes, all $e$ neighbors at inert primes. Write $\operatorname{tr}$ for the *average* over these neighbors, with no angular weights. Write $G=\log_C(\Phi_C-\Phi_C(x))$, with the full old projector, and $Z$ for the fixed horizontal parameter at the canonical center $x$. Thus $G=\sum H_jZ^j$ starts in degree seven. Choose **any** good algebraic uniformizer $T$ there with $T/Z$ of constant term one. We can take the fixed parameter with sixfold symmetry, but need no symmetry for the first formula. Write $G_{\le d}(T)$ for its characteristic-zero truncation in this uniformizer.

The following quotients are integral, with each denominator nonzero:
$$
 {\cal R}_{p,j}=
 \frac{\operatorname{tr}\!\left(T(y)^{n_j}G_{\le (2j+1)e+1}(T(y))\right)}
      {\operatorname{tr}\!\left(T(y)^{n_j+1}\right)},\qquad
              n_j=-\chi^j p^j,\quad j\ge1 .                         \tag{1}
$$
Let $\nu_p$ be the actual index of the marked local Heegner logarithm in the original finite lattice. Then
$$
      \min\{j+1,v_p{\cal R}_{p,j}\}=\min\{j+1,\nu_p\}.               \tag{2}
$$
In particular the **single unweighted algebraic** test
$$
 v_p\!\left(\operatorname{tr}
            (T(y)^{-\chi p}G_{\le e+1}(T(y)))\right)=1-\chi          \tag{3}
$$
is equivalent to $H_{1+e}$ being a unit and implies that $\mathrm{Sha}(C/\mathbf Q)[p^\infty]=0$. The smaller truncation in (3) suffices. Thus the threshold in (3) is zero for the inverse powers at split primes and two for the positive powers at inert primes. No primitive roots of unity or choice of a generator of the first orbit occur in these tests. We give a second form for every digit using only polynomials of degree $O(pj)$, even for the weights in (1).

## Local estimates and the index

Use the strict tame parameter $w$ at the marked center, normalized so that $Z=w+O(w^{e+1})$. In this parameter the neighbors are exactly $\zeta w_0$, $\zeta\in\mu_e$, where $w_0^e=p\eta$ for an unramified unit $\eta$. These are the actual orbits, by the [split logarithm formula](../notes/2026-12-10-the-split-serre-tate-logarithm-of-the-tame-heegner-point-and-its-exact-local-index-on-the-original-curve.md) and [inert parameter calculation](../notes/2026-12-10-a-fixed-horizontal-primitive-and-the-divided-heegner-coefficient-at-the-original-rank-two-curve.md), with the old markings of the all-prime comparison. Work over the completed unramified integers $O$, and set
$$
             L_G=\operatorname{tr}(G(y)/w(y)),\qquad
             L_T=\operatorname{tr}(T(y)/w(y)).
$$
By the marked logarithm comparisons, $v_p L_G=\nu_p$: the first angular sum is divided by $e w_0$, of valuation $1/e$, precisely the logarithm valuation of the primitive reference. The global projection and CM eigencharacter conventions are those of those comparisons. Also $L_T\equiv1\bmod p$ by the tangent normalization. Both traces lie over the unramified base.

Here are useful uniform estimates. In any one of these integral parameters, the coefficient of $G$ in degree $l\ge7$ has valuation at least
$-\lfloor\log_p(l/7)\rfloor$.
Indeed the pullback of an integral elliptic parameter has order seven, and the target formal logarithm has integral derivative. Thus $v_p G(y)\ge7/e$. Dividing by a uniformizer of the orbit, the error on truncating after $d_j=(2j+1)e+1$ has valuation strictly greater than $j$: for $l>d_j$, the lower bound is
$$
   (l-1)/e-\lfloor\log_p(l/7)\rfloor>j .
$$
In fact the subtracted integer is at most $(l-1)/(2e)$, since $l\ge7p^b$ implies $l-1>2be$ for every $b\ge1$. At $j=1$ one may take $d_1=e+1$ instead, since up to degree $7p-1$ there is no loss and beyond that the half bound suffices.

Put $B_y=T(y)/w(y)=1+O(w(y))$. By the binomial theorem
$$
                    v_p(B_y^{n_j}-1)\ge j-1/e .
$$
Indeed the first $p$-power takes a depth of at least $1/e$ to at least $\min(1+1/e,p/e)\ge1-1/e$; each further power gains a full digit, and taking a reciprocal preserves the bound. As $e\mid n_j+1$, the scalar $w(y)^{n_j+1}$ is constant on the orbit. Divide both traces by this scalar. Then the numerator in (1) differs from $L_G$ by terms of valuation greater than $j$, using $7/e-1/e=6/e$ and the truncation estimate. The denominator similarly differs from $L_T$ by terms of valuation at least $j-1/e$. Since both normalized traces belong to the unramified base, the respective errors have valuations at least $j+1$ and $j$. Finally $L_G\in pO$, by the positive valuation of each summand. We have proved the stronger congruence
$$
                 {\cal R}_{p,j}\equiv L_G/L_T\bmod p^{j+1}.          \tag{4}
$$
It also proves that the denominator before normalization has valuation $(n_j+1)/e$. Setting $j=1$ proves (3) since $(1-\chi p)/e=-\chi$. The equivalence between index one and the stated horizontal unit, and its usual primary consequence, are from the all-prime comparison. The determination of the index uses (4) only to finite precision, not a nonvanishing assertion about the formal expression at the limit.

## A polynomial version over the actual first fiber

Write
$$
       P(Y)=\prod_y(Y-T(y))=Y^e+pD(Y),\qquad D(0)\in O^\times .
$$
The polynomial is Eisenstein by the orbit and the uniformizer property. It is the unweighted Hecke fiber polynomial in the chosen parameter (omit the two CM axes at split primes). Put
$$
           B(Y)=(D(Y)/D(0))^{1/e}\in1+YO[[Y]] .
$$
The root is well defined since $p\nmid e$. Then $\tilde w(y)=T(y)/B(T(y))$ has $e$-th power $-p D(0)$ independent of $y$. Its ratios over the orbit are the original ratios of the $w(y)$: they are $e$-th roots of unity with identical reductions, by the tangent normalization. Thus $\tilde w(y)/w(y)$ is a common scalar.

It follows without approximation that
$$
 \frac{L_G}{L_T}=
 \frac{\operatorname{tr}((G(T(y))/T(y))B(T(y)))}
      {\operatorname{tr}(B(T(y)))} .
$$
Here $G(T(y))=G(y)$ denotes the same germ. Replace $B$ by its polynomial truncation to degree $je$ and $G$ by its truncation to $d_j$ above. Both averaged errors have valuation at least $j+1$ by the truncation estimates, integrality of $B$ and unramifiedness after taking the average. The denominator is a unit. These averages require polynomials of degrees at most $(3j+1)e$, and can be computed just by Newton sums of $P$. Only the coefficients of $D$ through precision $p^{j+1}$ are needed, since the integral binomial coefficients for the exponent $1/e$ preserve coefficient congruences and $D(0)$ is a unit. In this last precision statement the coefficients of $G_{\le d_j}$ are kept exact; when changing $P$ in the Newton sums, evaluation of a power can involve denominators from $G$. We detail the bound to avoid a uniform-integrality assumption on that logarithm.

If $P$ is perturbed by a multiple of $p^{j+2}$ in its nonleading coefficients, the normalized Newton sums of degree $l\ge1$ change by a multiple of $p^{j+1+\lceil l/e\rceil}$: as polynomials in the coefficients of $P$ they are homogeneous of weight $l$ for weights $1,\ldots,e$ and thus each monomial has at least $\lceil l/e\rceil$ factors divisible by $p$. Division by $e$ is harmless. A degree $l$ term of $(G/Y)B$ loses at most $\lfloor\log_p((l+1)/7)\rfloor$ digits from the primitive when $l\ge6$, which is covered by $\lceil l/e\rceil$. This proves the precision assertion. Neither the polynomial computation nor the Frobenius traces show that the first threshold is met at infinitely many primes.
