# R3215 — An augmentation-one integral polynomial removes all external denominators of the true orbit quotient at polynomial height

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-an-augmentation-one-integral-polynomial-removes-all-external-denominators-of-the-true-orbit-quotient-at-polynomial-height.md)。以下保留全部证明正文。

# An augmentation-one integral polynomial removes all external denominators of the true orbit quotient at polynomial height

Use the [global normal-basis coordinates](../notes/2026-12-13-global-descent-of-the-classical-orbit-quotients-and-the-exact-local-index-of-the-genuine-eisenstein-reference-lattice.md) $q_b\in J[G_b]$ of the two actual classical CM sums for the original $A=E_{225}$. Here $G_b$ is cyclic of order $N=p^{b-1}$, $\sigma$ is the generator for $1+p$ on the selected wild slope, and $J$ is the fixed old field. For every sufficiently large split strong-ray $p$ and every $b\ge2$ there are
$$
 D_b,\ P_b\in\mathcal O_J[G_b],\qquad
 \operatorname{aug}D_b=1,\quad \operatorname{aug}P_b=0,\quad
 P_b=D_bq_b,\qquad D_b\in J[G_b]^\times.                               \tag{1}
$$
All coefficients in every complex embedding can simultaneously be taken to satisfy
$$
       \max_k |(D_b)_k|\ll_J N^2p^{4b},\qquad
       \max_k |(P_b)_k|\ll_J N^2p^{7b/2}.                              \tag{2}
$$
In particular the coefficient heights are $O_J(b\log p)$ with **no external scalar denominator**. Multiplication by $D_b$ preserves the original first augmentation digit at the full depth $p^{b-1}$ since its augmentation is exactly one. The individual polynomials need not be compatible with projection as $b$ varies.

## Integrality of the coordinates at every study place

At the chosen place of $J$ above $p$, $q_b$ is the image of the integral quotient of the two true ordinary Mellin measures in the [orbit identity](../notes/2026-12-13-the-whole-original-ordinary-derivative-in-the-integral-orbit-lattice-of-a-second-fixed-classical-weight-one-form.md). This integrality holds at all places of $J$ above $p$. Here it is important to use the globally calibrated strictly descending sums. At any such place the source is good ordinary and the two CM lines split. The old data, after that embedding, are still integral, the nonzero fixed $F_C(P,\omega_0)$ is a unit, and the connected old prime generator acts trivially on the old markings. These conditions omit at most a fixed finite set on our strong ray. Both conjugate generators satisfy the prescribed old congruence and the residue of the étale one is different from one by the same trace and Hasse argument. Consequently the depleted reference augmentation $(1-1/\pi_{\rm et})^2F_C(P)$ is a unit and the two ordinary measures in that orientation again have an integral quotient.

Concretely a strictly descending subgroup on the split torsion is a line with both coordinates units. Replacing the chosen generators of the two lines multiplies its slope by a fixed unit modulo $p^b$; exchanging the connected and étale lines also inverts that slope. A common slope translation or inversion gives the corresponding common relabeling for both $F_B$ and $F_C$. The differential is intrinsically prescribed by pullback on the strictly descending map, so a change of horizontal decomposition does not change it. Thus the local orbit calculation applies with the same pair of algebraic sums; on $q_b$ the slope translation cancels and inversion is an integral group-ring automorphism. This gives integrality after completed unramified extension and hence over the local base by faithful flatness. In particular all character evaluations of $q_b$ are integral above $p$.

## Short integral pairs in each primitive coefficient field

For $1\le j\le b-1$ put $n=p^j$, $a=j+1$ and $M_j=J(\mu_n)$. Large $p$ is unramified in $J$ and hence $[M_j:J]=\varphi(n)$. Evaluate $q_b$ at a primitive character $\chi$ to get $q_j\in M_j$. Using its **own** conductor level $a$, write $\widehat C(\chi)$ and $\widehat B(\chi)$ for the resolvents of the actual integral reference and cusp sums, with the same $d$ and source differential. Take
$$
 c_j=\widehat C(\chi)\widehat C(\chi^{-1}),\qquad
 d_j=\widehat B(\chi)\widehat C(\chi^{-1})=q_j c_j .
$$
Both are algebraic integers in $M_j$: the action of the angular field over $M_j$ on each resolvent is multiplication by the corresponding character and the reciprocal labels cancel. The reference resolvents are nonzero at both labels. By the [complex reference estimate](../notes/2026-12-13-a-power-saving-for-the-small-prime-denominators-of-the-actual-classical-orbit-coordinates-for-almost-every-study-prime.md) and [the integral cusp-form bound](../notes/2026-12-13-a-single-tame-sum-of-integral-values-of-one-fixed-cusp-form-on-strictly-descending-cm-isogenies-suffices-at-conductor-p-cubed.md), in every embedding
$$
                     |c_j|\ll_J p^{4a},\qquad |d_j|\ll_J p^{7a/2}.
$$
Indeed the single-label sums are $O_J(p^{a+1})$ and $O_J(p^{1+a/2})$ respectively, and each resolvent has $p^{a-1}$ terms.

Let $\mathfrak d_j=\{z\in\mathcal O_{M_j}:zq_j\in\mathcal O_{M_j}\}$. It contains $c_j$ and is relatively prime to $N$ by the preceding local integrality. Choose $z\in\mathfrak d_j$ with $z=1\bmod N\mathcal O_{M_j}$. We can replace $z$ by
$$
               w_j=z-N c_j y,\qquad y\in\mathcal O_J[\zeta_n],
$$
so as to control $w_j$ and $q_jw_j$ simultaneously. Indeed expand $z/(Nc_j)$ in the real Minkowski space in the full real lattice basis given by products of a fixed integral basis of $J$ with $1,\zeta_n,\ldots,\zeta_n^{\varphi(n)-1}$. Here “real” means the real vector space obtained from the product of real and complex embeddings with the usual conjugation condition. Round every real coordinate to its nearest integer to obtain $y$. Each remaining coordinate has size at most $1/2$. At every embedding this gives
$$
 |w_j|\ll_J N\varphi(n)|c_j|,\qquad
 |q_jw_j|\ll_J N\varphi(n)|d_j|.
$$
This works even if $q_j=0$. Both entries are integral and $w_j=1\bmod N$ is nonzero. No norm bound for a scalar generator of $\mathfrak d_j$ is used.

## Assembly over the original integral group ring

In the semisimple decomposition of $J[G_b]$, choose $w_j$ for each primitive orbit and $1$ for the trivial character. Call the corresponding element $D_b$ and set $P_b=D_bq_b$. At each place away from $p$, Fourier inversion is integral because $N$ is a unit and all values of $D_b,P_b$ are integral. At a place above $p$ every character value of $D_b-1$ is in $N\mathcal O_{\overline J_v}$. Dividing their finite Fourier sums by $N$ shows $D_b-1$ is integral there as well. Since $q_b$ itself is integral in the local group ring at all these places, the same holds for $P_b$. Descent of coefficients gives (1). All component values of $D_b$ are nonzero, so it is invertible over the characteristic-zero group ring. Fourier inversion over a complex embedding averages $N$ values with root-of-unity weights, whence the coefficient bounds (2).

Modulo the square of the augmentation ideal, $G_b$ imposes $N(\sigma-1)=0$. Because $\operatorname{aug}q_b=0$, the coefficient of $\sigma-1$ of $P_b$ agrees modulo $N$ with that of $q_b$ at the study place. Thus permitting a polynomial denominator removes every external prime cost while keeping the exact first derivative test; (2) still leaves a substantial archimedean cost. It does not by itself force a nonzero digit at infinitely many primes.
