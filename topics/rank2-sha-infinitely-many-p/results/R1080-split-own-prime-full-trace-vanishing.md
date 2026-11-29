# R1080: The complete split own-prime trace vanishes

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**已证明。** 对原 $K=\mathbf Q(\sqrt{-43})$、重复 CM 角色、$p\parallel q-1$ 的完整原始源，其自身辅助素数处的整未分歧值 $y$ 为零。结论不判全域第一导数为零。实际判据与格见 [R1080](R1080-first-ring-class-derivative-usual-selmer.md)。

Use the original field $K=\mathbf Q(\sqrt{-43})$, curve $389{\rm a}1$, weights $(2h,h,h)$, source lattices, ordered ray labels and tame test vectors of the first-ring-class-derivative note. Let $q=\mathfrak q\bar{\mathfrak q}$, $v_p(q-1)=1$, $q\nmid Np$, and $w\mid\mathfrak q$ in $C_q$. Write $L=(C_q)_w$, $C=C_p$, $m=(q-1)/p$ and $k=\mathbf F_{p^2}$. The integral unramified value of the original class is $y\in T/(F-1)T$, with $F=T({\rm Fr}_L)$. Under the single Jordan block and $v_p\det(F-1)=1$, reduction identifies this with $V/(F-1)V$. We evaluate this local value. A global first derivative can have other localizations.

## A compactly supported test on a genuine curve

The first CM input has an ordered $\mathfrak q$-ray label, the second a $\bar{\mathfrak q}$-ray label. Before taking their ratio, label the two dual bases $b_d,c_d$, $d\in C$, using the same diamond translations. Thus the coefficient at the identity of the ratio pulls back to
$$
 \delta=\sum_{d\in C} b_d\boxtimes c_d .
$$
These vectors are the images of the single-ray dual bases under the duals of the actual integral Hecke quotients, with the fixed tame degeneracies. Use Marannino, Theorem 3.5, Notation 3.8 and Corollary 3.16, choosing the equal-embedding inducing line on the two legs. Common inversion of all basis indices leaves the sum unchanged.

On $G_L$ the two ray permutations are equal since the ratio cuts out $C_q$. Their common character $\chi$ is unramified since the $\bar{\mathfrak q}$ ray is unramified at $\mathfrak q$. The group $\Delta=(\mathbf Z/q)^\times$ acts freely on the generic affine modular curve $Y=Y_1(Nq)$ and diagonally on $Y^2$. The $p$-part of $\Delta$ maps isomorphically to $C$. Use the inverse to view $\chi$ as a diamond. Twist $Y$ and $Y^2$ by the inverse of the common shift on their cohomology, taking the simultaneous twist on the product. Denote the covers by $Y^\chi\to Y_1(N(q))$ and $\Pi:P^\chi\to W_q$. Their geometric maps are the original ones. This specification fixes the geometric twist also in the primed Hecke convention.

The single labels $b_1,c_1$ on the twisted product have only unramified CM scalar actions. A residue extension of degree prime to $p$ suffices to trivialize their residual scalars. Indeed $\psi((a))=a^{h+1}$ with $2(h+1)=p+1$, so for split $q\equiv1\bmod p$ both conjugate roots reduce to the same $\epsilon_q\in\{1,-1\}$. Tate factors are trivial modulo $p$ at $q$. This extension detects $y$: one tests with a dual vector fixed already over $L$, and restriction of an unramified scalar class multiplies its Frobenius value by the residue degree.

For a geometrically connected nonproper curve and lisse residual coefficient sheaf $\mathscr S$, $H_c^0(\bar Y,\mathscr S)=0$. The compactly supported Hochschild–Serre sequence gives a unique arithmetic lift of every invariant geometric class in $H_c^1(\bar Y,\mathscr S)$. This applies to $b_1,c_1$ on the twist and to a first-leg test $a$ dual to the Frobenius-coinvariant line. The Tate factors in the pairing may equivalently be kept throughout.

The geometric equality
$$
 \Pi^*\Pi_*(b_1\boxtimes c_1)=m\delta
$$
sums over every diamond, including the $m$ indistinguishable labels in the prime-to-$p$ kernel. Pullback identifies the compactly supported geometric $H_c^2(W_q)$ with the invariant upstairs $H_c^2$, also modulo $p$. Indeed the product has no compactly supported cohomology in degrees below two by Künneth, so the Cartan–Leray edge map is an isomorphism in degree two over $k$. The arithmetic lift is also unique by the same low-degree vanishing. Hence $m^{-1}\Pi_*(b_1\boxtimes c_1)$ is the precise balanced test downstairs.

The fibre product of $\Pi$ with Marannino's $\iota_q:Y_1(N(q))\to W_q$ is $Y^\chi$ with its common $q$-generator. Write $\mu:Y^\chi\to Y_1(N(q))$. Finite étale base change, the projection formula and the diagonal Gysin map give the class
$$
 m^{-1}\,{\rm tr}_{Y^\chi/L}
 \big\langle {\rm Det},(\pi_2\mu)^*a\smile b_1\smile c_1\big\rangle
 \quad\in H^1(L,k).                                           \tag{1}
$$
All three arithmetic compact-support lifts and all original tame tests enter here. The degree-three trace on a curve lowers degree by two. Indeed cup the arithmetic diagonal cycle class with the dual tests on $Y_1(N(q))\times W_q$ and push to the base. In the Hochschild–Serre filtration the push is contraction with the degree-one Abel–Jacobi class. Higher base filtration cannot contribute to $H^1$. Under Shapiro the identity coefficient at $G_L$ is restriction to the specified $w$. Thus (1) evaluates the local class on $a$, with the fixed unit from the normalization of Proposition 3.22 and Theorem 3.24; a ring-class translation preserves this unramified local value. The initial geometric formula has exactly the coefficient $m^{-1}$. This keeps the downstairs diagonal and its $\pi_2$ throughout.

## The two Igusa components

For the ordered rays at $\mathfrak q$ enlarge $L$ by the prime-to-$p$ cyclotomic inertia if necessary. Over the strict henselization the marked curve has Gross's regular semistable model: the inertial kernel agrees with that for the full $\zeta_q$ model, since $C_q$ already supplies its $p$-part. The stable pointed model descends with its arithmetic Frobenius. In particular one avoids an unramified extension of residue degree $p$ even when the original local ring-class line and the cyclotomic line differ by an unramified twist. Gross, Propositions 7.1–7.2, gives two smooth normalizations $I,I'$ crossing at supersingular nodes, with thickness one at our fine level. The arithmetic tame inertia is trivial on $I$ and is the inverse diamond on $I'$. Both components and the maps forgetting the Igusa marking are preserved by the unramified descent.

We explain the specialization of the inputs of (1). The original prime-to-$q$ Tate module local system is lisse at the interior nodes. At a cusp the smooth horizontal pair has only tame horizontal coefficient monodromy: adjoining roots of unity and the successive $p^n$-th roots of the Tate parameter trivializes each finite coefficient, compatibly in the vertical direction. Thus extension by zero at the separate cuspidal sections produces no vertical vanishing cycles there. Equivalently the sheaf is tamely ramified along a relative strict normal crossings divisor on the smooth cusp neighborhoods. The compact-support specialization sequence injects the special $H_c^1$ into geometric generic $H_c^1$ and maps their difference into the direct sum of the node fibres $\mathscr S_s(-1)$. The first assertion uses that the vanishing cycles have no degree zero. Over the fraction field Picard–Lefschetz sends each residue to the boundary of its node fibre, multiplied by the edge thickness. This boundary is injective for compact supports, by the normalization exact sequence and the vanishing of $H_c^0$ on the two open normalizations. In parabolic cohomology one may also use that the positive symmetric-power local systems have no geometric constant sections here: the auxiliary good-level torsion monodromy is full special linear, and adjoining the Igusa marking preserves this since its cover is totally ramified at a supersingular point, where the prime-to-$q$ level covering is étale. The ordinary-double-point variation formula with a lisse coefficient tensors the constant formula by its fibre.

Every integral characteristic-zero single label $b_d,c_d$ is fixed by the semistable inertia, since its finite ray inertia has been killed. Therefore its node residues vanish rationally and hence integrally, since their target is free. It extends to special-fibre cohomology. The first input is pulled back from good reduction and specializes without a condition on its integral Frobenius lift. After reduction the specialized classes are Frobenius invariant on the indicated twist. The injectivity and the uniqueness of the arithmetic compact-support lifts identify (1) with the specialized trace. The relative trace specializes by the fundamental class. The special fibre is reduced, so the trace is the sum of the traces over its two normalizations, each with multiplicity one. Equivalently normalization gives the sum on geometric $H_c^2$ since nodes have dimension zero, and over the residue field of cohomological dimension one the arithmetic $H_c^3$ trace is the induced map on $H^1$ of geometric $H_c^2$. Graph classes need not vanish as classes for this assertion.

There is an independent weight proof for the two CM inputs which avoids a property of the compact-support boundary map. Work at a sufficiently high finite residue field so the finitely many labelled nodes and ray coordinates are fixed, without using this extension to test the final mod-$p$ value. The integral residue map
$$
 H_c^1(Y_{\bar\eta},\mathscr S_h)\longrightarrow
 \bigoplus_{s\ {\rm node}}\mathscr S_{h,s}(-1)
$$
is Weil equivariant. In the cohomological convention the bottom CM character in the compactly supported dual has pure weight $h+1$, with any Tate twist common to both sides suppressed. This follows either from its two algebraic Hecke eigenvalues or from purity of the proper cuspidal representation. Finite ray translates and unramified diamond twists do not alter this weight; after the chosen Frobenius power each single-label line has this weight. On the right, each node corresponds to an elliptic curve over a finite residue field, its degree-$h$ symmetric power has pure weight $h$, and the indicated twist contributes two. Thus no eigenvalue on a CM line equals an eigenvalue in the node target, and its residue vanishes in characteristic zero. These two weights can equivalently be read after applying the same dual and Tate shift throughout. The target is a free integral lattice, so the original integral residues already vanish. This is applied before reducing modulo $p$: the two weights need not be distinguishable after reduction. In particular any subsequent residual normalization calculation keeps the integral node condition without relying on a residual weight separation. This argument applies also on a model with proper tail components.

Let $r_i:I_i\to X_1(N)$ denote the actual Igusa cover of degree $mp$, with cusps removed on both sides for compactly supported cohomology. In either component the two old degeneracies factor through $r_i$: they give the identity and relative $q$-Frobenius in one order, or with their dual isogeny and the old diamond in the other order. This follows by quotienting by the connected or the étale kernel; the composition of Frobenius and Verschiebung is $[q]$. Let $B_i,C_i$ be the actual operators on the two bottom CM lines $b_0,c_0$ obtained after factoring out $r_i^*$ in
$$
 {\rm pr}_1^*-\psi(\mathfrak q)q^{1-\nu}{\rm pr}_q^*,\qquad
 {\rm pr}_1^*-\psi(\bar{\mathfrak q})q^{1-\nu}{\rm pr}_q^* .
$$
The maps include their stated isogeny on the symmetric-power coefficients. The dual norm diagram of Marannino, Theorem 3.5 and preceding formula (ii), gives
$$
 \sum_{d\in C}b_d|_i=r_i^*(B_i b_0),\qquad
 \sum_{d\in C}c_d|_i=r_i^*(C_i c_0).
$$
Each operator preserves its indicated integral rank-one CM line. On it the ratio of the two geometric maps reduces to $\epsilon_q$, since geometric Frobenius and its dual act by the same sign modulo $p$, $q\equiv1\bmod p$, and the old $q$-diamond has character $\chi_K(q)=1$. Good isogenies commute with the fixed tame degeneracies. Thus both $B_i,C_i$ act by elements of $p\mathcal O$.

On $I$ arithmetic inertia is trivial and permutes the $b_d$ transitively, so all their restrictions coincide. Therefore
$$
 b_1|_I=r_I^*((B_I/p)b_0),\qquad r_{I,*}(c_1|_I)=m C_I c_0.
$$
The division in the first identity is on the good-level line and is integral. Rational equality implies integral equality since $H_c^1$ of a free lattice on the open curve is torsion-free, by the coefficient exact sequence and $H_c^0=0$. For the second identity use $r_I^*r_{I,*}=\sum_{\Delta}d^*$ and the trace identity; as a curve correspondence the sum of the graphs holds at the ramification points also, with their correct multiplicities. The map $r_I^*$ is rationally injective, and the good-level $H_c^1$ is torsion-free. Thus the second identity entails no division by $p$, and its right side reduces to zero. The first-leg class also factors through $r_I$ under $\pi_2\mu$. The determinant contraction is compatible with all the indicated coefficient identifications. Projection to $X_1(N)$ kills the whole $I$ contribution to (1).

On $I'$ arithmetic tame inertia is the inverse diamond. The $c$-ray is unramified at $\mathfrak q$, so all $c_d|_{I'}$ are equal. Exchanging the factors gives
$$
 c_1|_{I'}=r_{I'}^*((C_{I'}/p)c_0),\qquad
 r_{I',*}(b_1|_{I'})=m B_{I'} b_0 .
$$
Again the second factor vanishes modulo $p$, and projection kills the complete $I'$ contribution. The arithmetic identities follow from the geometric ones by the uniqueness of compactly supported lifts. Thus the split auxiliary prime's own unramified value is zero in this original repeated-root situation. This leaves the global first derivative to be evaluated at a different prime.

Primary sources: [Marannino, Theorem 3.5, equations (3.5)–(3.7), Proposition 3.22 and Theorem 3.24](https://link.springer.com/article/10.1007/s40687-026-00651-w). [Gross, Propositions 5.2, 7.1 and 7.2](https://www.math.purdue.edu/~tongliu/seminar/Mlift/Gross.pdf). [SGA 7 II, Exposé XV, §§2–3, especially Proposition 3.3.5](https://grothendiecksga.com/read/sga7/fr/15-3.html).

Bibliography: Benedict H. Gross, *A tameness criterion for Galois representations associated to modular forms (mod p)*, Duke Mathematical Journal 61 (1990), 445–517, Propositions 7.1–7.2. Luca Marannino, *Diagonal cycles and anticyclotomic twists of modular forms at inert primes*, Research in the Mathematical Sciences 13, article 70 (2026), Theorem 3.5 and (3.5)–(3.7). SGA 7 II, *Groupes de monodromie en géométrie algébrique*, LNM 340 (1973), Exposé XV, Proposition 3.1.2 and §3.3. The proof above applies these local models to the actual integral compact-support tests before reduction modulo p.
