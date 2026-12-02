# A single closed state's genuine Fermi collar, its first transverse curvature jet, and the full material phase

Let the actual radius-\(i\) protected ribbon be \(P(s,u)=\gamma(s)+uB(s)\), \(s\in\mathbb R/L\mathbb Z\), where \(T'=\kappa N,\ N'=-\kappa T+B,\ B'=-N\). The scalar \(\kappa\) is signed. Use the true correspondence on **both** edges \(u=\pm i\). Suppose the oriented, connected closed embedded surface is a torus and the protected longitude is essential. For the actual true ribbon this last condition follows from its proved framing linking number of absolute value two. Cutting out the open protected ribbon then leaves a connected annulus. These hypotheses do not identify any unrelated cut in a polygonal proxy with the true edges.

## An exact single-state criterion

Start intrinsic unit geodesics at \(P(s,i)\) with velocity \(+B(s)\) pointing into the exterior. Write \(Y(s,v)\) for their normal fan. Require the regularity permitting a differentiable geodesic variation, Gauss' lemma and the scalar Jacobi equation on each smooth piece, with continuous \(Y,Y_s,Y_v,j,j_v\) through joins. Smooth metrics suffice. For piecewise smooth calculations these are explicit hypotheses at every join. A generic \(C^2\) embedding alone is not invoked as a geodesic uniqueness or differentiability theorem. A *complete normal fan* below is a one-to-one regular covering of the whole exterior including both edges, with no earlier return, and \(j=|Y_s|>0\).

The true longitudinal shifts extend to a free isometric circle action on the whole state if and only if there is a complete fan with the following properties (in the necessary direction take the smooth effective action and its regular quotient):
 
- All geodesics arrive at the same \(v=V>0\) at \(Y(s,V)=P(s+b,-i)\), with \(Y_v(s,V)=B(s+b)\) for one constant \(b\bmod L\).
- For each \(v\), \(K(Y(s,v))=k(v)\) is independent of \(s\).

Indeed \(I=dv^2+j(s,v)^2ds^2\) by Gauss' lemma. For \(j(0)=\sqrt{1+i^2}\) and \(j_v(0)=i/\sqrt{1+i^2}\) the scalar Jacobi equation is \(j_{vv}+K(Y)j=0\). The initial data follow from the true metric \(du^2+(1+u^2)ds^2\). ODE uniqueness therefore gives the same \(j(v)\) at every label. The phase \(s\mapsto s+h\) is isometric on both pieces, and the fixed translation \(b\) and matching unit velocities identify the same smoothly transported action on both rims. Equivalently one may continue the very same normal coordinates slightly across each seam into the true strip, where they coincide with its material chart up to \(b\). The matched arrival data in particular give \(j(V)=\sqrt{1+i^2}\), \(j_v(V)=-i/\sqrt{1+i^2}\) when the metric derivatives match. Conversely for a free isometric circle action the quotient is a circle with its arclength metric. Its unit horizontal lift through the rims is geodesic (the vertical momentum is zero and its speed is one). Lifting the exterior quotient interval gives precisely the complete fan. The endpoint map commutes with all true shifts, hence is a constant translation, and \(K\) is preserved. This criterion needs only one nonaxisymmetric embedding, not a deformation from an ambient surface of revolution.

A test with controlled curvature dispersion also gives an all-phase error. Suppose the full fan and exact constant rim registration already hold, \(0<m\le j\le M\), \(|K|\le k_*\), and all same-\(v\) curvature differences are at most \(\eta\). For two columns with the common initial data the Volterra equation for their difference has inhomogeneity bounded by \(M\eta\). Iterating its absolute kernel gives
\[
 |j(s+h,v)-j(s,v)|\le M\eta\,B(v),\qquad
 B(v)=\frac{\cosh(\sqrt{k_*}v)-1}{k_*},\quad B(v)=v^2/2\quad(k_*=0).
\]
Thus the relative metric operator error under every phase is at most \(2d+d^2\), \(d=M\eta B(V)/m\). This estimate does not absorb nonconstant arrival time, incorrect rim velocity, a cut locus, or a missing exterior. Using the approximate chart as a candidate family also requires that the physical maps after every shift are globally $C^2$ across their joins and continuous in the $C^2$ topology in the phase parameter. The listed first-derivative hypotheses alone give the Gram estimate. The full time family of pure shifts has the same image. For a genuine image change use the previously proved localized rigid moving patches with strict reach and material margins on the actual state.

## Exact first jet at the boundary of the physical shoulder

Let \(S\) be the *corrected smooth entropy potential*. Over either rim set \(u=\sigma(i+v)\), \(\sigma=\pm1\), \(v\ge0\) pointing from the true strip into the shoulder. Suppose the shoulder graph is \(X=P+zN\), with
\[
 S(P+zN)=c(v)S(P),\quad c(0)=1,\quad c'(0)=c''(0)=0,\quad g_N=\nabla S(P)\cdot N>0.
\]
The quoted derivatives below are taken one-sided at smooth longitudinal labels. Implicit differentiation gives \(z=z_v=z_{vv}=0\) all along the seam and
\[
 z_{vvv}(s,0+)=c'''(0+)\,S(P(s,\sigma i))/g_N(s).
\]
All mixed third derivatives containing fewer than three \(v\)'s vanish there, by differentiation along the seam. With the normal \(n=(N+uT)/\sqrt{1+u^2}\), the reference \(s,u\) coefficients are
\[
 E=1+u^2,\quad F=0,\quad G=1,\quad
 l=\kappa\sqrt{1+u^2},\quad m=-1/\sqrt{1+u^2},\quad n_{II}=0 .
\]
Indeed \(P_s=T-uN,\ P_u=B,\ P_{ss}=\kappa(N+uT)-uB,\ P_{su}=-N\). In the outward \(v\) coordinate the mixed coefficient changes by \(\sigma\), with no change in the determinant. All first metric jets and the first derivative of the normal agree at the seam because the embeddings agree to second order. In the first transverse derivative of the second form only \(\partial_v n_{II}\) gains \(z_{vvv} n\cdot N\). Consequently
\[
 \partial_vK_X(s,0+)=\frac{4i}{(1+i^2)^3}
 +\frac{\kappa(s)c'''(0+)}{1+i^2}
   \frac{S(P(s,\sigma i))}{\nabla S(P(s,\sigma i))\cdot N(s)} .
\]
The physical curve \(v\mapsto X(s,v)\) and the launched intrinsic geodesic have the same initial unit velocity \(\sigma B\); their one-sided directional derivative of \(K\) is identical. No derivative of the proxy surface enters this formula. A true shift action makes the correction constant on each rim separately. Two rigorous incompatible point intervals suffice to disprove that static action. One actual zero of \(\kappa\) forces the constant to be zero, if the correction is continuous there. The elementary cutoff \(c=(1-t)^3(1+3t+6t^2)+b t^3(1-t)^3\), \(t=v/(w-i)\), gives \(c'''(0+)=(-60+6b)/(w-i)^3\). Thus varying \(w\) by itself does not fix a nonconstant correction on the same protected rim. Choosing a higher-order flat beginning removes this particular obstruction but does not certify a longitudinal action further into the surface. A genuinely variable cutoff would have to arrange that \(\kappa(s)c_{vvv}(s,0)S(P)/g_N\) is constant; the formula remains valid if its first two transverse jets agree identically on the whole rim.

For constructive integration on the analytic exterior the physical geodesic equation is
\[
 x'=e,\quad e'=-\frac{e^TD^2S(x)e}{|\nabla S(x)|^2}\nabla S(x).
\]
On the modified shoulder use its actual metric or physical implicit equation in the local Frenet columns. Evaluating only the analytic parent's equation across the changed patch computes a different fan. The first diagnostic reads the two genuine rim rows in the already returned physical shoulder NPZ (computed with its spline frame) and estimates the curvature correction from its stored end jets. These quantities are floating diagnostics. The bounds for the genuine Frenet curve and the full Gibbs residual are needed for a rigorous exclusion. No complete fan, phase-invariant exterior, reach bound on the graft, or final isometric deformation is asserted by the diagnostic.
