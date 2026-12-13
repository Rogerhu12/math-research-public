# R3149 — Polylogarithmic height and degree in the exact density test for the genuine Heegner point

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-polylogarithmic-height-and-degree-in-the-exact-density-test-for-the-genuine-heegner-point.md)。以下保留全部证明正文。

# Polylogarithmic height and degree in the exact density test for the genuine Heegner point

Use $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, a sufficiently large split $p$, a fixed $b\ge1$, $N=p^b$ and the original $Y_b\in A(L_b)$ as in the [density exponent formula](../notes/2026-12-13-the-density-exponent-of-small-primitive-lifts-of-the-original-point-is-three-or-four-according-to-the-entire-usual-primary.md). Write $L(\ell)=K((\psi_A/\bar\psi_A)\bmod\ell)$ for a different split prime $\ell$. We use the *same* curve at the two primes. Fix any real $C>1$ and $\eta>0$.

For a degree-one prime $\mathfrak q$ of $K$ of rational norm $q$, allow a single auxiliary split prime in
$$
        \log q\,(\log\log q)^2 < \ell \le (\log q)^C.                  \tag{1}
$$
Allow also one positive integer $d\le\log q$ prime to $p$. Define a success by the existence of these data, a degree-one mark $w$ over $\mathfrak q$ in
$$
         F=L_b L(\ell)K(\sqrt d),
$$
and a point $W$ with
$$
 \begin{gathered}
         W\in Y_b+[N]A(F),\qquad
         \operatorname{Ann}_{\mathcal O_K}(\widetilde W_w)=(N),\\
         \widehat h(W)\le(\log q)^{2+C+\eta}.                          \tag{2}
 \end{gathered}
$$
This retains the complete original class order by saturation over $K^{\rm ab}$. Both the degree over $L_b$ and the largest auxiliary ramified prime are $O((\log q)^C)$. The natural density among primes of $K$ is **exactly**
$$
     (1-C^{-1/2})\frac{p^{-b}}{\varphi(p^b)^2}
       \left(\frac{p-1}{p+1}p^{-t}+\frac{2}{p+1}p^{t-2b}\right),
       \qquad t=\min(b,k_p).                                          \tag{3}
$$
In particular both exponents three and four of the earlier theorem persist for every such $C$. For any $\varepsilon>0$ we can simultaneously use degree at most $(\log q)^{1+\varepsilon}$ over $L_b$ and height at most $(\log q)^{3+\varepsilon}$, with a fixed positive multiplier in the density, by taking $C=1+\varepsilon/2$ and $\eta=\varepsilon/2$.

The proof gives an additive covering result for the actual Heegner orbit. The two ingredients are a collision estimate averaged at all conjugate marks and the [square root diameter lemma](../notes/2026-12-13-a-square-root-diameter-bound-for-every-finite-eisenstein-module-with-a-unit-stable-generating-set.md). In particular the proof does not require that a rational point generate the group of a reduction.

## Splitting in at least one of the auxiliary fields

Write $L=\log X$ on $X<q\le2X$. In (1) we may replace $\log q$ by $L$, losing density zero. We justify this below. At every large split $\ell$ the field $L(\ell)/K$ is cyclic of degree $\ell-1$ with full inertia at either prime over $\ell$, since the two CM inertia lines are independent. Its conductor divides a fixed old modulus times $(\ell)$ by the CM character formula. For any fixed Galois extension $B/K$ and large $X$, the fields in the interval are jointly disjoint over $K$ with each other and $B$: at either prime above a new $\ell$, all other factors are unramified and this factor is totally ramified.

At primes in **any fixed Chebotarev condition** on $B$, the density relative to that condition of splitting in at least one $L(\ell)$ tends to $1-C^{-1/2}$ (for a condition of positive density). Here is the uniformity argument. For any fixed $h$ and distinct choices $\ell_1,\ldots,\ell_h$ in the interval, the number of primes in the dyadic range with the fixed condition of density $\beta$ and splitting simultaneously is
$$
 \beta\,\frac{\operatorname{Li}(2X)-\operatorname{Li}(X)}
                     {\prod_{j=1}^h(\ell_j-1)}
             +O_{B,C,h,D}(X(\log X)^{-D})                             \tag{4}
$$
for every fixed $D$. Expand the splitting indicator by the characters of the abelian product, with the reciprocal group order. Expand the fixed class function by irreducible characters, and apply Brauer induction on that fixed finite group to write them as integer combinations of induced one-dimensional characters. Twisting commutes with induction, so the prime sums reduce to Hecke character sums over fixed intermediate fields, up to prime powers and higher residue degrees contributing $O_B(\sqrt X\log^2 X)$ for each term. After norm pullback the finite conductors divide a fixed modulus times the extension of $\prod_j(\ell_j)$ and have norm $(\log X)^{O_{B,C,h}(1)}$. The fixed-field Hecke Siegel–Walfisz theorem applies, with no dependence on a growing base field; see L. J. Goldstein, [*A generalization of the Siegel–Walfisz theorem*](https://doi.org/10.2307/1995404). The average over the new character group costs no factor in the error. The trivial multiplicity is the group average of the product class function, which is exactly the coefficient in (4) by disjointness.

By Mertens in the fixed progression $1\bmod3$,
$$
           \sum_{\ell}\frac{1}{\ell-1}\ \longrightarrow\
                              \frac12\log C ,
           \qquad\sum_\ell\frac1{(\ell-1)^2}=o(1).
$$
For every fixed $h$, summing (4) over unordered sets gives limiting relative $h$-th binomial moment $(\tfrac12\log C)^h/h!$ by taking $D$ sufficiently large. The two Bonferroni bounds then give the asserted limit. Taking the two extreme dyadic endpoints instead of $L$ changes the sum of reciprocal degrees by $o(1)$, so (4) with $h=1$ controls the possible change. The estimates also apply in any fixed subinterval $[X,\lambda X]$ for $1<\lambda\le2$. Summing dyadic intervals gives natural density.

## Many small points in each auxiliary orbit

Let $\mathcal B_\ell$ be the full orbit over $K$ of the direct first Heegner point at $\ell$ from the [integral orbit theorem](../notes/2026-12-13-free-integral-orbits-of-direct-heegner-points-and-exact-descent-of-usual-sha-at-half-the-faithful-coefficient-primes-through-every-wild-layer.md). We use just two facts there. All points are in $A(L(\ell))$ and have canonical height $O(1+\log\ell)$ by the fixed isogeny height calculation there. The rational span modulo torsion of the orbit has dimension at least $\varphi(\ell-1)$. In fact it has nonzero projection on a faithful field character, and the rational representation of a cyclic group containing one such character contains every conjugate. If one uses the reflected integral point, the same two assertions apply. The elementary totient lower bound $\varphi(n)\gg n/\log\log(3n)$ shows this dimension exceeds $m=\lceil\log_2(4X)\rceil$ uniformly in (1) for large $X$.

Choose $m$ independent orbit points modulo torsion. Their $2^m$ signed sums are all distinct. The mean canonical height is the sum of the heights of the chosen points by cancellation in the quadratic form. Thus at least half the sums have
$$
                    \widehat h\ll L\log L .
$$
Let $\mathcal V_\ell$ consist of those sums below twice the mean and let $M=|\mathcal V_\ell|$, so $M\ge 2X$ (include equality in the height cut).

## Averaging before choosing the mark

Choose $0<\tau<\eta/3$ and put $R=L^{1+C+\tau}$. Except at $o(X/\log X)$ primes in the interval, **every** eligible $\ell$ for which $\mathfrak q$ splits in $L(\ell)$ has at least one mark where the reduction of $\mathcal V_\ell$ has size at least $X/R$.

Indeed fix $\ell$. At a split prime failing this conclusion, each of the $\ell-1$ marks has at least $M^2R/X-M\gg M^2R/X$ ordered distinct pairs with equal reduction by Cauchy–Schwarz. For a fixed distinct pair $V,V'$ such an equality forces the denominator of $x(V-V')$ at that mark. Summing its weights over all marks and primes costs at most
$$
       [L(\ell):\mathbf Q]\,h(x(V-V'))\ll
                           (\ell-1)L\log L .
$$
The primes of bad reduction are outside our range. Comparing after summing over pairs and giving each mark weight at least $L$, the factor $\ell-1$ cancels. There are $O(X\log L/R)$ failing primes per $\ell$. Summing over at most $L^C$ primes $\ell$ proves the exception bound. At any other mark the *full orbit of these sums* contains a set of reductions of this same size by transport of the good mark. Thus we have a height bound simultaneously at every mark with no loss for the degree.

## Preserving the original class

As in the density exponent formula, let $g_x,g_y$ be the two valuations of $\psi_A(\mathfrak q)-1$ and let $j$ be the truncated depth of the $x$-component of the reduced $Y_b$ modulo $N$ when $g_x,g_y\ge b$. The necessary local condition is
$$
       g_x\ge b,\qquad g_y\ge2b,\qquad j=\min(b,g_x-b).                 \tag{5}
$$
This is a fixed finite Chebotarev condition for fixed $p,b$, including the choice of the prime of $K$, by the Kummer calculation there. Its density is the right side of (3) without the first factor. Splitting in some $L(\ell)$ is also necessary because this entire field must have a degree-one mark. By (4) the conjunction has density (3).

For sufficiency outside density zero, use the fixed finite list of anti-invariant quadratic points $V_i\in A(K(\sqrt{d_i}))$ in the density exponent proof, independent of $X$. For a list of size $a$, outside an upper density at most
$$
                  \left(1-(1-1/p)^2/2\right)^a
$$
among primes satisfying the two torsion inequalities, there is some split $d=d_i$ for which the reduction of $V_i$ generates the full $p$-part over $\mathcal O_K$. This estimate may be used as an absolute exception bound even after (5) and auxiliary splitting are imposed. For a fixed list, $d_i\le\log q$ eventually. Fix such an $i$ and an eligible $\ell$ with splitting. All three fields defining $F$ split at $\mathfrak q$.

At any one mark $w$, let $H\subseteq A(\mathbf F_q)$ be generated over $\mathcal O_K$ by the reductions of $Y_b,V_i$ and the whole direct orbit $\mathcal B_\ell$. By (5) the coset of $\widetilde Y_b$ modulo $NH$ contains a point $T$ with annihilator exactly $(N)$. Indeed the full $p$-part is in $H$, and multiplication by $N$ on its prime-to-$p$ part is bijective. Choose $U_0\in H$ with $T=\widetilde Y_b+NU_0$.

Use as generating set for $H$ the reductions of the displayed generators and all transported small sums, together with zero and all unit multiples. Each has a lift in $A(F)$ of height $O(L\log L)$ for fixed $p,b$ and fixed list. By the collision estimate the ratio of group size to generating-set size is $O(R)$ outside density zero. The diameter lemma expresses $U_0$ as a sum of $O(\sqrt R\log(2R))$ of these reductions. Lifting the summands and adding gives $U\in A(F)$ with
$$
           \widehat h(U)\ll R\log^2(2R)L\log L .
$$
Hence $W=Y_b+[N]U$ meets the stated height bound for large $q$, and reduces to $T$. First let $X$ tend to infinity for the fixed list, then let $a$ tend to infinity. This proves (3).

The criterion for the original rank-two problem still needs infinitely many distinct study primes with density larger at some $b$ than $(1-C^{-1/2})p^{-2b}/\varphi(p^b)^2$. The orbit supplying the small lifts is auxiliary and does not itself produce this strict inequality.
