# R2679 — Maximal Cartier rank of the two old cubic angles of the coefficient-nine orbit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-maximal-cartier-rank-of-the-two-old-cubic-angles-of-the-coefficient-nine-orbit.md)。以下保留全部证明正文。

# Maximal Cartier rank of the two old cubic angles of the coefficient-nine orbit

Let $K=\mathbf Q(\sqrt{-3})$, $D:y^2=x^3+9$, and $\Omega$ be the cubic ring class character of $K(\sqrt[3]{5})/K$. Use the fixed rational integral old test function $f$, the compatible centering, and the stabilized measure $\mathscr T$ of [the coefficient-nine square](../notes/2026-12-12-one-bounded-coefficient-nine-table-is-a-rationally-calibrated-square-root-of-the-actual-mixed-robert-spectrum.md). Its primitive values squared, after the indicated fixed rational and ordinary factors, are the mixed Robert products of the original curve $y^2=x^3+225$ and the reference $y^2=x^3+5625$. Star is inversion of the variable alone. Take a sufficiently large split prime $p$, the marked reduction to $k=\overline{\mathbf F}_p$, and the generator $b=1+p$ of the pro-$p$ factor of the split torus ratio. Write $S=1+T=[b]$, $H_1=\mathscr T\bmod p$, $H_2=\mathscr T^*\bmod p$.

For a measure $H$ on the exponent group $\mathbf Z_p$, let $C_{a,s}H$ be its restriction to $a+p^s\mathbf Z_p$, transported by $a+p^sx\mapsto x$. At **every** $s\ge0$ the following $2p^s$ series are linearly independent over $k$:
$$
                 C_{a,s}H_j,\qquad 0\le a<p^s,\quad j=1,2.       \tag{1}
$$
A differential consequence uses $\mathcal D=S\,d/dT$. The $2p$ series $\mathcal D^i H_j$, $0\le i<p$, $j=1,2$, are linearly independent over $k(T)$. Every nonzero rational-function linear combination of these $2p$ series is transcendental over $k(T)$.

Thus both calibrated positive spectra of [the sign determination](../notes/2026-12-12-a-single-cubed-conductor-sign-selects-the-positive-mixed-branch-that-retains-the-original-first-derivative.md) are strictly positive on every sufficiently deep primitive orbit at each sufficiently large split $p$. This includes the sign whose mass after division by the spectral denominator is exactly zero. The depth in this assertion may depend on $p$.

## The two old eigencharacters on each accessible norm fiber

Fix the old conductor $c$ and level of $f$ as in the coefficient-nine square. Because $K$ has class number one, the class group of conductor $cp^h$ is the product of the old local-unit quotient
$$
 H_c=\prod_{v\mid c}\mathcal O_{K,v}^{\times}/
                  \bigl(\mathbf Z_v^{\times}(1+c\mathcal O_{K,v})\bigr)
$$
and the corresponding ratio group $(\mathbf Z/p^h)^\times$ at $p$, modulo the diagonal image of the global units. This is the class group exact sequence for orders, or follows by making the maximal-order extension of an invertible ideal principal. The diagonal has size three here. Since $\Omega$ is unramified on the $p$-units and trivial on global elements and rational ideles, the weight on this product is carried by $H_c$. For $\rho=\Omega,\Omega^{-1}$ define
$$
              f_\rho(y)=\sum_{v\in H_c}\rho(v) f(y\,v\,g_c),
$$
where $g_c$ denotes any fixed old translate in the CM representatives, with the identity allowed; the old level and conductor make the expression independent of lifts. We view these as functions at a common, possibly smaller, fixed level. The two functions are coefficient conjugates.

Write $\Delta=\mu_{p-1}$ in the local ratio group. Its subgroup of $p$-rational rotations in the sense of Cornut and Vatsal is precisely $\mu_6$. Indeed a rotation lift from $a\in K^\times$ has ratio $a/\bar a$, and if this ratio is torsion it is in $\mu_6(K)$. Conversely ratios of global units give $\mu_3$, while $\delta=\sqrt{-3}$ gives $-1$. For each $\nu\in\mu_6$ choose one such lift $a_\nu$ from the units and $\delta$ times the units. In particular all six are units at our $p$. Move the local translation by $\nu$ to the old vector by left multiplying by $a_\nu^{-1}$ globally. At $p$ only a central unit is left. Outside $p$ the vector is translated by $a_\nu^{-1}$, which is a level unit off the fixed old support. Summing the six resulting translates of $f_\rho$ gives a fixed old function $F_\rho$ independent of $p$ (choose embeddings to identify the six ratios as a set). The action by rational central ideles is trivial. The factor $1/3$ for the diagonal unit redundancy is common and harmless.

Consequently the coefficient at wild label $u$ of the raw, uncentered array of depth $h=n+1$, with old marking $\rho$, is
$$
       \frac13\sum_{\tau\in\Delta/\mu_6}
           F_\rho\bigl(x_h(\tau u)\bigr).                            \tag{2}
$$
Here $x_h(v)$ is the special point obtained from the downward Gross point by the $p$-unit of ratio $v$. Both functions are evaluated on the same finite definite Shimura set $X$ at fixed level, spherical at $p$. The common centering of the original array and its coefficient conjugate just translates $u$ compatibly. In particular (2) treats the extra rational rotation $-1$ even though its global lift need not be a unit at $3$.

At $5$ there is $t\in\mathcal O_{K,5}^\times$ of exact norm one on which $\Omega$ has order three. Indeed $K_5/\mathbf Q_5$ is unramified quadratic, and adjoining the cube root of its uniformizer gives a totally tamely ramified cubic extension. On $\mathbf F_{25}^\times/\mathbf F_5^\times$ the character is cubic; a primitive cube root of unity in the norm-one subgroup has nontrivial image. Right translation by this local $t$ acts on $F_\rho$ with eigenvalue $\rho(t)^{-1}$ by reindexing. All the $a_\nu$-translates commute with it. Take the common old level small enough to be normalized by $t$, by intersecting its three conjugates if necessary. The action preserves each reduced-norm fiber on $X$.

The two functions $F_\Omega,F_{\Omega^{-1}}$ are conjugate and have identical support in characteristic zero. Discard the finitely many rational primes dividing norms of their nonzero values and $6$. At every remaining prime, on each reduced-norm fiber where one function was nonzero, both reductions are nonzero and have distinct nontrivial eigencharacters for $t$. Thus no nonzero scalar combination restricts to a constant on such a fiber. Indeed the two eigenspaces are independent and averaging over $1,t,t^2$ kills them, whereas it multiplies a constant by three.

At each depth $h\ge3$ the primitive characteristic-zero toric sum of the coefficient-nine square is nonzero by [the cubed-conductor theorem and its higher-layer bound](../notes/2026-12-12-a-nonzero-conductor-p-cubed-central-norm-with-exact-study-valuation-four-times-the-original-ordinary-weierstrass-degree.md). At least one summand of (2) therefore meets the common support. For fixed $h$ all the split unit translates in (2) have the same reduced-norm class: at the only varying place their reduced norms are units and the spherical level has all unit determinants. The old level refinements above do not change this. Hence that fiber is a fiber on which the two reductions have the stated nonconstancy.

## Independent translated samples inside an arbitrarily small cylinder

Fix any finite set $J$ of distinct integers and a coset of $\Gamma^{p^s}$ in $\Gamma=1+p\mathbf Z_p$. Consider the translates $b^j\tau$ for $j\in J$ and a set of representatives $\tau\in\Delta/\mu_6$. They are pairwise distinct modulo the $p$-rational subgroup. In fact, if $b^{j-j'}\tau/\tau'=a/\bar a$ in the chosen split embedding, taking the $(p-1)$st power would put the rational number $b^{(j-j')(p-1)}$ in $K^1$. A rational norm-one number is $\pm1$, so $j=j'$; the preceding torsion calculation then identifies the representatives.

Apply [Cornut and Vatsal, Theorem 2.9 and Corollary 2.10](https://ems.press/journals/dm/articles/8965120) to this finite list, with their collection of reduction sets consisting of the empty set for the given definite quaternion algebra. Use the compact open Artin image of local units everywhere, sufficiently close to one at the old places for the common level, and with pro-$p$ ratio in $\Gamma^{p^s}$ at $p$. It is open of finite index by class number one and the finite local congruence conditions. We can also require trivial tame ratio at $p$. Off $p$ this action fixes the local input to every function. The chosen coset and common centering can be incorporated in the starting point. The points of growing conductor escape every finite subset in their $p$-isogeny class. The corollary realizes the full product of the reduced-norm fibers over the initial norm tuple for all sufficiently large $h$, for fixed $p,J,s$. This is simultaneous surjectivity on a finite set, so it applies to functions with values in any residue field.

Take coefficients $u_{j,1},u_{j,2}\in k$ not all zero and form the corresponding linear combination of raw arrays evaluated at labels $b^j v$, as $v$ varies in that coset. Pick $j$ with a nonzero coefficient pair. The resulting function is nonconstant at all sufficiently large depths: keep all coordinates of the product fixed except one $(j,\tau)$ and use two values of
$u_{j,1}F_\Omega+u_{j,2}F_{\Omega^{-1}}$ on its fiber. This proves nonconstancy, not just that the sum is sometimes nonzero.

The two actual centered arrays to use here are $T_n$ and $T_n^*=\overline {T_n}$, with coefficient conjugation **before** the chosen reduction. They have the same compatible centering relative to their respective raw arrays. Both obey the stabilization identity with the same ordinary root $\alpha$:
$$
         \alpha^{n+1}\mathscr T_n
                    =T_n-\alpha^{-1}\operatorname{Ver} T_{n-1}
$$
and its star. If a combination of their stabilized translates vanished on the chosen coset as a measure, then at every finite depth beyond $s$ the same combination of raw coefficients there would be $\alpha^{-1}$ times the combination at the projected labels of the preceding depth. Iteration makes it constant on the coset, since at depth $s$ its labels are fixed. This contradicts the proved nonconstancy. Taking the coset $\Gamma^{p^s}$ and the labels $b^a$, $0\le a<p^s$, gives (1). This argument also gives independence for arbitrary finite sets of distinct integer shifts restricted to any one coset, before transporting its variable.

## Differential operators and transcendence

On a coefficient at exponent $x$, the Euler operator $\mathcal D$ acts by multiplication by $x\bmod p$. This follows by differentiating $S^x$, including for $x\in\mathbf Z_p$, or on the compatible finite quotients in characteristic $p$. Clear rational denominators in any proposed combination, and write its numerator as
$$
        W=\sum_{m=0}^{M}S^m\sum_{j=1}^2 P_{mj}(\mathcal D)H_j,
                        \qquad \deg P_{mj}<p.                       \tag{3}
$$
Suppose some coefficient polynomial is nonzero. Choose a residue $r\bmod p$ such that some $P_{mj}(r-m)\ne0$. On the coset of exponents $a+p^s x$, $s\ge1$, $a\equiv r\bmod p$, the contribution from $(m,j)$ is the translated restriction of $H_j$ at $a-m+p^s x$, times the fixed scalar $P_{mj}(r-m)$. Choose as many such $a\in[M,p^s)$ as possible subject to gaps greater than $M$. Their number tends to infinity with $s$. The integer shift sets $\{a-m:0\le m\le M\}$ for different $a$ are disjoint. By (1), these sections $C_{a,s}W$ are linearly independent. In particular $W\ne0$.

All coefficients in this argument lie in a finite field after fixing (3). An algebraic power series has a finite-dimensional space containing all its iterated ordinary coefficient sections by [Christol, Kamae, Mendès France and Rauzy](https://www.numdam.org/item/BSMF_1980__108__401_0/). The group-coordinate sections used here preserve that same space. Indeed
$$
        H(T)=\sum_{a=0}^{p-1}(1+T)^a (C_{a,1}H)(T^p)
$$
is triangularly equivalent, by the invertible binomial matrix, to the usual decomposition with $T^a$. Iterating shows that the unbounded ranks just obtained contradict algebraicity. Algebraicity over $k(T)$ would already be defined over a finite coefficient field. Dividing by the nonzero cleared denominator preserves transcendence. This proves the differential conclusions.

Finally $\mathscr T$ is a constant unit times $Z=U_{225}U_{5625}^*$ by the coefficient-nine square. Both signed reductions $H_1\pm H_2$ are nonzero by (1) at $s=0$. Each of their characteristic-zero lifts consequently has finite Weierstrass degree and nonzero evaluations at every sufficiently deep primitive character. The calibrated positive spectra are precisely $q(T_i(\eta)\pm T_i(\eta^{-1}))^2$ with real values inside the square and $q>0$. This gives strict positivity as asserted. No bound for the order of the odd component at the unshifted center follows from the section ranks: the question whether $U_{225}'(0)\ne0$ at infinitely many different $p$ remains open.
