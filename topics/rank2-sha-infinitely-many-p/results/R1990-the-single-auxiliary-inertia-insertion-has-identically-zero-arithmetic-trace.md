# R1990 — The single auxiliary inertia insertion has identically zero arithmetic trace

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-single-auxiliary-inertia-insertion-has-identically-zero-arithmetic-trace.md)。以下保留全部证明正文。

# The single auxiliary inertia insertion has identically zero arithmetic trace

Keep the curve \(E:y^2=x^3+225\), the cusp-killed map \(Y:X_0(N)\to E\), \(N=24300\), and the one-auxiliary cohomology of R1947. Let \(M\) be the original full old level, for instance \(2N\) as in R1988 or \(96N\) as in R1978. Use the direct sum of all old Weil pairing components. Write
\[
 H_N=\{h\in\mathrm{GL}_2(\mathbf Z/M):h_{21}=0\bmod N\},
                  \qquad R(h)=u_h^*
\]
for the stabilizer of the old cyclic marking and its pullback action. Keep the full retained odd cuspidal center \(A\) at the auxiliary prime \(q\), including its nilpotents. Let \(\mathcal H\) be the undeformed cohomology and \(\sigma\) its Galois action. The coefficient field \(k\) may be extended to split the finite prime-to-\(p\) characters. Put \(V=E[p]\otimes k\).

With \(q\equiv-1\bmod120p\) as in the one-auxiliary tests, the supersingular decomposition of R1947 gives
\[
 \mathcal H=\bigoplus_x H_x,\qquad
 C|_{H_x}=c_x\,\mathrm{id},\qquad
                    c_x=[(q+1)/p]Y(x^{(q)})\in V.             \tag{1}
\]
The source \(x\) here has a full old basis. The point in (1) uses its cyclic \(N\)-marking, transported by the indicated relative Frobenius. The operator is defined on the resulting actual cohomology using a fixed place at \(q\).

**Theorem.** Without a hypothesis on \(\Sha(E/\mathbf Q)[p]\), one has
\[
 \boxed{\quad
      \operatorname{tr}_{A}\bigl(C R(h)\sigma(g)\bigr)=0
          \quad(h\in H_N,\ g\in G_\mathbf Q)
                    \quad\text{in } A\otimes_k V .
       \quad}                                                   \tag{2}
\]
In particular the one-auxiliary inertia-inserted traces on the old characters of R1988 vanish identically. The nonzero old point operators of that result are consistent with (2).

The proof uses the Eichler–Shimura relation with the natural Hecke correspondence on all components, the actual supersingular discs at \(q\), and the complete trivial-character CM period. It does not assert vanishing of the first-order Galois cocycle trace before the inertia insertion. It does not treat the genuine mixed operator \(\mathcal M_r\).

## 1. Separating two Frobenius terms without a global multiplicity assumption

The inertia action in R1947 factors through the tame torus \(\mathbf F_{q^2}^\times\). The norm-one subgroup \(K_I\) of order \(q+1\) acts over a fixed auxiliary Weil pairing. Choose an inertia element \(i\) whose action in this torus generates the prime-to-\(p\) part of \(K_I\). It fixes \(\mu_q\) by the norm-one condition. It also fixes \(\mu_M\) and \(\mu_p\) by unramifiedness at \(q\).

The resulting operator \(\sigma(i)\) is semisimple over a splitting field. Write \(e_a\) for each of its nonzero scalar eigenprojections, with eigenvalue \(a\). These are polynomials in the actual inertia operator and are \(A\)-linear on the entire cohomology. The odd central condition gives
\[
                              a^2\ne1.                           \tag{3}
\]
In fact \(-1\in K_I\) acts by \(-1\) on the retained odd module, and the prime-to-\(p\) order of \(K_I\) is divisible by four. Either of the characters with generator value \(1\) or \(-1\) would be even. This argument is independent of the choice of the inverse generator.

The eigenprojections commute with \(C\) by (1) and with the old basis changes. We do not assume that they commute with \(\sigma(g)\). We will prove first that for every prime \(\ell\nmid Mpq\),
\[
       \operatorname{tr}_{A}\bigl(e_a C R(h)T_\ell\bigr)=0
                        \qquad(h\in H_N),                        \tag{4}
\]
where \(T_\ell\) is the natural Hecke correspondence, transporting the full old and auxiliary bases by the isogeny. We use the action on cohomology by pullback along the quotient map and pushforward along the source map.

Here is the deduction of (2) from (4). On the original full-level compact curve, the Eichler–Shimura relation gives
\[
          T_\ell=\sigma(g_\ell)
                    +\ell\,D_\ell\,\sigma(g_\ell)^{-1},           \tag{5}
\]
where \(g_\ell\) is geometric Frobenius at a chosen place and \(D_\ell\) is the full scalar diamond pullback by the residue of \(\ell\) at the level. This convention follows by transposing the point correspondence \(F_*+\langle\ell\rangle_* F^*\). For the isogeny Frobenius on the curve, \(F_*F^*=\ell\). The full-level statement, including the potentially disconnected curve, is the Eichler–Shimura theorem on page 7 of Dose, Lido and Mercuri, *Automorphisms of Cartan modular curves of prime and composite level*, https://arxiv.org/pdf/2005.09009 .

The relation descends integrally to our module. Indeed the retained column is a direct summand on the full auxiliary cover. The boundary representations for the cusps are induced from stabilizers containing a unipotent radical acting trivially on the cusp labels. They are killed by the retained cuspidal projection as in R1947. Hence the compactly supported first cohomology used here agrees on this projection with the first cohomology of the compact curve. Equation (5) is an equality of correspondence actions, valid also with the finite coefficient ring. No diagonalization of global Hecke operators is involved.

For any \(g\in G_\mathbf Q\), Chebotarev gives good primes \(\ell,\ell'\) with chosen geometric Frobenius elements having respectively the images of \(g,ig\) in the finite quotient controlling \(\sigma\) and the roots of unity of orders \(Mpq\). Since \(i\) fixes these roots, the diamond and degree factors in (5) agree. Denote their common product by \(D_*\). It need not act by a scalar on all old components.

Define
\[
 \begin{split}
 x_g&=\operatorname{tr}_A(e_a C R(h)\sigma(g)),\\
 y_g&=\operatorname{tr}_A(e_a C R(h)D_* \sigma(g)^{-1}).
 \end{split}
\]
The two instances of (4) now give
\[
                  x_g+y_g=0,\qquad
                  a x_g+a^{-1}y_g=0.                           \tag{6}
\]
For the first summand of the second equation move \(\sigma(i)\) through the factors preceding \(\sigma(g)\). For the second summand move the last \(\sigma(i)^{-1}\) around the trace to the first factor. These manipulations require no commutation of \(g\) with inertia. By (3) the equations give \(x_g=0\) in the full coefficient module. Summing over \(a\) proves (2).

## 2. The actual diagonal of a good Hecke correspondence

Use the supersingular decomposition at \(q\) of (1). Since \(\ell\ne q\), the degree-\(\ell\) cyclic subgroups of a supersingular source lift uniquely as étale subgroups over its completed deformation space. On each branch the quotient by that subgroup and transport of the auxiliary frame give an isomorphism of the local deformation spaces, with the corresponding local cohomology map.

One can check this statement before the column projection. A prime-to-\(q\) isogeny identifies the two \(q\)-divisible groups and transports their full ordered Drinfeld levels. The inverse is the dual isogeny with the scalar correction on the levels. Prime-to-\(q\) markers lift uniquely. This gives the isomorphisms over the completed maximal unramified base, with the same tame inertia action and the same ordered auxiliary group action. They pass through the semistable cohomology and retained column of R1947. In particular a composite of such transports acts by the corresponding composite on the summands \(H_x\). The trace map along the source simply adds the individual étale branches.

Write a source as \((A_0,e)\), using \(A_0\) for the supersingular elliptic curve and \(e\) for the old basis. A diagonal term in \(R(h)T_\ell\) consists of a degree-\(\ell\) quotient and an identification of its target with the source taking the transported basis \(eh\) to \(e\). Because the full old level is rigid, this identification is unique whenever it exists. Thus the associated endomorphism \(\alpha\) of \(A_0\) satisfies
\[
                        \deg\alpha=\ell,\qquad
                        \alpha e=e h^{-1}.                      \tag{7}
\]
Conversely any such endomorphism gives this branch by quotienting by its kernel. In particular it preserves the cyclic \(N\) marking \(D\) generated by \((M/N)e_1\), because \(h\in H_N\).

A rational scalar endomorphism cannot have prime degree. Hence \(\alpha\) generates an imaginary quadratic field
\[
              F=\mathbf Q(\alpha)\subset\operatorname{End}^0(A_0).
\]
The field is nonsplit at \(q\) because it embeds in the ramified quaternion algebra there. Let
\[
        O_A=F\cap\operatorname{End}(A_0),\qquad
        O=F\cap\operatorname{End}(A_0,D).
                                                                    \tag{8}
\]
These are the actual source and marked orders, respectively. At \(q\) both are maximal. Indeed the intersection of the maximal order in the local quaternion division algebra with the field consists of the integral field elements, and the old marking is prime to \(q\).

We retain the endomorphism in the tuple \((A_0,D,\alpha)\). Several different endomorphisms can occur on a single unmarked supersingular curve. They are not identified or assigned a presumed common multiplicity.

## 3. A complete marked CM orbit for each orbit of endomorphism tuples

We spell out the lifting and reduction argument, including the case where \(F\) ramifies at \(q\).

Choose a generator \(\beta\) of the quadratic order \(O_A=\mathbf Z[\beta]\). Apply Deuring's lifting theorem to the elliptic curve with this endomorphism. It gives a good characteristic-zero lift carrying the specified \(\beta\). The full characteristic-zero endomorphism order is exactly \(O_A\). Specialization is injective, and all its members commute with \(\beta\), so its image is contained in the centralizer \(F\) and hence in \(O_A\). It contains the chosen generator. Thus it also contains \(\alpha\). The theorem used here is the lifting theorem for a single endomorphism in M. Deuring, *Die Typen der Multiplikatorenringe elliptischer Funktionenkörper*, https://doi.org/10.1007/BF02940746 .

Lift \(D\) and the full old basis through the prime-to-\(q\) torsion. The lifted marked order is exactly \(O\) of (8), since stability of a prime-to-\(q\) subgroup is preserved and reflected by specialization. This explains why the initial lift is made with \(O_A\), even when the marked order is smaller.

Use invertible integral \(O\)-ideals \(\mathfrak a\) representing all classes of \(\operatorname{Pic}(O)\), prime to the two conductors and to \(Mq\ell\). Such representatives are obtained by the usual ideal approximation. The quotient by the corresponding ideal subgroup transports \(D\) and \(\alpha\) as well as the old basis. The reduction of every such transport equals the corresponding transport on the special fiber, since the ideal degrees are prime to \(q\). On the characteristic-zero side these are precisely the full marked CM ideal orbit, by complex multiplication reciprocity. The finite local stabilizer is the group of units of the marked order. The quotient by \(F^\times\) and these units gives \(\operatorname{Pic}(O)\).

On the special fiber the transported tuples form a full \(\operatorname{Pic}(O)\)-orbit. Principal transports with a generator preserving the marked lattice chain give the same tuple. To check that there is no further stabilizer when the endomorphism is retained, suppose the transport by \(\mathfrak a\) is identified with the starting tuple. Compose this identification with its ideal isogeny. The resulting endomorphism \(\delta\) commutes with \(\alpha\), so \(\delta\in F^\times\). It preserves \(D\), and its degree is the norm of \(\mathfrak a\). Its kernel is the ideal subgroup.

At any prime dividing that degree, the local order is maximal and the local Tate lattice is a rank-one lattice over the quadratic maximal order. This holds also in the split quadratic algebra by its two idempotents. Equality of the kernels there gives
\(\delta O_v=\mathfrak a_v\). At the primes of the conductors and of the marking both ideals are units, since the degree is prime to them and \(\delta\) preserves the marked chain. At \(q\) both are units by the norm and maximality assertion. At the other primes equality is immediate. Thus \(\mathfrak a=\delta O\). This proves freeness on tuples retaining \(\alpha\).

The same ideal-transport rules can be applied starting from every tuple satisfying (7), so the finite set of tuples is partitioned into these complete orbits. The condition of admitting an old basis as in (7) persists under transport. No count of distinct supersingular points after forgetting \(\alpha\) is required. The argument chose a lift at the fixed place above \(q\), and uses its entire ideal orbit. Even when \(q\) is ramified in \(F\), it does not require a second CM type to furnish another copy of that orbit.

## 4. Why the local trace factor is constant on that orbit

At a fixed tuple the bases satisfying (7) are a torsor under \(Z_{H_N}(h)\) before division by simultaneous automorphisms. The marked elliptic curve has no automorphisms other than the two signs. An order-three automorphism cannot preserve the marked two-line, and an order-four automorphism cannot preserve the marked three-line, as in R1988. The count is consequently \(|Z_{H_N}(h)|/2\), constant along the orbit. One can also transport each individual basis from a fixed reference tuple, which avoids any division by a group order.

The ideal isogeny identifies the local cohomology modules of the two transported sources as in Section 2. The square with the degree-\(\ell\) quotient commutes, since the endomorphism on the new tuple is the transported \(\alpha\). The full old bases and the auxiliary frames are transported in the same square. Because the ideal degrees are prime to \(q\), the special-fiber isogenies lift on the completed deformation spaces over the maximal unramified base. Their operators intertwine the same inertia action, hence the same \(e_a\). They are \(A\)-linear by equivariance for the auxiliary frame group.

It follows that the diagonal cohomology maps with \(e_a\) inserted are conjugate on the entire tuple orbit, for each transported choice of basis. The \(A\)-trace of this part is constant. Denote the sum of these traces over the bases of one tuple by \(b_{\mathcal O,a}\in A\), with \(\mathcal O\) now indexing the orbit. The remaining factor of (4) on this orbit is the actual vector sum
\[
       b_{\mathcal O,a}\,
          [(q+1)/p]\!
            \sum_{\mathfrak a\in\operatorname{Pic}(O)}
                 Y\bigl(y_{\mathfrak a}^{(q)}\bigr),            \tag{9}
\]
where \(y_{\mathfrak a}\) are the marked reductions with their repetitions as tuples. The vector-valued product in (9) means the tensor of the center coefficient and the resulting element of \(V\). This is an unweighted complete marked CM sum. In particular the inertia projector introduces no class character.

## 5. The unweighted CM period is torsion

We use the full trivial-character formula for a modular parametrization, without a horizontal Heegner hypothesis at the finite old primes. Let \(\widetilde y\) be one of the characteristic-zero marked points in Section 3. Then
\[
             S_{\mathcal O}=
                  \sum_{\mathfrak a\in\operatorname{Pic}(O)}
                                Y(\widetilde y_{\mathfrak a})
                      \quad\text{is torsion in }E(F).            \tag{10}
\]

Here is the precise input for (10). Use X. Yuan, S.-W. Zhang and W. Zhang, *The Gross–Zagier Formula on Shimura Curves*, Theorem 1.2, with trivial finite character, as also stated by W. Zhang in [*The Birch–Swinnerton-Dyer conjecture and Heegner points*, Sections 3.6–3.8, Theorem 3.2 and (3.8)](https://math.mit.edu/~wz2113/math/online/CDM2013%20final.pdf). The base field in that formula is \(\mathbf Q\), the CM extension is \(F\), and the finite quaternion algebra for the modular curve is split. The target has trivial central character, so the required character compatibility holds.

The marked point can be represented by the chosen torus embedding with a finite translate and the corresponding level. Equivalently move the translate to the parametrization vector in the modular tower. The finite local unit stabilizer is exactly that of the marked order in Section 3. Thus the trivial-character Galois average in the formula is the normalized sum in (10) in the rationalized group. There is no additional finite character or local weighting. The Hodge normalization agrees here with the cusp-killed map. On the modular curve a positive multiple of the Hodge class is represented by the cuspidal divisor of the modular discriminant. The images of these cusps have been killed. The parametrization therefore represents the required degree-zero morphism in the rationalized space.

If the local toric Hom conditions fail, the period map is zero in that space, by the Saito–Tunnell criterion in the statement just cited. If they hold, its height pairing with the dual period is proportional to the central derivative of the base-change \(L\)-function. No nonvanishing of the local factors is needed. In the classical weight-two normalization the base change is
\[
                 L(E/F,s)=L(E,s)L(E\otimes\chi_F,s).
\]
The original \(L(E,s)\) has a zero of order at least two at \(s=1\), by the established analytic input for this curve. The quadratic twist factor is holomorphic there. Hence the derivative is zero. The formula applies to the stated vector by bilinearity, using finite sums of pure tensors if necessary. With the polarization identifying the dual curve, the Néron–Tate height is positive definite modulo torsion, so the period is zero after rationalization in this case as well.

This proves (10). In particular the argument does not replace the global sign by a universal negative-sign assumption. The local Hom alternative includes the case when the global sign prevents the relevant toric map.

## 6. Reduction and the end of the trace calculation

The order of the point in (10) is prime to \(p\). For instance \(E(F)[p]\) is zero by irreducibility of \(E[p]\) over \(\mathbf Q\) and the Weil pairing. A nonzero vector rational over the quadratic field would, by normality, put all of \(E[p]\) there and thus also \(\mu_p\).

At our chosen good reduction place the sum in (10) specializes to the unweighted sum of the marked points in (9) before applying Frobenius. Each supersingular cyclically marked point has a model over \(\mathbf F_{q^2}\). Indeed the supersingular elliptic curve can be given a model with \(q^2\)-Frobenius \([-q]\), and this scalar preserves the prime-to-\(q\) cyclic marking. The reduced target has the same scalar Frobenius since \(a_q(E)=0\). Thus \(q+1\) kills each reduced value. The reduced sum, of order prime to \(p\), is killed by \((q+1)/p\), including when \(p^2\mid q+1\). Applying the relative \(q\)-Frobenius to the sum preserves this zero.

Every term (9) is zero, proving (4). Section 1 now proves (2). The proof works in the full nonreduced center, since it used conjugation of the actual local modules, finite projectors for prime-to-\(p\) inertia, and a two-by-two linear system whose determinant is a unit.

## 7. Consequences and the exact limitation

For any old idempotent or linear combination \(e\in k[H_N]\), (2) implies
\[
                   \operatorname{tr}_A(e C\sigma(g))=0
                                      \quad(g\in G_\mathbf Q).
\]
This applies in particular to the single old simple-type lines with nonzero \(C\) in R1988. If an isolated summand on one of these lines satisfies the matrix density hypotheses of R1953, the same trace-pairing argument forces its compressed diagonal \(C\)-operator to vanish there. The result places no such unrestricted assertion on arbitrary multiplicity spaces.

The calculation concerns the insertion \(C\) extracted from the square-zero deformation by the special inertia element of R1947. It neither proves vanishing of the entire deformed arithmetic trace nor identifies the extension with an inner derivation. The genuine second auxiliary would leave an extra angular and point operator in (9). Its sum cannot be replaced by the trivial-character point period used in (10).
