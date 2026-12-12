# R2351 — Growing native precision, uniform confluent Wronskians, and the exact ordinary limit of the minimum-weight samples

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-growing-native-precision-uniform-confluent-wronskians-and-the-exact-ordinary-limit-of-the-minimum-weight-samples.md)。以下保留全部证明正文。

# Growing native precision, uniform confluent Wronskians, and the exact ordinary limit of the minimum-weight samples

Use $q_n=u_{225,n}/u_{5625,n}$ and $e_p=p-\chi_{-3}(p)$. Two uniform forms of [the fixed-precision result](../notes/2026-12-12-every-multiplier-class-at-fixed-native-precision-for-almost-every-moving-prime-and-approximation-to-the-minimum-weight-rational-value.md) hold.

* There are absolute positive constants $c,C$ such that for an integer $1\le J\le c(\log P/\log\log P)^{1/4}$, put $X=P^{C(J+1)^4}$. For all but $o(P/\log P)$ primes $P<p\le2P$, simultaneously for every $r\bmod p^J$, there exist $n_\pm=e_pk_\pm$ in $(X,2X]$ with $k_\pm\equiv r\bmod p^J$ and $|q_{n_+}|>(\log X)^A$, $|q_{n_-}|<(\log X)^{-A}$. Here $A>0$ is arbitrary and fixed. The error estimate is uniform in the displayed range of $J$.
* At every sufficiently large retained prime $p$, the same extreme samples in every class exist for arbitrary $J\ge1$ in the uniform window with $X=\exp(C_1((J+1)\log(2p))^2)$. The constant $C_1$ can be chosen independently of $J,p$ for each fixed $A$.

Choosing $r=p^{J-1}v$ with $p\nmid v$ gives two genuine samples of precision $h=1+v_p(n_\pm)=J$. If $t_p<J$ their valuation is $J+t_p$; otherwise both valuations are at least $2J$. At a vanishing derivative the reduced denominator of the small rational sample exceeds $p^{2J}(\log X)^A$ and is prime to $p$. At $r=1$ one must retain the ordinary Euler factor when $J$ exceeds $e_p$. We compute its exact effect below.

## Uniform constants in the higher-degree determinant

We give the estimates needed to let the index in the fixed-precision proof vary. Write $j=J$, $m=16(J+2)$ and $R=(m+1)^2$. For each of the finitely many fixed Cayley charts $f(x)=-y_*\cot(\pi x)$ or its negative reciprocal, every real polynomial $P(x,y)$ of separate degrees at most $m$, normalized by maximum coefficient one, has the following properties. With
$$
                 L_m=C_2(m+1)^4\log(2m+2)
$$
one has at every point of its compact chart
$$
 \max_{0\le l<R}\left|\frac{d^l}{dx^l}P(x,f(x))\right|\ge e^{-L_m},
 \qquad
 \max_{0\le l\le R}\left|\frac{d^l}{dx^l}P(x,f(x))\right|\le e^{L_m}.
                                                                        \tag{1}
$$
The upper bound follows from a fixed complex neighbourhood of each compact chart and Cauchy's estimates, even with exponent $O(R\log(2R)+m)$.

For the lower bound put $z=e^{2\pi i x}$. Writing $f=(a+bz)/(c+dz)$ with a fixed nonsingular matrix, multiply by $(c+dz)^m$ to obtain a polynomial combination of $x^i z^k$, $0\le i,k\le m$. The new coefficient vector has maximum norm at least $e^{-O(m+\log(2m))}$: the inverse transformation is the $m$th symmetric power of a fixed invertible matrix, and expanding the two binomials bounds its coefficient norm by $e^{O(m+\log(2m))}$. The jet matrix through order $R-1$ for $x^i e^{2\pi ikx}$ has determinant of constant absolute value at least one. At zero this is the confluent Vandermonde on the distinct nodes $2\pi i k$ with multiplicity $m+1$, including the factors $\prod_{k,i}i!$ for unnormalized node derivatives. Its nonzero inter-node differences have absolute value at least $2\pi$. For general real $x$, translation of the polynomial basis within each frequency is triangular with diagonal one, and the extra frequency multiplier has modulus one. The entries of the jet matrix are at most $e^{O(R\log(2m+2))}$ by Leibniz' rule on the fixed bounded chart. Its inverse therefore has entries at most $e^{O(R^2\log(2m+2))}$ by cofactors. This proves a lower bound for some jet of the multiplied polynomial. Multiplication by $(c+dz)^m$ costs at most $e^{O(R\log(2m+2))}$ in this finite jet norm, by the product rule. Increasing $C_2$ proves (1) for the unmultiplied real polynomial. Thus potential zeros of low-order minors at isolated points cause no loss of the entire jet.

The sublevel estimate used below has effective constants. A mesh with at most $e^{C_3 L_m}$ subintervals suffices to keep one derivative of order $<R$ of size at least $e^{-L_m}/2$ throughout each subinterval, by (1). The Rolle and divided-difference argument of the fixed-precision result shows that $\{|P(x,f(x))|\le V\}$ is contained in at most $e^{C_3 L_m}$ intervals of length at most $e^{C_3L_m} V^{1/R}$ for $0<V<1$. Indeed a derivative of order $l$ with that lower bound gives at most $O(l+1)$ components, and the length of an interval on which the function is bounded by $V$ is at most $O(l+1)(e^{L_m}V)^{1/l}$ when $l>0$. The case $l=0$ is empty for the sufficiently small sublevel used below.

For the determinant itself, let $D,B$ bound the rational heights of the two coordinates. Every nonzero $R$-row determinant has modulus at least $(DB)^{-mR}$ when the coordinates are written in lowest terms with denominators at most $D,B$. On an interval of length $L$ its exact graph determinant is at most $e^{C_3 L_m} L^{R(R-1)/2}$, by divided differences and (1) applied to the monomials. More explicitly, use the sharper Cauchy upper bound just before (1) for each divided-difference entry and then Hadamard's inequality; raising it to the $R$th power costs $e^{O(R^2\log(2m+2))}$. Perturbing each $y$ by $O(U)$ adds at most $e^{C_3L_m}U$ by multilinearity or telescoping row replacements on the bounded chart. Consequently intervals of length $e^{-C_4L_m}(DB)^{-2/(m+2)}$ work with $U\le e^{-C_4L_m}(DB)^{-mR}$, for large absolute $C_4$.

## The short uniform window for almost all primes

In the proof of the fixed-precision theorem the $p$-bearing reduced denominators have height $D\le(3P)^{J+1}$ and number at most $(3P)^{J+1}P$. We again split the prime interval into finitely many pieces of ratio at most $3/2$ so that roots of these denominators are distinct. Replacing $(3P)^{J+1}$ by $P^{J+1}e^{O(J)}$ keeps track of the variable factors. The Fourier height $H$ and coefficient norm of each tilt test are at most $\exp(h\sqrt{\log X})$. Since $\log X=C(J+1)^4\log P$ and the stated upper bound on $J$ implies $(J+1)^4\ll (\log P)/\log\log P$ for large $P$, these norms are $P^{o(1)}$, uniformly in $J$. The parameter $h$ can also be taken as small as required for the two-logarithm part of the quarter-level argument.

In the critical cusp range $P^{3/4}\le Q\le P^{J+1+1/4}$ the second height is $B\ll HQ$, so $D,B\le P^{J+2}$ for large $P$. Choose $c$ sufficiently small that all factors $e^{C_5L_m}$ used in the preceding determinant and sublevel counts cost at most $P^{1/10}$ in total. This is possible since $(J+2)^4\log(2J+4)\ll 1+c^4\log P$ in the stated range. The number of horizontal determinant intervals times the number of sublevel components per interval is therefore at most
$$
                 P^{1/10}(DB)^{2/(m+2)}\le P^{1/2}.
$$
There is an absolute $C_6$ such that the tolerance $U_0=P^{-C_6(J+2)^4}$ suffices for the determinant lower bound, the separation of $y$'s of height at most $B$, and the separation of $x$'s of height at most $D$ within each sublevel component. Indeed $mR\log(DB)=O((J+2)^4\log P)$, and
$$
 e^{C_3L_m}(e^{C_3 L_m}U_0)^{1/R}< (10D^2)^{-1}
$$
after increasing $C_6$. The second factor inside parentheses includes the conversion of the vertical error into the polynomial sublevel by the coefficient norm and the bounded chart. These inequalities imply that for $U\le U_0$ there are at most $O(P^{1/2})$ close pairs. Their contribution to the averaged prefix is at most $O(XP^{-J-1/2})$, before harmless logarithms. For $U>U_0$ the trivial count in the critical range costs at most $P^{C_6(J+2)^4+O(J+1)}$ times logarithms. Taking the absolute $C$ in $\log X=C(J+1)^4\log P$ sufficiently large leaves the latter at most $X^{1/2}$.

Outside the critical range the two spacing estimates in the fixed-precision proof give the same $XP^{-J-1/4}$ saving up to $e^{O(J)}$, and other terms bounded by $e^{O(J)}(P^{J+2}+P\sqrt X)$ and logarithms. For the non-$p$-bearing roots that proof applies verbatim, with bound $O(XP^{-J}e^{-\gamma\sqrt{\log X}})$ from the quarter-level estimate. The constant $\gamma$ here is independent of $J$: one can use the fixed level exponent $1/8$ because $2P+1\le X^{1/8}$ after the choice of $C$. The number of dyadic distance and height blocks is polynomial in $\log X$. Since $\sqrt{\log X}=o(\log P)$ uniformly over the stated range, the total $p$-bearing error including the full polynomial norm is $O(XP^{-J-1/8})$ for large $P$. Combining the two bounds gives a sparse progression estimate $O(XP^{-J}e^{-\gamma'\sqrt{\log X}})$ with absolute saved exponent after fixing the tests. Markov's inequality proves the first assertion by the earlier positive-tilt argument. In comparing with the model main term use $D_p\le (3P)^{J+1}$ and $J=o(\sqrt{\log X})$; thus the factor $3^{J+1}$ and the powers of $\log X$ in the mark do not spoil the density-zero exceptional bound.

## An arbitrary precision at each individual prime

Take $M=e_p p^J$. In the small-denominator proof of the quarter-level result, a single non-CM root of order at most $\exp(s_0\sqrt{\log X})$ has prefix bound
$$
 O\left(X^{1/4}Q_0\log(2X)+
      (X/Q_0+\sqrt X)\log^3(2X)\right),\qquad
                Q_0=\exp(4s_0\sqrt{\log X}),
$$
uniformly after twisting by any CM frequency of height at most $\exp(h\sqrt{\log X})$. This is the two-logarithm separation at the low cusp heights and angular spacing above $Q_0$. Choose $C_1$ sufficiently large that $M\le\exp(s_0\sqrt{\log X})$. Multiply the error by the total coefficient norm of the positive test, with $h$ sufficiently small, and sum the $M$ characters in the class filter with their $1/M$ factor. The resulting error is $o(XM^{-1}\log^{-B}X)$ for every fixed $B$, uniformly for $M$ in this range. As before all the CM additive roots give the exact $6/M$ density on $b=e_p r$. The two positive tilts now yield (1) of the fixed-precision theorem at every such $p$, with arbitrary $J$ and every residue simultaneously. The argument involves no effectiveness assertion for Roth constants.

## Exactly which value is recovered in the ordinary minimum class

Use the integral principal transform $F_p$ and $t_e=u_p^{e_p}-1$ of [the two native weight readings](../notes/2026-12-12-a-positive-holder-quotient-of-original-weights-for-both-usual-primary-sets-and-two-weight-recovery-of-the-central-order.md). For $k\equiv1\bmod p^J$, $q_{ke_p}$ agrees with $F_p(t_e)$ modulo $p^{J+1}$ at inert primes. The same is true at an ordinary prime for all positive indices $ke_p\ge J+1$, since the ordinary Euler multiplier is one modulo $p^{ke_p}$. Our windows have $ke_p\ge J+1$. At the minimum index itself one has
$$
 q_{e_p}=F_p(t_e) E_p(e_p),\qquad
 E_p(e_p)=\frac{1-\beta_{V,p}\lambda_p^{\,e_p}}
                {1-\beta_{C,p}\lambda_p^{\,e_p}},\qquad v_p(\lambda_p)=1 .
$$
If the two unit phases are equal this multiplier is one. Otherwise the exact difference has valuation
$$
 L_p=v_p(q_{e_p})+e_p+v_p(\beta_{C,p}-\beta_{V,p}).
$$
This follows by subtracting one from $E_p(e_p)$ and using its unit numerator and denominator. Consequently the raw extreme samples agree with $q_{e_p}$ modulo $p^{\min(J+1,L_p)}$, and when $J+1>L_p$ their difference from $q_{e_p}$ has valuation exactly $L_p$. The Euler-corrected value $q_{e_p}/E_p(e_p)$ is recovered to all the stated precision. This ordinary distinction does not affect the short uniform window, where $J+1\le e_p$ for large $P$. The conclusion at depth $J$ in the opening follows from the exact relation $(2J-v_p(q_n))_+=(J-t_p)_+$ on the indicated samples. It supplies a true measurement at that depth without proving $t_p$ finite.
