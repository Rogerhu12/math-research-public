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

## A fixed invertible affine direction on a single initial closed surface

Let $M$ be a compact surface without boundary, $X$ a $C^2$ immersion, $g=dX^T dX$, $c$ a fixed spatial point and $A$ a fixed invertible real $3\times3$ matrix. Suppose $Y_t=X+f_t A(X-c)$ has metric $g$ for every $t$ in a connected interval starting at $0$, with $f_0=0$, $f_t$ continuously differentiable in material position and $f_t(p)$ continuous in time. Then $Y_t=X$ for all $t$. No orientation or sign condition on $A$ is required.

Fix a time $t_1$ and take the open set on which the displacement of $Y_{t_1}$ is nonzero. Write $R=X-c$, $D=AR$. At each point of this set, $D\ne0$ and the scalar $f_t$ takes every value between $0$ and $f_{t_1}$. By the metric identity above, $m(s)=1$ throughout this interval. At an interior value $s$, take a $g$-unit vector $v$ attaining the norm. For small $\rho>0$ the two vectors $L(s\pm\rho)v$ have norm at most one and their average has norm one. Squaring and adding gives $\Pi APv=0$. Since $A$ is invertible and $D=AR$, $Pv$ is parallel to $R$. Moreover $1=|L(s)v|=|\Pi Pv|=|Pv|$, so $Pv$ is perpendicular to $D$. In particular, $R$ is tangent to the initial surface on this whole moving set and $R\cdot D=0$ there.

Define the global $C^1$ material vector field $u=(P^TP)^{-1}P^TR$. It is complete by compactness. On the open set in question $Pu=R$ and $dD(u)=D$. The exact norm equation on $u$ at $t_1$ becomes
\[
   |R+(df_{t_1}(u)+f_{t_1})D|^2=|R|^2 .
\]
Perpendicularity gives $df_{t_1}(u)+f_{t_1}=0$, so the displacement $f_{t_1}D$ remains constant on a flow line for as long as it is nonzero. By continuity that line cannot leave this open set in finite forward time. Yet $dR(u)=R$ on it, forcing the nonzero spatial radius to grow exponentially on a compact image. Thus the moving set is empty. The argument applies separately to every $t_1$.

The three nonlinear scalar fits use different pre-existing source surfaces at different times. Their reference is the initial metric, and a fixed affine matrix is used only for a correction to those time-dependent sources. Thus the numerical problem retains genuinely different base surfaces at the outset.
