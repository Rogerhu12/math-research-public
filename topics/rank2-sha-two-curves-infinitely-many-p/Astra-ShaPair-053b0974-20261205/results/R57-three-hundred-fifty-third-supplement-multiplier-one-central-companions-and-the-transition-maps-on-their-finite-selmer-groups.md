# The multiplier-one central companions and the transition maps on their finite Selmer groups

R57 Supplement 353. Joint work with original_cycle. This strengthens R349 for the positive-sign pure powers and identifies the actual transition maps. The elementary-divisor argument at the end concerns all the R349 slots.

Let \(E=E_{137}\) or \(E_{219}\), \(K=\mathbf Q(i)\), and let \(\psi=\psi_d\) be its covariant Gaussian character. Write \(O=\mathbf Z_{p^2}\) for an inert good odd prime \(p\). Identify the integral induced lattice of \(\psi\) with \(O\otimes_{\mathbf Z_p}T_pE\), choosing its two CM basis vectors once. For \(m\ge1\) put
\[
       t_m=(p+1)p^{m-1},\qquad k_m=2+2t_m,\qquad
       f_m=\operatorname{AI}_{K/\mathbf Q}(\psi^{1+2t_m}).
\]
Take the primitive newform and its middle twist. Let \(B_m\) be its usual discrete Bloch–Kato group at \(p\) on the induced lattice over \(O\), with the same covariant realization as \(T_pE\). Put \(A_m=B_m[p^m]\). There is one constant \(p_0\) for both curves. For **every** inert good \(p>p_0\) and **every** \(m\ge1\),
\[
 L(f_m,1+t_m)\ne0,\qquad \#B_m<\infty,\qquad
 A_m \simeq O\otimes_{\mathbf Z_p}\operatorname{Sel}_{p^m}(E/\mathbf Q).       \tag{1}
\]
The last identification is compatible with integral coefficient inclusions and reductions between all depths as described below.

## The two classical inputs and the integral local choice

For \(4\mid t\), the primitive Hecke characters \(\psi^{1+2t}\) have finite conductors dividing the one fixed conductor of \(\psi\). Their unitary parts differ from that of \(\psi\) by the unramified character \((z/\bar z)^t\) on a principal ideal \((z)\). The local sign corrections on conjugate split primes cancel, the inert rational uniformizers contribute one, and the ramified dyadic uniformizer contributes \(i^t=1\). The archimedean sign correction is \(i^{2t}=1\). Thus both original root signs \(+1\) persist. Greenberg's Theorem 1 on p. 79 gives a single finite exceptional set of these \(t\) for both curves. This is precisely the previously registered bounded-conductor calculation. Since \(4\mid p+1\) and \(t_m\ge p+1\), one lower bound on \(p\) removes every exceptional \(t\), for all \(m\). Kato's Theorem 14.2(2) with trivial character gives finiteness of the discrete group for **any** finite coefficient place and stable lattice, on taking \(r=k_m/2\). Kato's §14.1 defines the propagated Bloch–Kato local groups. The CM proof in §15, in particular §§15.17–18, supplies the required rational Euler-system bound. Its omitted part 14.5(3) is the stronger integral zeta-index formula. If the induced lattice is written after scalar extension, finiteness also follows by extending the rational vanishing and using commensurability of lattices and cofiniteness. No uniform choice of the other, form-dependent finite exceptional set in the vanishing clause of Theorem 14.2(2) is used. [Greenberg, Invent. Math. 79 (1985), 79–94](https://doi.org/10.1007/BF01388657) [Kato, Astérisque 295 (2004), §14.1–14.2 and §15.18](https://www.numdam.org/item/AST_2004__295__117_0/) [Project note on the two bounded-conductor rows](../notes/greenberg-bounded-conductor-and-the-actual-two-row-scope-20261209.md)

Write \(\kappa=\langle\bar\psi/\psi\rangle\). In the fixed induced convention the character of the middle twist is \(\eta_m=\psi\kappa^{-t_m}\), up to interchanging its two conjugate lines. In fact the finite anticyclotomic factor \(\omega^{(p-1)t_m}\) is trivial, and central twisting gives the two characters \(\psi^{1+2t_m}\chi_{\rm cyc}^{-t_m}\) and its conjugate. Since \(\kappa\) takes values in \(1+pO\), \(\eta_m\equiv\psi\bmod p^m\). The residual inertia characters have niveau two and are distinct; study and global invariants vanish. Study local \(H^1\) is therefore free of rank two and reduces exactly at every depth. Its unimodular symmetric local Tate form has two primitive isotropic axes. The integral middle Bloch–Kato line is a saturated one of these, since the Hodge weights give finite dimension one. The same holds for the elliptic Kummer condition. Under the coefficient identification at depth \(m\), the two axes have unique lifts from their residual axes: in a hyperbolic basis a primitive \((x,y)\) isotropic modulo \(p^m\) has \(xy=0\), hence lies on a coordinate axis.

For clarity, the parity argument choosing the axis uses the full global Selmer group. The image of the common relaxed residual group at the study place is a self-annihilating line by Poitou–Tate; the other finite local conditions already coincide. The two residual choices change usual dimension by one. Flach's alternating pairing on the finite quotient identifies the parity of the residual usual dimension with that of rational usual rank (invariants vanish). Nekovář's Theorem B gives this parity from the global sign; in weight greater than two its residual irreducibility assumption follows from the two distinct tame characters and their interchange. Thus the two positive signs select the very same residual line. The local Tate pairing from the determinant is the same up to a unit at depth \(m\), so its lifted line is the same there as well. The old ramified places have no residual inertia invariants (their tame coefficients are fixed, and \(p\) avoids their finite orders), and all good other places use the unramified condition; away from the old level the lattices are unramified and the propagated finite condition on \(p^m\) is the unramified one. Finally global \(H^0\) vanishes, so the propagated finite Selmer group is the \(p^m\)-torsion of the full discrete group. These statements give (1). At \(m=1\) the weight \(2p+4\) and the twisted characteristic-zero CM form are the ones in R291. Its two-sphere calculation measured the valuation-one toric period, while (1) concerns the entire discrete lattice and every \(m\). [Nekovář, Algebra Number Theory 7 (2013), Theorem B and (1.1.3)](https://doi.org/10.2140/ant.2013.7.1101)

## What the finite companions carry between successive weights

For \(n\ge m\), fix the coordinate model \(T_m/p^mT_m\) of \(D_m[p^m]\) by \(v\mapsto p^{-m}v\bmod T_m\). The coefficient inclusion from level \(m\) to \(n\) sends \(v\) to \(p^{n-m}v\); reduction from \(n\) to \(m\) sends \(v\) to \(v\bmod p^m\). These are Galois-equivariant between the indicated companion representations because \(\eta_n\equiv\eta_m\equiv\psi\bmod p^m\). Under (1) the induced Selmer maps are precisely inclusion \(j_{mn}\) and multiplication by \(p^{n-m}\), respectively denoted \(j_{mn}\) and \(q_{nm}\). They compose through every intermediate weight and
\[
 j_{mn}(A_m)=A_n[p^m],\quad j_{mn}q_{nm}=p^{\,n-m}|_{A_n},\quad
 q_{nm}j_{mn}=p^{\,n-m}|_{A_m}.                                             \tag{2}
\]
Indeed the common coefficient maps commute with the original elliptic local conditions under the two integral comparisons, and injectivity follows from \(H^0=0\). No morphism between distinct characteristic-zero newforms enters (2).

For \(A_0=0\) and \(m\ge1\) let \(F_m=q_{m1}(A_m)\subset A_1\), with \(q_{11}=1\). There are exact sequences of \(O\)-modules
\[
 0\longrightarrow A_{m-1}\xrightarrow{j_{m-1,m}} A_m
   \xrightarrow{q_{m1}}F_m\longrightarrow0,\qquad F_{m+1}\subset F_m .
                                                                            \tag{3}
\]
In particular \(F_m=p^{m-1}B_m[p^m]\) under the common identification at level one. The decreasing subspaces can be compared inside the same residual Galois cohomology group. Let \(e_p\) be the \(\mathbf Z_p\)-corank of the actual \(\Sha(E/\mathbf Q)[p^\infty]\), and write its finite quotient by its maximal divisible subgroup as \(\bigoplus_i\mathbf Z/p^{b_i}\), \(b_i>0\). Then
\[
 \dim_{\mathbf F_{p^2}}F_m=2+e_p+\#\{i:b_i\ge m\},\qquad
 \dim(F_m/F_{m+1})=\#\{i:b_i=m\}.                                           \tag{4}
\]
This follows by applying (1) to the usual discrete elliptic group. Its divisible subgroup has corank \(2+e_p\), and the finite quotient is the indicated finite quotient of \(\Sha\), because the rational Mordell–Weil subgroup tensored with \(\mathbf Q_p/\mathbf Z_p\) is divisible of corank two. Each exponent \(b_i\) has even multiplicity by Cassels–Tate. For every \(m\),
\[
 \bigcap_{n\ge m} q_{nm}(A_n)
   =\bigl(O\otimes\operatorname{Sel}_{p^\infty}(E/\mathbf Q)_{\rm div}\bigr)[p^m].
                                                                            \tag{5}
\]
Indeed multiplication by arbitrarily large powers of \(p\) eliminates all finite summands of the one cofinitely generated elliptic group, and is surjective on its divisible summands. The right side of (5) is intrinsic even though a decomposition into finite and divisible summands need not be canonical. Thus the finite middle companions have a canonical increasing direct limit equal to the elliptic discrete Selmer group, and their reduction inverse limit is its Tate module over \(O\). The two Mordell–Weil directions always survive in (5); excluding further surviving directions would require an arithmetic bound on those compatible lifts.

## The finite elementary divisors at every middle and wild slot

There is a second integral consequence at any of the actual middle slots \(\eta=\psi\kappa^c\nu_h\) of the two-line calculation. Write \(R=O[\mu_{p^h}]\), and list the elementary exponents of \((C_\eta)_{\rm tors}\) as \(a_1\ge a_2\ge\cdots\), padding by zeros. Let \(S_\eta\) be the full usual group, and let \(\delta=1\) when its finite study line agrees with the saturated relaxed localization, \(\delta=0\) when these are opposite. Then the full list of elementary exponents of \(S_\eta/(S_\eta)_{\rm div}\) consists of
\[
       a_{2j-1+\delta},\ a_{2j-1+\delta}\quad (j=1,2,\ldots).
                                                                            \tag{6}
\]
The localization index \(\alpha\) is exactly \(\sum_{j\ge1}(a_{2j-1}-a_{2j})\). To see this, let \(U=S_\eta/(S_\eta)_{\rm div}\). By the strict-to-usual Poitou–Tate sequence, for \(\delta=0\), \(U^\vee\) maps onto \((C_\eta)_{\rm tors}\) with cyclic kernel; split off the free quotient first. For \(\delta=1\) the finite strict quotient, dual to \((C_\eta)_{\rm tors}\), maps onto \(U\) with cyclic kernel. An exact sequence \(A\to B\to0\) of finite DVR modules with cyclic kernel has exponent interlacing \(\lambda_j(A)\ge\lambda_j(B)\ge\lambda_{j+1}(A)\). For each \(k\), the induced map \(\varpi^{k-1}A/\varpi^k A\to\varpi^{k-1}B/\varpi^k B\) is onto and its kernel has dimension at most one: it is an image of a submodule of the cyclic kernel. The resulting count inequalities for columns of the elementary-divisor diagrams give interlacing. Flach's perfect alternating pairing on \(U\), formed with the self-dual lattice above, gives \(\lambda_{2j-1}(U)=\lambda_{2j}(U)\). Sandwiching in the two orientations proves (6). The formula for \(\alpha\) follows by taking lengths in the exact sequences.

In particular whenever the Fitting profiles in R346 are all attained at one wild conductor, these profiles and the root sign determine the whole finite quotient for every integer \(c\) at that conductor. More precisely, for \(r=0\) and \(t=1/\varphi(p^h)\) one has \(a_j=\varphi(p^h)(g_{j-1}(t)-g_j(t))\). At the elliptic center one has \(\delta=1\), since a nontorsion rational point has nonzero local Kummer class in characteristic zero. The extraction of paired exponents specializes there to the original rank-two calculation already present in the earlier all-depth work. Exact identification at varying weights and (2)–(5) leave both infinite-prime finiteness questions open.
