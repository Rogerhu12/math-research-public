# The entire wild Satake character specialization of the integral Bianchi target and all its lengths at identical point translations

Let $E:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. Keep both $p$-adic CM characters $\psi,\bar\psi$, with $\epsilon=\psi\bar\psi$, and use the minimal unramified splitting ring $\mathcal O$ ($\mathbf Z_p$ in the ordinary case). Put $a\ge1$ and $R=\mathcal O/p^a$. Let $F/K$ be any finite abelian extension containing $B_a=K(E[p^a])$, with $G=\operatorname{Gal}(F/K)$. All the following characters are taken modulo $p^a$:
$$
 \lambda_a=\bar\psi^2,\qquad \chi_a=\lambda_a/\epsilon=\bar\psi/\psi,\qquad
 A=R(\chi_a),\qquad B=R(\psi^2)=R(\epsilon/\chi_a).
$$
For an $R[G]$-module $L$ write $L_{G,\lambda_a}$ for its quotient by the elements $gx-\lambda_a(g)x$. We determine
$$
 \mathcal K_a(F)=\bigl(K_2(\mathcal O_F)\otimes R\bigr)_{G,\lambda_a}
$$
at all sufficiently large $p$, including the wild part of the character. This is the actual full-character quotient of the target in the [two-point Bianchi Satake comparison](2026-12-14-the-two-actual-kummer-symbols-in-the-matching-bianchi-satake-character-and-a-conjugate-commutator-for-the-squared-weil-regulator.md).

Let $D$ consist of the nonstudy places $v$ with $c_v=v_p(e_v(F/K))>0$. For sufficiently large $p$ these are places of good reduction: the orders $Nv-1$ at the finitely many bad places are fixed and tame abelian $p$-inertia divides $Nv-1$. Put
$$
 d_v=\min\{a,c_v,v_p(\psi(\operatorname{Frob}_v)^2-1)\}.
$$
There is a free rank-one relaxed Selmer line for $B$, unrestricted at $p$ and unramified elsewhere. Choose any generator $z_a$ coherently under reduction. Then $\mathcal K_a(F)$ is the cokernel of a single column
$$
 R \ \longrightarrow\ \bigoplus_{v\in D}\mathcal O/p^{d_v},\qquad
 1\longmapsto\bigl(z_a(\operatorname{Frob}_v)\bmod p^{d_v}\bigr)_v .     \tag{1}
$$
The components in (1) use independent local frames and generators; changing any of them multiplies its coordinate by a unit. The valuation of each component and the isomorphism type of the cokernel are unambiguous.

## The local and global modules

The [integral adjoint localization theorem](2026-12-14-integral-adjoint-localization-and-unique-local-normalizations-for-the-two-true-point-cup-primitives.md) with central character $\psi^2$ identifies the relaxed Selmer group with the sum at $p$ of the finite-coefficient singular quotients. Away from $p$ the finite condition is unramified, also at the old bad places for large $p$ since inertia has bounded order there. To compute the sum at $p$, use $T=\mathcal O(\psi^2)$ and $V=T\otimes\operatorname{Frac}(\mathcal O)$. Local $H^2(K_v,T)$ vanishes for $v\mid p$ by local duality: $\bar\psi/\psi$ is residually nontrivial on inertia, so its divisible module has no invariants. Reduction therefore identifies the singular quotient for $B$ with $(H^1(K_v,T)/H_f^1(K_v,T))/p^a$. This is the reduction of a free lattice since the lattice finite condition is propagated from the rational space.

The ranks in the sum are computed by the local Euler characteristic and the crystalline Bloch–Kato formula $\dim H_f^1=\dim D_{\mathrm{dR}}(V)/\mathrm{Fil}^0+\dim H^0$. Across the two embeddings of $K$, the CM character squared has Hodge–Tate weights $-2,0$ (cyclotomic weight $-1$). The sum of the dimensions of these de Rham tangent spaces is one, whereas the sum of the local field degrees is two. Local $H^2(V)$ vanishes as just seen. Hence the total singular rank is one, for either splitting type of $p$. This constructs $z_a$, with reduction a generator for each smaller depth by the same integral localization. In particular its residual value is the [ordinary global unit class](2026-12-14-one-global-unit-gives-the-exact-number-of-integral-bianchi-generators-at-auxiliary-primes-with-prescribed-original-point-translations.md).

The Kummer sequence on $\mathcal O_F[1/p]$, now tensored with the full $\mu_{p^a}\subset F$, and Tate's number-ring $K_2$ comparison give the identification of the entire $\lambda_a$ tame component with the corresponding class group component tensored with $\mu_{p^a}$. Here "tame component" means projection to the actual Teichmüller idempotent of the prime-to-$p$ subgroup of $G$. The local Brauer term has none of this component at any study place, by the nontrivial residual inertia of $\chi_a$. All these identifications are $G$-equivariant before forming the wild-character quotient. As in the [ray-tower proof](2026-12-14-the-entire-matching-integral-bianchi-k-two-character-vanishes-through-the-unbounded-cm-division-ray-tower.md), the $p$-primes in the class group also have no $\chi_a$ tame component. Taking $R$-linear duals (and using the unramified trace for perfect finite duality) identifies $\mathcal K_a(F)^\vee$ with the $G$-invariant homomorphisms
$$
 G_F\longrightarrow A
$$
which are everywhere unramified and zero at $p$. Invariance includes the full coefficient character $\chi_a$. This step accounts for the cyclotomic twist of the class group and thus for the distinction between the wild Satake and Teichmüller specializations.

Inflation–restriction gives unique descent to $H^1(K,A)$: $H^1(G,A)$ and $H^2(G,A)$ vanish by the presence of a central element with $\chi_a(g)-1$ invertible. At $p$ the same argument with the decomposition group gives zero localization. Elsewhere descent is unramified outside $D$. At each $v\in D$ the unramified coefficient $A$ allows tame inertia value in $A(-1)^{\operatorname{Frob}_v=1}$. It must be killed by $p^{c_v}$ upon restriction to $F$. These conditions are sufficient as well, since tame $p$-inertia is procyclic. The permitted ramification subgroup in the singular quotient is
$$
 A(-1)[\,p^{c_v},\ \operatorname{Frob}_v-1\,]\simeq\mathcal O/p^{d_v};
$$
indeed $\chi_a/\epsilon=\psi^{-2}$. Every globally admissible class restricts to an unramified class over $F$ which is zero over $p$. This proves equality with the Selmer group with the prescribed local conditions.

The same group with unramified condition everywhere away from $p$ and zero condition at $p$ vanishes by the adjoint theorem. Its dual Selmer group is the free line $Rz_a$. Poitou–Tate comparing this strict structure with the enlarged one gives the desired group as the kernel of the sum of the local Tate functionals with $z_a$. Dualize over $R$. The dual of allowed inertia at $v$ is the quotient of $H^1_{\rm ur}(K_v,B)$ by the annihilator, identified in the chosen frames with $\mathcal O/p^{d_v}$. The image of $z_a$ is the Frobenius value modulo $p^{d_v}$, proving (1). In particular (1) is an equality of whole finite modules.

## Units and independent exact lengths

Over $B_a$, $z_a$ with its coefficient frame comes from a genuine global unit class tensored with $\mathcal O$, in the $\chi_a$ eigenspace of $\mathcal O_{B_a}^\times/(\mathcal O_{B_a}^\times)^{p^a}\otimes\mathcal O$. To see this apply Kummer over $B_a$ and the unramified condition outside $p$. The full $\chi_a$ tame component of $\operatorname{Pic}(\mathcal O_{B_a}[1/p])\otimes\mathcal O$ vanishes by the ray-tower theorem and finite generation. Thus the corresponding Kummer space comes from $p$-units. The prime-divisor module above $p$ has no such tame component, so these classes are supplied by ordinary units.

The restriction of $z_a$ to $G_{B_a}$ is onto its additive coefficient $R$ in a frame. Modulo $p$ the restriction of $z_1$ to $G_{B_a}$ stays nonzero by the abelian central-element argument. Its additive image at depth $a$ is stable under the scalar action of $\psi^2(G_K)$. At split $p$ this is already a $\mathbf Z_p$-submodule; at inert $p$ the squares of the fundamental character on tame inertia generate the quadratic residue field as an algebra, and their lifts generate $\mathcal O$ over $\mathbf Z_p$ by reduction and Nakayama. Therefore the image is an $\mathcal O$-submodule with nonzero residue in $R/p$ and hence is $R$.

Fix arbitrary attainable translations of both rational points modulo $p^b$ for any $b\ge a$, on the identity-Frobenius locus $B_b$. Surjectivity of $z_a$ still holds on $G_{B_b}$ by the same proof. Over $B_b$ its additive extension and the two-point division extension are linearly disjoint: any nontrivial common abelian $p$-quotient would have a residual tame constituent from $\psi^2$ (or its residue conjugate) and from $\psi,\bar\psi$. These sets are disjoint as checked in the residual proof. Thus, up to choosing a prime above the conjugacy class, Chebotarev realizes the chosen translations together with any value $z_a(\operatorname{Frob}_{\mathfrak q})\in R$ on a positive-density set of degree-one primes $\mathfrak q$ of $K$. One can instead prescribe only the valuation, which is independent of frames.

Take the compositum of $B_b$ and a ray $p$-extension ramified to order at least $p^a$ at just $\mathfrak q$ away from $p$. Such an extension exists since $p^b\mid N\mathfrak q-1$, the class number of $K$ is one, and $p\nmid|\mathcal O_K^\times|$. Here (1) gives
$$
 \mathcal K_a(F)\simeq R/\bigl(z_a(\operatorname{Frob}_{\mathfrak q})\bigr).
$$
Hence all lengths from zero to $a$ occur at identical prescribed point translations, including when the native squared Weil reading is a unit. In the conductor comparison the reduction of $H_q(g)$ at identity Frobenius depends only on that squared reading and the fixed study-place scalar, after the chosen Weil and tame frames are matched. The moving character-specialized target alone consequently cannot give its index at every one-sided conductor by taking the order of that target. Identifying a distinguished cochain or element of a different relative group still requires a comparison of the original test and its local conditions.
