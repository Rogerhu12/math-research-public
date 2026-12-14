# The fixed Bianchi boundary with the exact CM Hecke polynomials and its identically zero diagonal pairing with the original cusp form

Let $K=\mathbf Q(\sqrt{-3})$, let $E:y^2=x^3+225$, and let $\Psi,\overline\Psi$ be the two algebraic Hecke characters inducing its weight-two form $f$, with product the ideal norm $N$. Use $\Psi$ of infinity type $(1,0)$ in the convention $\Psi((x))=x$ on the ray at its finite conductor. The analytic central value $L(E,1)$ is zero for this fixed curve. We distinguish the Eisenstein cohomology of a fixed Bianchi boundary, the integral Gersten homomorphism on absolute homology, and restriction of complex Eisenstein series to the rational modular curve.

## Fixed coefficients and both ends of the twist

In Harder's characteristic-zero description of the Borel–Serre boundary for $\mathrm{GL}_2/K$ with trivial local coefficients, the pairs $(\mu_1,\mu_2)$ of types $(-1,0),(1,0)$ and their conjugate/Weyl partners occur at levels divisible by the product of their two conductors. The eigenvalues away from the level are $Nw\,\mu_1(w)+\mu_2(w)$ and $\mu_1(w)\mu_2(w)$ for $T_w,S_w$ respectively. This description and the calculation on the principal series are also given in [Lecouturier–Sharifi–Shih–Wang, Lemma 5.2.2](https://arxiv.org/pdf/2504.19125), citing Harder. The characteristic-zero Eisenstein cohomology lift and its rationality are discussed in [Berger's treatment of Harder's construction](https://arxiv.org/pdf/math/0606531).

Take the two pairs
$$
  (\overline\Psi^{-1},\overline\Psi),\qquad
  (\Psi^{-1},\Psi).
$$
They are Weyl partners in the above convention. Either gives the exact native Hecke polynomial $(X-\Psi(w))(X-\overline\Psi(w))$ at a fixed level independent of the study prime. This gives an actual characteristic-zero boundary eigenspace with the required system. It also explains the formal determinant twist of the distinct Gersten construction: the roots $Nw,\overline\Psi(w)^2$ both acquire the factor $\overline\Psi(w)^{-1}$. On a ray-trivialized, determinant-one arithmetic subgroup, tensoring a Betti coefficient system with the inverse conjugate determinant line leaves the underlying subgroup cochains canonically identifiable after a frame is fixed. On a good Hecke correspondence it multiplies its action by the corresponding inverse determinant character, with the finite CM character supplied by the fixed level. This is an algebraic Hecke twist over $K$, with the usual localization at the prime of a nonintegral inverse isogeny. It does not turn the finite Artin reciprocity character of one fixed ray field into the infinite-order character $\overline\Psi^2$.

The same distinction has an exact étale formulation. In any tensor category the simultaneous twist by the invertible CM line $U=\overline\Psi^{-1}$ transports extensions by
$$
 \operatorname{Ext}^2(\mathbf1,\Psi^2)\longrightarrow
               \operatorname{Ext}^2(U,U\otimes\Psi^2).
$$
Both endpoints change. Pulling the first endpoint back to $\mathbf1$ would require a map $\mathbf1\to U$. It is zero in the Galois realizations, including modulo every sufficiently large study prime, by nontriviality on inertia. In particular, while $(\Psi\oplus\overline\Psi)\overline\Psi=N\oplus\overline\Psi^2$ as a compatible system, twisting this pure two-dimensional representation gives no map from an absolute $K_2$ Chern class to the two Kummer entries of the original points. A fixed ray target $K_2(\mathcal O_L)$ is also finite. The finite-precision ray-field and secondary constructions have different functorial requirements, as illustrated by the [integral Satake specialization](2026-12-14-the-entire-wild-satake-character-specialization-of-the-integral-bianchi-target-and-all-its-lengths-at-identical-point-translations.md).

## The diagonal automorphic map vanishes on the entire native cuspidal component

Let $\pi$ be the unitary automorphic representation of $f$ over $\mathbf Q$. Write $w=\Psi/N^{1/2}$, so $w^c=w^{-1}$. The above cohomological pairs correspond in **normalized induction** to the two orderings of $w,w^{-1}$. For either ordering, for every section of the induced representation over $K$, every vector $\phi\in\pi$, and every value of the standard Eisenstein spectral parameter $s$, the meromorphic pairing
$$
 \int_{\mathbf A_\mathbf Q^\times\mathrm{GL}_2(\mathbf Q)\backslash
                     \mathrm{GL}_2(\mathbf A_\mathbf Q)}
             E(h,s)\,\phi(h)\,dh                                       \tag{1}
$$
is identically zero. This includes all Laurent coefficients in $s$ and all choices of finite translates. One may replace $\pi$ by its contragredient, which is isomorphic to it.

Indeed the closed orbit in $\mathbf P^1(K)$ under $\mathrm{GL}_2(\mathbf Q)$ is $\mathbf P^1(\mathbf Q)$. After unfolding, its contribution contains the constant term of a cusp form and vanishes. The complement is one orbit with stabilizer $\operatorname{Res}_{K/\mathbf Q}\mathbf G_m$. A torus element has eigenvalues $t,\bar t$. The factor $|t/\bar t|_{\mathbf A_K}^{s}$ is one, and the toric character in the convention of [Keaton–Pitale, equations (9), (10) and the basic identity](https://math.ou.edu/~apitale/Doc-math-paper.pdf) is
$$
 \Omega(t)=\Omega_1(\bar t)^{-1}\Omega_2(t)^{-1}
             =w(t)^2\ \text{or}\ w(t)^{-2},
$$
where $\Omega_1,\Omega_2$ are the normalized inducing characters. The unfolded integrand contains, for every translate of $\phi$, its toric period against $\Omega^{-1}$. Waldspurger's necessary nonvanishing condition is that the central value of $\operatorname{BC}_K(\pi)\otimes\Omega$ be nonzero. Its two characters are $w\Omega,w^{-1}\Omega$. For $\Omega=w^{\pm2}$ at least one is $w$ or $w^{-1}$, and its central value is $L(E,1)=0$ (the two conjugate characters have the same $L$-function here). Thus all these toric periods vanish. Absolute unfolding first proves the identity in the convergence half-plane and meromorphic continuation proves it identically. No assumption about test vectors or conductors at the additive bad places is required for this necessity.

In particular all regular Harder Eisenstein representatives in these induced representations have zero diagonal cuspidal pairing against every old or translated native vector. For differential-form pairings one applies (1) to the finitely many scalar coefficients of the archimedean relative Lie-algebra cochains, including their translates. The toric vanishing precedes the archimedean integral. Moving the two endpoints of the rational path or applying additional finite Hecke correspondences while remaining in this family cannot change its diagonal cuspidal projection.

This rules out a specific transfer: restriction of the native fixed Bianchi Eisenstein representative followed by projection to the original rational cuspidal system. It does not rule out relative cochains with nontrivial boundary terms, torsion congruences, or a deformation of the actual toric character. In particular differentiation in the induction variable in (1) is distinct from deforming that toric character. The [secondary commutator](2026-12-14-the-two-actual-kummer-symbols-in-the-matching-bianchi-satake-character-and-a-conjugate-commutator-for-the-squared-weil-regulator.md) already realizes the geometric determinant; the diagonal map in (1) cannot supply its analytic coefficient.
