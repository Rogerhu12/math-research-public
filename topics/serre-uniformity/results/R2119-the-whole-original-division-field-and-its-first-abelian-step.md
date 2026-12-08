# The intersection with the whole original division field and one abelian step at a true pole

Let $E/\mathbf Q$ be non-CM, suppose that it has an actual nonsplit Cartan prime $p>37$, and let $q$ be a genuine pole of $j(E)$. Thus $q\ge 2p-1>3$. Write
$$
 T=\mathbf Q(E_{\rm tors}),\quad M=\mathbf Q(\zeta_3),\quad
 B_c:y^2=x^3+c,\quad V_j=B_c[q^j],\quad F_j=M(V_j),\quad F_0=M
$$
for any $c\in\mathbf Q^\times$. The superscript $\mathrm{ab}$ on a field denotes its maximal abelian extension in the chosen common algebraic closure. In particular $T^{\mathrm{ab}}$ allows a single abelian step after forming the entire original division field. For every $j\ge1$ we prove
$$
 F_j\cap T=(F_1\cap T)\,M(\mu_{q^j}),                                      \tag{1}
$$
and determine the full kernel of restriction on the rational Galois cohomology of $V_j$:
$$
 \ker\big(H^1(\mathbf Q,V_j)\longrightarrow H^1(T^{\mathrm{ab}},V_j)\big)
 =
 \begin{cases}
 0,&F_1\not\subset T,\\
 H^1(\mathbf Q,V_j)[q],&F_1\subset T.
 \end{cases}                                                               \tag{2}
$$
Both assertions apply at split and inert poles, for every sextic twist. In the second case (2) detects the exact residual loss, including all higher exponents. We also give unramified consequences for explicit finite levels of the original curve. No boundedness of $q$, $j$, the height, or the Mordell–Weil rank is assumed beyond the displayed hypotheses.

## 1. An anticyclotomic character in the original tower cannot ramify at its own pole

We use the actual surjectivity $\overline\rho_{E,q}(G_{\mathbf Q})=\mathrm{GL}_2(\mathbf F_q)$ at a genuine pole. Its proof, including the potentially multiplicative inertia, Dickson's alternatives, and the Borel and split-normalizer exclusions from the original $p$, is given in [the original division tower proof](./R2119-actual-ordinary-class-quotients-throughout-the-original-division-tower.md). The Weil pairings give $\mathbf Q^{\rm cyc}\subset T$. The only quadratic field in $\mathbf Q(E[q])$ is the quadratic subfield of $\mathbf Q(\mu_q)$: $\mathrm{SL}_2(\mathbf F_q)$ is perfect for $q>3$, and the determinant is the cyclotomic character. This quadratic field is ramified at $q$, whereas $M$ is not. It follows that
$$
              G=\mathrm{Gal}(T/M)\longrightarrow\mathrm{GL}_2(\mathbf F_q)
$$
is surjective.

Let $J$ be the subgroup of $G$ acting identically on $E[\ell^\infty]$ for all $\ell\ne q$, with $q$-adic determinant one. Its action on $T_qE$ is faithful, so $J$ is a closed subgroup of $\mathrm{SL}_2(\mathbf Z_q)$. It is normal in $G$. Its residual image $\overline J$ is a normal subgroup of $\mathrm{GL}_2(\mathbf F_q)$ contained in $\mathrm{SL}_2(\mathbf F_q)$. If it is noncentral, it surjects onto the simple group $\mathrm{PSL}_2(\mathbf F_q)$; a proper subgroup surjecting there would have index two in the perfect group $\mathrm{SL}_2(\mathbf F_q)$. Thus $\overline J$ is central of order dividing two or is the entire special linear group.

Every continuous character $\theta:G\to C_q$ kills $J$. Indeed, with $J_n=J\cap(1+q^nM_2(\mathbf Z_q))$, each $J_n/J_{n+1}$ is naturally a $\mathrm{GL}_2(\mathbf F_q)$-stable subspace of $\mathfrak{sl}_2(\mathbf F_q)$ by the leading matrix coefficient. The adjoint module is irreducible and nontrivial. One can see this using conjugation by $\operatorname{diag}(u,1)$ for $u$ of order $q-1$: the diagonal traceless line and the two elementary off-diagonal lines have distinct eigenvalues, and conjugation by the upper and lower unipotents shows that a nonzero invariant sum of these lines contains all three. Since $\theta$ is invariant under $G$-conjugation, it induces no nonzero map from a surviving graded quotient to the trivial module. Continuity kills a deep $J_n$; descending induction kills $J_1$. The description of $\overline J$ then kills the remaining quotient.

Suppose that $A/M$ is cyclic of degree $q$, is contained in $T$, and is Galois over $\mathbf Q$ with complex conjugation acting by inversion. At a chosen place over $q$ consider a pro-$q$ Sylow subgroup of inertia in $G_{\mathbf Q_q}$. Its image lies in $G$ because $M/\mathbf Q$ is unramified at $q$. For any element $i$ of that image and any $\ell\ne q$, potentially multiplicative reduction at the true pole gives an inertia action on $T_\ell E$ which is an extension of a group of order at most two by a pro-$\ell$ group. More explicitly the cyclotomic character is unramified at $q$ and the two diagonal entries are the same quadratic character, while the upper-right term comes from the Tate parameter. Hence $i$ acts identically on all these prime-to-$q$ factors. Choose an actual complex conjugation $c_\infty\in\mathrm{Gal}(T/\mathbf Q)$. Then $[i,c_\infty]\in J$: both $i$ and its conjugate fix all the other factors and every commutator has determinant one. The quotient character $\theta$ of $A/M$ takes this commutator to $\theta(i)^2$. It kills $J$, so $\theta(i)=1$. All inertia maps to a $q$-group in $A/M$, and consequently $A/M$ is unramified at $q$. The argument conjugates the inertia globally and works even when the two places of $M$ over $q$ are distinct.

## 2. The exact intersection

Over $M$ the $q$-adic representation of $B_1$ has values in $\mathcal O_{M,q}^\times$. For inert $q$ its local inertia image is all of this group at each finite level. For completeness, $B_1$ has good supersingular reduction at $q$. On its height-two formal group, the first coefficient of $[q](z)$ which is a unit occurs at degree $q^2$, and its linear term is $qz$. The nonzero $q$-torsion parameters have valuation $1/(q^2-1)$. Inductively a primitive $q^j$-torsion parameter has valuation $1/((q^2-1)q^{2(j-1)})$, because preimages of a nonzero point of valuation at most $1/(q^2-1)$ have valuation smaller than that cutoff, where the degree-$q^2$ term is the unique term of least valuation. Over the maximal unramified local field this denominator forces inertia degree at least $(q^2-1)q^{2(j-1)}$, the full size of the unit group modulo $q^j$. At a split $q$, the two CM idempotents split the good $q$-divisible group into an étale and a connected height-one group. Inertia acts on them by $1$ and the cyclotomic character, with the two positions exchanged at the two primes above $q$. Together these inertia images contain the entire split torus at each level. The twist from $B_1$ to $B_c$ changes the character by $\mu_6$, of order prime to $q$. Thus the principal-unit part of the Galois image remains full, regardless of the ramification of this sextic twist. Reduction from level $j$ to level one has exactly this principal-unit kernel.

Let $A_{q,j}/M$ be the field cut out by the $q$-primary part of $x/\bar x$ for the CM character of $B_1$ modulo $q^j$. This character is the same for $B_c$. Its image is cyclic of order $q^{j-1}$, by the logarithm on local principal units and the fact that $2$ is invertible. At inert $q$ the local inertia computed above surjects onto it. At split $q$ either of the two local inertia groups surjects: $(x,1)$ or $(1,x)$ maps surjectively to the principal norm-one factor. Complex conjugation inverts this character, so every nontrivial subextension contains a degree-$q$ anticyclotomic field ramified at $q$. Section 1 proves
$$
                         A_{q,j}\cap T=M.                                  \tag{3}
$$
The same holds for $DT$ with the fixed $D=M(B_1[5])$, since $[D:\mathbf Q]\le48<q$; a degree-$q$ subfield disjoint from $T$ cannot become contained after an extension of degree prime to $q$.

The extension $F_j/M$ is abelian. Its prime-to-$q$ subfield is exactly $F_1$ and its $q$-primary subfield is the product of the cyclotomic $q$-primary subfield of $M(\mu_{q^j})$ and $A_{q,j}$. Indeed, determinant on principal units is the norm, and the pair of norm and quotient by conjugation recovers each unit, since squaring on principal units is bijective. Both constituents have order $q^{j-1}$. Now $T$ contains the whole cyclotomic constituent and intersects the anticyclotomic constituent trivially. Any subfield of the $q$-primary compositum which contains the cyclotomic constituent is that constituent times a subfield of $A_{q,j}$, by the Galois correspondence. The Hall decomposition also prevents mixing with the prime-to-$q$ subfield. This proves (1), with the same proof for $DT$ in place of $T$. There remains the single residual membership test $F_1\subset T$; no equality with the trivial residual intersection is asserted.

## 3. Full cohomology at the first abelian step

Put $X=TM^{\mathrm{ab}}$. It contains all torsion of all $B_c$ and is contained in $T^{\mathrm{ab}}$, by complex multiplication and the abelian character of the base change $TM^{\mathrm{ab}}/T$. The [original division tower proof](./R2119-actual-ordinary-class-quotients-throughout-the-original-division-tower.md) gives injectivity of
$$
     H^1(\mathbf Q,V_j)\longrightarrow \operatorname{Hom}(G_X,V_j)
$$
and full joint $V_j^k$ on the $q^j$-division points of $k$ rational marks independent in $B_c(\mathbf Q)/qB_c(\mathbf Q)$. Here $q$ is a pole of the original $E$; this input applies to all $B_c$ and uses the single-prime-tower exclusions proved there. We keep the same rational cohomology classes throughout.

For $h\in G_T$, $g\in G_X$ and a $V_j$-valued cocycle $f$ on $G_{\mathbf Q}$, we have
$$
             f([h,g])=(\rho_j(h)-1)f(g),\qquad [h,g]\in G_{T^{\rm ab}}.     \tag{4}
$$
Indeed $g$ acts trivially on $V_j$, and the linear action of the commutator is trivial. The two terms involving $f(h)$ in the cocycle expansion cancel. Both $h$ and $g$ fix $T$. All elements of $G_T$ act through the norm-one CM torus since $M$ and all roots of unity lie in $T$. If $F_1\not\subset T$, choose one whose value is not $1$ on $V_1$. Its difference from $1$ is invertible on $V_j$ for all $j$: at inert $q$ the residue order is a field, and at split $q$ the two entries $x,x^{-1}$ are either both $1$ modulo $q$ or both different from $1$. Thus if $f$ vanishes on $G_{T^{\rm ab}}$, (4) makes it vanish on $G_X$. Injectivity on $X$ proves the first case of (2).

If $F_1\subset T$, formula (1) gives $F_2\not\subset T$. Choose $h\in G_T$ acting nontrivially modulo $q^2$. Its difference from $1$ is $q$ times an invertible endomorphism on $T_qB_c$. In the split case the two components have the same exact valuation; in the inert case use the unramified quadratic order. Thus (4) and injectivity over $X$ imply $q[f]=0$ whenever $f|_{G_{T^{\rm ab}}}=0$. Conversely every class of $H^1(\mathbf Q,V_j)[q]$ comes from $H^1(\mathbf Q,V_1)$. For $j>1$ use the exact sequence with quotient $[q]:V_j\to V_{j-1}$. The map induced by inclusion $H^1(\mathbf Q,V_{j-1})\to H^1(\mathbf Q,V_j)$ is injective because its cokernel module $V_1$ has no rational fixed vector ($q>37$ and rational elliptic-curve torsion contains no point of prime order $q$). The composite of quotient and inclusion is multiplication by $q$. For $j=1$ the assertion is immediate. Since $G_T$ acts trivially on $V_1$, each residual class restricts to a homomorphism on $G_T$ and vanishes on its closed commutator subgroup $G_{T^{\rm ab}}$. This proves the other inclusion in (2).

For any $k$ independent rational marks as above, the joint translation image on $G_{T^{\rm ab}}$ is $V_j^k$ when $F_1\not\subset T$, and $q V_j^k$ when $F_1\subset T$. For the lower inclusion apply (4) with the same $h$ to the entire surjective joint image on $G_X$. For the upper inclusion in the second case reduce to the residual torsors: their division fields over $T$ are abelian. This gives the corresponding inverse limits $T_q(B_c)^k$ or $qT_q(B_c)^k$. Since the full torsion already lies in $T^{\rm ab}$, a further abelian step there contains all divisions of rational points. Equations (1) and (2) describe the intervening first step.

## 4. A split pole contributes an independent unramified direction

Retain the ordinary class-field situation of [the two-class-field result](./R2119-two-ordinary-class-groups-with-one-fixed-cm-auxiliary-field.md) and [all split pole powers](./R2119-all-split-pole-powers-and-the-exact-inert-wild-cost.md). Thus $C:y^2=x^3-1728\Delta_E$ and $R=(c_4,c_6)$ are the original marked curve and point. At its true pole $q$ the free-index correction gives a rational $q$-primitive point $S_q$ and an integer $e_q$ such that adjoining $q^{-j}S_q$ to $M(C[q^j])$ is everywhere unramified for $1\le j\le e_q$. Let $q$ split in $M$, let $6q^j\mid t$, and take $Y=D\mathbf Q(E[t])$. By the prior split-pole theorem $YF_j/Y$ is unramified cyclic and the full marked $V_j$ survives over $YF_j$. It suffices that $t$ be divisible by $6$ and by each prescribed split level. Only the marked assertions require $j\le e_q$.

The fixed anticyclotomic field $A_{q,j}$ is in $F_j$, and (3) gives $[YA_{q,j}:Y]=q^{j-1}$. This gives an everywhere unramified cyclic degree-$q^{j-1}$ quotient on the original base $Y$, for every $j\ge1$. For $1\le j\le e_q$ put $b=\max\{0\le i\le j:F_i\subset Y\}$. The exact intersection with $DT$ gives $b\le1$. The marked level-$b$ field over $Y$ has group $C[q^b]$. It is linearly disjoint from $YA_{q,j}$ over $Y$: after base change to $YF_j$ the marked group at level $b$ retains its full order, as follows by multiplying the full set of translations at level $j$ by $q^{j-b}$. Consequently
$$
 \mathrm{Cl}(Y)\twoheadrightarrow C[q^b]\times\mathbf Z/q^{j-1}\mathbf Z,
 \qquad
 \mathrm{Cl}(\mathrm{Hilb}(Y))\twoheadrightarrow C[q^{j-b}].               \tag{5}
$$
The second quotient is the derived subgroup computed in the split-pole theorem. In particular $q^{3j-1}\mid h(Y)h(\mathrm{Hilb}(Y))$. Take $t=6\prod q^{j_q}$ for any distinct split poles and chosen $1\le j_q\le e_q$ to make these assertions simultaneous. All factors for different $q$ have coprime orders. Of the three exponents per pole in this count, $2j$ are supplied by the original marked point; the additional $j-1$ is supplied by the fixed anticyclotomic field at the stated level. At an inert pole (1) and (2) still apply, while the local wild ramification cost of the fixed anticyclotomic extension is given separately by the preceding split and inert result.


## Verification record

The full source is immutable Git blob `98ae51bb50fa35186cac4a9eb4231e98f696ccad`. Root, height and kummer independently checked the complete intersection and first-abelian-step arguments. Root also reread the normal-base criterion and the original-pole tower proof used for the injection on $X$. The pure-coordinate special-linear subgroup, continuity on its congruence filtration, exact principal-unit cyclotomic/anticyclotomic decomposition, split norm-one equal valuations, the $q$-torsion kernel in cohomology, and disjointness of the additional finite unramified direction were checked with their stated quantifiers. The residual membership condition is not omitted; it is what distinguishes the two cases of the theorem.
