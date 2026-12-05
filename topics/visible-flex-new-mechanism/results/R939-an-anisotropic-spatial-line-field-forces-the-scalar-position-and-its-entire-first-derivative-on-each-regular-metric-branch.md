# A prescribed spatial line field determines the scale and its gradient on every regular metric branch

Take a positive definite material tensor \(g\), a \(C^2\) source immersion \(X\) and a prescribed nonvanishing \(C^2\) spatial vector field \(D\) along \(X\). Both \(X\) and \(D\) can depend on physical time. The following computation concerns each actual time and material point. In a regular material chart write \(P=dX\), \(E=dD\), \(n=D/|D|\), \(\Pi=I_3-nn^T\). A single scalar material field gives the actual physical surface \(Y=X+fD\). With \(L(s)=\Pi(P+sE)\) and \(a(s)=(P+sE)^T n\), its metric is
\[
 dY^TdY=L(f)^TL(f)+(a(f)+|D|\,df)(a(f)+|D|\,df)^T.
\]
Here covectors are columns. This identity also holds for a field such as \(D=A(X-c)\) with an anisotropic or nonsymmetric \(A\). The [rigid-frame scalar construction](R940B11-two-material-gradient-branches-for-a-bending-frame-on-the-entire-surface.md) gave the two optimal gradients at a prescribed scalar value. The [fixed spatial direction](R939-one-fixed-spatial-direction-gives-affine-finite-curvature-and-two-sided-ball-cones-for-an-entire-changing-surface.md) gives the case \(E=0\). The numerical [three-center reconstruction](../scripts/r939_reconstruct_the_scalar_radius_at_every_material_point_about_three_distinct_spatial_centers_on_the_full_meridian_spindle.py) used \(A=I_3\).

## Admissible scalar values before gradient integration

Let \(C^TgC=I_2\) and \(m(s)=\|L(s)C\|_{\mathrm{op}}\). At a prescribed scalar value \(s\), the minimum possible relative operator error over an unrestricted choice of its two gradient components is exactly \(|m(s)^2-1|\). Indeed, if \(a_1\le a_2=m(s)^2\) are the eigenvalues of \(C^TL(s)^TL(s)C\), the interlacing for a positive rank-one addition bounds the upper eigenvalue below and the lower eigenvalue above by \(a_2\). Adding \(\max(0,1-a_1)\) in a lower eigendirection attains the bound. As \(D\ne0\), every such rank-one addition can be obtained by a point gradient. The two sign choices generally have distinct integrability conditions.

For \(0\le\epsilon<1\), the complete set of pointwise possible values \(s\) is
\[
 \{m(s)\le\sqrt{1+\epsilon}\}\ \setminus\ \{m(s)<\sqrt{1-\epsilon}\}.
\]
The norm of an affine matrix is convex. Thus each set on the right is an interval, allowing an empty or unbounded interval. The second is open. For zero error this describes endpoints of the closed unit sublevel, and includes every interval on which \(m\) is identically one. Equivalently, \(g-L(s)^TL(s)\) must be positive semidefinite with zero determinant. This is a scalar polynomial condition of degree at most four together with a two-dimensional matrix inequality. A root from a *smaller* singular value can violate that inequality.

## The forced gradient on a transverse simple root

Suppose \(m(s)=1\) and its top singular value is simple. Let \(v^T g v=1\) with \(L^TLv=gv\). If \((Lv)\cdot(\Pi E v)\ne0\), the root defines a unique \(C^1\) function \(f\) locally when \(g\) is \(C^1\). Differentiating the generalized eigenvalue equation at the root gives, for both material coordinates,
\[
 f_i=\frac{v^Tg_i v-2(Lv)\cdot[(\partial_iL)_s v]}
             {2(Lv)\cdot(\Pi E v)},\qquad
 (\partial_iL)_s=\Pi(P_i+sE_i)-(n_i n^T+n n_i^T)(P+sE).
\]
The formula uses the actual source two-jet and the derivative of the fixed metric. No derivative of the extremizing eigenvector is required. Hence a further necessary and sufficient first-order compatibility on that regular branch is the full covector identity
\[
 (a(f)+|D|\,df)(a(f)+|D|\,df)^T=g-L(f)^TL(f)
\]
with this *forced* gradient. A pointwise optimum that chooses a different gradient does not realize the fixed metric. Conversely, if a global \(C^2\) scalar function selects these values and satisfies the covector identity throughout, \(X+fD\) is an actual \(C^2\) isometric immersion. Across a degenerate root the scalar branch and its first two derivatives must be supplied or matched. The pointwise calculation does not imply their existence. To produce the whole closed physical family one must also pay embedding, reach and the displacement requirements.

For \(D=A(X-c)\), \(E=AP\) and \(E_i=AP_i\). All components in the forced-gradient equation are available directly from the original six Cartesian jets. A numerically fitted scalar is a single integral field, with actual second derivatives
\[
 Y_{ij}=X_{ij}+f_{ij}D+f_iD_j+f_jD_i+fD_{ij}.
\]
The [spindle kernel](../scripts/r939_recover_the_implicit_scale_and_its_forced_gradient_on_three_nonradial_spatial_line_fields_of_the_actual_spindle.py) evaluates both the forced derivative and the two free optimal-gradient choices on transverse roots, then fits a common time-dependent scalar spline and reconstructs the full Cartesian two-jet. Its finite bracket search can miss tangencies, out-of-range roots and multiple crossings inside one cell. Its fitted surfaces must be checked separately on actual complete layouts. A positive error for one prescribed field only concerns that particular choice of \(D\).
