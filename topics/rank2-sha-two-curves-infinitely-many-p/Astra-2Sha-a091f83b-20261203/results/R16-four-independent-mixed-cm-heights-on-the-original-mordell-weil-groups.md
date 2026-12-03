# R16：两条原 Mordell–Weil 群上的四个独立混合 CM 高度

**已证明（中间结论）。** 2026-12-03。结论为指定高度的代数系数线性独立；不主张通常 Selmer 维数上界。

Put $a=137,\ b=219,\ E=E_a:y^2=x^3-a^2x,\ L=\mathbf Q(\sqrt{ab}),\ K=\mathbf Q(i),\ N=KL,\ k'=\mathbf Q(\sqrt{-ab})$. Let $c$ conjugate $i$ and fix $L$; let $s$ fix $i$ and conjugate $L$. Write $\xi:\operatorname{Gal}(N/\mathbf Q)\to\{\pm1\}$ for the character with $\xi(c)=\xi(s)=-1$, whose fixed field is $k'$. Fix independent $P_1,P_2\in E_a(\mathbf Q)$ and independent $\widetilde Q_1,\widetilde Q_2\in E_b(\mathbf Q)$. Identify the latter points with $Q_1,Q_2\in E(L)$ using
$
 (x,y)\longmapsto(\gamma^2x,\gamma^3y),\qquad\gamma=\sqrt{a/b}\in L .
$
Thus $sQ_k=-Q_k,\ cQ_k=Q_k$; $[i]Q_k\in E(k')$. The two pairs can be taken from the [$137$ certificate](../../../rank2-sha-infinitely-many-p/results/R1082-exact-rational-rank-and-the-entire-two-primary-sha-of-the-original-curve.md) and the [$219$ certificate](../../../rank2-sha-infinitely-many-p/results/R1082-two-independent-points-on-E219-and-its-fixed-rank-one-companion.md).

**Theorem.** For every sufficiently large rational prime $p$ splitting completely in $N$, choose $\iota:\overline{\mathbf Q}\hookrightarrow\mathbf C_p$. On $N$, let $\lambda$ be the global $p$-adic idèle class character with ramified logarithmic slopes $\xi(g)$ at the places given by $\iota\circ g$, as normalized below. Use the ordinary unit-root complement at every $v\mid p$, and let $h_\lambda$ be the resulting Coleman–Gross height. The four numbers
$
             h_\lambda([i]P_j,Q_k),\qquad 1\le j,k\le2 ,
$
are linearly independent over $\iota(\overline{\mathbf Q})$. Each is also $-h_\lambda(P_j,[i]Q_k)$. In particular the two original curves have nonzero mixed height on every pair of nonzero rational Mordell–Weil directions, on this fixed density-$1/4$ set of rational primes after finite exclusions. This assertion concerns the stated Dirichlet-character direction of the height over $N$.

The proof uses the local, individually symmetric Coleman–Gross pairing to eliminate a product of logarithms in a single completion. This local identity is needed here because the real quadratic sign of $P_j Q_k$ cannot be isolated by a global additive character on the real quadratic field. The related one-curve argument and its comparisons are in [R37, §§2–6](../../../rank2-sha-infinitely-many-p/results/R37-cm-period-reciprocity-nonvanishing.md).

## The global character and its algebraic finite-place terms

For $\alpha\in N^\times$, set
$
 \Lambda_{\iota,p}(\alpha)=\sum_{g\in\operatorname{Gal}(N/\mathbf Q)}
                \xi(g)\log_p(\iota g\alpha),\qquad \log_p(p)=0.
$
It vanishes on units: $u/cu$ is a root of unity for every unit in a CM field, and pairing the $g,cg$ terms gives zero. Let $h$ be the class number of $N$; for each prime $\mathfrak q$ choose $(\alpha_{\mathfrak q})=\mathfrak q^h$. At every finite place $\mathfrak q$ take the unramified term
$
       x\longmapsto -h^{-1}\operatorname{ord}_{\mathfrak q}(x)
                                  \Lambda_{\iota,p}(\alpha_{\mathfrak q}).
$
At the places over $p$ add the standard local logarithm with coefficient $\xi(g)$ under the indicated completion. The resulting sum vanishes on $N^\times$, by applying $\Lambda_{\iota,p}$ to the factorization of the principal ideal $(x)^h$; changing the chosen generators multiplies them by units. This constructs $\lambda$. Conjugation acts on it by $\xi$. Equivalently its ramified slopes are those of the norm pullback of the anticyclotomic direction on $k'$; unramified global additive characters vanish by finiteness of the ideal class group.

For any of the finitely many disjoint pairs of fixed degree-zero divisors used below, the contribution to the global height from the unramified terms is the logarithm of a fixed algebraic number, for every sufficiently large $p$. Indeed the local coefficients are rational intersection numbers on proper regular models, including the usual vertical correction. Only finitely many places have a nonzero such intersection. Outside a fixed finite set, at every $v\mid p$ there is good reduction, the indicated supports remain disjoint, and the unramified part of the height at $v$ vanishes (there is one component in the special fiber). At each remaining fixed $\mathfrak q$ the term is a fixed rational multiple of $-h^{-1}\sum_g\xi(g)\log_p(\iota g\alpha_{\mathfrak q})$. Taking a fixed algebraic root clears all rational denominators in the resulting product. Different roots only change torsion. This rationale applies to the sums of unramified terms of the **global** $\lambda$-height; the local identity below uses $\log_p(p)=0$ alone.

## Divisors and local reciprocity

The four $P_1,P_2,Q_1,Q_2$ are independent over $\operatorname{End}^0(E)=\mathbf Q(i)$. Apply $s$ to separate the two original rational eigenspaces and then $c$ to separate the real and imaginary parts of their coefficients. This proves the assertion from the two given rational independences. Their eight multiples with coefficients $1,i$ are therefore independent over $\mathbf Z$.

For any of these eight non-torsion points $U$, set
$
 A_U=(U)-(-U),\qquad
 \eta_U=\frac{2y(U)}{x-x(U)}\,\omega,\qquad \omega=dx/(2y).
$
The residues of $\eta_U$ are $A_U$. It is regular away from the two indicated points. One has $\eta_{-U}=-\eta_U$ and $[i]^*\eta_{[i]U}=\eta_U$. Let $R\in E(\mathbf Q)$ be a fixed auxiliary point and define $B_U=\tau_R A_U$ for $U=P_1,P_2,Q_1,Q_2$. Choose $R$ outside the finitely many differences which would put an endpoint of a $B_U$ in an $A_V$. The four $B_U$ are pairwise disjoint because their original endpoint pairs are. Such an $R$ exists in the infinite cyclic group generated by $P_1$. The divisor classes of $A_U$ and $B_U$ are both $2U$. Fix a rational function $f_U$ over $\overline{\mathbf Q}$ with $\operatorname{div}(f_U)=A_U-B_U$; the evaluations below have degree zero and do not depend on the scalar used to specify it.

In the distinguished completion let $I_{U,V}=\int_{B_V}\eta_U$ and $\ell_V=\int_{B_V}\omega=\log_E(2V)$. The unit-root complement is the $-i$ eigenspace $\langle x\omega\rangle$ of $[i]^*$: it is the Frobenius-stable non-Hodge line of this ordinary CM curve and the other eigenspace is $\langle\omega\rangle$. Let $a_U$ be the $\omega$-coordinate of $\Psi(\eta_U)$ relative to this complement. Functoriality and $[i]^*\omega=i\omega$ give $a_{[i]U}=-i a_U$. The local height for the logarithm $\log_p$ is
$
             h_v(A_U,B_V)=I_{U,V}-a_U\ell_V .
$
The local pairing is symmetric since this one-dimensional complement is isotropic. Moreover $h_v(\operatorname{div}(f),B)=\log_p(f(B))$ on disjoint supports. Applying these statements to $B_P,B_Q$ for $P=P_j,\ Q=Q_k$, we obtain
$
 h_v(A_P,B_Q)-h_v(A_Q,B_P)
   =\log_p f_P(B_Q)-\log_p f_Q(B_P).
$
In fact the difference through $h_v(B_P,B_Q)=h_v(B_Q,B_P)$ gives the two terms separately, with the displayed signs. Thus
$
 a_P\ell_Q-a_Q\ell_P=I_{P,Q}-I_{Q,P}
                   -\log_p f_P(B_Q)+\log_p f_Q(B_P).                     \tag{1}
$
All logarithms of algebraic arguments in formulas are evaluated through $\iota$. Formula (1) uses symmetry at one specified place, including the principal-divisor corrections created by the moving of the columns. [Coleman–Gross, especially Proposition 5.2](https://doi.org/10.2969/aspm/01710073) [Besser, §2](https://arxiv.org/pdf/math/0209006). The symmetry and principal-divisor formulas are also explicitly recalled in [Bianchi–Kaya–Müller, §2, p. 4](https://antsmath.org/ANTSXVI/papers/BianchiKayaMuller.pdf); the one-dimensional complement here is automatically isotropic.

## The actual mixed height

The divisor $B_Q$ has the $s$-sign of $Q$ as an exact divisor, because $R$ is rational. Likewise $A_{[i]P}$ has the $c$-sign of $[i]P$. The same assertions hold for the corresponding differentials. Thus after transport to the distinguished completion, the local height of $(A_{[i]P},B_Q)$ for the plain logarithm at the $g$-place is $\xi(g)$ times its value there for $g=1$. The slopes $\xi(g)$ of $\lambda$ give four identical contributions. The same calculation holds for $(A_{[i]Q},B_P)$. The standard log branch is preserved under the identifications of all four completions with $\mathbf Q_p$. At a sufficiently large study prime one may also verify branch independence on these particular integrals using the generalized Jacobian below: the finitely many column points belong to its integral compact subgroup, on which all branches of the toric logarithm agree. The elliptic and additive logarithms which give the normalization are already branch-independent. Accordingly, with fixed algebraic numbers $u_{PQ}$ and $u'_{PQ}$ accounting for the unramified contributions,
$
\begin{split}
 H_{PQ}:=h_\lambda([i](2P),2Q)
     &=4(I_{[i]P,Q}+i a_P\ell_Q)+\log_p(u_{PQ}),\\
 h_\lambda([i](2Q),2P)
     &=4(I_{[i]Q,P}+i a_Q\ell_P)+\log_p(u'_{PQ}).
\end{split}                                                               \tag{2}
$
The global height is symmetric. The automorphism $[i]$ preserves it when applied to both variables: at $p$ it preserves the chosen complement and pullback of the normalized third-kind form, and at the remaining places it preserves the local intersection pairing. Since $[i]^2=[-1]$, the second line of (2) equals $-H_{PQ}$. Subtracting, and substituting (1), gives
$
\begin{split}
  2H_{PQ}={}&4\big(I_{[i]P,Q}-I_{[i]Q,P}
                          +iI_{P,Q}-iI_{Q,P}\big)\\
        &+\log_p(u_{PQ}/u'_{PQ})
                   +4i\log_p\big(f_Q(B_P)/f_P(B_Q)\big).
\end{split}                                                               \tag{3}
$
The sign, factor of four, and the algebraic-log terms in this formula are relevant. The global symmetry alone would not eliminate the product in (2).

## A single semiabelian group and four fixed algebraic columns

Let $\mathfrak m$ be the reduced union of the endpoints of all eight $A_U$. In the generalized Jacobian $J_{\mathfrak m}$, push out the torus by the map with pullback on character lattices $e_U\mapsto A_U$. The $A_U$ generate a primitive sublattice (their endpoint pairs are disjoint), and this gives a quotient semiabelian variety
$
            1\longrightarrow\mathbf G_m^8\longrightarrow G
                 \longrightarrow E\longrightarrow0 .
$
Its eight extension classes in $E^\vee\cong E$ are the $2U$, up to one simultaneous sign dictated by the Jacobian convention. They are $\mathbf Z$-independent, so $\operatorname{Hom}(G,\mathbf G_m)=0$: a torus character extends exactly when its pushout extension splits. In particular $G^4$ has no nontrivial torus quotient.

Each $\eta_U$ defines an invariant differential $\theta_U$ on $G$. On $J_{\mathfrak m}$ the invariant form with pullback $\eta_U$ has torus restriction given by its residues $A_U$, and therefore descends to this quotient. Choose the compatible orientation of its coordinates so the restrictions of the $\theta_U$'s are the corresponding $d\log$'s. Let $b_V\in G(\overline{\mathbf Q})$ be the image of $[B_V]_{\mathfrak m}$. The Abelian-integration comparison yields
$
           I_{U,V}=\theta_U(\log_G b_V),\qquad b_V\longmapsto 2V .
$
Here the standard branch of the logarithm on the torus is used. The comparison follows by pulling back the invariant form through the generalized Abel map and integrating the degree-zero divisor. [Besser, Proposition 2.3/Corollary 2.4](https://arxiv.org/pdf/math/0209006) [Zarhin, §3](https://arxiv.org/pdf/alg-geom/9603006)

For each column $Q_k$, multiply $b_{Q_k}$ by a fixed algebraic torus point with $[i]P_j$-coordinate $(u_{P_jQ_k}/u'_{P_jQ_k})^{1/4}$ and $P_j$-coordinate $f_{Q_k}(B_{P_j})/f_{P_j}(B_{Q_k})$, for $j=1,2$; set its other coordinates equal to one. Denote the resulting four columns (the $P_j$-columns being unmodified) by $b'_V$, and write $z_V=\log_G b'_V$. This absorbs the two algebraic logarithms from (3) in different coordinates, preserving the algebraic multiplier $i$. All four points can be fixed independently of the study prime, after the finite geometric exclusions above. They lie in the finite local points of the analytic subgroup theorem for all sufficiently large $p$: take a semiabelian model over a localization of the ring of integers of a common definition field, spreading out the extension and these finitely many points. Its local integral points form a compact group. Equivalently one may make the torus-valuation adjustment choosing $\log_p(p)=0$ as in R37 §3.1.

We have thus obtained for all four pairs the actual linear forms
$
 2H_{P_jQ_k}
  =4\{\theta_{[i]P_j}(z_{Q_k})-\theta_{[i]Q_k}(z_{P_j})
                  +i\theta_{P_j}(z_{Q_k})-i\theta_{Q_k}(z_{P_j})\}.       \tag{4}
$
Their coefficients are algebraic and the four linear forms are independent: the $[i]P_j$-torus coordinate of column $Q_k$ appears only in the form for $(j,k)$.

The tuple $(b'_{P_1},b'_{P_2},b'_{Q_1},b'_{Q_2})$ generates $G^4$ as an algebraic group. The identity component of its algebraic subgroup closure maps onto $E^4$, because a proper abelian subvariety there would give a nonzero $\operatorname{End}^0(E)$-relation among $2P_1,2P_2,2Q_1,2Q_2$ up to torsion. The quotient by this component is consequently a quotient of the torus kernel, hence is a torus; the vanishing of torus characters proved above makes it trivial. By the $p$-adic analytic subgroup theorem the logarithm of the tuple can lie in no proper $\overline{\mathbf Q}$-defined Lie hyperplane. Indeed its logarithm is nonzero (its projections are non-torsion algebraic elliptic points); a containing hyperplane would supply a proper algebraic subgroup containing the tuple, contrary to the algebraic closure. Combining this with the independence of the forms (4) proves the theorem. Bilinearity gives $H_{P_jQ_k}=4h_\lambda([i]P_j,Q_k)$. [Fuchs–Pham, Theorem 2.2](https://doi.org/10.1134/S2070046615020065), equivalently the authors' published [Theorem 1.1 in Glasnik Matematicki 51 (2016), pp. 336–337](https://web.math.pmf.unizg.hr/glasnik/51.2/51%282%29-04.pdf). That version explicitly supplies a subgroup containing the given algebraic point.

The four nonzero heights are periods of a common fixed algebraic object for every indicated study prime. Linear independence of four numbers over $\overline{\mathbf Q}$ by itself gives no conclusion on the quadratic relation $h_{11}h_{22}-h_{12}h_{21}$. The argument computes pairings on the known Mordell–Weil classes; it does not bound the dimension of their full usual Selmer groups.
