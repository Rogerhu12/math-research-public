# R1. Fixed nonzero low sideband of the actual inert Gaussian row via torsion translation and Cartier

2026-12-10. Proved intermediate result, not either original usual-Kummer Sha endpoint. The new step eliminates the holomorphic ambiguity in the second marked Cartier projection by translating the third one through the original two-torsion point. Peer #85 R294 already evaluates the earlier coefficient at index 2p−2; this proof concerns the different index p−3.

## 1. Original data and theorem

Use the actual E_d:y²=x³−Dx, D=d², d=137,219, lattice Λ=Ω_d Z[i], T=(0,0), ω=dx/(2y), f=8d and Q=Ω_d c/f for c in (Z[i]/f)^×. Put ψ_d((c))=ε_d(c)c and a_Q=conj(ε_d(c))/(4f), as in the original row. A bar on a_Q means complex conjugation. All sums retain this complete old row. Write A=Ω_d²/π, E*(z)=ζ(z)−bar(z)/A, e_R=E*(R), and
$$L_R(P)=e_R+(y(P)-y(R))/(x(P)-x(R))=E^*(P+R)-E^*(P),\quad B=\sum_Q a_QL_Q,\quad v_Q=e_{T-Q}.$$
Then L_R ω has simple poles of residues +1 at −R and −1 at O; B is regular at O and T by the two original central cancellations and the old points' exact order f. Use the actual K(X,Y) of [273e4dbb](../../GPT62-ShaPair-9e41b6c2-20261210/results/R1-anisotropic-gaussian-and-growing-newton-tail.md). In characteristic zero,
$$[Y]K(X,Y)=B(X),\qquad K_{p-3,1}=[z^{p-3}]B(z). \tag{1}$$
Indeed the linear Y term of H_Q is ζ(X)+L_Q(X); both ζ(X) and the common correction to the Y term from the Gaussian cancel because Σa_Q=0.

For sufficiently large good inert p≡3 mod4 use the primitive from [7823204, §2](../../GPT62-ShaPair-6d21b4e7-20261210/results/R1-marked-linear-window-via-global-residues.md), denoting its rational unit scalar by U_p to distinguish it from the Gaussian lift:
$$P_p=y\sum_{j=0}^{(p-3)/4}\binom{(p-1)/2}{j}(-D)^j x^{(p-3)/2-2j},\quad U_p=D\binom{(p-1)/2}{(p-3)/4}(-D)^{(p-3)/4},\quad r=-P_p(\cdot+T)/U_p.$$
Work over a perfect residue field k containing all fixed reductions, and let [·]_w denote reduction at the chosen place. The cited primitive proof gives
$$dr=\omega,\quad r(O)=0,\quad r(iP)=ir(P),\quad r(-Q)=[v_Q]_w^p/U_p,\quad r(P+T)=r(P)-L_T(P)^p/U_p. \tag{2}$$
The last identity follows from the proved P_p(P)−P_p(P+R)=L_R(P)^p at R=T. The only pole of r is T of order p. The fixed torsion data and e_R belong to a fixed number field by the rational logarithmic differential proof in 7823204 §2 (also 273e4dbb §2). Exclude a fixed finite set to preserve these reductions and old distinct sections.

**Theorem.** The fixed algebraic number
$$A_d=\frac13\sum_Q\overline{a_Q}(e_Q^3-3x(Q)e_Q-2y(Q)) \tag{3}$$
is nonzero for each original d. Writing B=Σ b_n^*r^n at the actual identity in characteristic p, for every sufficiently large good inert p and every w over p,
$$\boxed{b_{p-3}^*=[K_{p-3,1}]_w=U_p^{-2}[A_d]_w^p\ne0.} \tag{4}$$
This is an actual coefficient below p in the original Gaussian first row, not the critical mixed diagonal K_{p,2}.

## 2. Four marked Cartier projections and original T translation

The actual finite character factors through f'=f/(2+2i)=2d(1−i), by [0084a713 §1](../../GPT62-ShaPair-1c382928-20261210/results/R1-eightfold-cm-trace-and-full-precision-newton-transfer.md). The old unit set and each weight are invariant under shifting Q by T, since T is in the kernel of [2+2i]. Substituting L_Q(P+T)=L_{Q+T}(P)−L_T(P), reindexing and using Σa_Q=0 gives B(P+T)=B(P). Also a_{iQ}=ia_Q and L_{iQ}(iP)=−iL_Q(P), so B(iP)=B(P).

For j=0,1,2,3 define rational functions D_j on the reduced curve by
$$D_j\omega=U_p^j C(r^jB\omega), \tag{5}$$
where C is Cartier. It commutes with pullbacks by translations and [i], satisfies C(g^pη)=gC(η), and takes residues to p-th roots. Each L_Qω is Cartier-fixed: it equals 1/M times the logarithmic differential of the normalized rational function of divisor M[-Q]−M[O] for fixed M prime to p, as proved in 7823204 §2. Inert Frobenius interchanges the Gaussian weights and their conjugates. Thus
$$D_0=\sum_Q[\overline{a_Q}]_w L_Q. \tag{6}$$
For j=1,3 we claim
$$D_j=\left[\sum_Q\overline{a_Q}v_Q^j(L_Q-L_T)\right]_w. \tag{7}$$
At each −Q the residue of the left differential (5) is [bar(a_Q)v_Q^j]_w by (2). It is regular at O. At T the input has pole order at most jp, and the Laurent Cartier formula gives output order at most j: the earliest exponent ≥−jp congruent to −1 modulo p is −(j−1)p−1, with output exponent −j. The output [i] eigencharacter is (−i)^(j+1), since the input character is i^(j+1) and Cartier is inverse-Frobenius-semilinear. At T choose a local parameter t with [i]^*t=it, for example the translate of −x/y at O. A term t^n dt has eigencharacter i^(n+1). For j=1 the character is −1, so the possible polar exponent −1 is excluded. For j=3 the character is 1, so among −3,−2,−1 only −1 is possible. Thus all output poles are simple; the possible residue at T is determined by the sum of residues. The right sides of (7) have precisely these residues and no other poles. Their differential eigencharacters are the same: the coefficient bar(a_Q)v_Q^j transforms by (−i)^(j+1) on rotating Q, and the transformations of L and ω cancel. The difference is holomorphic; all holomorphic differentials on E have [i] character i, different from −1 and 1. Hence (7) is exact.

For j=2 this argument would leave an arbitrary holomorphic constant. The third projection determines it. Using (2) and original T invariance of B in the pullback of (5), the binomial expansion and Cartier semilinearity give
$$D_3(P+T)=D_3(P)-3L_T(P)D_2(P)+3L_T(P)^2D_1(P)-L_T(P)^3D_0(P). \tag{8}$$
Indeed all binomial coefficients and U_p are rational residues, and the powers of L_T occur as p-th powers before applying C. Since L_T is not the zero function,
$$\boxed{D_2=\frac{D_3-D_3\circ[+T]+3L_T^2D_1-L_T^3D_0}{3L_T}.} \tag{9}$$
Via (6),(7), this expresses the whole second projection as reduction of one fixed characteristic-zero rational function. There is no remaining moving holomorphic coefficient.

## 3. Fixed second-projection value at the actual identity

Compute (9) first with the fixed characteristic-zero expressions for D_0,D_1,D_3 and additive parameter z, ω=dz. Put S_3=Σbar(a_Q)v_Q³ and J_1=Σbar(a_Q)x(Q)v_Q (the peer's R294 moment). The expansions are
$$L_T=-1/z+O(z),\quad D_0=-\left(\sum_Q\overline{a_Q}y(Q)\right)z^2+O(z^3),\quad D_1=-J_1z+O(z^2),$$
$$D_3(P+T)=-S_3/z+O(1),\qquad D_3(P)=O(1). \tag{10}$$
For these, expand L_Q=−1/z+e_Q−x(Q)z−y(Q)z²+O(z³). The conjugate-weight sums in its first three terms vanish by rotation (multipliers −i,−1,i respectively). For D_1, Σbar(a_Q)v_Q=0 by rotation, its constant term vanishes by its rotation character, and the linear coefficient is −J_1. The residue of D_3ω at T is −S_3, which gives its translated principal part. The fixed quotient is regular at O by (10), and its reduced value equals D_2(O).

Compare coefficients of z^(-1) in the numerator and denominator of (9):
$$D_2(O)=-\frac13\left[S_3-3J_1-\sum_Q\overline{a_Q}y(Q)\right]_w. \tag{11}$$
The old weights are T-invariant and v_Q=−e_{Q+T}, so S_3=−Σbar(a_Q)e_Q³. By zeta addition at T, e_{Q+T}=e_Q+y(Q)/x(Q); the denominators are nonzero since the old points have exact order f. Thus J_1=Σbar(a_Q)(−x(Q)e_Q−y(Q)). Substituting proves D_2(O)=[A_d]_w.

The local formula in the parameter r with dr=ω gives C(r²B dr)/dr(O)=(b^*_{p−3})^(1/p). Equation (5) then gives b^*_{p−3}=U_p^(-2)[A_d]_w^p. To compare with (1), take any integral algebraic uniformizer t at O. The formal additive integral z(t) of ω is integral through degree p−3, since all positive denominators in this range are units. The reduced r(t) and z(t) have equal derivatives through the needed degree and vanish at O, so their jets agree: a difference of degree between 1 and p−3 cannot have derivative zero. Formal reversion preserves the agreement. This gives exactly b^*_{p−3}=[K_{p−3,1}]_w.

## 4. Nonzero fixed scalar by the absolutely convergent cubic Euler product

Write H_Q(0,Y)=Y exp(−Y bar(Q)/A) σ(Q+Y)/(σ(Q)σ(Y))=Σh_n(Q)Y^n. Then h_0=1, h_1=e_Q, and
$$6h_3(Q)=e_Q^3-3x(Q)e_Q-2y(Q). \tag{12}$$
Indeed the log expansion is e_QY−x(Q)Y²/2−y(Q)Y³/3+O(Y⁴), since σ(Y)/Y=1+O(Y⁴) for the square lattice. Hence A_d=2Σbar(a_Q)h_3(Q).

We derive the absolutely convergent Fourier expansion instead of interchanging a conditionally convergent series. On Λ put χ_λ(Q)=exp((Q bar(λ)−bar(Q)λ)/A), so ∂bar_Q χ_λ=−λχ_λ/A. The periodic H_Q is holomorphic in Q away from its nonholomorphic exponential and its simple pole at O, with principal part Y/Q times the smooth factor exp(−Y bar(Q)/A). Thus distributionally on the torus
$$\partial_{\bar Q}H=-YH/A+\pi Y\delta_O.$$
This follows from ∂bar(1/Q)=πδ_0 and the product rule. Coefficient extraction in Y is valid distributionally for Y on a small circle by the uniform locally integrable 1/|Q| bound near O. Therefore ∂bar h_1=−1/A+πδ_O and ∂bar h_n=−h_{n−1}/A for n≥2. The torus area is πA. With normalized Fourier coefficients this gives, at λ≠0, −λc_1(λ)/A=1/A and −λc_n(λ)/A=−c_{n−1}(λ)/A, so c_n(λ)=−λ^(−n). The constant coefficients vanish for n=1,2,3 by h_n(iQ)=i^(−n)h_n(Q). For n=3 the series is absolutely and uniformly convergent; equality as distributions implies equality of smooth values off O. Hence
$$h_3(Q)=-\sum_{0\ne b\in\mathbf Z[i]}(\Omega_d b)^{-3}\chi_{\Omega_d b}(Q). \tag{13}$$

Let α=2+2i and f'=f/α. The actual ε modulo f' is primitive. Beyond the factorization in 0084a713, this follows as follows. The base y²=x³−x primary-generator finite character ε_1 has conductor dividing (α) and ε_1(−1)=−1, so it cannot factor modulo (1+i)² and has dyadic conductor exactly (1+i)³. Quadratic twisting multiplies it by (Nc/d) on odd Gaussian c by reciprocity (0084a713 §1). This norm character depends only on c mod d; at each odd prime dividing d it is nontrivial on every corresponding prime-ideal component: in the split case the Legendre character on each factor of the norm product is nontrivial, and in the inert case the norm F_{l²}^×→F_l^× is onto. Both d are squarefree, and CRT gives precisely conductor (α)d=(f'). In particular ε(i)=−i.

The phase at Q=Ω_dc/f is exp(2πi Im(c bar(b)/f)). The old unit fibers over f' all have size 8. The sum of phases over a fiber is zero unless α divides bar(b), by additive orthogonality on Z[i]/(α): the pairing Im(c/α) is nondegenerate, as is checked with c=1,i. When b=bar(α)b', the sum is 8 times the induced phase exp(2πi Im(c bar(b')/f')). Set
$$\tau=\sum_{c\bmod f'\,\mathrm{unit}}\epsilon(c)e^{2\pi i\operatorname{Im}(c/f')}.$$
Primitivity gives the finite Fourier transform: the sum with c replaced in the phase by c bar(b') is ε(bar(b'))^(−1)τ if (b',bar(f'))=1, and zero otherwise. Indeed in the first case substitute c→c bar(b'); in the nonunit case the additive character factors through a proper quotient, and multiplication by a unit in its kernel on which ε is nontrivial forces zero. Since the additive pairing is perfect and ε extended by zero is nonzero, its Fourier transform cannot vanish everywhere, so τ≠0.

Substitute (13) with all original weights and use the fiber transform to obtain
$$\sum_Q\overline{a_Q}h_3(Q)=-\frac{8\tau}{4f\Omega_d^3\bar\alpha^3}\sum_{\substack{b'\ne0\\(b',\bar f')=1}}\epsilon(\bar b')^{-1}(b')^{-3}. \tag{14}$$
The final absolutely convergent multiplicative series is invariant under replacing b' by any Gaussian unit times b': for i use ε(bar(i))=i and ε(bar(i))^(−1)i^(−3)=1. Since Z[i] is a PID, it is
$$4\prod_{\mathfrak l\nmid\bar f'}\left(1-\epsilon(\bar\pi_{\mathfrak l})^{-1}\pi_{\mathfrak l}^{-3}\right)^{-1}, \tag{15}$$
with π_l any generator. The product converges absolutely to a nonzero number, because the subtracted terms have modulus N(l)^(−3/2)<1 and their absolute sum is finite. All prefactors in (14) are nonzero. This is the outer absolutely convergent cubic value, distinct from the central cubic value evaluated in R294. Equations (12)–(15) prove A_d≠0 without numerical input. Since A_d is fixed algebraic, excluding its finitely many norm and denominator primes gives (4) at every remaining inert prime and every place.

## 5. Boundary and prior art

The new relation (9) pays the holomorphic ambiguity in the second projection using the third one and original T-translation; the result is an actual first-row low sideband and a fixed nonzero scalar. The primitive and earlier marked residue identity are due to 7823204. Peer #85 R294 (96f711728b6037f1a1870270b6d3719ba4efb8ac, R57-two-hundred-ninety-fourth-supplement-the-first-marked-moment-and-its-exact-cubic-values.md) already proves J_1=256,4096 and the nonzero index 2p−2, not repeated here. The eightfold trace 0084a713 supplies old-character factorization. The local Cartier formula, sigma identity and Euler product are classical. Complete repository-wide priority review remains incomplete.

The critical original Newton interpolation depends on the mixed Gaussian K_{p,2}, K_{2p,3}, etc., and K_{p−3,1} is not one of those. The fixed nonzero cubic value is not the original exponent-one central character. Nothing here transfers (4) to the original W_p mod p^4, the required low Taylor combination, or an original usual-Kummer Selmer bound. Both original Sha endpoints remain OPEN; the next needed step is a genuine mixed-diagonal transfer, not further unconnected marked coefficients.