# R371. Global full curvature charts on short and overhanging positive rotational disks

**Proved for each fixed smooth positive rotational disk.** Every smooth symmetric projected angular-curvature input has a unique positive Codazzi solution on a short cap. On an overhanging cap, a once-rotated directional curvature has a corresponding global chart after removing exactly its mean and second cosine coefficient. These are genuine whole-disk solutions, with all finite input amplitudes allowed. Their complete remaining boundary rows are outputs. Curvature is bounded in terms of the prescribed data, with no assertion that arbitrary inputs meet the numerical closed-surface budget.

This differs from the finite difference-spectrum/anchor-phase chart of [R367](R367-finite-difference-spectrum-on-variable-curvature-caps-with-an-explicit-budget.md): the boundary input here is a projected directional normal curvature, and no free boundary phase is concealed. The theorem does not itself identify the cap with the actual negative donor of [R368](R368-the-finite-gripped-belt-reaches-a-true-simple-root-with-the-full-difference-winding.md).

## Part I. All nonconstant angular normal curvature on a short positive cap

Let g=dr²+a(r)²dθ² be a smooth regular polar disk 0≤r≤R, of strictly positive Gaussian curvature K=−a''/a, with a'(R)>0. All angular variables have period 2π. Fix the normal giving positive second form, and write its entries in the radial and angular orthonormal frame as A,B,C. For every smooth real even π-periodic f with angular mean zero, there is exactly one smooth positive Codazzi tensor of determinant K, invariant under the half-turn and the two coordinate reflections, such that
$$
 C(R,\theta)-\langle C(R,\cdot)\rangle=f(\theta).
$$
The actual rim mean and the entire mixed row B are outputs, not free prescriptions. The tensor develops into an isometric immersion of the disk. This theorem gives a global nonlinear cap chart for *all* finite smooth f in this symmetry class. Its curvature estimate depends on the specified f; embeddedness, a numerical tube, and coincidence with the negative body are separate conditions.

The regular convex rotational reference exists: a'(0)=1, a''=−Ka<0 off the pole and a'(R)>0 imply |a'|<1 away from the pole. Its height derivative √(1−a'²) gives a regular smooth pole since K(0)>0 and the regular polar metric has the standard odd radial a. Its positive angular curvature at the rim is the constant C₀=√(1−a'(R)²)/a(R). This reference starts the homotopy prescribing λf for λ from zero to one.

### A comparison and a linear inverse

Use a pole-regular global conformal coordinate with the symmetry axes real and imaginary. Write w for the complex traceless coefficient in its orthonormal frame, q=e^{2ω}w, h=(A+C)/2=√(K+|w|²). In the polar frame write w_pol=e^{2iθ}w=(A−C)/2−iB. Then C=h−Re w_pol. For two positive solutions, or a solution and its variation, the difference in C is respectively
$$
 \delta C=\Re(U\,\delta w_{\rm pol}),\quad
 U=(\bar w_{1,{\rm pol}}+\bar w_{2,{\rm pol}})/(h_1+h_2)-1,
 \qquad U_{\rm lin}=\bar w_{\rm pol}/h-1.
$$
Both U take values strictly in the left half-plane. Subtracting the conformal Codazzi equations q_bar=e^{2ω}∂_z h as in the relative cap theorem gives |(δq)_bar|≤k|(δq)_z|+c|δq| with k<1 on the disk. For fixed solutions the constants may depend on their derivatives. The linearized homogeneous equation has the same property. Every zero of a nontrivial such scalar is isolated and of strictly positive index by the local similarity principle.

If δC has one strict sign on the whole rim, then U δw_pol lies in a single open half-plane; δw_pol is nonzero of winding zero. Consequently δq in the pole-regular frame has boundary winding −2, impossible by its positive zero indices. If δC is identically zero on the rim, δq takes values on the oriented real line with direction proportional to e^(−2iθ)i/U; the positive conformal factor is immaterial. This line has winding −2. Unless δq≡0, local division by the smooth nonzero line direction and real reflection across the boundary show that its rim zeros also have positive reflected indices. Argument counting on the disk (excise small semicircles around rim zeros, each contributing minus half its full local index) gives
$$
 2\sum_{\rm interior}m(z)+\sum_{\rm rim}m(z)
   =2\operatorname{wind}(e^{-2i\theta}i/U)=-4 ,
$$
impossible. Thus projected boundary data PδC=0 (P removes the mean) imply equality in the nonlinear comparison and trivial kernel in the linearized problem. In particular the output mean lies between min and max values allowed by comparison with the rotational reference, although this alone need not bound C uniformly away from zero at large prescribed oscillation.

The linearized interior/rim operator
$$
 \dot q\longmapsto (L\dot q,\ P\Re[U_{\rm lin}e^{2i\theta}e^{-2\omega}\dot q])
$$
is Fredholm of index zero on half-turn and reflection invariant Hölder spaces (say unknown C^{m,α}, bulk C^{m−1,α}, rim C^{m,α}, m≥2). Pointwise real-line boundary conditions complement a first-order scalar real-linear uniformly elliptic Beltrami system: the decaying principal mode spans a complex nonreal eigendirection, on which no real nonzero boundary functional vanishes. Removing one output constant is finite-dimensional and preserves Fredholmness. Restriction to this finite symmetry group also preserves Fredholmness by averaging a parametrix. Homotope the bulk principal coefficients to those of ∂bar, lower terms to zero and U_lin to −1 in the left half-plane. All these homotopies respect these symmetries; the rotational conformal factor is a positive constant along the rim. At the model operator take any particular smooth symmetric solution of the bulk row by the Cauchy transform followed by symmetry averaging. For the remaining projected real rim row it suffices to solve P Re(e^{2iθ}q)=g, with g mean-zero even and π-periodic. The holomorphic function G whose real part on the unit circle is g and imaginary constant is chosen zero at the center satisfies G(0)=0, is even and real under conjugation, and has a double zero at the pole. Thus q=G/z² solves the remaining problem with the required regularity. The zero mean and the two symmetries exclude the constant and linear holomorphic contributions to G; there is no kernel since all cos(2jθ), j≥1, are independent. This also shows the correct cokernel is gone after projection and symmetry. Index zero and the previous trivial-kernel argument give an inverse at each solution. The Banach implicit function theorem gives openness.

### A rim estimate for the unknown shear at the largest trace

Put H=A+C. The standard Codazzi-cofactor identity
$$
 (\operatorname{cof}S):\nabla^2H=\Delta K-4K^2+KH^2-2\sum_i\det(\nabla_i S)
$$
bounds H² by sup(4K−ΔK/K) when the global maximum is attained in the interior: there the two derivatives of S are traceless and their determinants are nonpositive. Suppose instead that H*=max H occurs at θ0 on the rim. In this paragraph all variables and positive constants a=a(R), b=a'(R)/a(R), K=K(R), K_r=K'(R) are evaluated there, and primes on angular data denote θ derivatives. At that point H_θ=0, A_θ=−C_θ and the outward radial derivative H_r≥0. Codazzi and differentiated Gauss are
$$
 C_r=B_\theta/a+b(A-C),\qquad B_r=A_\theta/a-2bB,\qquad
 C A_r=K_r-A C_r+2BB_r .
$$
They give the identity without any division by B,
$$
 C H_r=K_r-b(H_*^2-4K)-[(A-C)B_\theta+2B C_\theta]/a .
$$

A curvature estimate for the unknown B_θ at that *same* maximum follows solely from the prescribed nonmean C on the whole rim. Set
$$
 E(\theta)=C(\theta)(H_*-C(\theta))-K .
$$
For every θ, E−B²=C(H*−H)≥0, and equality holds at θ0. With L_j=‖∂_θ^j f‖∞ (j=1,2), one has 0<C≤H* and
$$
 \|E''\|_\infty\le H_*L_2+2L_1^2 .
$$
Indeed C' and C'' equal λf' and λf'' along the homotopy. Any nonnegative periodic C² function obeys |E'|²≤2‖E''‖∞E by applying Taylor's upper bound to the real periodic lift at step −E'/‖E''‖∞; the identically zero second derivative case is immediate. If B(θ0)≠0, differentiation at contact gives E'=2BB_θ, hence |B_θ|≤√(‖E''‖∞/2). If B(θ0)=0, the second derivative of E−B² there is nonnegative and gives the same inequality. Since |A−C| and 2|B| each are at most H*, the rim maximum satisfies
$$
 b(H_*^2-4K)\le (K_r)_+
    +H_*[\sqrt{H_*L_2/2+L_1^2}+L_1]/a .                 \tag{1}
$$
The right side grows only as H_*^{3/2}, whereas b>0. This gives a uniform finite upper bound for every λ, with no lower bound on C assumed beforehand and no restriction on the size or oscillation of f. For example the larger of the interior bound and
$$
 1+\max\{4\sqrt{K},\ \sqrt{8(K_r)_+/b},\ 32L_2/(a^2b^2),\ 16L_1/(ab)\}
$$
bounds H*. This follows by splitting √(H*L₂/2+L₁²)≤√(H*L₂/2)+L₁ in (1). The positive eigenvalues then belong to [min K/H*,H*] throughout the disk. In particular both C and every shear are bounded, C has a uniform positive lower bound, and the unknown output mean lies in a compact interval.

### Closedness and the entire cap chart

The preceding ellipticity and curvature estimates suffice for continuity up to λ=1. Details of the boundary normalization matter because prescribing C gives a parabola in the Hopf-coefficient plane, not a modulus circle. In a smooth conformal chart a fixed distance from the pole use X=Re w_pol, Y=Im w_pol. At each z the map
$$
 (X,Y)\longmapsto (X-h,Y)=(-C,Y)
$$
preserves orientation with Jacobian factor 1−X/h>0. On the above compact ranges of the tensor and of K≥min K>0 it is uniformly smoothly invertible with uniformly bounded distortion (explicitly X=(K+Y²−C²)/(2C)). Its smooth dependence on z and the known frame is uniformly bounded there. Conjugating the original first-order elliptic system by this change in target coordinates therefore leaves a uniform local inequality |v_bar|≤k'|v_z|+c' with k'<1 and c' finite independent of derivatives of the solution. In detail the derivative chain rule multiplies with a real-linear orientation-preserving target derivative of bounded distortion; composing two linear maps of bounded quasiconformal distortion multiplies their distortion bounds, and the explicit z-derivatives give bounded additive terms. This can equivalently be checked in the solved real-linear Beltrami equation. Add to its real coordinate a smooth extension of λf plus the bounded unknown constant mean, so v=−C+λf+mean+iY has real boundary part zero. Reflection by v↦−conjugate(v) across real conformal boundary charts gives the same uniform inequality across the rim, with v uniformly bounded on the enlarged collar. Off the collar use the original uniform inequality and bounds for q itself.

For clarity, |v_bar|≤k'|v_z|+c' implies a measurable equation v_bar=μv_z+g with |μ|≤k', |g|≤c'. Localize by a cutoff, absorb the bounded cutoff derivatives using the L∞ bound for v and invert I−μB in L^p for p>2 close enough to 2; the Beurling transform B is an L² isometry with L^p norm tending to one at 2. Cauchy transformation gives uniform local W^{1,p} and hence a uniform Hölder bound up to the boundary. With this Hölder bound, all original quasilinear coefficients in the transformed variable (and known metric) have uniform Hölder bounds; the boundary condition now is a fixed real line. First-order elliptic interior/boundary Schauder estimates yield a uniform C^{1,α} bound (decreasing α if necessary), and differentiation bootstraps to each fixed order. Smoothness of f ensures that all needed boundary derivatives of its extension are fixed. These are the same Ahlfors–Bers and Agmon–Douglis–Nirenberg estimates used for the relative-spectrum disk. The limit of any sequence of solutions whose parameter converges has the original symmetry, smoothness, determinant, Codazzi and projected rim condition, with positive eigenvalues since min K/H*>0. This proves closedness. The reference start, openness, closedness, and uniqueness furnish the claimed entire chart; its local maps are smooth in finite Hölder spaces and agree by uniqueness. The Gauss–Weingarten development exists globally on the disk by simple connectedness.

For overlapping-domain matching this removes the nonlocal spectral phase from the *choice of individual positive cap*; it gives its whole angular C profile up to its determined mean and returns its actual mixed B. A joint construction still has to enforce the scalar mean at the outer feedback, the full data at the second positive latitude (or a compact self-consistency argument there), and the true negative/turn continuation and waist or grip on the same metric. Estimate (1) is a finite a priori bound, not an automatic numerical curvature bound 2.8 for arbitrary input.


## Part II. All-amplitude directional curvature at an overhanging rim

Let g=dr²+a(r)²dθ² be a smooth rotational disk with regular pole, K>0 on the closed disk, and a'(R)>−1. The rotational convex immersion exists as before: a' decreases from 1 to a'(R), so |a'|<1 off the pole. Use the positive second form and both coordinate reflections. In the boundary polar orthonormal frame define h=(A+C)/2 and w=(A−C)/2−iB. Rotate the frame by the additional angle γ(θ)=θ, put ŵ=e^{2iθ}w, and take the directional normal curvature C̃=h−Re ŵ. Then for any smooth even π-periodic real function f having zero mean and zero cos(2θ) coefficient there is a unique positive Codazzi tensor with determinant K, invariant under both coordinate reflections and half-turn, such that
$$
 P_{\ge4}\widetilde C=f .
$$
The projection removes just the constant and cos(2θ) on this symmetry space. Those two coefficients and the other directional row are outputs of the actual whole-disk solution. The tensor develops to a single isometric immersion. In particular one may use this graph directly for an overhanging rim −1<a'(R)<0, with no preliminary decrease of the outward-to-waist donor slope required to make a short cap. The tensor still has to meet the other material solution on the same metric.

### Sign changes give exactly the correct two missing scalar outputs

In a conformal coordinate regular at the pole use the global traceless coefficient q and conformal factor e^{2ω}. At the rim ŵ=e^(4iθ)e^(−2ω)q. For two positive solutions let δq=q1−q2. Then
$$
 \delta\widetilde C=\Re(U e^{4i\theta}e^{-2\omega}\delta q),\quad
 U=(\overline{\widehat w_1}+\overline{\widehat w_2})/(h_1+h_2)-1 .
$$
U lies strictly in the open left half-plane. At an infinitesimal variation use U=overline(ŵ)/h−1. In either case the homogeneous difference solves |(δq)_bar|≤k|(δq)_z|+c|δq| throughout the disk, k<1; this follows by subtracting q_bar=e^{2ω}∂_z√(K+e^(−4ω)|q|²), keeping the principal pair at one actual solution. The same holds for the true linearized interior operator.

Unless δq vanishes identically, the real boundary function δC̃ has at least eight alternating sign intervals. Here are the global factorization details. Write δq_bar=μδq_z+νδq with |μ|≤k and |ν|≤c, measurably, and extend the coefficients by zero past the disk. The inhomogeneous Beltrami solution σ obtained via the L^p inverse near 2 belongs locally to W^{1,p}, p>2, and exp(−σ)δq is μ-quasiregular. Stoilow factorization gives exp(−σ)δq=H∘χ, where χ may be chosen an orientation-preserving quasiconformal homeomorphism of the disk onto the disk by uniformizing the image quasidisk. Its boundary map θ↦β is a Hölder homeomorphism with Hölder inverse (a planar quasidisk Riemann map has a quasiconformal reflection extension), and H is holomorphic and continuous up to the rim. The nonzero coefficient W(β)=U e^(4iθ)e^(−2ω)exp σ in these coordinates has winding four. Thus e^(−4iβ)W/|W| has a periodic Hölder argument ψ. Take the nonvanishing holomorphic L whose logarithm has boundary imaginary part ψ using harmonic extension and a harmonic conjugate on the disk. Its boundary values are Hölder, decreasing the exponent if needed. Consequently
$$
 \delta\widetilde C(\theta(\beta))
  =(|W|/|L|)\,\Re[e^{4i\beta}L(e^{i\beta})H(e^{i\beta})].
$$
The real part on the right has all Fourier modes of order <4 zero. It cannot vanish identically unless H=0: the holomorphic function z⁴LH then has identically zero real part and vanishes at 0. A nonzero continuous real periodic function orthogonal to all modes of order <4 has at least eight alternating sign intervals. Otherwise put one separating point between each consecutive change of sign, including zeros or zero intervals if present. For 2j≤6 intervening sign changes the product of sin((β−β_i)/2) over these 2j points is a periodic real trigonometric polynomial of degree at most j; choose the constant sign to make its product with the original function nonnegative and positive on some interval. With no changes use a constant. Its integral contradicts the orthogonality. A positive weight and the orientation-preserving circle reparametrization preserve sign alternation. This proves the claim in both the fixed and linearized equations.

A nonzero constant plus cos(2θ) has at most four sign changes. Thus P_{≥4}δC̃=0 implies δq=0 and the whole tensor agrees, both nonlinearly and in the linearized kernel. For the linear inverse use the Fredholm homotopy in Part I above. The boundary functional is pointwise nonzero before projecting out the two known finite outputs and complements the first-order real elliptic system. Homotope U to −1 in its left half-plane, and deform the interior operator to ∂bar preserving reflection and half-turn. At the endpoint prescribe a symmetric particular solution of the bulk row; its remaining real even boundary residual g lies in modes 4,6,... . Its harmonic conjugate yields a holomorphic G with boundary real part g, real reflection symmetry, and Taylor expansion starting at z⁴. Then q=G/z⁴ realizes the remaining boundary row up to its inessential constant sign and positive radial scale. Conversely such a holomorphic q has no kernel. Thus index zero and the zero-kernel comparison give an inverse at every solution in the required Hölder spaces. The reference starts the path along λf and the implicit theorem proves openness.

The same sign comparison gives explicit control of the as-yet-unprescribed low rows. At the rim the rotational reference has C̃_ref=h0−X0 cos(2θ) for known X0=(A0−C0)/2. Write the solution minus its reference as
$$
 \delta\widetilde C=\lambda f+\ell_0+\ell_2\cos(2\theta).
$$
In 0≤θ≤π/2, reflection gives |f'|≤‖f''‖∞min(θ,π/2−θ), whereas sin(2θ)≥(4/π)min(θ,π/2−θ). If |ℓ2|>(π/8)‖f''‖∞ then δC̃ is strictly monotone on each quadrant, so cannot have eight alternating signs. The identically zero difference also obeys the resulting bound. Strict one-sign comparison also gives
$$
 |\ell_2|\le(\pi/8)\|f''\|_\infty,\qquad
 |\ell_0|\le \|f\|_\infty+|\ell_2|.
$$
Thus the entire directional rim profile and all its angular derivatives of any specified finite order are bounded along the homotopy solely by the prescribed smooth f and the known reference. In particular set L_j to any uniform upper bounds on |∂_θ^j C̃| for j=1,2 using these two inequalities.

### Curvature even where the ordinary boundary geodesic curvature has the wrong sign

Let b=a'(R)/a(R), a=a(R), and H=A+C. If H*=max H is attained in the interior, the same cofactor maximum estimate gives H*²≤sup(4K−ΔK/K). At a rim maximum θ0, H_θ=0 and H_r≥0 in the outward meridian coordinate; the unrotated Codazzi identity there is
$$
 C H_r=K_r-b(H_*^2-4K)+2\operatorname{Im}(\bar w w_\theta)/a .
$$
For any smooth angular rotation γ, ŵ=e^(2iγ)w has Im(bar w w_θ)=Im(conj(ŵ)ŵ_θ)−2γ'|w|². With Ã=h+Re ŵ, B̃=−Im ŵ this gives, **with the physical C still on the left**,
$$
 C H_r=K_r-(b+\gamma'/a)(H_*^2-4K)
       -[(\widetilde A-\widetilde C)\widetilde B_\theta+
                         2\widetilde B\widetilde C_\theta]/a.
$$
For γ=θ the effective coefficient b_eff=(a'(R)+1)/a is strictly positive. Because rotating the frame preserves Gauss, E=C̃(H*−C̃)−K≥B̃² on the whole rim, with equality at the same maximizing point. One has ‖E''‖∞≤H*L2+2L1²; the nonnegative-function derivative bound |E'|²≤2‖E''‖∞E and contact give |B̃_θ|≤√(‖E''‖∞/2), also when B̃=0 by taking second derivatives. Therefore
$$
 b_{\rm eff}(H_*^2-4K)
  \le (K_r)_+ + (H_*/a)[\sqrt{H_*L_2/2+L_1^2}+L_1].
$$
This bounds the trace uniformly at every λ and imposes a positive lower eigenvalue min K/H*. It does not depend on any a priori ellipticity of the moving solutions. As in the short-cap proof one can explicitly bound the rim H* by 1+max(4√K,√(8(K_r)_+/b_eff),32L2/(a²b_eff²),16L1/(ab_eff)).

In a collar transform the target tensor variable smoothly to (−C̃,Im ŵ) after the two frame rotations. Its distortion is uniformly bounded on this compact tensor range: the derivative determinant of (X,Y)↦(X−√(K+X²+Y²),Y) is 1−X/h>0. Add the controlled complete real boundary datum by a radial smooth extension. Real reflection then yields uniform local W^{1,p} and Hölder control of this transformed variable, with p>2 near two; the interior uses q. Coefficients of the first-order elliptic equation are Hölder after this improvement, and the fixed real boundary condition gives C^{1,α} Schauder bounds. Differentiated estimates bootstrap to every fixed order, exactly as in the short-cap theorem. All derivatives of the two low boundary outputs are controlled since they are multiples of 1 and cos(2θ). Compactness and the positive eigenvalue margin now close the path up to λ=1. This proves the all-amplitude graph.

It is a global result for an individual cap on each fixed positive rotational metric. It does not identify two arbitrary Cauchy traces, construct a strictly positive full collar of the nonanalytic donor, or ensure that the actual principal curvatures for its target spectrum are <2.8. A closed matched immersion and its required geometric estimates are still needed.


## Primary analytic inputs and the remaining global task

The measurable Beltrami estimate is supplied by L. Ahlfors and L. Bers, *Riemann's mapping theorem for variable metrics*, Annals of Mathematics 72 (1960), 385–404, §1, especially the Cauchy and Beurling operators and the inhomogeneous inverse for $p>2$ near two: [primary article](https://www.cimat.mx/~mmoreno/teaching/fall10/AhlforsBers.pdf), [DOI 10.2307/1970141](https://doi.org/10.2307/1970141). The real-line boundary condition used after the displayed target change satisfies the complementing condition. The subsequent classical system Schauder input is S. Agmon, A. Douglis and L. Nirenberg, *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. II*, Communications on Pure and Applied Mathematics 17 (1964), 35–92, [primary publisher article](https://onlinelibrary.wiley.com/doi/10.1002/cpa.3160170104).

The degree and sign arguments, the exact boundary maximum identity, the shear estimate at contact (including zero shear), and the bounds on the two unprescribed low coefficients have all been given explicitly above. In particular the effective positive boundary coefficient in Part II is $(1+a')/a$; the physical unrotated $C$ remains on the left of the radial maximum identity. No replacement of that physical factor by the directional one is used.

For the closed construction the task is still to produce a self-consistent cap and negative/turn body on one metric, with complete matching and the finite geometry required in [R364](R364-finite-belt-improved-grip-and-held-with-a-complete-closed-tube-window.md). The all-amplitude graph supplies actual cap outputs for that problem; it is not an invariant-ball or fixed-point theorem for the coupled problem.
