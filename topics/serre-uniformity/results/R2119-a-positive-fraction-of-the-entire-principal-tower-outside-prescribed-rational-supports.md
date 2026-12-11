# A positive fraction of the entire principal tower outside prescribed rational supports

Assume the noncyclic second local projective field of [the higher rank alternative](R2119-a-lower-level-multiplicative-subspace-and-the-external-rank-cost-at-every-higher-level.md). Fix the pair $(E,p)$, an admissible auxiliary prime $r$ and an auxiliary depth $N$. Keep one of its indicated sibling types $W=W_l$, of rank $w$. Write
$$
     K_m=\mathbf Q(\mathbf P E[p^m]),\qquad H_m=K_m\mathbf Q(\mathbf P E[r^N]),
     \qquad \Gamma_m=\operatorname{Gal}(H_m/H_1),\qquad
     s=p^{m-1},\quad b=[K_1:\mathbf Q]w,\quad n=p+1 .
$$
Thus $|\Gamma_m|=s^3$ by [the full filtration](R2119-the-entire-upper-ramification-filtration-above-every-noncyclic-second-projective-level.md). Use the fundamental localization of $J_r$, counting **multiplicities** of $W$ throughout. In particular the full dimension of a displayed multiplicity on the sibling type is obtained by multiplying by $w$ once more.

Let $A_m$ be the completed free Mordell–Weil multiplicity lattice, and let $\mathcal S_M$ be the full residual Selmer multiplicity space over $H_m$, with map $\omega$ to the $p$-torsion of the localized Tate–Shafarevich group. Let $\mathcal S_C$ be the additive endpoint Selmer space, viewed in $\mathcal S_M$ as in [the dihedral vanishing theorem](R2119-a-dihedral-vanishing-theorem-for-the-full-selmer-lifting-obstruction.md). These additive classes need not arise from markings.

Take any saturated left ideal $J$ of $\mathbf Z_p[\Gamma_m]$, and write $Y[J]$ for the subspace or submodule annihilated by $J$. Use
$$
   h(J)=\operatorname{rank}_{\mathbf Z_p}\mathbf Z_p[\Gamma_m]/J,\qquad
   R(J)=\operatorname{rank}A_m-\operatorname{rank} A_m[J].
$$
Set
$$
                  D(J)=\omega(\mathcal S_C)/
               \big(\omega(\mathcal S_C)\cap\omega(\mathcal S_M[J])\big).
$$

**Theorem.** Uniformly in $J$ as $m\to\infty$,
$$
 \boxed{\qquad
     R(J)+\dim D(J)\ \ge\
          b\left(\frac{s^3-h(J)}2-\frac{2s^3}{n}\right)-O(s^2).
       \qquad}                                                            \tag{1}
$$
The implied constant may depend on the fixed data. The same statement holds using the external Mordell–Weil quotient $Q_m$ in the rational rank difference, since the entire marked lattice removed has multiplicity $ns-2$.

For example take $G=\operatorname{Gal}(H_m/H_{m-1})$ and define the terminal characters by the trace pairing as in [the orbit calculation](R2119-nilpotent-and-semisimple-costs-for-an-external-mordell-weil-summand.md).

* For any subgroup $P\subset\Gamma_m$ one may take $Y[J]=Y^P$ and $h(J)=s^3/|P|$. Then the denominator defining $D(J)$ includes all the classes in the numerator obtained by restriction from $\Sha(H_m^P,J_r)[p]$, by restriction of Selmer lifts. Even for every line in $G$ the leading lower bound is $b s^3((1-1/p)/2-2/n)$.
* One can count in $R(J)$ only the **semisimple nonzero** terminal characters, excluding the zero and all nilpotent ones. Then $h(J)=s^3/p$. More generally, if $t_m$ denotes the number of distinct terminal characters in the entire rational Mordell–Weil multiplicity space, one has
$$
                 \dim\omega(\mathcal S_C)
               \ \ge\ b s^3\left(\frac{1-t_m/p^3}{2}-\frac2n\right)
                           -O(s^2).                                        \tag{2}
$$
In particular if this Tate–Shafarevich contribution is $o(s^3)$, the rational support contains a fraction at least $1-4/n-o(1)$ of **all** terminal characters. Its semisimple rank also satisfies the lower bound in the preceding bullet for a line.

The estimate uses unrestricted additive characters first, and then charges the exact size of the local condition removed at $p$. It does not assume vanishing of an Iwasawa invariant, weak Leopoldt, finiteness of the Tate–Shafarevich group or an upper bound on class groups.

## 1. An unrestricted additive module

Let $S$ consist of $p,r$ and the finite denominator primes of $j(E)$. Set
$$
                  X_m=H^1(G_{H_m,S},\mathbf F_p)
$$
on the chosen multiplicity, with $G_{H_m,S}$ allowing ramification above $S$ and at infinity. Put $\mathcal A=\operatorname{Gal}(H_1/K_1)$. This auxiliary action is independent of the projective $p$-tower and of order prime to $p$ by §2 of [the two-block calculation](R2119-two-full-cyclic-blocks-of-actual-points-at-every-depth-of-the-exceptional-prime.md). The sibling type is absolutely simple modulo $p$, self-dual with the symmetric sibling pairing. The multiplicity functor over $\mathbf F_p$ is exact and commutes with duality after this identification. The integral multiplicity lattice may be taken by applying $\operatorname{Hom}_{\mathcal A}(W,-)$, since taking invariants commutes with reduction here.

One has the unconditional bound
$$
                                \dim X_m\ge b s^3/2 .                      \tag{3}
$$
In fact take the product of principal units over $p$, reduced modulo $p$-th powers. It has multiplicity $[K_m:\mathbf Q]w$. To see this first use the integral pro-$p$ lattice of these units, which has no torsion since the completions have absolute index $ns^3$ and cannot contain $\mu_p$. Rationally the logarithm and normal basis give $[K_m:\mathbf Q]$ copies of the regular auxiliary representation. The multiplicity calculation is unchanged by reduction by exactness, using the integral $W$.

The global units contribute multiplicity $[K_m:\mathbf Q]w/2$. Indeed complex conjugation acts nonscalarly on $E[p]$, so $K_m$ is totally imaginary. The complex places above each complex place of $K_m$ form a regular auxiliary orbit. By the unit theorem the rational character is this permutation character minus a trivial character, and $W$ is nontrivial. There is again no $p$-torsion. The ray class sequence, or global reciprocity on the local units, gives (3) using just the maximal abelian pro-$p$ extension unramified outside $p$. More explicitly the local pro-$p$ units modulo the closure of global units map with finite cokernel to that abelian group, with injection on the quotient. Taking rational ranks and then reducing the receiving finitely generated pro-$p$ group gives a lower bound, so possible extra $p$-divisibility in the image causes no loss in (3).

The local cost satisfies
$$
                       \operatorname{codim}_{X_m}\mathcal S_C
                                    \le 2 b s^3/n+O(s^2).                  \tag{4}
$$
At $p$ the quotient by the additive finite condition has dimension $2s^3 f_v$ at a place of residue degree $f_v$, by local duality with the $h$-finite space in §2 of [the good multiplicative calculation](R2119-exact-local-multiplicative-descent-at-every-good-exceptional-level.md). Equivariantly the latter has one residue field for each of $2s^3$ permitted unit grades. We verify the multiplicity on these grades without assuming that $H_m/K_m$ is unramified at $p$. The joint completion in $H_m$ has absolute index $ns^3$ by §1 of [the second field calculation](R2119-exact-additive-descent-in-the-noncyclic-bad-second-field.md) and the full filtration. For each place $v$ of $H_m$ above $p$, let $D_v\subset\mathcal A$ and $I_v\subset D_v$ denote the local decomposition and inertia subgroups over $K_m$. Since $|I_v|$ is prime to $p$ and divides the absolute index, it divides $n$. In particular it is less than $r$ for the admissible $r>p$ (a prime strictly larger than the odd prime $p$ is larger than $p+1$).

On a unit grade the action of $D_v$ is the residue action times the scalar arising from the chosen uniformizer to the power of the grade. Every element outside $I_v$ therefore has zero Brauer character on that grade. Indeed after scalar extension the residue field splits into the lines of its embeddings, permuted without fixed points by that element. Each cycle contributes zero since its length and the element's order are prime to $p$. On the other hand every nonidentity element of $I_v$ has zero Brauer character on $W$. It reduces to a nonidentity element modulo $r$ since the reduction kernel is an $r$-group, and has order prime to $r$. It thus fixes either no auxiliary lines at both levels $r^{l-1},r^l$, or exactly two at each, since distinct residual eigenlines lift uniquely. The difference of the two permutation characters is the character of $W$, and $l\ge2$.

As $p\nmid |D_v|$, the usual character inner product of these lifted characters computes the dimension of the intertwining space. Only the identity contributes, giving $w f_v/|D_v|$ per grade. The same holds on the dual. By induction and Frobenius reciprocity, summing over one place of $H_m$ above each $p$-place of $K_m$ gives per grade
$$
             \sum_{v} w f_v/|D_v|
                       =\frac{w[K_m:\mathbf Q]}{ns^3}=\frac b n ,
$$
where $[H_{m,v}:\mathbf Q_p]=ns^3 f_v$ and $[H_{m,v}:K_{m,v|K_m}]=|D_v|$. Thus the exact local cost is $2 b s^3/n$.

At a denominator prime the projective inertia in $K_m$ has order at least a fixed positive multiple of $s$ for large $m$, by Tate uniformization after a quadratic extension. Thus there are $O(s^2)$ places even in $H_m$ and each local character space has dimension at most two. It suffices to require local vanishing. At $r$ it also suffices to require vanishing. If the projective Frobenius of $E$ has infinite order on the $p$-adic Tate module, its order modulo $p^m$ is bounded below by a fixed positive multiple of $s$ by the principal congruence power rule, giving the same estimate.

If that Frobenius has finite projective order, the ratio of its two eigenvalues is a root of unity. They have equal $r$-adic valuation $1/2$ since their product is $r$. Thus the integral trace is divisible by $r$ and $E$ is supersingular at $r$. Projective inertia on the auxiliary $r^N$ data acts transitively on every $r^l$ sphere by the good supersingular calculation of §1 of the two-block calculation with $r$ in place of $p$. This inertia fixes $K_m$ and the local additive character group at $r$ has trivial action of it. Indeed the valuation and residue-unit pieces of local reciprocity are fixed and the auxiliary inertia has order prime to $p$. Hence the induced local space has no indicated sibling summand by Frobenius reciprocity, since $W$ has no invariants under that inertia. This proves (4). At all remaining places away from $p$ the additive condition is unramified.

## 2. Approximation by a regular module

We give the module argument to control every ideal in (1) with the same error term. Let $U=\varprojlim_m\Gamma_m$, the full first principal projective group, $R=\mathbf F_p[[U]]$, $R_m=\mathbf F_p[\Gamma_m]$. There is a fixed integer $k\ge b/2$ and a map of $\Gamma_m$-modules
$$
                           X_m\longrightarrow (R_m^\vee)^k               \tag{5}
$$
whose kernel and cokernel have dimension $O(s^2)$. Here the dual has the contragredient action.

First let $\Pi$ be the maximal pro-$p$ group over $H_1$ unramified outside $S$. The tower over $H_1$ is unramified outside $S$ since at a potentially good place away from $p$ the inertia on $T_p E$ is finite of order prime to $p$ for large $p$, and here the relative group is pro-$p$. Thus $\Pi$ surjects onto $U$. This pro-$p$ group is finitely generated by finiteness of the first mod-$p$ character space and the Frattini criterion. Choose a lift of the auxiliary group acting by conjugation on $\Pi$, possible by prime-to-$p$ splitting in the extension by $\Pi$ (finite Schur–Zassenhaus and compactness). Its action on $U$ is trivial by independence. The resulting action on the character groups is the actual auxiliary action since this lift fixes the projective $p$-tower over $K_1$, its image there being both prime to $p$ and pro-$p$.

Use the compact left $R$-module $\mathcal D$ generated by continuous symbols $dx$ for $x\in\Pi$ with relations
$$
                            d(xy)=dx+\bar x\,dy ,
$$
where $\bar x$ denotes the image in $U$. Equivalently take the completed scalar extension to $R$ of the augmentation ideal of $\mathbf F_p[[\Pi]]$, with $dx=1\otimes(x-1)$. This is finitely generated by the differentials of topological generators of $\Pi$. The auxiliary group acts $R$-linearly by transport of symbols. For $K(m)=\ker(\Pi\to\Gamma_m)$ one has an equivariant exact sequence
$$
          0\longrightarrow K(m)^{\rm ab}/p
            \longrightarrow R_m\otimes_R\mathcal D
            \longrightarrow I_{\Gamma_m}\longrightarrow0 ,                \tag{6}
$$
where the last term is the augmentation ideal in $R_m$. Indeed dualizing the middle gives the continuous crossed homomorphisms to $R_m^\vee$ via evaluation on symbols, sending a functional $u$ to the cocycle $x\mapsto[g\mapsto u(g^{-1}dx)]$ on the regular permutation basis. The dual of the augmentation ideal maps onto the coboundaries up to the harmless sign choice. Shapiro identifies the quotient by the coboundaries with the character space of $K(m)$. Equivalently the left map in (6) sends $x$ to $dx$ on the kernel, contragredient to evaluation of the cocycle at the identity coset after restriction. This also verifies the conjugation action in (6). Every allowed degree-$p$ extension over $H_m$ occurs in this pro-$p$ tower by taking its normal closure over the finite Galois $p$-extension $H_m/H_1$.

The auxiliary group acts trivially on $I_{\Gamma_m}$. Taking the chosen nontrivial multiplicity in (6) therefore identifies $X_m^\vee$ with $R_m\otimes_R L$ for the fixed finitely generated $R$-module $L$ of that multiplicity in $\mathcal D$. Taking multiplicity commutes with scalar extension here by the auxiliary averaging idempotent.

## 3. The error bound for this module

Choose three first principal elements lifting a basis of the first congruence layer and write $X_1,X_2,X_3$ for these elements minus one in $R$. The associated graded of $R_m$ for the augmentation filtration is
$$
                \mathbf F_p[x_1,x_2,x_3]/(x_1^s,x_2^s,x_3^s).
$$
Indeed successive $p$-th powers generate the successive layers, so the three group elements generate $\Gamma_m$. Their commutators are in the second principal group, generated by $p$-th powers, whence commutators of the $X_i$ lie in the $p$-th augmentation power. Also $X_i^s=0$ in $R_m$. These observations give a graded surjection from the indicated truncated ring. The dimensions are both $s^3$ since the augmentation ideal of a finite $p$-group is nilpotent. Passing to the inverse limit gives the ordinary polynomial ring as associated graded of $R$, taking the inverse limits of the filtration steps. Indeed each finite quotient has the ordered monomial basis of exponents below $s$, and truncation to smaller quotients just removes out-of-range monomials. The filtration is complete and separated.

Consequently $R$ is a domain and is left and right noetherian. For the latter, choose lifts of finitely many homogeneous generators of the initial ideal of any left ideal, using the noetherian graded ring. Subtraction of leading terms in strictly increasing degrees expresses every member in their span since the successive coefficients converge in $R$. The same proof works for right ideals. Any two nonzero principal right ideals meet nontrivially. Otherwise for $fR\cap gR=0$ with $f,g$ nonzero one obtains the direct sum of the right ideals $g^i f R$ for $i\ge0$ inside $R$, contrary to the ascending chain condition. The left version follows identically.

For fixed $0\ne f\in R$ of initial degree $d$, multiplication on either side by $f$ on $R_m$ has rank at least $(s-d)^3$ when $s>d$. In fact on the span of ordered monomials of individual exponents $<s-d$ no initial product can be lost by truncation. Thus the kernel and cokernel dimensions are $O_f(s^2)$.

Choose a maximal left-linearly independent subset $e_1,\ldots,e_k$ of a fixed finite generating list of $L$, and denote the remaining generators by $y_j$. For each such generator there is a relation
$$
                 a_j y_j=\sum_h b_{jh}e_h,\qquad 0\ne a_j\in R .
$$
After passage to $R_m$, the cokernel of the map $R_m^k\to R_m\otimes_R L$ given by the $e_h$ has dimension $O(s^2)$ by the preceding multiplication estimate for the $a_j$. For its kernel, choose a single nonzero $c\in R$ with $b_{jh}c\in a_j R$ for all pairs. This is possible by successive common right multiples. Put $b_{jh}c=a_j d_{jh}$. There is a left-linear map $L\to R^k$ taking $e_h$ to $c$ in coordinate $h$ and $y_j$ to $(d_{jh})_h$. To check a relation, multiply it by a common nonzero left multiplier making each coefficient of $y_j$ a left multiple of $a_j$. The new relation holds on the proposed images by the independence of the $e_h$ and the displayed equations. Cancellation in the domain proves the original one. Thus the composite from $R^k$ to $L$ and back is right multiplication by $c$ in every coordinate. Reduction gives the $O(s^2)$ kernel bound, including the empty-list case by the cokernel bound. Dualizing proves (5), and (3) implies $k\ge b/2$ on letting $m$ grow.

## 4. Removing any prescribed rational support

Write $\bar J$ for the reduction of $J$ in $R_m$. By saturation its codimension is $h(J)$. For the dual regular module the annihilator of $\bar J$ has dimension exactly $h(J)$. Indeed the required functionals vanish precisely on $\bar J^* R_m=\bar J^*$, where $*$ is group inversion extended linearly. Therefore (5) implies
$$
                    \dim X_m[J]\le k h(J)+O(s^2),
                 \qquad \dim X_m=k s^3+O(s^2)
$$
uniformly. By (4) and the lower bound on $k$,
$$
             \dim\mathcal S_C-\dim\mathcal S_C[J]
                       \ge b(s^3-h(J))/2-2bs^3/n-O(s^2).                  \tag{7}
$$

Apply simultaneously a $\mathbf Z_p$-basis of $J$ to the classes in $\mathcal S_C$, viewing them in $\mathcal S_M$. This map has kernel $\mathcal S_C[J]$ by injectivity of the additive map. The preimage of $\omega(\mathcal S_M[J])$ under $\omega$ consists, in $\mathcal S_C$, of classes which become Kummer after subtraction of an element killed by $J$. The simultaneous map on this subspace thus has image contained in the image of the same map on $A_m/pA_m$. This latter image has dimension at most $R(J)$ since reduction of $A_m[J]$ contributes to the kernel and that sublattice is saturated. The Kummer identification uses the absence of $p$-primary torsion in the chosen sibling types as in the higher rank alternative. The remaining codimension in $\mathcal S_C$ is exactly $\dim D(J)$. Combining with (7) proves (1).

For $P\subset\Gamma_m$ use the left ideal generated by $g-1$ for $g\in P$. Its quotient is the permutation lattice on the cosets, so it is saturated. Restriction from the fixed field takes full Selmer classes into the $P$-fixed part, and every $p$-torsion Tate–Shafarevich class there has such a lift.

For the terminal character assertions let $\Omega$ be a coefficient-Galois stable set of characters of $G$. Take $J$ to be the intersection with $\mathbf Z_p[\Gamma_m]$ of the rational left ideal generated by the complementary Fourier idempotent of $\mathbf Q_p[G]$. It is saturated and has $h(J)=s^3|\Omega|/p^3$ by freeness over the terminal group algebra. In characteristic zero the annihilator retains exactly the characters in $\Omega$. For the semisimple rank take $\Omega$ to be the zero character and the $(p+1)(p-1)$ nonzero nilpotents, so $|\Omega|=p^2$. For (2) take the actual rational support, so $R(J)=0$. This proves the stated consequences.
