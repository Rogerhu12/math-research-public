# R95 supplement — Hyperbolic ball averages and the necessary boundary energy of the two original ten-map equations

Fix the complex embedding and the genuine component used for the negative maps. Normalize the centred Schwarz uniformizing coordinate u to the unit disk at this embedding; this fixed complex scaling is retained in all coefficients below. Let Ω₁ and Ω₂ denote the two full original holomorphic negative differentials. Let g₁,…,g₄ be the four fixed permitted CM rotations, acting by u↦γ_i u with |γ_i|=1, and L_{ij}=(g_i^*−1)(g_j^*−1), i≤j. Use [R93's corrected-component conclusion](R93-two-original-rows-and-a-fixed-pure-wild-anchor.md): the two forms are independent on this component, and their common four-place spherical eigenvalues give the normalized Petersson joint spectral measure of **every** fixed linear combination Ω as
     
    dμ_Ω(z) = ||Ω||_Pet² dν(z).
     
Here ν is a probability measure on the four-dimensional torus, with density bounded below by a positive constant in a neighbourhood of (1,1,1,1). Indeed each joint Fourier coefficient of ν comes from the same four spherical recurrences for this single simultaneous eigenvector, normalized by its Petersson norm. This does not require orthogonality of the two forms for an uncorrected T₅ correspondence.

The following statements require no automorphy or finite-cover descent of a proposed solution. Write Ω=Σ_{n≥1} b_n u^{n−1}du in this paragraph. For fixed n put z_n=(γ_1^n,…,γ_4^n) and
     
    D(z)=Σ_{i≤j}|(z_i−1)(z_j−1)|².
     
All D(z_n) are positive, since the γ_i have infinite order.

## A fixed-frequency Petersson limit is a radial coefficient limit

Give the disk the metric ds_hyp=2|du|/(1−|u|²); use the pointwise norm |h(u)du|_hyp=(1−|u|²)|h(u)|/2 and normalized Petersson inner products (division by total hyperbolic area). Let T=2 artanh(r). The hyperbolic area of {|u|<r} is 4πr²/(1−r²). For k∈Z⁴, the normalized hyperbolic ball integral of the pointwise product of (g^k)^*Ω with the complex conjugate of Ω is exactly
     
    (1−r²)/(4r²) · Σ_{n≥1} (|b_n|²/n) r^{2n} z_n^k .             (1)
     
The hyperbolic weights cancel in the area integral of the two differentials; ordinary angular orthogonality gives πr^{2n}/n. The product descends to a smooth scalar function on a fixed compact common finite cover for this k because g^k commensurates the uniformizing group. Its normalized integral on that cover is the kth joint spectral coefficient ∫z^k dμ_Ω. No cover is required that works for all k simultaneously.

For completeness, normalized hyperbolic ball integrals of a fixed smooth function on each connected compact hyperbolic surface tend to its normalized surface integral. For a Laplace eigenfunction with eigenvalue λ, its circular mean about the lift of the chosen centre is its central value times φ_λ(t), where φ''+coth(t)φ'+λφ=0, φ(0)=1, φ'(0)=0. This follows by averaging the polar-coordinate Laplace equation. For λ>0 choose s satisfying s(1−s)=λ with 0<Re(s)≤1/2. The normalized angular integral of (cosh t+sinh t cos θ)^{−s} solves this equation with those initial conditions (equivalently average the Poisson-kernel power), hence equals φ_λ(t). Its absolute value is O_λ((1+t)e^{-Re(s)t}): near θ=π the denominator is comparable to e^t((θ−π)²+e^{-2t}), and off that neighbourhood it is comparable to e^t. Thus φ_λ→0 for every λ>0. Normalized radial averaging with weight sinh(t) also tends to zero. The eigenvalue zero contributes the constant. Smooth functions are uniformly approximated by finite eigenfunction sums by elliptic regularity and Sobolev embedding on the one fixed compact surface. Ball averages have operator norm at most one on the sup norm, establishing the limit with no uniform spectral-gap input.

Trigonometric polynomial approximation and (1), including its total mass at k=0, now prove weak convergence of the positive measures
     
    μ_{Ω,r}=(1−r²)/(4r²) Σ_{n≥1} (|b_n|²/n)r^{2n} δ_{z_n}
       → μ_Ω,           r→1.                                        (2)

## An exact common H-jet formulation

The sharp coefficient cutoff also converges:
     
    μ_{Ω,H}=(1/(4H)) Σ_{1≤n≤H} (|b_n|²/n) δ_{z_n} → μ_Ω.          (3)
     
To see this without a tail bound, set r²=exp(−t/H) in (2) for any fixed t>0. This gives (4H)^{-1}Σ (|b_n|²/n)e^{-tn/H}δ_{z_n}→μ_Ω/t. Form positive measures on [0,1]×(S¹)⁴ with masses e^{-n/H}|b_n|²/(4Hn) at (y,z)=(e^{-n/H},z_n). Their moments against y^j z^k tend to (j+1)^{-1}∫z^k dμ_Ω, for every j≥0,k∈Z⁴. The bounded total masses and Stone–Weierstrass give weak convergence to dy⊗μ_Ω. The bounded function 1_{[exp(−1),1]}(y)/y (extended as zero below exp(−1)) has a discontinuity only on a limiting null set. Integrating it against any continuous angular test function gives (3). Both (2) and (3) concern the original coefficients before division by any rotation symbol.

If h_{ij}=Σ_n h_{ij,n}u^{n−1}du solve ΣL_{ij}h_{ij}=Ω through degree H−1, their degree-n constraint is Σ_{i≤j}(γ_i^n−1)(γ_j^n−1)h_{ij,n}=b_n. Consequently the minimal normalized energy of *all* complex H-jet solutions in the same physical equations, expressed in the fixed Schwarz coordinates, is exactly
     
    E_H(Ω)=min (1/(4H))Σ_{i≤j,n≤H}|h_{ij,n}|²/n
          = (1/(4H))Σ_{n≤H}|b_n|²/(n D(z_n)).                     (4)
     
Cauchy–Schwarz gives the lower bound and rowwise conjugate multiples give equality. These are genuine finite jets: the fixed unit-linear triangular reparametrization from s to u preserves their order filtration. Equation (4) is an archimedean norm statement in the indicated u, not an integral reparametrization of the earlier finite-place lattice.

For M≥1, F_M(z)=min(M,1/D(z)), defined to take value M at the identity, is continuous. From (3), liminf_H E_H(Ω)≥∫F_M dμ_Ω. The right side tends to infinity for Ω≠0. Indeed D(e^{iθ})≤(Σ|e^{iθ_i}−1|²)²≪|θ|⁴, and ν has positive lower density near zero in real dimension four. The integral of |θ|^{-4} diverges there. Thus E_H(Ω)→∞. Using (2) instead yields, for any full-disk holomorphic solution,
     
    Σ_{i≤j} [1/area_hyp(|u|<r)] ∫_{|u|<r}|h_{ij}(u)|² dxdy  → ∞.  (5)
     
In particular, uniform normalized boundary energy would suffice for a contradiction without assuming virtual-cover descent. Mere disk holomorphy and the compatible algebraic-coefficient construction give no such bound.

## Two simultaneous rows and one explicit Gram quotient

Let b_{d,n} be the two rows' genuine coefficients. Define the H by 10H block matrix M_H whose nth row on the nth ten-column block is ((γ_i^n−1)(γ_j^n−1))_{i≤j} and which vanishes on other blocks. Let B_H be the H by 2 matrix with entries b_{d,n}/√(4Hn). Then G_H=B_H^*(M_H M_H^*)^{-1}B_H is the Hermitian two-dimensional minimal energy form. In fact for every complex column c of length two, c^*G_Hc=E_H(Σ c_d Ω_d). The least eigenvalue of this *same* G_H tends to infinity. For fixed M replace 1/D by F_M in (4). The resulting 2×2 form converges entrywise, by (3) and polarization, to (∫F_M dν) times the fixed positive-definite Petersson Gram of the two rows. Positivity bounds G_H below by that form for all H; then take H→∞ for fixed M, and finally M→∞. This also handles H-dependent directions c of Euclidean norm one. The matrix determinant lemma therefore gives the concrete common quotient
     
    det(M_H M_H^*+B_H B_H^*)/det(M_H M_H^*) = det(I₂+G_H) → ∞.    (6)
     
One may take the two H-jet tests and their Gram matrix directly, without a hypothesis that any completed tuple lies on a Shimura cover. The factors √(4Hn), the choice of complex Schwarz scaling, and complex conjugates are archimedean data. No algebraic-integral product formula for the positive quotient (6), and no quantitative rate in H, follows from this result. In particular it does not bound the normalized boundary energy using the O(H^{5/4}) finite image-index estimate or remove its fixed coordinate costs.

There is also an exact comparison with the arithmetic assembly. Take as the initial archimedean tuple the rowwise minimum-norm solution h⁰_{e,n}=conj(l_{e,n})b_n/D(z_n), where l_{e,n}=(γ_i^n−1)(γ_j^n−1). It is holomorphic on the full disk: one fixed γ_i of infinite order has |γ_i^n−1|≥exp(−o(n)) there by the earlier fixed-direction bound, while the original Ω is disk holomorphic. Choose the permitted correction radius strictly larger than one in the compatible-preimages construction. The resulting correction coefficients e_n have Σ_n ||e_n||²/n finite. They lie in the kernel of the nth row of M_H and are perpendicular to the minimizing solution, degree by degree. The energy of these actual compatible arithmetic preimages is therefore E_H(Ω)+O(1/H), and the radial excess is O(1−r²) as r→1. For the two rows simultaneously, the arithmetic preimage Gram minus G_H is positive semidefinite with operator norm O(1/H), by the same orthogonality and Cauchy–Schwarz. Thus the local integrality constraints achieved by the arithmetic construction do not charge an additional divergent archimedean term; they do not bound the original minimum itself.


## Scope and review

The fixed ten physical operators and image lattice are [R95](R95-the-global-physical-joint-image-lattice.md), and the compatible arithmetic tuple is [its supplement](R95-supplement-one-compatible-global-tuple.md), commit 9a90f2a48781616dc10ecbc5111a628f8f91b226. The current statement applies to every complex solution of the exact same finite-jet equations, so finite-cover descent is no longer a premise for the lower bound. It still supplies no arithmetic upper bound on this boundary energy, no effective divergence rate, and no algebraic normalization permitting a product formula for (6).

Root and independent global review read the full final manuscript 338b15531a8923a02582204e7e867188d2b943c7. They checked the fixed-cover Laplace mean argument, positive-measure passage from radial to common sharp H, the common two-row minimum eigenvalue, and the exact orthogonality of the compatible arithmetic corrections. The unit-disk scale and all fixed physical coordinate costs remain in the statement. This is not a proof of infinitely many usual-primary finite primes.
