# A principal-branch preserving integral Schur complement of the original étale trace

Use the fixed function $g$, residues $r_A$, the ordinary prime $(\pi)$ and opposite étale generator $Q$ from [the reciprocal-mode calculation](2026-12-05-reciprocal-original-hecke-modes.md). Let $T_b h(Z)=h([b]Z)$ for an ordinary integer $b$. Fix $n=103$ and $r=307$, both congruent to one modulo the original CM conductor and relatively prime to each other. For $1\le i\le s$ put
$$
 g_i=nT_{n^i}g-T_{n^{i-1}}g,\qquad h_i=(T_r-1)^4g_i.
$$
Define the bilinear form by the exact unramified characteristic-zero sum
$$
 (u,v)_p=\sum_{a\in\mathbf F_p^\times}u([a]Q)v([a]Q).
$$
All functions in this construction vanish at the origin, so this equals the complete trace on the opposite kernel. For any fixed $s$, at a relative density-one set of good split primes its Gram matrix $H=((h_i,h_j)_p)$ is integrally invertible at $(\pi)$. The projection
$$
 c=H^{-1}((h_i,g)_p)_{i=1}^s,\qquad g_p^\perp=g-\sum_i c_i h_i
$$
lies in $K(E)$, has integral coefficients in this displayed basis, satisfies $(g_p^\perp,h_i)_p=0$, and has $(g_p^\perp,g_p^\perp)_p$ a unit on the same density-one set after further excluding density zero. These statements continue to hold simultaneously for $s=\lfloor c_0\log X\rfloor$ at all but $o(X/\log X)$ split primes in $[X,2X]$, for each fixed $0<c_0<1/(4\log n)$.

## Polar calculation

Let $Y_i=[n^i]^{-1}\mathcal A\setminus[n^{i-1}]^{-1}\mathcal A$, where $\mathcal A$ is the old polar support. Its points have $n$-component of exact order $n^i$ since $n=103$ is prime. The support of $T_{r^u}g_i$ lies over $Y_i$ and still has that exact $n$-component. Consequently the supports for different $i$ are disjoint, and disjoint from $\mathcal A$. On $Y_i$ write $t_B$ for the residue of $g_i\varpi$. The map $[r]$ permutes $Y_i$ and preserves $t_B$ since it fixes the old points modulo the conductor.

For $u\le v$ the common poles of $T_{r^u}g_i$ and $T_{r^v}g_i$ are all the points $D$ with $[r^u]D=B\in Y_i$. Their residue products are $t_B^2/r^{u+v}$. The normalized $Z_2$ distribution over all these fibres introduces a factor $r^{2u}$. Here $\pi=\psi(\mathfrak p)$ is the canonical generator, for which the original conductor character satisfies $\chi(\pi)=1$, and likewise $\chi(\bar\pi)=1$ by conjugation. Multiplication by $\bar\pi$ therefore permutes the fibres and preserves the actual residues on the old support. Thus the double-pole contribution of this product to its $\bar\pi$ trace, after removing the factor $\bar\pi^2$, is
$$
 r^{-|v-u|}D_i,\qquad D_i=(n^2-1) C_2,\qquad
 C_2=\sum_{A\in\mathcal A}r_A^2 Z_2(-A)\ne0 .
$$
The nonvanishing of $C_2$ was proved in the linked note. Put $c_u=(-1)^{4-u}\binom4u$ and $K_r=\sum_{u,v=0}^4c_uc_v r^{-|v-u|}$. This constant is strictly positive: with $a=1/r$ the matrix $(a^{|i-j|})$ is the covariance matrix of $X_0=Z_0$, $X_i=aX_{i-1}+\sqrt{1-a^2} Z_i$ for independent real variance-one variables. The coefficient transformation is triangular with nonzero diagonal. Thus $D_i K_r\ne0$ and all off-diagonal double coefficients vanish. Adjoining $g$ itself adds the disjoint zeroth layer with double coefficient $C_2$.

The complete trace in this augmented basis is exactly of the form
$$
 p C + \bar\pi B_\rho + \bar\pi^2 \operatorname{diag}(C_2,D_1K_r,\ldots,D_sK_r),
$$
where $\rho$ is the action on the fixed level $\mathfrak f n^s r^4$, the constant matrix $C$ is independent of $\pi$, and the entries lie in $K$. The same trace, residue calculation and algebraicity as in the linked note give this identity before reduction. The old denominator and archimedean estimates apply with the additional fixed prime divisors of $r$ and constant factor $r^4$ in the common torsion level; the finite valuations of normalized first Eisenstein terms are still $O(s)$ by reducing the $n$-part to the fixed level $\mathfrak f r^4$. Modulo $(\pi)$ both the side determinant and the determinant in the augmented basis thus have nonzero leading coefficients as polynomials in $\bar\pi\equiv a_p$. The zero-density argument in the linked note applies to their union. Integral invertibility and the assertion about the residual norm follow because the latter is the quotient of these two determinants. On a fixed ray the coefficients $c_i$ are rational functions of $p,\bar\pi$ with coefficients in $K$, by the exact trace identity and Cramer's rule.

## The original four digits

For the original measure $\mu_g$, the formula of [R1138](../results/R1138-the-original-fourth-digit-as-a-self-dual-etale-torsion-sum.md) gives at every level the masses on nonzero unit classes as a level-dependent fixed scalar times the evaluations of $g$ on the corresponding opposite étale points. For $p\nmid b$, the pushforward of $\mu_g$ under $x\mapsto b^{-1}x$ has mass on $a+p^j\mathbf Z_p$ equal to the old mass on $ba+p^j\mathbf Z_p$. Therefore it has étale test function $T_b g$ on the units in this formula. On the tame-trivial Mellin branch at $v\in\mathbf Z_p$ the multiplier is $\langle b\rangle^{-v}$, where $\langle b\rangle=b/\omega_p(b)$. This calculation concerns the étale test. Substituting $[b]Z$ in a formal Amice transform instead pushes its measure forward under $x\mapsto bx$.

Extend the étale rule linearly with the displayed coefficients $c_i$ to a true measure $\mu^\perp_p$. For every $v\in\mathbf Z_p$ its Mellin value is exactly
$$
 \mathcal M^\perp_p(v)=\mathcal M_g(v)\left[
 1-(\langle r\rangle^{-v}-1)^4
 \sum_{i=1}^s c_i\big(n\langle n\rangle^{-iv}
                 -\langle n\rangle^{-(i-1)v}\big)\right].
$$
The expression in brackets belongs to $1+p^4\mathcal O_{K,\pi}$. In particular the operation retains the original four digits at $v=p-1$ and $v=-1$ and retains their exact valuations. The first-level norm of the residual test is nevertheless a unit at the primes just described. Since $g$ and all its dilates have zero trivial first-level étale Fourier coefficient, this residual norm comes from reciprocal noncentral modes. The proof supplies genuine unit pivots and a genuine orthogonal projection. An estimate eliminating the remaining modes or controlling a common horizontal residual is still required for the original central valuation.
