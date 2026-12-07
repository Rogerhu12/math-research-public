# A converse for the original anticyclotomic sigma derivative on $y^2=x^3+17$

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+17$, $P=(-2,3)$ and $Q=(-1,4)$. Use the original six-sigma series $S(z)=\sum_m s_mz^m$, the ordinary Mellin transform $G_p$ and the anticyclotomic Katz branch $\mathcal K_p$ of [R295](../results/R295-jzero-original-ordinary-central-square-and-full-selmer-bridge.md). For every $p>7$ with $p\equiv1\pmod 3$,
$$
 G'_p(0)\ne0
 \quad\Longleftrightarrow\quad
 \#\Sha(E/\mathbf Q)[p^\infty]<\infty.
 \tag{1}
$$
The implication from left to right is R295. The inverse uses the [nonvanishing of a marked anticyclotomic height](2026-12-07-the-eisenstein-mixed-height-on-the-two-marked-rational-points.md) and the algebraic leading term theorem of Perrin-Riou.

## The height entering the leading term

Fix a prime under consideration and write $p=\mathfrak p\mathfrak p^*$. The multiplication by $\delta=\sqrt{-3}$ identifies the $+$ and $-$ eigenspaces of complex conjugation on $E(K)\otimes\mathbf Q$. Its square is $-3$. The $+$ eigenspace is $E(\mathbf Q)\otimes\mathbf Q$, with basis $P,Q$ by [R294](../results/R294-jzero-exact-rank-two-by-rational-three-isogeny.md). In particular $\operatorname{rank}_{\mathcal O_K}E(K)=2$. The $-3$-quadratic twist of $E$ is $y^2=x^3-27\cdot17$ and is rationally $3$-isogenous to $E$. Thus finiteness of $\Sha(E/\mathbf Q)[p^\infty]$ implies finiteness of $\Sha(E/K)[p^\infty]$, by restriction and corestriction and the two eigenspaces for a quadratic extension. We use this implication only under the right side of (1).

Let $H=h^-$ be the anticyclotomic ordinary $p$-adic height of the linked note. Complex conjugation sends the idèle character of $H$ to its negative, and $H$ is symmetric and satisfies $H(\delta X,Y)=-H(X,\delta Y)$. Consequently $H(P_i,P_j)=H(\delta P_i,\delta P_j)=0$, where $(P_1,P_2)=(P,Q)$, and $H(\delta P_i,P_j)$ is alternating. Put $j_p=H(\delta P,Q)$. The linked theorem gives $j_p\ne0$.

For $d=\iota_{\mathfrak p}(\delta)$ put $t=(1+\delta/d)/2$ and $t^*=(1-\delta/d)/2$ on $E(K)\otimes\mathbf Q_p$. Under our finiteness assumption the rational compact $\mathfrak p$- and $\mathfrak p^*$-Selmer groups are exactly $t\langle P,Q\rangle$ and $t^*\langle P,Q\rangle$, by the Kummer sequences. In these bases the matrix of $H$ between the two Selmer groups is
$$
 \big(H(tP_i,t^*P_j)\big)_{ij}
  =\frac{1}{2d}\begin{pmatrix}0&j_p\\-j_p&0\end{pmatrix}.
 \tag{2}
$$
Indeed the same-parity terms vanish and the two remaining summands in the expansion give $H(\delta P_i,P_j)/(2d)$. Thus the determinant is $j_p^2/(4d^2)\ne0$.

## The original Selmer characteristic series

Write $F_\infty/K$ for the $\mathbf Z_p^2$-extension and $D_\infty/K$ for its anticyclotomic quotient. Let $H_{\mathfrak p}$ be the characteristic series for the dual usual one-CM-component Selmer module over $F_\infty$. In the notation of Perrin-Riou, Chapter V, §3.1, this is the series for the Selmer module $Y$, with the CM twist already included. The character of the anticyclotomic line can be taken to be $\rho=\kappa/\kappa^*$, where $\kappa,\kappa^*$ are the pro-$p$ parts of the two CM characters. It is nontrivial, and its logarithm is a nonzero multiple of the anticyclotomic idèle character defining $H$. Perrin-Riou, Chapter III, §1.3, p. 59, gives the local character for $\log\kappa$: at $v\ne\mathfrak p$ it is $v(x)\log_p\iota_{\mathfrak p}(\alpha_v)$ for an ideal generator $(\alpha_v)=v$, and at $v=\mathfrak p$ one also subtracts $\log_p\iota_{\mathfrak p}(x)$. This is the negative of the single-$\mathfrak p$ character of the mixed-height note, including its unramified term at $\mathfrak p^*$. The formula for $\kappa^*$ is its conjugate. Thus the difference gives exactly the anticyclotomic direction, up to sign and scaling the coordinate. The ordinary splitting is the unit-root splitting at both primes over $p$. Perrin-Riou's Chapter III height for that idèle character is the canonical ordinary sigma height. Its Coleman–Gross expression is the unit-root height used in (2), up to simultaneous scaling from the character and height normalizations. The local terms at all places enter both heights. [Perrin-Riou, Chapters II–III and V](https://www.numdam.org/issue/MSMF_1984_2_17__1_0.pdf) and [Balakrishnan–Besser, §§3–4](https://doi.org/10.1515/crelle-2012-0095)

Perrin-Riou, Chapter V, Theorem 8(2) and §5, formula (18), identify the order of $H_{\mathfrak p}(\rho^s)$ at $s=0$. It is exactly $n+r$ when the corresponding height on the two compact Selmer groups is nondegenerate, where $n=\operatorname{rank}_{\mathcal O_K}E(K)$ and $r=\operatorname{rank}_{\mathbf Z_p}T_{\mathfrak p}\Sha(E/K)$. Formula (18) uses the height extended from the Chapter III analytic height, as explicitly stated in the opening of §5. The same conclusion follows by restricting the two-variable homogeneous term of Theorem 17 to $(s,-s)$, as on pp. 118–120. The class number of $K$ is one, $E$ has CM by its full ring of integers, and $p$ is split of good reduction. The abelian torsion fields and the finite layers needed in the Leopoldt hypothesis of Chapter II, §2.2 are abelian over $K$, the case proved there using Brumer's theorem. The local Euler factors in (18) are nonzero since Frobenius at either prime has complex absolute value $\sqrt p$. Under our finiteness assumption $r=0$; (2) therefore gives
$$
 \operatorname{ord}_{s=0}H_{\mathfrak p}(\rho^s)=2 .
 \tag{3}
$$
The opposite CM component gives the same order by transposition and inversion, also by Chapter V, Theorem 6.

Rubin's two-variable main conjecture identifies the principal characteristic ideal of this usual Selmer module with the Katz measure for the corresponding CM branch. Agboola–Howard make both this twist and its restriction to $D_\infty$ explicit on pp. 1002–1003: their $\mu_{\mathfrak p^*}(F_\infty,\psi_{\mathfrak p^*})$ generates the usual $\mathfrak p^*$-Selmer characteristic ideal, and the coefficient of degree zero in the cyclotomic variable is the anticyclotomic branch. For the root number $+1$ of R295 this branch also generates the anticyclotomic usual Selmer characteristic ideal, as in their Theorem 2.4.17(1). Thus (3) computes the central order of the same anticyclotomic characteristic ideal that occurs in R295, §5.2. Evaluating a two-variable Iwasawa unit on this line gives a unit at its origin. Passing from $s$ to an Iwasawa parameter with nonzero linear term, or inverting the anticyclotomic character, preserves order. [Agboola–Howard, Introduction and Theorem 2.4.17](https://doi.org/10.5802/aif.2206)

For clarity, R295, §§1 and 4, uses the twist by $\psi_{\mathfrak p}$ followed by the weight character $\langle\psi_{\mathfrak p}/\bar\psi_{\mathfrak p}\rangle$. Its exact square identity, with $s_K=(1-\zeta_3)^{-1}$ and $a_{34,p}=\log_p\langle34\rangle/\log_p(1+p)$, is
$
 \mathcal K_p(T)=\frac{48940416}{s_K}\Omega_p
              (1+T)^{-a_{34,p}}G_p(T)^2.
 \tag{4}
$
Its factor outside the square is nonzero at $T=0$. The finite ray degree is $288$ and the auxiliary ideal $(5)$ has central factor $-30$, both prime to each $p$ in the stated range. Thus (3) and (4) imply $\operatorname{ord}_0G_p=1$. This proves the new implication in (1). By R295, formula (7), for $m_n=(p-1)p^n$ this gives the entirely rational criterion
$
 \#\Sha(E/\mathbf Q)[p^\infty]<\infty
 \quad\Longleftrightarrow\quad
 \exists n\ge0:\ v_p(m_n!\,s_{m_n})<2n+2 .
$

On the admissible set for the [fixed clean auxiliary pair](2026-12-07-a-fixed-auxiliary-cm-pair-on-the-six-sigma-ray.md), the established application of Castella's Theorem B therefore gives
$$
 G'_p(0)\ne0\quad\Longleftrightarrow\quad
 \kappa_{\xi,p}\ne0\quad\Longleftrightarrow\quad
 h^-([\delta]P,\kappa_{\xi,p})\ne0 .
$$
The comparison identifies the primes where the three expressions are nonzero. It gives no proportionality constant between their normalizations. The required horizontal statement is the infinitude of distinct primes in such a set of nonvanishing, or in the full range of (1).
