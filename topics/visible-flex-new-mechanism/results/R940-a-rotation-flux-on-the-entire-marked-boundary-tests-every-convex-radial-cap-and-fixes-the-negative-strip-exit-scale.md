# A necessary signed flux for an entire marked cap

Suppose a compact disk immersion \(X\) carries an isometric circle action \(\Phi_\alpha\) for its induced metric, with its marked outer boundary a single orbit. Write \(S=dN\) with the outward convention that a round sphere has positive principal curvatures. The shape \(B=\Phi_\alpha^*S\) is taken in the same intrinsic frame. The cap need only be \(C^2\) for the following integral identity when the given rotations and boundary chart are \(C^2\). Let \(I_a=|X-a|^2/2,\ h_a=(X-a)\cdot N,\ D=S-B\). Then
\[
 \nabla^2 I_a=g-h_a\,II,\qquad {\rm div}(\operatorname{cof}D)=0,\qquad
 \operatorname{cof}D:S=2K-\operatorname{cof}B:S=\det D.
\]
The middle identity is distributional Codazzi, using \(\operatorname{cof}D=(\operatorname{tr}D)I-D\) in dimension two. It is valid for a \(C^2\) immersion by distributional differentiation of its \(C^1\) tangent frame. \(S,B\) and their boundary values are continuous. One may first integrate with a smooth collar cutoff tending to the indicator function and take the boundary limit. The trace difference integrates to zero since the rotation preserves the metric area form and the entire disk.

On the boundary let \(T\) be the increasing unit tangent, \(V\) the unit conormal pointing out of the cap, \(k=\langle dN(T),T\rangle\) and \(m=\langle dN(T),V\rangle\). A subscript \(\alpha\) denotes the same datum at the shifted arclength mark in the rotated intrinsic frame. Integration gives
\[
 {\cal F}_\alpha(a)=\oint \left[(k-k_\alpha)(X-a)\cdot V-(m-m_\alpha)(X-a)\cdot T\right]ds
             =-\int h_a\det(S-B)\,dA .
\]
In particular \({\cal F}_\alpha(a)\ge0\) for every phase if both forms are positive semidefinite and \(h_a\ge0\). For positive definite matrices with the same determinant, \(\det(S-B)\le0\) by diagonalizing \(S^{-1/2}BS^{-1/2}\); equality forces \(S=B\). At a parabolic point take the rank-one semidefinite forms directly. On a cap contained in the boundary of a convex body any \(a\) in the convex hull of its rim satisfies the support condition, without specifying a cap height. Equivalently the scalar at origin must dominate the support of the boundary convex hull in the direction of its translation coefficient, since the left side is affine in (a). The new gate depends only on the entire marked rim and its normal. The post-cylinder ambient changes were certified for tube and cap diameter; global convexity after those changes is an extra hypothesis if this sign is applied to those particular objects. It does not furnish a continuous relative-Gram lower bound for general near-isometries. The divergence calculation is the localized Herglotz identity. [Ghomi and Spruck, §6 and references](https://ghomi.math.gatech.edu/Papers/rigidity.pdf).

A check on the first derivative is available. Use arclength shift as the phase variable and write \(T_s=\eta V-kN,\ V_s=-\eta T-mN\); the geodesic curvature in this convention is \(\eta\). If it is constant, integration by parts gives
\[
 {\cal F}'_0=-\oint m\,ds-\eta\oint (X-a)\cdot(kT+mV)\,ds=-\oint m\,ds ,
\]
since \(kT+mV=N_s\). Thus the zero mixed period already certified for b3 removes the first-order obstruction. The finite shifts test further data.

## Which side of a short analytic saddle can meet an everywhere convex radial cap

Let \(\Gamma(s)\) be a strictly convex analytic planar waist with nonconstant curvature \(\kappa\), parametrized by arclength. Set \(J(0)=1,\ J'(0)=0,\ J''=-KJ\) with \(K(z)=\gamma(z^2-\epsilon^2),\ \gamma>0\). Set the waist conormal to the constant vertical vector, \(k(0,s)=\kappa(s)>0,\ m(0,s)=0\), and \(n(0,s)=-\gamma\epsilon^2/\kappa(s)\). The waist is a reflection seam, with no straight cylindrical insert. Its two-sided \(C^2\) reflection has \(X_{sz}=0\) and \(X_{zz}\) horizontal there. The analytic Codazzi system for \(k,m\) is in evolution form with \(n=(K+m^2)/k\), so Cauchy–Kovalevskaya with the parameter \(\epsilon\) supplies a uniform open neighborhood of this compact periodic waist. The Gauss–Weingarten connection is flat and has the initial periodic frame and position, hence the developed strip closes around the material circle. All sufficiently small \(\epsilon\) give true solutions on \(0\le z\le L\epsilon\) for each fixed \(L\).

Apply the same divergence identity to this complete belt. Its lower boundary flux is zero: \(m=0\), \((X-a)\cdot V\) is constant there, and \(k-k_\alpha\) has zero mean. The upper belt conormal is the opposite of the conormal of the prospective cap. Hence its prospective \({\cal F}_\alpha(a)\) equals \(\int_{\rm belt} h_a\det(S-B)\,dA\), determined before the cap is chosen. Uniformly up to \(L\epsilon\), \(J'/J=O(\epsilon^3)\);
\[
 m_z=n_s/J-2(J'/J)m,\qquad k_z=m_s/J+(J'/J)(n-k)
\]
give \(m=O(\epsilon^3),\ k=\kappa+O(\epsilon^4),\ n=K/\kappa+O(\epsilon^6)\). The analytic angular estimates hold also for the derivatives needed here after a fixed shrink of the common strip. Thus
\[
 {\cal F}_\alpha(a_\epsilon)=
 \gamma\epsilon^3(L-L^3/3)\oint h_{a_0,\Gamma}
 \frac{(\kappa-\kappa_\alpha)^2}{\kappa\kappa_\alpha}\,ds+o(\epsilon^3).
\]
One may choose \(a_\epsilon\) as the average of the terminal rim; then it is in its convex hull and \(a_0\) is interior to the planar convex waist. At any phase that changes the curvature function the integral is strictly positive. For \(L>\sqrt3\) a convex radial completion is therefore impossible for all sufficiently small \(\epsilon\). For \(1<L<\sqrt3\) the positive first term at a fixed such phase clears this one necessary sign test. It supplies neither an exact completion nor a uniform positive bound for every phase. Existing compactness obstructions to taking the nonconvex portion to zero still apply. The arbitrary convex geometric lid without a global isometric clock is unaffected.
