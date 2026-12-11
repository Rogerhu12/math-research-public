# A lower-level multiplicative subspace and the external rank cost at every higher level

Assume the noncyclic second local projective field with $p$ sufficiently large. Use the indicated simple sibling types, with total weight $w_N$, and the fundamental localization of [the global second-level theorem](R2119-global-selmer-classes-and-a-weighted-rank-bound-at-the-bad-second-level.md). Any admissible auxiliary prime is allowed by [the away-from-$p$ theorem](R2119-all-auxiliary-primes-and-depths-for-additive-differences-over-an-initial-line.md). Write $S_i$ for the saturated marking lattice through distance $i$ and $\bar S_i$ for its reduction. Throughout this proof cohomology, Mordell–Weil lattices and Tate–Shafarevich groups refer to the indicated localization and sibling types, as in the second-level theorem.

Let $m\ge3$, $a=p^{m-2}$, $s=pa$, $n=p+1$, $d=n-j$, and
$$
       G=\operatorname{Gal}(H_m/H_{m-1}),\qquad
       D_m=\ker\big(\mathrm{Sha}(H_m,J_r)[p]\longrightarrow\mathrm{Sha}(H_{m+1},J_r)[p]\big).
$$
Let $\mathcal A_m$ be the completed free Mordell–Weil lattice over $H_m$ and put
$$
                      Q_m=\mathcal A_m/S_{m-1},\qquad
                      R_m=\operatorname{rank}Q_m-\operatorname{rank}Q_m^G .
$$
Use $F_{C,m},k_C,I_C,S_C$ for the finite space, exponent and two support sets in [the additive tower](R2119-exact-additive-descent-throughout-the-noncyclic-higher-tower.md) at $m$. Use $F_{\mu,m-1},k_\mu,I_\mu,S_\mu$ for those of [the multiplicative tower](R2119-exact-multiplicative-descent-throughout-the-noncyclic-tower.md) at $m-1$.

**Theorem.** There is a canonical inclusion
$$
      U_m=F_{\mu,m-1}/\mu\bar S_{m-2}
           \ \longrightarrow\ V_m=(F_{C,m}+\bar S_{m-1})/\bar S_{m-1}.      \tag{1}
$$
The target consists of actual full Selmer classes over $H_m$ modulo old Kummer classes. The image in (1) consists exactly of those classes with an invariant representative in $B_m+\bar S_{m-1}$ whose multiplicative descent at $H_{m-1}$ is finite at $p$. In particular every multiplicative class on the left has a full lift over $H_{m-1}$ that becomes Selmer over $H_m$. This last assertion does not impose the full Selmer condition before restriction.

Write $D_m^{\rm low}$ for the image of $U_m$ in $D_m$. Then
$$
 \boxed{\quad
    \frac{R_m}{p-1}+\dim_{\mathbf F_p}(D_m/D_m^{\rm low})
                  \ \ge\ c_m w_N,\qquad
    c_m=n(k_\mu-k_C)+|I_C|+|S_C|-|I_\mu|-|S_\mu| .
       \quad}                                                              \tag{2}
$$
Uniformly in $m$ one has $c_m=(j+O(1))a$. Thus the inequality forces a cost at every higher level, even after removing the indicated lower multiplicative subspace from the Tate–Shafarevich contribution.

## 1. The invariant reduction of the old lattice

We have
$$
                    \bar S_{m-1}^{G}=\bar S_{m-2}+B_{m-1}.                 \tag{3}
$$
We give the integral argument per sibling multiplicity. Write $\mathcal L$ for the undivided sphere lattice at distance $m-1$ and $S=S_{m-1}$. By [the simultaneous elementary divisors](R2119-all-elementary-divisors-of-the-simultaneous-actual-marking-lattice.md) and [maximal fixed-distance rank](R2119-maximal-fixed-distance-rank-for-arbitrary-exceptional-pairs-and-failure-of-joint-saturation.md), $\mathcal L$ is saturated in $S$ and consists of $na$ cyclotomic lattices for the terminal translations. Each of these factors through a cyclic quotient of $G$ of order $p$ on which $\sigma=\tau^a$ acts by a generator. The quotient $S/\mathcal L$ is free and trivial under $G$ by rational decomposition. Moreover $S^G=S_{m-2}$ by saturation of the earlier levels. Here $G$ is the full last principal layer by the local hypothesis.

The first cohomology of $\mathcal L$ is elementary abelian of dimension $na$. Its restriction to $\langle\sigma\rangle$ is an isomorphism, by inflation on each summand and torsion freeness. The connecting image of $S/\mathcal L$ has order
$$
                  [S:S_{m-2}+\mathcal L]=p^{(p-1)a-1}
$$
by §1 of [the good multiplicative calculation](R2119-exact-local-multiplicative-descent-at-every-good-exceptional-level.md), whose index argument uses only the common elliptic element. As $H^1(G,S/\mathcal L)=0$, this proves
$$
         \dim_{\mathbf F_p}H^1(G,S)=2a+1,\qquad
             H^1(G,S)\hookrightarrow H^1(\langle\sigma\rangle,S).
$$
The injection follows also directly by comparing the connecting images from the same trivial quotient. The coefficient sequence identifies the quotient of $\bar S^G$ by $\bar S_{m-2}$ with this first cohomology. The subspace $B_{m-1}$ already supplies this dimension since it is invariant and its intersection with $\bar S_{m-2}$ has dimension $(p-1)a-1$ in its dimension $na$, by the same index calculation. This proves (3).

## 2. The inclusion and its image

We use [the high additive test](R2119-the-high-additive-selmer-test-and-restriction-from-one-level-lower.md), §5. Set $\Delta=\sigma-1$ on $B_m$. By that calculation
$$
       \Delta^2 B_m=\Delta\overline{\mathcal L}\subset\bar S_{m-1}.
                                                                            \tag{4}
$$
In particular $G$ acts trivially on $V_m$ since the finite additive classes belong to $\Delta B_m$ and every terminal element acts on each initial subtree by a power of $\sigma$. The additive theorem and the away-from-$p$ theorem give the full Selmer condition on these classes. Their Weil–Châtelet images lie in $D_m$ by actual evaluation of the derivatives over $H_{m+1}$. All these comparisons are made inside full residual cohomology, where restriction is injective on the indicated sibling types by the elementary-divisor theorem and the trivial auxiliary action on the inflation kernel.

An invariant representative in $B_m+\bar S_{m-1}$ projects to a multiplicative class fixed at level $m-1$. Its descent is unique, and by (3) changing this invariant representative of a class in $V_m$ changes its projection by an element of $\mu\bar S_{m-2}$. This latter subspace is finite by actual Kummer evaluation over $H_{m-1}$. If the projected descent lies in $\mu\bar S_{m-2}$, subtract the corresponding invariant element of $\bar S_{m-2}$. The remainder is additive and invariant, hence belongs to $B_{m-1}$ by the rooted orbit calculation of §1 of the good multiplicative calculation. It contributes zero to $V_m$. Thus on classes with invariant representatives, the projection to multiplicative descents modulo $\mu\bar S_{m-2}$ is well defined and injective.

Conversely, apart from the root, the finite multiplicative classes at level $m-1$ have representatives on the sphere of that level of $T$-order at least $k_\mu-1$. The numerical formulas of the two tower theorems give
$$
                  k_\mu-k_C=(j+O(1))a/n,\qquad k_\mu-1\ge k_C+1            \tag{5}
$$
for large $p$. Indeed the respective cutoffs are $(p+O(1))a$ and $(d-1+O(1/p))a$, and each numerical index before subtraction of $a/p$ is $(p-1)/(pn)$ times the cutoff up to an absolute $O(1)$. Since $a\ge p$ and $j\ge n/3-1$, this gives (5). In particular the row sums of the sphere coefficients $h_u$ above every initial line vanish.

Take the corrected markings $\sum h_u X'_u$ at distance $m-1$ as in §5 of the high additive test. By that argument one can add an additive element of $\bar S_{m-1}$ to make the representative invariant under $G$. Its multiplicative projection is the given class, and modulo $\bar S_{m-1}$ it is a common nonzero constant times
$$
                       \sum_u h_u\ell_{x(u)}(J)^{-1}
                                             \Delta\lambda_{u,0}.
$$
This last expression belongs to $\Delta T^{k_\mu-1}B_m+\Delta^2 B_m$. Indeed multiplication by the weight is constant on each initial subtree, and reduction modulo $\Delta^2$ removes the choice of child. By (5) and the additive tower the expression is finite. Thus the representative defines a class of $V_m$. It descends in full residual cohomology to $H_{m-1}$ by the inflation-restriction argument of the high additive test, since the auxiliary action is trivial on both outer terms for the constant invariant line. The resulting descent has the prescribed multiplicative projection by uniqueness. Including the old root gives the desired full lift. This proves the stated image and defines (1) by the inverse of the injective projection.

## 3. The rank alternative

Let $V_0$ be the kernel of $V_m\to D_m$. Kummer injectivity identifies $V_0$ with a subspace of $(Q_m/pQ_m)^G$ as in §4 of the global second-level theorem. We claim
$$
                         V_0\cap (Q_m^G/pQ_m^G)\subset U_m .                \tag{6}
$$
Take a representative $P\in\mathcal A_m$ of a fixed element of $Q_m$ as on the left. Then $g\mapsto(g-1)P$ takes values in $S_{m-1}$. Modulo $p$ the class of $P$ is an additive finite element plus an element of $\bar S_{m-1}$. Thus by (4) the value at $\sigma$ is a coboundary modulo $p$ on the cyclic subgroup. We used saturation to compute the reduction in $S_{m-1}$. The cyclic restriction class vanishes integrally, since it is killed by $p$ and the kernel of reduction is $p$ times the cohomology group. The injection of §1 therefore makes the cocycle a coboundary on $G$.

Subtract an element of $S_{m-1}$ so that $P$ itself becomes fixed by $G$. It comes from the completed Mordell–Weil lattice over $H_{m-1}$: the indicated sibling types have no $p$-primary torsion, and fixed points for a finite group commute with flat completion of finitely generated modules. Its reduction is an invariant representative in $B_m+\bar S_{m-1}$ and its multiplicative descent is finite over $H_{m-1}$ by actual evaluation. This proves (6).

By the coefficient sequence, (6) bounds the dimension of $V_0/(V_0\cap U_m)$ by that of $H^1(G,Q_m)[p]$, at most $R_m/(p-1)$ by the cyclotomic composition series argument of §4 of the global second-level theorem. The kernel of
$$
                           V_m/U_m\longrightarrow D_m/D_m^{\rm low}
$$
is exactly $(V_0+U_m)/U_m$. Per sibling multiplicity, (3) of the additive tower and the old intersection dimension give
$$
            \dim V_m=n(s-a-k_C-1)+|I_C|+|S_C|-(p-1)s+1 ,
$$
while the multiplicative tower and the old multiplicative dimension give
$$
            \dim U_m=n(a-k_\mu-1)+|I_\mu|+|S_\mu|-2a+1 .
$$
Subtract using $s=pa$ to obtain (2). The estimate follows from (5) since the four supports have size at most $n$ and $a\ge p$.
