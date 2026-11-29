# R935. A physical area correction on the complete marked sphere and a calibrated positive material density

## 1. A nonzero spatial direction on the actual return

Use the R925 two-port world, the R926 pair of stationary marked caps, and the original zero Cartesian coefficients. Write A(Y)=(2π)⁻¹∫|Y_x×Y_φ| dx dφ for the area of the whole moving upper annulus in its normalized raw coordinates. The lower moving annulus is its reflection. All remaining pieces have constant area. Fix A_* = A(Y₀) as a real integral of the original full world. The endpoints and existing charge records are those of R930/R933. The variable introduced here moves the surface in three-space.

In the last return use v∈[0,1], w=1−v. Before taking the outward normal offset, its radius and height are
\[
 r_0=.82-.02 f^3 z,\qquad h_0=1.06+f/100,\qquad
 f=1-(1-v)^3(1+v),\qquad z=1-(1-v)(1+v)^{1/3}.
\]
On 0<v<1 one has f′=2(1−v)²(1+2v)>0, f″=−12v(1−v)<0, z′>0 and z″>0. In fact z′=(1+v)^{1/3}−(1−v)/[3(1+v)^{2/3}] and z″=2/[3(1+v)^{2/3}]+2(1−v)/[9(1+v)^{5/3}]. Define
\[
 p=-r_0'/h_0'=2(3 f^2z+f^3 z'/f'),\qquad S=(1+p^2)^{-1/2}.
\]
Here p>0, p′>0, with limits zero and infinity at the two ends. For R=.105 the actual physical ray and height before the unequal horizontal bend are ρ=r₀+RS and H=h₀+RpS. Their derivatives satisfy H′=h₀′+Rp′S³>0 and ρ′=−pH′<0. Thus the physical return ranges through every radius between .80 and .925 precisely once at each angle. For H=H(ρ),
\[
 H_ρ=-1/p,\quad H_{ρρ}=-p'/(p^3H')<0,\qquad
 -H_ρ/\sqrt{1+H_ρ^2}=S=(ρ-r_0)/R .
\]
The function ρS increases strictly with ρ. On |cosφ|≤1/4 the physical horizontal x coordinate has absolute value at most .925/4<.31. Both R925 bend amplitudes act identically as the identity there, including their two derivatives. The original angular coordinate on the return is the ordinary polar angle. These are physical horizontal graphs in the actual shell.

Let E(a)=(1−a²)³ for |a|≤1 and zero elsewhere. In that patch put
\[
 f_0(ρ,φ)=E((ρ-.86)/.04)E(4\cosφ).
\]
Set it to zero on all other pieces. It is C², supported in [.82,.90] and |cosφ|≤1/4, with zero value, gradient and Hessian on its support boundary. The upper correction is λ f₀e_z. The lower correction is its reflected Cartesian vector. In each phase first use the same original material patch, then the same physical rotation and the same re-registration as for the whole moving shell. This leaves both ends, the collar, the bent sheet, the two complete stationary grips, their four distinct marks, and every shared Cartesian two-jet pointwise fixed relative to their prescribed motion. At |cosφ|<1/4 and .82<ρ<.90 the deformation is a true height change in the interior. For later Cartesian controls the bump remains a function of these original material labels.

## 2. A quantitative interval of true areas, with the full sphere geometry

On the support of f₀, the normalized physical area is the integral of √(1+|∇(H+λf₀)|²) against dX dY/(2π); the complementary area is constant. The function of λ is strictly convex because the integrand has positive-definite Hessian in the horizontal gradient and ∇f₀ is nonzero on an open set. Differentiating at zero and integrating by parts on the horizontal patch gives
\[
 A'(0)=(2π)^{-1}\int f_0(ρ,φ)(ρ S)'\,dρ\,dφ .
\]
Throughout [.84,.88] and |cosφ|≤1/8, f₀≥(3/4)⁶>1/6. The angular fraction is 2 arcsin(1/8)/π>1/13, using π<22/7. Since .80≤r₀≤.82, the increase in ρS on this radial interval exceeds [.88(.88−.82)−.84(.84−.80)]/.105>.18. All other support adds a nonnegative contribution. Consequently A′(0)>1/450.

For every real λ, 0<A″(λ)≤(2π)⁻¹∫|∇f₀|² dX dY. The angular support occupies less than 1/6 of the period because sin(π/12)>1/4. The radial derivative contribution is bounded by
\[
 (.90/6)(36/.04)\int_{-1}^{1}s^2(1-s^2)^4 ds<10,
 \qquad \int_{-1}^{1}s^2(1-s^2)^4 ds=256/3465 .
\]
The angular derivative has absolute value at most 24, so its contribution is at most (24²/6)(.08/.82)<10. This gives A″(λ)<20 on the full real line. For |λ|≤1/25000 it follows that A′(λ)>1/900. The actual attainable normalized areas include the entire closed interval A_*±1/22500000. Each requested area in that interval has exactly one root in the stated amplitude interval. The original mean-square-root surrogate and the current material action do not enter this claim.

This family preserves all the R930 geometry margins simultaneously. One has |E′|≤96/(25√5) and |E″|≤6. Thus on its physical support the cutoff factors have bounds |∂ρE|<43, |∂φE|<7, |∂ρρE|≤3750, |∂φφE|<98. In the orthonormal polar frame the two mixed Hessian entries are f_{ρφ}/ρ−f_φ/ρ² and the second angular entry is f_ρ/ρ+f_{φφ}/ρ². Using ρ≥.82 gives |∇f₀|<44, |mixed|<380, |angular|<200, and the full Cartesian Hessian norm is <4140. Extend the vertical shear in a neighborhood of this physical patch by making it independent of height there. For each local chart c=44/25000 bounds its distortion of tangent vectors and b=4140/25000 bounds the norm of its second derivative. The comparison length factor is at most 1+c<1.002. For a unit tangent use a reference unit-speed geodesic at that point. Its acceleration has norm at most 1/.095. Projecting the shear's second derivative onto the new unit normal and bounding the denominator by (1−c)² gives
\[
 |κ_λ|\le ((1+c)/.095+b)/(1-c)^2<11.1 .
\]
The rest of the sphere keeps its original estimates. Across a support boundary the actual second derivatives agree. These are local calculations of the metric and curvature on the entire glued surface. Global injectivity and both ordered normal balls now follow from the R919 short-chord comparison applied with the original complete surface at the very same phase, reference reach .095, displacement d=1/25000, length factor 1.002 and K=11.1. The already verified R930 strict inequalities use the larger budget d≤.0005 and give reach at least .09005. The actual diameter bound is 2.999+2d≤2.99908, which pays .03 of the initial diameter. The fixed grip diameter is .61, and the held-frame witness is at least .9035−d≥.90346. The corrected moment estimate of the R930 directed supplement uses only d and full reach for the marked and unmarked comparison spheres. Both have just been covered, since the same local modification is supported away from the caps. Its strictly positive lower bound for the Hausdorff change after arbitrary Euclidean alignment therefore applies.

## 3. Shape trials with exactly the original total physical area

Let q be any of the finite R925 Cartesian shape vectors, including additional clamped modes on subsequent levels. Let A(q,λ) be the normalized area of the corresponding upper shell, with the vertical correction just defined in the original registered patch. In every regular immersion this integral varies continuously in (q,λ) and has continuous first and second derivatives in these finite shape coefficients. It requires the actual first spatial derivatives of the vector field. In raw coordinates write C=Y_x×Y_φ and D=(f₀e_z)_x×Y_φ+Y_x×(f₀e_z)_φ. The area integrand for the vertical change is |C+λD|; the quadratic cross product of two vertical vectors vanishes identically. Its first and second derivatives are
\[
 ((C+λD)\cdot D)/|C+λD|,\qquad
 |(C+λD)\times D|^2/|C+λD|^3 .
\]
Horizontal regularity on the support is stable under small q, and the vertical correction leaves the oriented horizontal Jacobian there untouched. These formulas provide direct directed bounds for a changed candidate. One may certify the signs of A(q,±a)−A_* by integrating the pointwise differences at the same raw labels before forming the rational enclosure, and certify ∂λA>0 on the whole bracket. Directed bisection then yields a single physical λ(q). A failed sign, loss of regularity or unresolved cell keeps that candidate open. The original numerical sign is never transferred to an arbitrary new q.

For all q in a neighborhood of zero there is a unique small λ(q) with A(q,λ(q))=A_* by the implicit function theorem. It has derivative −A_q/A_λ. This is a genuine codimension-one area constraint. A clamped horizontal Cartesian shape mode which is nonzero off the vertical support remains nonzero after projection along the correcting column. The entire family therefore contains real spatial changes. For a sufficiently small finite-dimensional neighborhood, the strict displacement, tangent and curvature margins used in §2 persist uniformly by compactness. For a named finite trial one can instead retain the two full ordered physical balls or use the whole-cover R919 test. The primitive endpoint data have no q correction.

## 4. Calibrating the material density without introducing a fixed area bias

For the R933 raw annulus let δ=1/64 and let h be the real shared Hermite/Fourier field of any chosen fit, including its prescribed endpoint value and radial derivative. Use the normalized measure dx dφ/(2π), whose total measure is one. Let w=S₅(x/e)S₅((1−x)/e) for 0<e<1/2. Here S₅ is zero below 0, one above 1 and 10u³−15u⁴+6u⁵ in between. These piecewise polynomial cutoffs obey 0≤w≤1, vanish through order two at both hard rims and approach one on every interior point as e decreases. Write
\[
 A_0=\int(δ+h^2),\quad b=\int w h^2,\quad c=\int w^2 h^2.
\]
Since h is nonzero on an open interior set next to its hard trace, b,c>0 for a sufficiently wide plateau. For λ_c≥−1, ν_c=δ+(1+λ_c w)²h² has total A_0+2bλ_c+cλ_c², strictly increasing for λ_c>−1. At λ_c=−1 its total tends to δ by dominated convergence as the cutoff widens. The required A_* exceeds δ: on the unchanged actual unbent return its projected area alone is at least ((.925²−.80²)/2)·2 arcsin(1/4)/π>1/64. Hence choose a finite cutoff with A_0−2b+c<A_*. The unique admissible coefficient is
\[
 λ_c=\frac{A_*-A_0}{b+\sqrt{b^2+c(A_*-A_0)}}>-1.
\]
The resulting ν_c remains a positive finite piecewise polynomial/Fourier density with the exact two prescribed endpoint conditions. Every integral involving h and w here is a finite coefficient integral. The physical number A_* is a separate original integral. A calculation using a finite estimate of A_* retains the full directed or quadrature error of that estimate.

For any world from §3 with A(q,λ(q))=A_*, choose ν_c of the same total by this construction and freeze the reference radial mass m_f of total A_* from the calibrated reference once. This chooses a new material identity whenever the previously uncalibrated R933 reference had a different total. The two positive inverse equations now use m_q=m_f exactly. Their column redistribution and all free zero-marginal controls remain available, their genuine spatial support is unchanged, and their true all-phase physical area row is s=log(μ/ν_c) at the actual inverse labels. There is no hidden global area debt in M and no additional total-area penalty on this class. The two actual anisotropy rows and the local density ratio, the whole surface and hard material two-jets, and refinements to solver precision remain independent requirements. These results give an exact total-area subfamily and a calibratable positive finite coordinate system. They do not establish a common pointwise metric on the complete physical shell.
