# R4627 — A bounded total exterior height per unit of the original Fermat Hecke multiplier

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-bounded-total-exterior-height-per-unit-of-the-original-fermat-hecke-multiplier.md)。以下保留全部证明正文。

# A bounded total exterior height per unit of the original Fermat Hecke multiplier

Fix $q=19$ or $37$ and a fixed finite marked product $V_q(n)$ of the [original norm-one Fermat rows](../notes/2026-12-14-a-common-norm-one-fermat-product-with-trivial-tame-residues-on-an-entire-interval-of-split-and-inert-primes.md). Fixed integral Hecke filters evaluated at indices prime to their support may also be included. Fix $M$ divisible by $3q$, the marked primes and all the fixed shell multipliers. Let $f_0=\theta(D)$ be the weight-two CM form of level $27$, and put $a_m=a_m(f_0)$ for $(m,M)=1$ and zero otherwise. The original good Hecke multiplier at a retained index $m$ is the integer $a_m$. Write $h$ for absolute logarithmic Weil height on $K^\times$, $K=\mathbf Q(\sqrt{-3})$.

**Proved.** There are integer weights $c_m(Y)$, supported on $m\le Y\log Y$ prime to $M$, such that
$$
 A(Y)=\sum_m c_m(Y)a_m=3^{h_Y}\asymp_M Y^2,\qquad
 Z(Y)=\prod_m V_q(m)^{c_m(Y)},\qquad h(Z(Y))\ll_{V,M} A(Y).           \tag{1}
$$
In particular the tensor $Z(Y)\otimes 3^{-h_Y}$ has bounded total exterior height and exactly its original marked multiplier (including any previously specified fixed filter). At each fixed split exterior place its normalized valuation tends to zero. More precisely the total normalized height from primes $s\le\eta Y$ has limsup $O_{V,M}(\eta^\delta)$ as $Y\to\infty$, $0<\eta$ sufficiently small, for some $\delta>0$. At primes $s\ge CY$ the limsup is $O_{V,M}(e^{-c_{V,M}C})$ for $C$ sufficiently large. These are estimates for the reduced valuations of one integral product. The archimedean modulus of every factor is one. All bounds here permit dependence on the prescribed marked depths.

## An estimate uniform in all exterior signs

Use the [full split-valuation formula, equations (4) and (5)](../notes/2026-12-14-the-sharp-mean-denominator-exponent-of-the-original-fermat-norm-one-products-and-their-genuine-determinantal-columns.md). With $C$ the cubic one-sided character or its inverse, write $b_C(n)$ for the coefficients of $F_C=\theta(C)$, normalized by the six units. Marking the valuation at $\lambda=(\pi)\mid s$ gives
$$
       \sum_{j\ge1}(C(\pi)^j-C(\bar\pi)^j)F_C(s^j z).
$$
Each coefficient multiplying a dilation has modulus at most two. At $q$ one of its bases can be zero. The other input is the weight-one cusp of inverse character. The old $3$ mask is the fixed sum of products at dilations $1$ and $9$, and the two charts at $q$ give $U_q+1$. The projection onto indices $1\bmod3$ is automatic on nonzero $a_m$ at the retained $m$ for all the original split or even inert shell multipliers. Equivalently keep the finite old residue projection in the testing weight-two input by translations. Thus all terms at a retained $m$ have the form $[Lm](F(s^j z)B(z))$, times fixed constants and the above bounded local coefficients, where $L$ is fixed and $F,B$ are the two actual cusps, with any fixed old dilations absorbed. Here $[n]$ extracts a Fourier coefficient. Both cusps have holomorphic weight one.

For a sequence of real weights $d_m$ supported at retained $m\le X$, the integral estimate extends homogeneously to the real divisor vector. Choose the signs at the split primes to dualize its sum of absolute weighted valuations. The distinguished theta input then has, before the fixed operations, coefficients
$$
 d_\epsilon(n)=\sum_{s^j\mid n}\epsilon_s(\log s)(C(\pi)^j-C(\bar\pi)^j)b_C(n/s^j),\qquad |\epsilon_s|\le1 .
$$
By Cauchy–Schwarz, $\sum_{s^j\mid n}\log s\le\log n$, and $\sum_{v\le U}|b_C(v)|^2\ll_q U$, we have $\sum_{n\le U}|d_\epsilon(n)|^2\ll_q U\log^2(2U)$ uniformly in all signs. Indeed the remaining prime sum is $\sum_{s^j\le U}(\log s)/s^j\ll\log(2U)$. This estimate applies also to the conjugate input. On height $y=1/(LX)$ the distinguished theta therefore has horizontal $L^2$ norm $O_q(\sqrt{LX}\log(2LX))$ by Parseval. The other cusp satisfies $\sup_x |B(x+iy)|\ll_q y^{-1/2}$. Parseval for $\sum_m d_m e^{2\pi Lmy}e(-Lmx)$ and Cauchy–Schwarz show that the total height of this weighted divisor is
$$
                    \ll_{V} X\log(2X)\Big(\sum_{m\le X}|d_m|^2\Big)^{1/2}.       \tag{2}
$$
All estimates are on the actual signed sum across the indices $m$. In particular nearest-integer rounding of each weight at $m\le Y\log Y$ costs $O_V((Y\log Y)^{3/2}\log(2Y))$ in total height.

## Transferring the long dilation to a Hecke operator at fixed level

First consider the real heat weights $a_m e^{-4\pi m/Y}$. For one of the old terms put $g(z)=L f_0^{[M]}(Lz)$, where the superscript removes coefficients at indices not coprime to $M$. This is an old vector in the $f_0$ representation. The finite depletion follows from the Euler polynomial at each of the finitely many primes. For a weight-$k$ form use its unitary lift $f^\#(x+iy)=y^{k/2}f(x+iy)$ at a frame of angle zero, with its usual right $K_\infty$ type on the frame bundle. Put $H=\overline{g^\#}B^\#$ of weight $-1$. This fixed smooth rapidly decreasing vector has the central character inverse to that of $F^\#$. At the fixed old level, for every good $n$,
$$
                      \int (T_n^{\rm u}H)F^\#=0.                       \tag{3}
$$
Here the Hecke operator is unitarily normalized. Indeed adjunction puts its translates on the $F$ leg. The two weight-one representations are induced by $C,C^{-1}$. With $f_0$ the triple product has the actual rank-two Fermat central zero among its four Hecke factors. The [full trilinear vanishing](../notes/2026-12-14-hecke-contractions-at-unshifted-indices-remove-the-actual-exterior-valuations-and-converge-to-the-original-fermat-eigenspace.md) applies to each choice of the three old local vectors and every finite translate, including the depletion and dilation of $f_0$ just specified.

Set $y=1/(LY)$, $n=s^j$, $v=ny$, and $z=x+iy$. The heat pairing with this dilation, in classical coefficient normalization, is exactly
$$
 \sum_m a_m [Lm](F(nz)B(z))e^{-4\pi m/Y}
       =\frac{y^{-2}}{L\sqrt n}\int_0^1 H(x+iy)F^\#(nx+iny)\,dx.      \tag{4}
$$
At good $s$, split the interval into its $n$ equal segments. The resulting first leg at $w=x+iv$ is $n^{-1}\sum_{b\bmod n}H((w+b)/n)$. The weight-$-1$ unitary Hecke formula writes it as
$$
                    n^{-1/2}T_n^{\rm u}H(w)+O(\|H\|_\infty/s).          \tag{5}
$$
The terms removed have positive upper-left entry $a=s^i$, $i\ge1$, and $n/a$ choices of the upper-right entry. Their normalized total mass is at most $\sum_{i\ge1}s^{-i}\le2/s$. The phases at the old level have modulus one. The leading $a=1$ coefficient is one. All matrices here are upper triangular with positive diagonal, so their archimedean frames have the same angle. The error in (4) from (5), divided by $Y^2$ and summed against $\log s$ over all $s,j$, is bounded by a constant times $\sum_{s,j}(\log s)/(s\sqrt{s^j})<\infty$. For finitely many $s$ dividing the fixed working level one uses the integral in (4) itself, giving a summable geometric bound in $j$.

## The dyadic prime second moment on the fixed space

Use a fixed sufficiently high right-invariant differential Sobolev norm $\mathcal S$. With $u\ge2$,
$$
 \sum_{u<s\le2u\ {\rm prime\ good}} \log s\ \mathcal S(T_s^{\rm u} H)
                              \ll_H u.                                 \tag{6}
$$
Indeed apply Cauchy–Schwarz to the prime sum and decompose the squared Hilbert norm spectrally. For every cuspidal constituent $\tau$ of this fixed level the prime second moment is $\ll u(1+\mathcal C(\tau))^A$ for an absolute $A$. When $2u$ exceeds a fixed power of the analytic conductor this follows from the nonnegative Rankin–Selberg logarithmic coefficients in [I. Kaneko and J. Thorner, *Highly uniform prime number theorems*, 2025, Theorem 2.5](https://doi.org/10.5802/aif.3698), applied to $\tau\times\widetilde\tau$. Possible exceptional zeros leave an upper bound of this size. Below that conductor threshold local unitarity and the prime Chebyshev bound suffice after increasing $A$. The weight of $H$ excludes one-dimensional residual representations, and unitary continuous parameters have $|\lambda_\tau(s)|\le2$. Finite-level conductor is bounded in this space. Smoothness and rapid decrease absorb the remaining polynomial in the archimedean conductor by increasing the fixed Sobolev order. The Hecke operators commute with these differential operators. The same space, by the unramified $\mathrm{GL}_2$ bound of Kim and Sarnak and the prime-power recurrence, has
$$
       \mathcal S(T_{s^j}^{\rm u}H)\ll_H(j+1)s^{j\vartheta},
                    \qquad \vartheta=7/64<1/2.                          \tag{7}
$$

Put $J_n(v)=\int_0^1(T_n^{\rm u}H)(x+iv)F^\#(x+iv)\,dx$. This product is scalar of weight zero. On the fixed congruence quotient its Haar mean is zero by (3), so for $0<v\le1$ the effective closed-horocycle theorem gives
$$
                  |J_n(v)|\ll_F \mathcal S(T_n^{\rm u}H)v^\delta.       \tag{8}
$$
One may use $\delta=1/2$ from [Burrin, Shapira and Yu, *Translates of rational points along expanding closed horocycles*, Proposition 2.3](https://doi.org/10.1007/s00208-021-02267-7), on a fixed common congruence subgroup of cusp width one, or rescale a fixed width. The Laplacian norms of the product are bounded by the displayed Sobolev norm because the fixed cusp and its invariant derivatives are bounded. For $v\ge1$ the same estimate holds with $v^\delta$ replaced by $O_F(e^{-c_Fv})$. Indeed the fixed cusp is exponentially small on that horizontal line, and the local Sobolev inequality in a standard cusp bounds point evaluation by a fixed power of $1+v$ times the fixed global Sobolev norm (lift a ball to the upper half-plane, with $O(1+v)$ overlapping period strips). The fixed polynomial is absorbed in the exponential.

In (4) the main term from (5), divided by $Y^2$, is $LJ_n(v)/n$. For $j\ge2$ its absolute sum with weights $\log s$ converges uniformly by (7) since $2(1-\vartheta)>1$. For $j=1$ split into dyadic intervals $u<s\le2u$. By (6) and (8) the contribution per interval is
$$
            \ll_{V,M} (u/(LY))^\delta\ \ (2u\le LY),\qquad
            \ll_{V,M} e^{-c_Fu/(LY)}\ \ (u\ge LY).
$$
These bounds are summable, including the bounded number of central intervals. This proves the total $O_{V,M}(Y^2)$ bound for the real heat-weighted divisor, uniformly over the signs used for its height.

For each fixed $s^j$, the integral in (4) tends to zero after division of (4) by $Y^2$: it is a closed horocycle at height $y$ of the full old trilinear product at the fixed enlarged level, whose Haar mean is zero. Thus the summable error in (5), the higher-power main terms and all fixed bad-prime contributions tend to zero in total by domination (for each fixed error subtract the main term, which also tends to zero). The remaining dyadic estimates at $j=1$ give the claimed bounds on both tails. In particular this use of horocycle convergence takes place at fixed level before domination, and the only estimates needed at the unbounded levels came from the explicit Hecke identity (5).

## Finite integer weights and the normalization at three

Let $S_Y=\sum a_m^2e^{-4\pi m/Y}$. The Rankin–Selberg simple pole and positivity give
$$
 S_Y\sim \frac{Y^2}{(4\pi)^2}
              \operatorname*{Res}_{s=2}\sum_{(m,M)=1}a_m(f_0)^2m^{-s}.
$$
The residue is positive, since removing finitely many local factors multiplies the original residue by positive constants. Set $A(Y)=3^{\lceil\log_3 S_Y\rceil}$ and $u=A(Y)/S_Y\in[1,3)$. Round $ua_m e^{-4\pi m/Y}$ to its nearest integer for $m\le Y\log Y$ and put the other weights equal to zero. Keep zero inputs at indices not coprime to $M$. The exponentially small discarded tail is $o(1)$ in height and in the multiplier as $Y\to\infty$, from $|a_m|\le d(m)\sqrt m$, the elementary bound $h(V_q(m))\ll_V m\log^4(2m)$, and $4\pi>10$. Rounding costs $o(Y^2)$ in total height by (2). It changes the multiplier by at most $O_M((Y\log Y)^{3/2}\log(2Y))$ by the same Hecke coefficient bound. Add the exact integer difference from $A(Y)$ to the first weight; $a_1=1$ and its height cost is at most the absolute difference times the fixed $h(V_q(1))$. This finishes (1), preserves the limiting tails, and gives the original multiplier without a prime-to-three denominator. The finitely many prescribed marked places are included in $M$ when the good-index reading is used.

This bound is uniform in $Y$ for the fixed original row. Its constant may grow with the initial marked levels. The normalization is a genuine division in the rational tensor and gives a unit at the good coefficient places. The theorem supplies neither an integral product of bounded height before division nor uniform control as the initial marked depths grow. Finiteness of the original usual primary part at infinitely many primes remains open.
