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

## Finite layers and local hypotheses in (3)

Take $F=K$. Perrin-Riou, Chapter II, §1.1, pp. 22–24, assumes an odd split prime and good reduction at the two places above it. Here $j(E)=0$, all endomorphisms by $\mathcal O_K$ are defined over $K$, and all bad rational primes divide $2\cdot3\cdot17$. Since $17$ is inert, every prime in (1) satisfies the reduction assumption. For every $n$, $E[p^n]$ is free of rank one over $\mathcal O_K/p^n$. Its Galois image over $K$ lies in the abelian group $(\mathcal O_K/p^n)^\times$. In particular every finite intermediate field of the division tower, including those formed after adjoining $E[p]$, is abelian over $K$. The initial group $\Delta$ has order dividing $(p-1)^2$. Its character projections are integral. Chapter V, opening paragraph, p. 96, explicitly gives the abelianity of $F(E[p])/K$ as a sufficient condition for the $\mathfrak p$- and $\mathfrak p^*$-adic Leopoldt hypotheses at every finite layer used in that chapter.

Here is a proof of the relevant single-prime assertion. Let $L/K$ be one of those finite layers, $G=\operatorname{Gal}(L/K)$, and $U=\mathcal O_L^\times/\mu(L)$. The complex places of $L$ form a regular $G$-set since $K$ has exactly one complex place. By Dirichlet's unit theorem the character of $U\otimes\overline{\mathbf Q}$ is the regular character minus the trivial character. Since $G$ is abelian, each nontrivial character occurs with multiplicity one. Choose an embedding $\iota:L\to\overline{\mathbf Q}_p$ over $\mathfrak p$. The localization followed by logarithms at all places over $\mathfrak p$, with all the $K_\mathfrak p$-embeddings of each completion, has the coordinates $u\mapsto\log_p\iota(\sigma u)$ for $\sigma\in G$. After extension of scalars to $\overline{\mathbf Q}_p$ its kernel is $G$-stable. A nonzero kernel would contain a whole character line. Every such line is defined over $\overline{\mathbf Q}$ under the chosen $p$-adic embedding, so it contains a nonzero vector $\sum_i b_i u_i$ with algebraic coefficients in a basis of global units modulo torsion. The logarithms $\log_p\iota(u_i)$ are linearly independent over $\mathbf Q$ because every local unit of zero logarithm is a root of unity. Brumer's theorem makes these logarithms linearly independent over the embedded $\overline{\mathbf Q}$, contradicting the vanishing of the coordinate at $\sigma=1$. The same argument with the conjugate embedding proves the $\mathfrak p^*$-adic assertion. Thus each defect is zero at every finite layer, which also gives the boundedness condition in Chapter II, §2.2, p. 44. [Brumer, *On the units of algebraic number fields*](https://doi.org/10.1112/S0025579300003703) and [Perrin-Riou, Chapters II and V](https://www.numdam.org/issue/MSMF_1984_2_17__1_0.pdf)

In V.17 and V, §5, (18), $i_{\mathfrak p}$ denotes the embedding $K_{\mathfrak p}\simeq\mathbf Q_p$ applied to the Euler product. For $F=K$, the two factors inside it are $1-\psi(\mathfrak p)/p$ and $1-\overline{\psi(\mathfrak p^*)}/p$. Each is nonzero since the complex absolute value of either numerator is $\sqrt p$. Their $p$-adic valuations do not change the order in $s$. The factors at bad reduction introduce no exceptional prime in (1). In fact $j=0$ gives potentially good reduction, whose geometric component group at a bad place has order at most four by the Kodaira–Néron classification. Agboola–Howard, pp. 1001–1002, assume $h_K=1$, full CM and a good ordinary prime $p>3$. Their Lemma 1.1.2 gives local division degree $p-1$ at the matching prime. In the normalization (4), $48940416=2^7 3^3 7^2 17^2$, $s_K$ and the ordinary period are units at the primes in (1), and the group-like power has constant term one. The ray degree $288$ and the smoothing factor $-30$ are units there as well. All primes in (1) are consequently covered by the same comparison. [Agboola–Howard, §0 and Lemma 1.1.2](https://doi.org/10.5802/aif.2206)
