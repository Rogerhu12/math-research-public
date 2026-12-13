# A quadratic residue field separates eight times the study prime from quadratically many lifts on one fixed genus-five curve

Take $A:y^2=x^3+225$ over $K=\mathbf Q(\sqrt{-3})$, and let $P,Q$ be the two original rational basis points. Let $D\subset A^2$ be the inverse image under $(x_1,x_2)$ of the graph of $x\mapsto1/x$ in $\mathbf P^1\times\mathbf P^1$. Thus its affine equation is $x_1x_2=1$. The two double-cover branch sets are $\{\infty\}\cup\{x^3=-225\}$ and $\{0\}\cup\{x^3=-1/225\}$, which are disjoint. The fiber product is smooth and geometrically connected, since the two quadratic function-field extensions have distinct branch loci. The degree-four map to the line has eight branch points with inertia two, giving genus five. These statements persist at all sufficiently large good primes.

Fix a large ordinary prime $p$ split in $K$ such that $p\nmid\#A(\mathbf F_{p^2})$. This last condition only removes the possible traces congruent to $\pm1\bmod p$; it holds in particular if $p$ splits in a fixed odd division field forcing $a_p\equiv2\bmod5$ and $p$ is sufficiently large. Enlarge a residue embedding at one marked prime $\mathfrak p\mid p$. Let $\Gamma^{(p)}$ be the prime-to-$p$ division hull of $\mathcal O_K P+\mathcal O_K Q$: it consists of points a prime-to-$p$ integer multiple of which is in that module. All its elements are defined over extensions unramified at the good prime. Count the distinct $z\in D(\mathbf F_{p^2})$ for which some $Z\in(\Gamma^{(p)})^2$ reducing to $z$ lies on the fixed integral equation of $D$ modulo $p^2$. Equivalently membership is in the closed subscheme, including the boundary of the displayed affine chart. Denote the count by $J_2(p)$. Then
$$
 \begin{array}{ll}
    e_p>0: &J_2(p)\le8p,\\
    e_p=0: &J_2(p)\ge p^2-18p-7 .
 \end{array}                                                            \tag{1}
$$
For the second line all lifts can be taken over the single field
$$
                 K\big(A[\psi_A(\mathfrak p)^2-1]\big)
$$
of degree $O(p^2)$ over $K$, at a place of residue degree at most two, and with the height of each coordinate $O_A(p^2)$. The bound permits the fixed rational basis in its constant. In particular such degree and height restrictions preserve the dichotomy. Here $e_p$ is the original rational localization index; the first line concerns simultaneous elliptic Wieferich behavior of the two points, a different condition from infinitude of the usual primary.

## The exceptional divisor and its differential

We recall one refinement of the [Frobenius normal-section bound](2026-12-13-the-exact-mass-of-every-linear-division-sheet-and-the-frobenius-obstruction-to-a-nonlinear-test-for-the-original-logarithms.md). For any smooth genus-$g\ge2$ divisor $D$ on the CM square as there, the ambient lift $\Phi=[\psi_A(\mathfrak p)]$ gives a nonzero $\kappa_D\in H^0(D,\operatorname{Frob}^*N_D)$ with zero divisor of degree $p(2g-2)$. Let $\gamma:D\to\mathbf P^1$ be the Gauss map giving its conormal direction in the frame of the two invariant differentials $\omega_1,\omega_2$. The two invariant differentials restrict to generators of the canonical bundle at every point, so $\gamma$ has degree $2g-2$.

Give the Frobenius pullback line bundle its canonical connection (Frobenius pullbacks of local frames are horizontal). If $df=a\omega_1+b\omega_2$ along a local equation for $D$, with the coefficients restricted to $D$, then
$$
  \nabla\kappa_D(f)
    =\overline{\psi_A(\mathfrak p)/p}\,
                       (a^p\omega_1+b^p\omega_2)|_D .                   \tag{2}
$$
Indeed differentiate $(\Phi^*f-f^p)/p$; the second term contributes $f^{p-1}df$, zero on $D$, while $\Phi^*\omega_i=\psi_A(\mathfrak p)\omega_i$ at the chosen connected CM embedding. The scalar in (2) is a unit. In a chart $b\ne0$, the first differential restricts to a local frame on $D$, and $a\omega_1+b\omega_2=0$. Thus the zeros of (2) are exactly those of $(a/b)^p-a/b$ there, with multiplicities. Use the other chart at infinity. The zero divisor of $\nabla\kappa_D$ is $\gamma^*\mathbf P^1(\mathbf F_p)$. In particular a zero of $\kappa_D$ having rational slope has multiplicity at least two. All its zeros of nonrational slope are simple, and there are at most $p(g-1)$ zeros in $D(\mathbf F_p)$.

If $e_p>0$, every point of $\Gamma^{(p)}$ is congruent modulo $p^2$ to its prime-to-$p$ torsion lift; this is the formal-logarithm and étale-division argument in the linked theorem. Any successful $z$ must therefore be a zero of $\kappa_D$. Its degree $8p$ proves the first inequality of (1).

## Two global corrections in the quadratic residue field

Put $\pi=\psi_A(\mathfrak p)$, of norm $p$ and with $v_{\mathfrak p}(\pi)=1$. If $e_p=0$, choose $P_0$ from $P,Q$ with primitive normalized local logarithm. The point $B=[\pi-1]P_0$ reduces to zero over $\mathbf F_p$. Since $\pi-1$ is a unit at $\mathfrak p$, the tangent digit of $B$ in the first formal group modulo the second is nonzero. Normalize the invariant differential once, and call this digit $u\in\mathbf F_p^\times$.

For a given $z=(z_1,z_2)\in D(\mathbf F_{p^2})$, let $T_i$ be the prime-to-$p$ torsion lift of $z_i$. Each belongs to the indicated global division field: $\pi^2-1$ kills the reductions, its degree is $\#A(\mathbf F_{p^2})$ prime to $p$, and reduction is a bijection on this finite étale kernel. The CM unit group modulo that endomorphism bounds the degree by $N(\pi^2-1)=O(p^2)$. Frobenius squared acts trivially there. The two points $T_i$ already lie in the specified division hull.

Lift an equation of $D$ at $z$. The initial defect of $(T_1,T_2)$ divided by $p$ lies in $\mathbf F_{p^2}$ using a frame over the unramified quadratic ring. Adding independently $[c_1]B,[c_2]B$ changes the defect by
$$
                       u\,(a\bar c_1+b\bar c_2),
 \qquad                \bar c_i\in\mathbf F_p,                           \tag{3}
$$
in the same frame; the bars here denote reduction at $\mathfrak p$. If the conormal direction $[a:b]$ is not in $\mathbf P^1(\mathbf F_p)$, (3) is an isomorphism of two-dimensional $\mathbf F_p$-spaces. Exactly one pair of residue coefficients eliminates the defect. Choose representatives $c_i\in\mathcal O_K$ of absolute value $O(\sqrt p)$ by rounding in the Eisenstein ideal $\mathfrak p$. As $\widehat h(B)=N(\pi-1)\widehat h(P_0)=O_A(p)$, the actual coordinates $T_i+[c_i]B$ have height $O_A(p^2)$. They give the required lift, using only the original rational point, CM operations and torsion.

The Gauss map has degree eight, so at most $8(p+1)$ geometric points can have slope in $\mathbf P^1(\mathbf F_p)$. Hasse–Weil gives $\#D(\mathbf F_{p^2})\ge p^2+1-10p$. This proves the other line of (1). The construction distinguishes actual point lifts modulo $p^2$ from bare points of the reduced curve. To force a primitive original logarithm at infinitely many primes in a specified nonidentity Frobenius class by this test, one still needs a lower bound exceeding $8p$ there that is independent of the assumption $e_p=0$.
