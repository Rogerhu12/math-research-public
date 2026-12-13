# R3259 — Single global points with no growing external denominator for the two ordinary division logarithm lattices

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-single-global-points-with-no-growing-external-denominator-for-the-two-ordinary-division-logarithm-lattices.md)。以下保留全部证明正文。

# Single global points with no growing external denominator for the two ordinary division logarithm lattices

Fix a prime, a frame and the rows of the [global Heegner logarithm comparison](../notes/2026-12-13-global-heegner-logarithm-generators-of-the-original-ordinary-division-lattices-using-two-tame-orbits-per-conductor.md). For $D=B,C$ let $A_{D,p}^+$ denote the ordinary weight-two modular abelian quotient used there, with normalized eigenform differential $\eta_D$. Write $m_D$ for the number of old markings in this row. For every $b\ge1$ there is a single point
$$
  \mathscr P_{D,b}\in (A_{D,p}^+)^{2m_D}(\overline{\mathbf Q})
$$
and there is a single algebraic differential $\ell_D$ on that product, fixed for all $b$, such that
$$
              \log_{\ell_D}\mathscr P_{D,b}
                       =(p-1)\pi^{b-1}H_{D,b}.                         \tag{1}
$$
The coordinates of the point are integral sums of actual images of CM points under cusp-based maps and diamond automorphisms. The number of coordinates has fixed ratio to the number of original markings for all $p$. For a fixed $p$ and any fixed product polarization one has
$$
          \widehat h(\mathscr P_{D,b})\ll_{D,p}(1+b\log p)p^{b-1}.      \tag{2}
$$
The implied constant includes the modular map and polarization. In the lattice comparison, replacing both global logarithms by (1) scales both lattices by the same element, so their relative index stays exactly $p^{\min(b,t_p)}$ over $\mathbf Z_p$, in the sense of length after unramified base change.

## Integral realization on a fixed product

For the old marking $r$ write $\kappa_r=c_r\langle d_r\rangle^{1/2}$, using the original algebraic square root from the Igusa normalization. The old differential factor $\kappa_r$ is independent of the depth. After multiplying the compressed expression for $H_{D,b}$ by $(p-1)\pi^{b-1}$, every scalar on a point logarithm for $r$ has one of the two forms
$$
 \kappa_r\,u\,\pi^{i-1}\quad(1\le i\le b),\qquad
 -\kappa_r\,u'\,\pi^{i-2}\quad(2\le i\le b),                          \tag{3}
$$
where $u,u'\in\mu_{p-1}$. Indeed the scalar at the second tame orbit, before absorbing a root of unity, is $-\kappa_r\omega(k_i/v)\pi^{i-1}\alpha_D/p$. The original ordinary eigenvalue at the unramified ideal is
$$
 \alpha_B=\Omega^{-1}((\bar\pi))\,\bar\pi/\omega(\bar\pi),\qquad
 \alpha_C=\bar\pi/\omega(\bar\pi).
$$
Thus $\alpha_D/\bar\pi$ belongs to $\mu_{p-1}$, since $3\mid p-1$. This cancels the entire denominator at the conjugate prime as well. The formula for the first tame orbit follows directly from the single-label part of the primitive character projector. Numerators of the additive translations depend on the depth, but their remaining tame phases are among these same roots. There is no growing coefficient field in (3).

For any $u\in\mu_{p-1}$ choose an actual diamond automorphism $\delta_u$ of the old-refined modular quotient whose pullback on $\eta_D$ is $u$. To check surjectivity, impose the identity on the prime-to-$p$ old level. The nebentype of the inducing ordinary theta form there, considered on the remaining $p$-diamond subgroup, is $\omega^{-1}$ or its inverse with opposite diamond convention. In fact on a rational ideal $(a)$ prime to the levels the inducing character is $a/\omega(a)$ times the finite old factor. Dividing by $a$ and inserting the quadratic induction character gives the stated restriction. Chinese remaindering allows all $a\bmod p$ with the old factors trivial. Diamonds preserve the newform quotient since they preserve its Hecke eigensystem orbit. If $P$ is an image of a cusp-based divisor, its abelian logarithm after $\delta_u$ is therefore $u\log_{\eta_D}P$. This takes place on the abelian quotient itself, including when changing a representative of the cusp would add torsion.

Fix $\tau$ with $\mathcal O_K=\mathbf Z[\tau]$, $K=\mathbf Q(\sqrt{-3})$. For any $j\ge0$ write $\pi^j=a_j+b_j\tau$ in that integral basis. Use two coordinates for every $r$. For each term in (3), replace its root-of-unity factor by the diamond acting on its actual point $P$. Add $a_j\delta_u P$ and $b_j\delta_u P$ to the respective coordinates with the indicated sign. On the two factors take the differential $\kappa_r\eta_D$ and $\tau\kappa_r\eta_D$, respectively, and sum these differentials over $r$ to obtain $\ell_D$. Linearity proves (1). In particular all new coefficients in the group laws are rational integers at all finite primes. Neither an integral CM endomorphism of the modular quotient by $\pi$ nor a division of a point is required.

Both points in (1) are nontorsion. In the Fourier expansion on the primitive levels their tame-level constituents are $G_{1,1}W_D(0)/(p-1)$ up to the nonzero depth scale. Here $W_C(0)$ is a unit and $W_B(0)\ne0$ by [inverse-weight nonvanishing](../notes/2026-12-13-the-actual-ordinary-point-quotient-is-nonzero-at-every-inverse-weight-wild-character-by-a-holomorphic-rank-one-cm-point.md). The higher constituents have zero trace to the first layer. Thus the logarithm in (1) is nonzero.

## Archimedean size

All the CM points used from the first orbit of conductor $p^i$ have underlying elliptic curve linked to the corresponding old CM curve by an isogeny of degree at most $p^{2i}$. In fact multiplying the rational translation matrix by $p^i$ gives an integral matrix of determinant $p^{2i}$. A change of old congruent numerator does not change this determinant. In the second orbit there is first a canonical $p$-isogeny and then a translation at denominator $p^{i-1}$; their composite has degree at most $p^{2i-1}$. Target diamonds only change the level structure. The absolute logarithmic height of the elliptic $j$-invariant is consequently $O_D(1+i\log p)$ by the isogeny inequality of [Pazuki, Theorem 1.1](https://arxiv.org/abs/1611.01094).

On the single fixed-level modular curve mapping to $A_{D,p}^+$, the $j$-map is finite. The pullback of an ample height on the abelian quotient is bounded above by a constant times $1+h(j)$, by ampleness of the pullback of $\mathcal O(1)$ on this curve. This gives the same upper bound, with a constant depending on $p$, for the canonical height of each point in the two orbits. The finitely many diamond automorphisms for the fixed $p$ preserve such a bound; one may equally use a diamond-invariant polarization. In the Eisenstein integer basis, $|a_j|+|b_j|\ll|\pi^j|=p^{j/2}$. The square root of canonical height is a seminorm. There are at most $p-1$ terms per orbit and two orbits per depth per old marking. Summing their seminorms and using the geometric series in $p^{-1/2}$ bounds each coordinate by $O_{D,p}(\sqrt{1+b\log p}\,p^{(b-1)/2})$ in this seminorm. This proves (2).

The point in (1) belongs to the global modular product; the equality with the original formal group's local division lattice is still through the compatible unit of the logarithm comparison. Formula (2) bounds depth at fixed $p$. Its constant and the factor $p^{b-1}$ do not give a bound for the first strict lattice inclusion at infinitely many $p$.
