# R617. The infinite Frobenius return at the explicit physical rotation lock

Fix the scalar and metric of [R607](R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md), their [R609 characteristic labels](R609-analytic-characteristic-labels-at-the-explicit-physical-rotation-lock.md), and both [R616 complete positive graphs](R616-complete-physical-caps-at-the-explicit-rotation-lock.md). At this point the reanchored [R501](R501-an-exact-self-adjoint-newton-row-by-an-angular-change-of-the-residual.md) differential has the type-fixed principal determinant \(KW\) on the negative band. The actual \(F=XC-M^2-KW\) remains in its lower terms. For exterior orders \(j\ge J\) in the reflection-even threefold space, let \(M_J\) be the complete [R518 normalized weak matching row](R518-the-complete-negative-band-return-at-angular-order-minus-one.md) with the two exterior halfweights. Only the incoming and testing trace indices are compressed. Then \(M_J\) is invertible for every sufficiently large \(J\), and
\[
               \limsup_{J\to\infty}\|M_J^{-1}\|_2
                  \le 1/.5714555 <1.749918 .
\]
The full boundary row is Fredholm of index zero on its diagonal graph domain. The cutoff here is qualitative. The actual [R608](R608-the-complete-355-mode-meridional-inverse-at-the-explicit-cauchy-matched-rotation-lock.md) 355-mode inverse acts on material radial functions. Bounding the remaining finite boundary feedback and the nonlinear correction still requires separate estimates.

## The physical time joins

The two characteristic coordinates have positive angular derivative and strictly different speeds in the interior. Following either family makes the other coordinate strictly monotone until the opposite end, with degree one on each periodic angular section. The locked endpoint identities fix both terminal optical times. On the true root neighborhoods use the [R612](R612-the-signed-phase-and-both-turning-symbols-at-the-explicit-rotation-lock.md) clearance from the polynomial, smoothing and background seams. The compact control and the polar corrections vanish there. The nonsingular turning change in [R569](R569-the-complete-fredholm-return-at-the-sixteen-mode-two-phase-solution.md) produces \(Y_{XX}-X Y_{xx}+\mathcal VY=0\) with bounded local potential. In optical time \(s\), subtract the whole cosecant reference. The remainder \(U\) is \(O(s_e^{-2/3})\) near each end. On compact interior slabs there are finitely many smooth pieces with bounded one-sided jets. The physical field is C², so \(P=\frac12\log(\sqrt{-k}/(wW))\) and its first optical derivatives have matching traces. The weak second derivative in the Liouville potential has no surface measure. Thus \(U\in L^1_sL^\infty_x\), including possible spatial jumps on fixed optical-time slices.

Every ordered interaction of degree at least two in R518 contains one full compact internal \((1+|D_x|)^{-1}\). Truncate that factor. Integrating finite sums of rank-one operators with strongly measurable vector factors gives compactness, and the ordered factorial bound gives norm convergence of the entire series. All intermediate orders, including zero, are present. For the first insertion discard the end strips at cost \(C\int_{\rm ends}\|U\|_\infty ds\). On the remaining compact slab the halfweighted reference factors differ from their plane-wave expansions by compact diagonal factors, uniformly small on high indices by the interior R518 asymptotics. Truncation and the same rank-one integration argument give compact errors.

To treat the plane waves, split both outer Fourier lines into positive and negative parts before expanding the sines. With circle length \(L=2\pi/3\), speed \(v=1\), and \(T_a f(x)=f(x+a)\), all the resulting operators are integrals of \(T_{\pm vs}M_{U(s)}T_{\pm vs}\) with endpoint translations and outer projections. Opposite translations yield multiplication by \(p_\pm(x)=\int U(s,x\pm vs)\,ds\). These profiles are continuous: each ray crosses each fixed material-time join exactly once and transversally on the interior slab. At all other times the integrand is locally continuous as the starting angle varies. Dominated convergence there, followed by removal of the end interval truncation, proves the claim. Reflected half-line blocks of continuous multipliers are compact by uniform polynomial approximation.

For equal translations on an interior interval \(I\) the plus case has integral kernel, in normalized measure \(dy/L\),
\[
 K_I(x,y)={L\over2v}\!
 \sum_{\substack{s\in I\\ y=x+2vs\pmod L}} U(s,x+vs).
\]
At almost every \((x,y)\) it has at most \(1+\lfloor2v|I|/L\rfloor\) terms. Bounded interior \(U\) gives a Hilbert–Schmidt kernel. Reflection treats the minus case, and restoring the ends converges in operator norm. These arguments handle the actual material seams without assuming spatial uniform approximation by polynomials at fixed \(s\).

## Two bounds for the reflected first insertion

For any measurable part \(U_0\), put \(a_\pm=\sup_y\int |U_0(s,y\pm vs)|\,ds\). The absolute row and column integrals of the above kernel are bounded by the two \(a_\pm\), respectively. Hence \(\|K[U_0]\|\le\sqrt{a_+a_-}\). For a second bound put \(b(y)=\operatorname{Var}_s[1_I(s)U(s,y-vs)]\), including both end jumps. The variation in \(x\) of the periodically folded kernel is at most \(L b(y)/(2v)\). The Fourier coefficient inequality \(|\widehat f(j)|\le{\rm Var}(f)/(2\pi|j|)\) and \(\sum_{j\ge J}j^{-2}\le1/(J-1)\) therefore give
\[
 \|\Pi_{\ge J}K_I\| \le {L\over 2v\pi\sqrt{2(J-1)}}\,
                      \|b\|_{L^2(dy/L)},\qquad J>1 .
\]
Input high projection uses the other ray by adjunction. The formulas are unchanged for normalized angle \(3x\) with \(L=2\pi,v=3\). Exterior constants in the R518 matching row still multiply these unnormalized bounds.

For the actual narrow sleeves put \(h=t_{\rm low}-s_{\rm meridian}\), \(z=\sqrt{-k}\), \(Q=-wC/\sqrt W\), \(p=v_\tau\). Use unscaled angular variables. \(H_\sigma=x-\sigma s\) is constant along the physical velocity \(-M/C+\sigma z/Q\); \(ds/d\tau=zH_{-\sigma,\theta}/Q\) on this ray. The [signed physical identity](../notes/2026-12-07-e68bc6c3-R515-directional-optical-phase-primitive.md) gives
\[
 L_{-\sigma}P={Q(L+g)/(2z)-\sigma P_\theta\over H_{\sigma,\theta}},
 \quad L=k_\tau/(2k),\quad g=-u+2p(X-M^2/C)/W,\quad
 X=(v_{\tau\tau}-up)/w^2-1 .
\]
The only term of \(U\) with three pure time derivatives on \(h\) is consequently
\[
 U_3=-{Q^2p\,h_{\tau\tau\tau}\over
                 z^2H_{+,\theta}H_{-,\theta}\,Ww^2}.
\]
Indeed along the \(\sigma\) ray it comes from \(-d_\tau(L_{-\sigma}P)\); the derivative of \(H_{\sigma,\theta}\) there is \(-(\partial_\theta c_\sigma)H_{\sigma,\theta}\). This produces the same \(U_3\) using either ray. All other factors of \(U-U_3\) use at most two radial derivatives of \(h\) and its angular derivatives. A first ray derivative of this remainder on each piece uses at most three. Any jumps in its remaining fixed coefficients must be included in its variation.

With \(r_\sigma=H_{\sigma,\theta}/Q\) the R564 material volume density is \(\ell=2zr_+r_-/(r_++r_-)\). Thus \(U_3\,ds= -p\,h_{\tau\tau\tau}\,d\tau/(zr_\sigma Ww^2)\) and \(\ell U_3=-2p h_{\tau\tau\tau}/[z(r_++r_-)Ww^2]\). On the real band \(1/r_\sigma<.919527398(1.682)\exp(.255926759+1.561\cdot.0017)\) by the northern inverse-density identity, R609 §3 and R612. Also \(|p|/(Ww^2)<1.515(1.112)/.630\). Hence either real ray mass and \(\int\|\ell U_3\|_\infty d\tau\) cost at most \(5.36\int\sup_\theta|h_{\tau\tau\tau}|\,d\tau/z\). This separates the actual thin high-derivative part from the rest of the potential. It is not itself the total Born term. [Density identity](../notes/2026-12-08-e68bc6c3-R606-reference-curvature-and-foot-energy.md) · [Current clipping and clock bounds](../notes/2026-12-08-e68bc6c3-R607-all-interior-material-propagation.md)

## Complete graph composition and limiting inverse

Use the cutoff Airy lift with the constant column on each positive collar. As in R569, the local residual maps \(H^{-1/3}\) to \(L^2\). The true whole zero-turn inverse and its adjoint exist by [R614](R614-complete-positive-cap-coercivity-at-the-explicit-rotation-lock.md). Testing the corrected extension against the Airy lift shows that the difference from the local Airy impedance maps \(H^{-1/3}\) to \(H^{1/3}\). The exact cosecant impedance has the same principal multiplier with difference \(O(j^{-4/3})\). Thus applying both exterior halfweights to the normalized end error gives a compact operator at either port, also for the admitted R616 cut perturbations. The left test uses the adjoint of the actual northern graph. Products of two order-minus-one errors have a compact intermediate \((1+|D_x|)^{-1}\).

The directional integration by parts in R515 has no interior endpoint term because the first derivatives of \(P\) and the chart have common traces. The actual R612 phase \(b\in(.69447969872,.70523388664)\) gives, after the R569 constant Cayley normalization, diagonal \(j[1+\exp(2\pi i(j\alpha+b/j))]+O(j^{-2})\). The rest consists of continuous mean-zero multipliers with bounded diagonal factors, and a compact error. The exact model gap is \(g=.5714555\). Fix \(T\) greater than the total multiplier norm bound \(m\), and take exceptional indices where the diagonal modulus is at most \(T\). Their minimum mutual spacing tends to infinity on \(j\ge J\): a fixed nonzero spacing \(k\) would require \(\|k\alpha\|\to0\). Every mean-zero trigonometric polynomial then has zero direct exceptional block. Uniform approximation gives \(o(1)\) there. The ordinary inverse costs at most \(1/(T-m-o(1))\); all feedback through it costs at most \((m+o(1))^2/(T-m-o(1))\). The triangular reconstruction factor tends to at most \((1+m/(T-m))^2\). First let \(J\to\infty\), then \(T\to\infty\). Restoring the finite square boundary gives index zero on \(\{u\in\ell^2:D(I+R)u\in\ell^2\}\), where \(R\) is the locked rotation multiplier and \(D_j=|j|,\ D_0=1\). Bounded finite scalar columns and rows may be retained as a square border. The material interior-source and trace readback use [R615](R615-complete-trace-coordinates-and-the-inhomogeneous-material-comparison.md).
