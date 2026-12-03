# A physical Robert-unit radical for the normalized angular tower

Put \(I=\mathbf Q(i)\), \(a=137,b=219,D=ab\), and let \(p\) be a sufficiently large split prime. Let S be the places of I above 2, 3, 73, 137, p and infinity. Choose one CM axis \(A=\psi_{1,p}\chi_a\) of \(T_pE_a\) and the opposite axis \(C=\bar\psi_{1,p}\chi_b\) of \(T_pE_b\). Write \(\omega=\psi_{1,p}\bar\psi_{1,p}\), \(\chi=C/A\), and let \(c\in H^1(G_{I,S},\mathbf Z_p(\chi))\) be the corresponding component of the actual integral angular generator of [#55 R8](../../Astra-ShaPair-83a984dc-20261204/results/R8-integral-angular-kato-detector-and-original-compact-cups.md), using a lattice-preserving comparison. Shapiro identifies this global lattice with \(\mathbf Z_p\), with its generator determined up to a unit. Choose an integral cocycle for it. At depth \(N=p^n\), define \(M_n/I\) by the kernel of the actual affine action
\[
                 g:t\longmapsto\chi(g)t+c(g)\pmod N.
\]
Coboundaries and unit changes conjugate the action and do not change its kernel. At a split place over \(p\), inertia on \(\chi\) is the inverse cyclotomic character, so its full image is \(\mathbf Z_p^\times\). Since this character is abelian and nontrivial modulo \(p\), Sah's elementary argument shows that \(H^1(\operatorname{Gal}(I^{\rm ab}/I),\mathbf F_p(\bar\chi))=0\): a central element acts on the coefficient by a scalar different from one. Inflation–restriction therefore makes \(c|_{G_{I^{\rm ab}}}\bmod p\) nonzero. On that group the cocycle is an additive homomorphism. Its closed integral image contains a unit and is all \(\mathbf Z_p\). In particular the affine image at each depth is the full affine group, and its translations still have order \(N\) after every abelian base extension. This proves the field-theoretic fact used below directly on the normalized original angular class.

Choose the split axis for which
\[
 \beta=\chi/\omega=\Psi_p^{-1},\qquad
 \Psi=\psi_1^2\chi_{30003}
\]
in the homological convention for Hecke characters (\(\omega\) is cyclotomic). Interchanging the two split embeddings gives the conjugate formula. Take a fixed tame modulus \(\mathfrak f\) containing the Hecke conductor, supported on the bad primes, and large enough for Kato's rigid CM pair and \(\mathcal O_I^\times\) to inject in its residue units. Fix \(\mathfrak a=(2+i)\), of norm \(5\), coprime to \(6\mathfrak f\); exclude \(p=5\). Write \(N=p^n,\ F_n=I(N\mathfrak f), G_n=\operatorname{Gal}(F_n/I)\). The ray field contains \(\mu_N\) and trivializes both \(\beta,\chi\bmod N\) (Kato §15.8's idele formula). Let
\[
 u_n={}_{\mathfrak a}\theta_{E_n}(\alpha_n)^{-1}\in F_n^\times,\qquad
 w_n=\prod_{\sigma\in G_n}(\sigma u_n)^{[\beta(\sigma)]_N}
       \quad \text{in }F_n^\times/F_n^{\times N},                 \tag{1}
\]
using the canonical CM pair of modulus \(N\mathfrak f\), and any integral lifts of the indicated exponents. Thus the only raw arithmetic input in \(w_n\) is Kato's smoothed Robert unit at this modulus. For all sufficiently large split \(p\), at **every** \(n\),
\[
 F_n M_n=F_n(\sqrt[N]{w_n}),\qquad [F_nM_n:F_n]=N.              \tag{2}
\]
The two original central elliptic derivatives are still undetermined.

## The finite-depth corestriction

Kato §15.5 gives the displayed inverse Robert units and their norm compatibility, and §15.6 gives the smoothing operator \(N\mathfrak a-\operatorname{Art}(\mathfrak a)\) on the untwisted inverse limit. Choose an integral generator of the one-dimensional coefficient \(\beta\), or equivalently use one fixed nonzero \(I\)-Betti vector in the canonical CM realization, omitting its finitely many nonbasis primes. Twist the norm-compatible units by that vector and specialize to \(I\), obtaining \(c_{\rm EU}\in H^1(G_{I,S},\mathbf Z_p(\chi))\). At coefficient depth \(N\) the twist is trivial over \(F_n\); hence the definition of the Iwasawa twist and transitivity of corestriction give
\[
 c_{\rm EU}\bmod N=\operatorname{Cor}_{F_n/I}(\kappa_N(u_n)\otimes e_\beta).
\]
Indeed this equality may first be evaluated from a deeper ray field where the same vector is fixed modulo \(N\), then the unit norm relation reduces it to \(F_n\). Restrict back to \(F_n\) and apply the restriction-corestriction double-coset formula. The tensor contributes exactly the exponent \(\beta(\sigma)\) in (1). Its inverse \(\beta^{-1}=\omega/\chi\) is the eigencharacter of the resulting radical, consistent with the action \(\chi\) on its Galois group of translations. The smoothing specializes to \(N\mathfrak a-\beta(\operatorname{Art}(\mathfrak a))^{-1}=N\mathfrak a-\Psi(\mathfrak a)\), using Kato §15.8's Artin convention. This fixed scalar is nonzero: above 5 the Frobenius of the ordinary Gaussian elliptic curve has roots among the associates of \(2+i,2-i\) and their squares are nonreal. The finite quadratic twist preserves this assertion.

Kato (15.16.1), with the corestriction map (15.12.1), identifies the normalized elliptic-unit specialization with the weight-three modular zeta element after the rational comparisons specified there. Here \(I\not\subset\mathbf Q(\mu_{p^\infty})\). The trivial character at the twist \(k-r=1,\ k=3,r=2\) retains the plus component of the Betti vector by Theorem 12.5(1). On either nonzero inducing Betti line the plus projection is an isomorphism to the plus line. Kato explicitly distinguishes the Betti and étale comparisons after (15.11.3). For this reason, uniform integrality in (2) is checked independently on the CM realization below; no integral compatibility of those two comparison maps is assumed. [Kato, §§12.5, 15.5–6, 15.8–12, 15.16](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=2)

## An integral local check on the original CM model

Choose the split place \(v\mid p\) where \(U=\mathbf Z_p(\beta^{-1})\) has weight \(2\) in the Tate-module convention. Here \(T=\mathbf Z_p(\chi)=U^\vee(1)\) has weight \(-1\). The crystalline Frobenius on \(D_{\rm cris}(U_{\mathbf Q_p})\) is \(p^{-2}u\) with \(u\in\mathbf Z_p^\times\), and \(\operatorname{Fil}^0D_{\rm dR}(U_{\mathbf Q_p})=0\). For the Fontaine–Laffaille lattice \(D\) of \(U\), Bloch–Kato Lemma 4.4 and 4.5(b,c) give the integral finite group \(D/(1-\varphi)\operatorname{Fil}^0D=D\), while the usual exponential acts under that identification by \(1-\varphi\). Thus
\[
 \log_{\rm BK} H_f^1(I_v,U)=(1-up^{-2})^{-1}D=p^2D.
\]
There is no local residual invariant on either \(U\) or \(T\) for \(p\ge5\), since their residual inertia characters are \(\bar\omega^2,\bar\omega^{-1}\). Local integral Tate duality and adjointness of the exponential therefore give
\[
 \exp^* H_s^1(I_v,T)=p^{-2}D^\vee,
\]
where \(D^\vee\) denotes the dual differential line after the usual Tate-period identification. These assertions use only the weight interval of length \(2<p-1\). [Bloch–Kato, Lemmas 4.4–4.5, pp. 364–366](https://virtualmath1.stanford.edu/~conrad/BSDseminar/refs/BKTamagawa.pdf)

In these expressions a fixed basis of Kato's algebraic differential space \(S(\Psi)\) gives a basis of \(D^\vee\) for all sufficiently large split \(p\). Here is the integral comparison in this assertion. Over the fixed ray field \(I(\mathfrak f)\), Kato §15.8 realizes the \(\beta\) line inside the CM tensor square of \(H^1(E)\), over \(I\), of one fixed elliptic curve. Use the integral good-reduction model outside finitely many primes, its full integral crystalline \(H^1\) module, the ordinary split CM idempotents integral over \(\mathbf Z_p\), and their tensor product. Integral crystalline comparison in the Fontaine–Laffaille interval identifies its lattice with the corresponding étale \(H^1\) lattice and tensor square (the Hodge filtration and trace-dual pairing have no denominators for these good primes). For the chosen \(v\) the Hodge line is the square of the invariant-differential line, so a fixed rational nonzero differential, and its square, are integral bases outside finitely many primes. Equivalently one may start with the filtered Dieudonné module of the elliptic \(p\)-divisible group at every good unramified place, take its split rank-one factor and tensor twice. Kato's descent is by the isogenies in §15.8 and the scalar \(\Psi(\mathfrak b)^{-1}\). Choose finitely many fixed prime-to-\(\mathfrak f\) ideals \(\mathfrak b\) representing the fixed ray group. Their degrees and these scalars are units outside a fixed finite set. The local extension from \(I_v\) to the ray field is unramified here, and integral bases can be checked after unramified scalar extension. The fiber of any fixed nonzero vector of \(S(\Psi)\) differs from that square by a fixed algebraic scalar. This proves the normalization, using only the CM model's own integral lattices.

Kato (15.9.1) at the trivial finite character now evaluates \(\exp^* \operatorname{loc}_v c_{\rm EU}\) as a fixed nonzero algebraic multiple of
\[
 (N\mathfrak a-\Psi(\mathfrak a))\,\frac{p^2-a_p(g)+1}{p^2}\,g_{\rm CM}
\]
for a fixed basis \(g_{\rm CM}\) of \(S(\Psi)\). More explicitly (15.9.1) pairs the smoothed differential with its fixed Betti vector by \(L_{p\mathfrak f}(\bar\Psi,2)\); the factors omitted at fixed \(\mathfrak f\) are fixed and nonzero, and removing the two primes over the varying split \(p\) gives exactly the displayed Euler quotient. The common scalar is algebraic by the identity at any one good prime and the rationality in §15.9, and nonzero by #55 R2's \(L(g,2)\ne0\). The reciprocal sign or change of marking of the raw theta units only affects the fixed scalar. By #55 R2 the numerator \(p^2-a_p(g)+1\) is a \(p\)-unit at each split \(p\ge11\). Thus \(c_{\rm EU}\) generates the integral singular lattice at \(v\), outside fixed exclusions. This proves primitivity directly where the raw unit lives.

Finally Shapiro for the integral CM inducing block and #55 R8 identify \(H^1(G_{I,S},\mathbf Z_p(\chi))\) with a free rank-one group generated by the actual \(c\). Identifying the two copies of the rank-one coefficient by any lattice isomorphism, local primitivity gives \(c_{\rm EU}=u_pc\) for \(u_p\in\mathbf Z_p^\times\). On \(G_{F_n}\) the cocycle coboundary vanishes modulo \(N\) because \(\chi\) is trivial there. The fixed field of its kernel is precisely the field on the right in (2), by (1). The degree is full: on \(G_{I^{\rm ab}}\) the primitive residual class already surjects onto \(\mathbf F_p\), by inflation-restriction and the nontrivial central multiplier argument in the opening affine-kernel argument, hence its full integral translation image is \(\mathbf Z_p\). This verifies the equality at the originally stated depth without a shift of \(n\).

The weights in (1) are \(\Psi^{-1}\), the product of the inverses of the two same-axis original Hecke twists, up to the choice of the two \(\mathfrak p\)-axes. Formula (1) takes this product **in the exponents** of a common physical unit. Multiplication of two separately weighted radicals would add their characters as summands in a Kummer module and does not give (1). No implication from the unit in (1) to the original central first derivative or to an upper bound for either original usual Selmer group is proved.

## Reduction to the same one-sided raw Robert distribution

Write \(p=\mathfrak p\overline{\mathfrak p}\) with \(\beta\) ramified only at \(\mathfrak p\) among the \(p\)-adic places, and \(F_n^+=I(\mathfrak p^n\mathfrak f)\). Kato §15.8's idele formula shows that \(\beta\bmod N\) factors through \(G_n^+=\operatorname{Gal}(F_n^+/I)\). Let \(u_n^+\) be the same smoothed inverse theta value at the one-sided modulus \(\mathfrak p^n\mathfrak f\), and
\[
 w_n^+=\prod_{\sigma\in G_n^+}(\sigma u_n^+)^{[\beta(\sigma)]_N}.
\]
Group the product in (1) by the cosets of \(\operatorname{Gal}(F_n/F_n^+)\); this takes the norm of the **raw unit**, and does not norm the already weighted radical or divide by the extension degree. The raw-unit distribution relation is
\[
 N_{F_n/F_n^+}u_n
  =(u_n^+)^{1-\operatorname{Frob}_{\overline{\mathfrak p}}^{-1}},
\]
where arithmetic Frobenius acts in the one-sided ray group. For completeness, removing an exponent of \(\overline{\mathfrak p}\) above the first uses the full isogeny fiber, by (15.4.2). At the step from exponent one to zero the primitive ray orbit consists of all preimages except the unique preimage with no \(\overline{\mathfrak p}\)-part. The full product is the original theta value by isogeny norm. The missing preimage gives its inverse-Artin conjugate by CM reciprocity (15.3.3) at the coprime modulus. Rigidity of the tame modulus removes stabilizer unit factors. This is the usual single omitted Euler factor for Robert units.

Since the weight of the exponents is \(\beta\), replacing \(u_n^+\) by its inverse-Frobenius conjugate multiplies \(w_n^+\), in additive Kummer notation, by \(\beta(\operatorname{Frob}_{\overline{\mathfrak p}})\). Hence
\[
 w_n=(w_n^+)^{\,1-\beta(\operatorname{Frob}_{\overline{\mathfrak p}})}
       \quad\text{in }F_n^\times/F_n^{\times N}.
\]
The value \(\Psi(\overline{\mathfrak p})\) is \(\eta(p)\alpha_p^2\) in this completion, with \(\alpha_p\) the ordinary unit Frobenius root of \(E_1\). Thus the exponent \(1-\beta(\operatorname{Frob}_{\overline{\mathfrak p}})=1-\eta(p)\alpha_p^{-2}\) is a \(p\)-unit by #55 R8's split Frobenius computation. This proves the same radical equality (2) with \(w_n^+\) at full depth.

There is a smaller Kummer base. Put \(L_{\beta,n}=I(\beta\bmod N)\), the field fixed by the kernel, and \(F'_n=L_{\beta,n}(\mu_N)\). Constant representatives of the exponents on cosets of \(\ker(\beta\bmod N)\) give a representative of \(w_n^+\) genuinely in \(L_{\beta,n}^\times\), since its definition can be grouped into conjugates of the norm of \(u_n^+\) to \(L_{\beta,n}\). To verify the equality over the smaller field, factor the corestriction in the preceding section through \(F'_n\) before restricting back. The coefficient twist is trivial there. The resulting radical is the \(\beta\)-weighted product of conjugates of \(N_{F_n/F'_n}u_n\). Grouping its terms by the cosets of the kernel of \(\beta\) gives the same weighted product of conjugates of \(N_{F_n/L_{\beta,n}}u_n\), now formed inside \(L_{\beta,n}\). By transitivity of the raw norm, the one-sided Euler relation holds on \(N_{F_n^+/L_{\beta,n}}u_n^+\) in this smaller field. Changes of integral representatives of exponents are \(N\)th powers of elements already in \(L_{\beta,n}\). Thus the preceding unit power relation holds in \(L_{\beta,n}^\times/L_{\beta,n}^{\times N}\) for these grouped representatives. Consequently
\[
 F'_n M_n=F'_n(\sqrt[N]{w_n^+}).
\]
Finally \([L_{\beta,n}:I]=\varphi(p^n)/2\). The character \(\beta=\psi_{1,p}^{-2}\eta\) takes values among squares since \(p\equiv1\bmod4\), while its inertia at the selected place contains all the squares.

The same one-sided raw unit permits the individual degree-one weights \((\psi_{1,p}\chi_{137})^{-1}\) and \((\psi_{1,p}\chi_{219})^{-1}\), using one common tame multiple of their conductors, with the corresponding fixed imprimitive Euler factors retained in those specializations. The product of these *weights* is exactly the exponent \(\beta\). This unit-level comparison does not calculate the central derivatives of the individual projections.

## Registered inputs and review

The fixed angular coefficient and nonzero off-center value are [#55 R2](../../Astra-ShaPair-83a984dc-20261204/results/R2-weight-three-kato-class-on-the-angular-line.md); its exact global and finite-depth lattices are [#55 R8](../../Astra-ShaPair-83a984dc-20261204/results/R8-integral-angular-kato-detector-and-original-compact-cups.md). The root checked the published Kato §§15.3–6, 15.8–9, 15.12, 15.16 and Bloch–Kato Lemmas 4.4–4.5, including the exponential factor and the explicit warning about the two modular comparisons. The integral comparison used here is made on the fixed CM elliptic tensor square; no unproved compatibility of Kato’s two modular identifications is assumed. The precise primitive choice f=(2D) and its relation to the two original marked rational functions are proved in [the translation-product supplement](R15-supplement-two-original-robert-functions-give-the-angular-radical.md).
