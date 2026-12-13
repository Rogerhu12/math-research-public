# R2995 — One integral additive trace of a single old CM Artin value detects the entire usual primary at arbitrary angular depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-integral-additive-trace-of-a-single-old-cm-artin-value-detects-the-entire-usual-primary-at-arbitrary-angular-depth.md)。以下保留全部证明正文。

# One integral additive trace of a single old CM Artin value detects the entire usual primary at arbitrary angular depth

Retain $K=\mathbf Q(\sqrt{-3})$ and $A,B,C$ given by $y^2=x^3+a$, with $a=225,2025,25$, respectively. Fix the real-sign old CM tests of [the Artin–Eisenstein comparison](../notes/2026-12-13-one-eisenstein-cm-denominator-identifies-the-genuine-wild-table-with-the-actual-heegner-point-quotient-up-to-its-original-augmentation.md) on $g=\theta(\Omega)$ and $e=\theta(1)$. Take any sufficiently large study prime $p$ of either splitting type, choose $\mathfrak p\mid p$ in $K$, and put $O=\widehat{\mathcal O}_{K,\mathfrak p}$. A regular conductor $q$ here is a good split rational prime, $p\mid q-1$, with $p$ prime to the three orders $\#A(\mathbf F_q),\#B(\mathbf F_q),\#C(\mathbf F_q)$. For $N=p^a\mid q-1$, $a\ge1$, let $F/K$ be the cyclic ring class subextension of degree $N$, $\sigma$ a generator, and $L=\mathcal O_F\otimes_{\mathcal O_K}O$. Write $b,c$ for the identity-label coefficients of the **undepleted** first descending stratum of the old $g,e$ tests, with the fixed weight-one Hecke normalization. Each is a single algebraic number obtained by summing the CM evaluations with that label. All translates are its Galois conjugates. 

**Theorem.** There exists $u_a\in L/p^a L$ with $\sigma u_a-u_a=1$. The trace
$$
                  M(q,a)=\operatorname{Tr}_{(L/p^a L)/(O/p^a)}(u_a b)
$$
is independent of the solution. With $X=\sigma-1$ and $U=\Theta U'$ the actual common-target Heegner point quotient over $F$, one has
$$
               (M(q,a))=([X]\Theta)\quad\text{in }O/p^a.                 \tag{1}
$$
Here $[X]$ is the first augmentation coefficient, well defined modulo the order of the group. In particular for the original usual group $\Sha(A/\mathbf Q)[p^\infty]$, finiteness is equivalent to $M(q,a)\ne0$ for some $q,a$. In the finite case put $t=\log_p|\Sha(A/\mathbf Q)[p^\infty]|$. At each depth the truncated valuation is at least $\min(a,t/2)$, and at every $a>t/2$ a positive-density set of regular conductors attains $t/2$. If the group is infinite then all the traces vanish. The question of finding such a nonzero trace for infinitely many distinct study primes is open.

## Matching the missing-conductor factors

We give the integral comparison needed for (1). At a singleton write $\mathcal B,\mathcal C$ for the full Artin and Eisenstein first-edge tables. We prove, up to an odd-order translate $h$, an orbit sign and the fixed scalar $\lambda\in K^\times$ of the old comparison,
$$
                     \mathcal B/\mathcal C=\pm\lambda [h]\Theta.           \tag{2}
$$
A separate primitive-character sign at each order would not imply (1).

For the proof temporarily allow a product of independent regular conductor coordinates, with a real descending edge at each prime and the same old tests. The two normalized tables are integral at $p$. The CM isogenies have prime-to-$p$ degree and the old denominators are fixed. Galois over $K$ translates the tables by identical group elements since the two projective torsion characters differ by sixth roots of unity. Their quotient descends to $K[G]$ whenever the denominator is a unit. At the empty support the Eisenstein CM value is a fixed nonzero number. At every deletion its augmentation is multiplied by $2-a_v(C)/v$, a $p$-unit by regularity. Thus $\mathcal C$ is a unit on each support, and the quotient is integral over the chosen $O$. The determinant of multiplication by $\mathcal C$ in its coefficient field is nonzero as well. The Artin augmentation vanishes at every support.

Let $\delta=\psi_A(\mathfrak v)/\psi_C(\mathfrak v)$, $x=\psi_C(\mathfrak v)$, $\bar x=v/x$. Use reciprocity on both tables compatibly with the two point maps, and let $z$ be arithmetic Frobenius of $\mathfrak v$ in the other coordinates. Under deletion the two point maps have quotient multiplier $H_1/H_2$, where
$$
          H_1=a_v(C)-\delta z-\delta^2z^{-1},\qquad
          H_2=a_v(A)-\delta^2z-\delta z^{-1}.
$$
These are the two operators in [the all-support point comparison](../notes/2026-12-12-one-sign-on-all-regular-split-supports-and-the-exact-first-coefficient-of-the-bounded-cubic-table-in-the-true-heegner-point-quotient.md). On the Artin and Eisenstein sides the deletion operators are $D_B/v,D_E/v$, where
$$
 D_B=v(\delta+\delta^2)-\delta^2xz-\delta\bar xz^{-1},\qquad
 D_E=2v-xz-\bar x z^{-1}.                                               \tag{3}
$$
Indeed the sum over all neighbors is the spherical Hecke eigenvalue $\delta+\delta^2$ or $2$. The two horizontal ideals shift the other angular labels by $z,z^{-1}$, and in the normalized weight-one trace contribute the CM eigenvalues of $B,C$ divided by $v$. This gives (3) after subtracting the two horizontal edges. The same conventions apply at $\delta=1$. Inverting the common reciprocity convention inverts $z$ in all four factors.

All four are units at the residual augmentation. For $H_1,H_2$ this is the point comparison. For $D_B,D_E$, use $\bar x=x^{-1}\bmod(v-1)$ and put $w=xz$. In the Laurent polynomial ring modulo $v-1$,
$$
       D_B=-\delta^2(w-1)(w-\delta^2)/w,\qquad
       D_E=-(w-1)^2/w .
$$
At residual augmentation, $x=1$ would make $C$ anomalous, and $x=\delta^2$ would make $A$ anomalous. The identical ratio holds for the two horizontal point operators. In fact $H_1,H_2$ have leading $z$-coefficients $-\delta,-\delta^2$ and respective pairs of roots $(\delta^2x,\delta^2/x)$ and $(\delta^2x,1/x)$ in their Laurent factorizations. Multiplication gives the polynomial congruence $D_BH_2=D_EH_1\bmod(v-1)$, including at a shared zero. Thus $R_v=D_BH_2/(D_EH_1)$ is one modulo $v-1$ in the whole integral lower group ring. If $N_v$ denotes the sum of group elements in the $v$ coordinate $G_v$, put
$$
                  W=\prod_v\left(1+N_v\frac{R_v-1}{|G_v|}\right).
$$
It is an integral unit, invariant under simultaneous coefficient conjugation and group inversion. At a character trivial on $G_v$ the corresponding factor has value $R_v$ at the remaining character. At any other character its value is one.

For every fully ramified character the absolute-square comparison of the Artin and Eisenstein readings with $\Theta$ has exactly the old fixed constant. The local computation in [the prime-order comparison](../notes/2026-12-13-one-eisenstein-cm-denominator-identifies-the-genuine-wild-table-with-the-actual-heegner-point-quotient-up-to-its-original-augmentation.md) applies to every nontrivial residue-unit character, of any $p$-power order. Its two local squared sizes are both $v/(v-1)^2$. On a product the normalized integrals multiply. The old places and the infinite place are fixed; the actual point norm ratio on fully ramified characters follows from [the split ring class system](../notes/2026-12-11-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md). Reflection has a fixed sign on each old CM test, since the new edges are real. The point ratio has its fixed old reflection scalar and a group translate; the latter has a unique square root in the odd-order group. Consequently after the same fixed scalar normalization $\lambda$ as at prime order, and a translate $h$, the squares of
$$
                  V=\lambda^{-1}[h]^{-1}W^{-1}\mathcal B/\mathcal C,
                   \qquad T=\Theta
$$
agree on the full group algebra. To see this at an arbitrary character, successively delete its missing coordinates. Formula (3) and the two point operators give precisely $R_v$ on each missing coordinate, with all Frobenius labels projected to the surviving ones. The reflection and the characterwise square comparison therefore give $V^2=T^2$, also at zero primitive readings. All entries are integral after the fixed exclusions.

## One sign on the cyclic ring

Fix the desired singleton with $R=O[C_N]$, maximal ideal $\mathfrak m$ and residue field $k$. For each large $n$ append a fresh regular split prime with an angular quotient of order $p^n$ and an invertible first alternating obstruction on the original residual group. The scalar $-1$ baseline, compatible cyclotomic depth and regularity for all three curves are proved in [the integral Pfaffian on the point quotient](../notes/2026-12-12-the-integral-pfaffian-of-the-two-source-point-quotient-on-arbitrary-simultaneously-regular-ring-class-groups.md). On the fresh axis alone the reduction of $\Theta$ has initial augmentation degree $s/2$, with $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q)$, by the Pfaffian of this invertible first tangent. Deleting the fixed conductor multiplies it by a unit.

Lift the two enlarged operators to $R[[Y]]$ in the fresh generator difference, taking integral polynomial representatives. Compactness gives a subsequence with coefficientwise limits $V_\infty,T_\infty$. The relations $(1+Y)^{p^n}-1$ tend coefficientwise to zero $p$-adically, with integral quotients for the square identity. Hence $V_\infty^2=T_\infty^2$. The residual coefficient of $Y^{s/2}$ of $T_\infty$ is nonzero after passing to a subsequence, by the preceding axis calculation. Over $k[[Y]]$ the two residues agree up to sign, and one of the sums or differences has nonzero residue. Such a series is regular in $R[[Y]]$. For if it kills a nonzero series, take the smallest $\mathfrak m$-adic order among the latter's coefficients and reduce in that graded piece. The coefficient space is a vector space over $k$, on which multiplication by a nonzero scalar series is injective. Thus $V_\infty=\pm T_\infty$ in $R[[Y]]$.

Specializing $Y=0$ on each enlarged support multiplies both normalized sides by the same unit $H_1/H_2$ from deleting the fresh prime, up to the projected translate on the first side. This follows from the definition of $W$ and projection of the other Frobenius labels. Take the subsequence with this unit converging to a unit and the projected translate fixed. Cancellation proves a single sign comparison at the initial singleton. There $W$ acts identically on $\Theta$, since its only possible exceptional character is the augmentation, where $\Theta=0$. This proves (2).

## An additive coordinate modulo the full cyclic order

The algebra $L$ is unramified étale of rank $N$ over $O$, possibly with several factors. The trace of $c$ is the augmentation of the Eisenstein table and is a unit. Its $N$ conjugates form an integral normal basis. In fact $k[C_N]=k[X]/X^N$ has socle generated by the norm $X^{N-1}$. The map $k[C_N]\to L/pL$ generated by $\bar c$ is nonzero on that socle, hence is injective, and both sides have dimension $N$. Lifting the basis gives the assertion over $O$.

Use $\sigma$ or its inverse so the coefficient at identity of multiplication of the table of $c$ by $\sum l_j[\sigma^j]$ is $\sum l_j\sigma^j c$. Write $b=\sum_{j=0}^{N-1}l_j\sigma^j c$ by the normal basis. By (2) and the common label action, the group-ring multiplier $l$ is $\pm\lambda[h]\Theta$, up to simultaneous generator inversion. In particular $\sum l_j=0$ and $\operatorname{Tr} b=0$ exactly.

The regular module over $O/p^a$ has image of $\sigma-1$ equal to the kernel of the group norm, as seen by successive differences of its cyclic coefficient array. The element $1\in L/p^a L$ is in this kernel since $N=p^a$. Hence $u_a$ exists. Two solutions differ by an invariant; in this regular module the invariant line is generated by $\operatorname{Tr}(c)$, a unit scalar. Such a difference makes zero contribution to $\operatorname{Tr}(u_ab)$. Trace invariance gives the explicit formula
$$
 \operatorname{Tr}(u_a b)=
     \sum_j l_j\operatorname{Tr}\big((u_a-j)c\big)
       =-\operatorname{Tr}(c)\sum_j j l_j\pmod {p^a}.
$$
The sum is $[X]l$. Since $\Theta$ has zero augmentation, any group translate has the same first coefficient, and generator inversion merely changes its sign. This proves (1).

Finally $(\Theta)=(\operatorname{Pf}N_q)$ by the integral Pfaffian theorem cited above. At augmentation the integral alternating matrix splits into its rational-point kernel and elementary nonzero alternating blocks. If its kernel has rank larger than two, its linear Pfaffian coefficient is zero at every depth. If the usual primary is finite its kernel has rank two, and the constant product of the other blocks has valuation $t/2$. The first coefficient is this product times the induced entry of the first tangent on the rank-two kernel, up to an integral unit. The scalar-baseline alternating tangent prescription at either splitting type realizes a nonzero residual entry at a positive-density set at each prescribed depth. This is the native attainment used in [the local Artin reading](../notes/2026-12-13-one-local-artin-period-detects-the-usual-primary-at-a-positive-density-set-of-inert-study-primes-with-arbitrarily-long-unchanged-fourier-prefixes.md); its nonscalar ordinary refinement is [the horizontal attainment theorem](../notes/2026-12-13-unsquaring-the-actual-horizontal-toric-reading-and-attaining-the-exact-primary-length-with-nonscalar-auxiliary-frobenius.md). Applying (1) gives the stated assertions.
