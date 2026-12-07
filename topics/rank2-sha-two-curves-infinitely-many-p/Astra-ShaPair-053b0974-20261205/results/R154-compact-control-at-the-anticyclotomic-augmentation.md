# R154. Compact control at the anticyclotomic augmentation

Castella, *Generalised Kato classes on CM elliptic curves of rank 2*, arXiv:2204.09608v3, Proposition 6.2.1 (printed pp. 22–23), calls both of its specialization maps isomorphisms. The proof diagrams on p. 23 establish the discrete map. The compact map needed in Theorem B is injective. Its cokernel can have positive rank. This distinction preserves the nonvanishing criterion of Theorem B and the comparisons of the original ordinary angular series. [Original version, pp. 22–26](https://arxiv.org/pdf/2204.09608v3#page=22)

## The injective specialization

Keep the split ordinary CM setting, the field \(K\), and the two labelled primes of the paper. Write \(\Lambda=\mathcal O[[S]]\), where \(S\) is its anticyclotomic augmentation parameter, \(\mathbb T=T_{\psi_E}\otimes\Psi_S^{c-1}\), and \(T=\mathbb T/S\mathbb T\). Write \(V=T[1/p]\). The compact condition \(\mathcal F=(0,\varnothing)\) is strict at the first prime over \(p\), unrestricted at the other, and unramified away from \(p\), as in §4.2. All control assertions in this note are made after inverting \(p\), so the propagated zero local condition agrees with literal vanishing. For the full rational two-torsion curves used here the residual local invariants also vanish at every sufficiently large good ordinary prime, giving the same injectivity integrally. Localization of \(\Lambda\) at \((S)\) gives a DVR \(R\) with residue field \(F=\operatorname{Frac}\mathcal O\).

The global coefficient sequence for multiplication by \(S\) gives
\[
 H^1(G_{K,\Sigma},\mathbb T)/S
 \ \lhook\joinrel\longrightarrow\ H^1(G_{K,\Sigma},T).
\]
To restrict this injection to the quotient of the Selmer group, check that \(\operatorname{Sel}_{\mathcal F}(\mathbb T)\) is \(S\)-saturated inside global \(H^1\). If \(Sz\) has zero localization at the strict prime \(w\), then the localization of \(z\) belongs to \(H^1(K_w,\mathbb T)[S]\), which is zero by the local coefficient sequence and \(H^0(K_w,T)=0\). The local CM character is nontrivial: its ordinary unramified constituent has a Frobenius eigenvalue of complex absolute value \(\sqrt p\) (or its inverse in the dual convention), and the ramified constituent is also nontrivial. At \(v\nmid p\) the anticyclotomic tower is unramified. On inertia the variable is therefore constant, and \(H^1(I_v,\mathbb T)=H^1(I_v,T)[[S]]\) with coefficientwise action. This follows by first using the finite free truncations in \(S\) and then their split inverse transitions on inertia. Multiplication by \(S\) is injective there. Thus vanishing of the inertia restriction of \(Sz\) implies the same for \(z\). The unrestricted place imposes no condition. We have proved the natural injection
\[
 r:\ \operatorname{Sel}_{0,\varnothing}(K,\mathbb T)/S
 \ \lhook\joinrel\longrightarrow\
 \operatorname{Sel}_{0,\varnothing}(K,T).
\]
At infinite level the compact group measures compatible norm classes. Its specialization can be a proper subspace of the finite compact Selmer group.

The obstruction has an exact cohomological description. Let \(C_{\mathcal F}(\mathbb T)\) be the mapping fibre of the global cochain complex plus the local-condition complexes mapping to the sum of the local cochain complexes. Use zero and full local complexes at the two \(p\)-adic places and the unramified complex \([\,\mathbb T^{I_v}\xrightarrow{\mathrm{Fr}_v-1}\mathbb T^{I_v}\,]\) away from \(p\). Derived reduction modulo \(S\) must compute \(C_{\mathcal F}(T)\) for this description of the *stated* local conditions. Here it does: the full coefficient complexes have the multiplication-by-\(S\) triangle, the zero complex specializes to zero, and \(\mathbb T^{I_v}/S=T^{I_v}\) because the tower is unramified there. The degree-zero local terms identify the first cohomology of the mapping fibre with the usual kernel definition at both levels: the unramified and full terms surject on the corresponding \(H^0\), and \(H^0(K_w,T)=0\) at the strict place, also at the big level. Thus after localization the multiplication triangle yields
\[
 0\longrightarrow H^1(C_{\mathcal F}(\mathbb T)_R)/S
 \longrightarrow H^1(C_{\mathcal F}(T))[1/p]
 \longrightarrow H^2(C_{\mathcal F}(\mathbb T)_R)[S]\longrightarrow0 .
\]
Surjectivity requires the last term to vanish. The discrete control map \(r^*\) of Proposition 6.2.1 has discrete coefficients and takes \(S\)-invariants upstairs. The two diagrams on printed p. 23 establish its isomorphism under their stated invariant-vanishing hypotheses. Its Pontryagin dual controls coinvariants of the **dual of the discrete group**, the module denoted \(X\) in (6.6).

## A rank-four check using rational coordinates

Let \(d=29274=2\cdot3\cdot7\cdot17\cdot41\) and \(E_d:y^2=x^3-d^2x\). The curve has CM by \(\mathbf Z[i]\) over \(K=\mathbf Q(i)\). The following four points are recorded by Rogers. The final two columns give their two-descent coordinates \((x,x-d)\) up to rational squares. [Rogers's points](https://math.mit.edu/~drew/crk4.html)

| \(x\) | \(y\) | first square class | second square class |
|---:|---:|---:|---:|
| \(-6027\) | \(-2223963\) | \(-123\) | \(-21\) |
| \(53958\) | \(10528848\) | \(102\) | \(51\) |
| \(85918\) | \(-23677192\) | \(238\) | \(1\) |
| \(-2975/256\) | \(408757265/4096\) | \(-119\) | \(-119\) |

Substitution verifies all four curve equations. The points \((0,0)\) and \((d,0)\) give \((-1,-d)\) and \((d,2)\) by the usual limiting two-descent rule at the roots. Put these two rows first, followed by the four displayed rows. In each of the two coordinates use the ordered square-class basis \((-1,2,3,7,17,41)\). The concatenated binary rows are
\[
100000111111,\quad 011111010000,\quad 101001101100,\quad
011010001010,\quad 010110000000,\quad 100110100110.
\]
For completeness, the displayed two-descent coordinates define a homomorphism to a group of exponent two. For a line meeting the cubic in three non-root points, evaluating the monic intersection polynomial at each cubic root shows that the product of the three corresponding differences is a square. This is exactly the group-law identity for each coordinate; tangent intersections count with multiplicity. At a root one replaces its zero difference by the product of the other two root differences, which follows by the same limiting identity. The homomorphism therefore kills twice every rational point. Injectivity of a descent map is not needed for this lower bound.

Elimination gives pivot columns \(1,2,3,4,5,11\) in one-based numbering. Since \(\dim_{\mathbf F_2}E_d(\mathbf Q)/2=\operatorname{rank}E_d(\mathbf Q)+2\), these points certify rank at least four. The twist has positive global sign because \(d\equiv2\bmod8\); for the root-number criterion see [Tian, *Congruent numbers with many prime factors*, introduction](https://pmc.ncbi.nlm.nih.gov/articles/PMC3535615/). Coates–Wiles gives \(L(E_d,1)=0\) from positive Mordell–Weil rank. Hence its central order is positive and even. Proposition 6.1.1 of Castella supplies auxiliary characters satisfying the companion-value hypotheses at good split study primes to which his setup applies.

For such \(p\), restriction to \(K\) followed by projection to either CM axis embeds the rational Mordell–Weil Kummer classes in the usual single-axis Selmer group: a rational class restricts to a conjugation-invariant pair, so vanishing of one component forces both to vanish, and restriction is injective since \(p\) is odd. The localized usual finite condition at the strict place has dimension at most one. Imposing zero there and then allowing arbitrary localization at the opposite place therefore leaves at least three independent classes in the finite reversed Selmer group. At infinite level the compact relaxed group is torsion-free of rank one by Agboola–Howard, Prop. 2.4.4; changing the CM label conjugates the assertion. The reversed compact group lies in it. Localizing at \((S)\), its quotient modulo \(S\) has dimension at most one. Thus the compact map \(r\) is genuinely not onto in this example. This argument needs only the explicit Mordell–Weil lower bound. [Agboola–Howard, §2.4](https://web.math.ucsb.edu/~agboola/papers/bisi_aif_2006.pdf#page=27)

## The nonvanishing equivalence only needs support

Here is the argument at the augmentation under the other inputs of Castella's proof of Theorem B. Write \(M\) for the reversed compact group over the anticyclotomic algebra, \(z\) for the projected big diagonal class, \(Z=M/\Lambda z\), and \(X\) for the dual of the opposite discrete group in (6.5)–(6.6). In that argument \(M_R\) is free of rank one and \(X_R\) has rank one. The companion factors have nonzero values at the augmentation by (1.5). The discrete control \(r^*\), followed by finite-level coefficient comparison and complex conjugation in (6.6), identifies \(\dim_F(X_R/SX_R)\) with the rank of the finite reversed compact Selmer group.

The characteristic-ideal comparison of Theorem 5.2.1 used on printed p. 25 gives
\[
 (X_R)_{\rm tors}=0\quad\Longleftrightarrow\quad Z_R=0.
\]
Explicitly, in the decomposition (1.2) the second summand depends on \(W_1\) alone, and its compact class line comes by extension of scalars from a one-variable torsion-free rank-one module. At the characteristic-zero augmentation this line is free. The other three torsion factors in the dual decomposition have characteristic series nonzero at the marked point by (1.5) and the Katz interpolation used in (6.7). After inverting \(p\), each such one-variable torsion module is zero near its augmentation if its characteristic series is a unit there; there is no remaining codimension-two module over this one-dimensional local ring. The completed scalar extension in the unused variable is flat and coefficientwise cohomology commutes with it, since the transition maps in that variable split. The surviving compact module is therefore a free line over the two-variable local ring. Localizing the characteristic-ideal equality there, the torsion characteristic ideal of the surviving dual is extended from \(W_1\), and equals the square of the coefficient ideal of the big class in that free line up to a unit. A unit specializes to a unit on \(W_2=0\) at the origin; a nonunit remains a nonunit there. This gives the claimed support equivalence. Equivalently, one may use only the vanishing and nonvanishing of the specialized characteristic generators in the argument for (6.7). An equality of characteristic ideals counts lengths over the DVR, and on its own does not identify the numbers of \(S\)-primary elementary divisors. For instance \(R/(S^2)\) and two copies of \(R/(S)\) have equal length and different dimensions modulo \(S\).

Since \(M_R\) is a free line, \(Z_R=0\) exactly when \(z\) has nonzero image in \(M_R/SM_R\). Its image under the compact **injection** is the finite class \(\kappa_p\) of Definition 6.1.2. A rank-one module over a DVR has one-dimensional reduction exactly when its torsion is zero. We obtain
\[
 \dim_F\operatorname{Sel}_{0,\varnothing}(K,V)=1
 \quad\Longleftrightarrow\quad \kappa_p\ne0 .
\]
This is (6.8), which with Lemma 6.2.2 supplies Theorem B. The specialization used here carries the actual class and does not require every finite compact Selmer class to lift. The original angular projections in R150 and R152 and the augmentation-local comparison with the norm-compatible Robert class only use the indicated injection or direct specialization of their own classes. This correction adds no prime to the nonvanishing results for the original curves.

## Exact arithmetic verification and scope

The accompanying `scripts/r154-compact-control-rank4-check.py` uses only exact rational arithmetic. The root independently verified four curve equations, all eight square-class ratios and the six-row rank with pivots 1,2,3,4,5,11. Global review independently performed the same computations and checked the original PDF pages, including the local condition labels. The source of the four points is credited above; the lower-bound certificate does not rely on the table's asserted rank. The root directly read the original compact/discrete diagrams and (6.6)–(6.8), and the published Agboola–Howard rank-one assertion. This note corrects the overstrong compact-surjectivity statement, retains the nonvanishing equivalence, and does not itself prove a new successful prime for E137 or E219.
