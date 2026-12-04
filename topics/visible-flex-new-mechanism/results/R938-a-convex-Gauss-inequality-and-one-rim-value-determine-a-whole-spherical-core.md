# A convex Gauss inequality and one rim value determine a whole spherical core

Fix a regular polar disk of constant Gauss curvature \(K>0\), with metric \(dt^2+p(t)^2du^2\), where \(t\) is arclength **outward from the pole**, \(p(0)=0\), \(p'(0)=1\), and \(u\) has period \(2\pi\). Use half-turn symmetry as in the [regular-pole balance](R938-the-regular-pole-balance-at-every-potential-spherical-receiving-latitude.md). Write \(v=p'\), \(t_R\) for the outer arclength and \(Z_R=Z(t_R)\) for the balance computed from the two rim traces \(\ell,m\). Let the polar second form be regular and satisfy both Codazzi equations exactly, with the regularity required for that balance. For instance one can use the [signed Hopf moments on the full disk](R938-one-signed-moment-per-frequency-registers-a-whole-mixed-curvature-polar-disk-to-the-actual-shoulder.md). In the conformal coordinate \(g=q^{-2}|dz|^2\) write \(y=(q^2\operatorname{Re}Q,q^2\operatorname{Im}Q)\). Its magnitude is well defined at the pole in a Cartesian frame. The two principal curvatures are \(H\pm|y|\), and \(E=H^2-|y|^2-K\). Choose a consistent normal giving the positive branch. Reversing the normal switches to that branch if the two curvatures are negative.

## Exact convex feasibility on a cap up to the equator

Assume the outer latitude is at or before the first equator, \(0<t_R\le\pi/(2\sqrt K)\). With the rim traces fixed, the following is a sufficient and necessary test for a regular positive Gauss--Codazzi field extending these data with principal curvatures at most \(B\). Check the rim scalar \(Z_R=1\) and find one regular Codazzi field with the prescribed traces satisfying on the entire disk
\[
       \|(\sqrt K,y)\|_2\le H,\qquad H+|y|\le B.                         \tag{1}
\]
For fixed \(g\), Codazzi and the two physical rim trace conditions are linear in the second form. Both inequalities are second-order cones in that field. In the signed-moment representation \(H,Q\) are affine in the remaining controls. If the rim is a free joint variable of a transition problem, \(Z_R=1\) is an additional scalar quadratic constraint. An angular or radial grid alone does not establish (1).

Indeed \(v^2+p^2K=1\), \(Z(0)=1\). With the angular average normalized by \(2\pi\), the pole identity gives
\[
   \pi(Z_R-1)=\int_{D_R} v E\,dA.                                       \tag{2}
\]
The orientation choice matters here. When the stored meridian points toward the pole, take the opposite of its slope for \(v\). The quadratic \(Z\) itself is invariant under simultaneous reversal of the meridian and its mixed curvature. Under (1), \(E\ge0\) and \(v>0\) at every interior point, so (2) gives \(E=0\) throughout by continuity. Conversely a positive Gauss solution with the stated bound satisfies (1) and (2). The fundamental theorem of surfaces then develops this disk into one immersion, unique up to registration for its two forms. A prescribed registered rim position and frame must satisfy the angular frame equation with those same data. When they do, matching at one angular label matches the entire rim. Global embedding, attachment to the other pieces and the normal tube of the assembly require their own estimates.

The feasible exact field in this test is unique for fixed \(\ell,m\). The midpoint of two feasible fields is feasible and has the same \(Z_R\), hence also has \(E=0\). Strict convexity of \(f(y)=\sqrt{K+|y|^2}\) forces the two \(y\)'s to coincide at every point. Their common \(H=f(y)\) then agrees as well. This uses the full exact Codazzi and prescribed traces, regardless of how many affine directions are used to search for a field.

## Error estimates at positive slack

Suppose first that \(v\ge v_0>0\) and a single field satisfies \(E\ge-\eta\) everywhere, \(\eta\ge0\). Equation (2) gives
\[
 \int_{D_R}(E+\eta)\,dA\ \le\
 J=\big[\pi(Z_R-1)+\eta\int_{D_R}v\,dA\big]/v_0.                       \tag{3}
\]
Here \(\int v\,dA=\pi p(t_R)^2\). Suppose \(E\) has Euclidean Lipschitz constant \(L\) in the conformal disk \(|z|\le r_R\), and \(q\le q_{\max}\). Write \(M=\max(E+\eta)\). For \(L>0\),
\[
 M\min\{r_R^2,M^2/(4L^2)\}\ \le\ 8q_{\max}^2 J/\pi .                   \tag{4}
\]
At a maximum \(z_*\), put \(d=\min(r_R,M/(2L))\). The disk of radius \(d/2\) centered at \((1-d/(2r_R))z_*\) lies in the domain and within distance \(d\) of \(z_*\); on it \(E+\eta\ge M/2\). Integrating with \(dA=q^{-2}dx\,dy\) proves (4). A constant field can be bounded directly by \(J/\operatorname{Area}(D_R)\). In particular (3)--(4) and \(E\ge-\eta\) control both signs of the actual defect when the geometric and regularity constants are uniform.

There is also quantitative control of the difference of two fields in the cone with identical \(\ell,m\) and common curvature bound \(B\). On the segment between their \(y\) values, \(f(y)\le B\) and \(\nabla^2 f\succeq (K/B^3)I\). Thus their midpoint field has
\[
 E_{\rm mid}\ge\frac{K^{3/2}}{4B^3}|y_1-y_2|^2,\qquad
 \int_{D_R}v |y_1-y_2|^2\,dA
       \le\frac{4\pi B^3}{K^{3/2}}(Z_R-1).
\]
For the first inequality use the strong convexity midpoint deficit \(K|y_1-y_2|^2/(8B^3)\) and \(H_{\rm mid}+f(y_{\rm mid})\ge2\sqrt K\). The scalar on the right is computed solely from the shared rim. These estimates refer to whole fields with the stated inequalities. A computed field with Codazzi error needs a separate error allowance in (2).

## An obtuse disk needs a second balance

For \(\pi/(2\sqrt K)<t_R<\pi/\sqrt K\), let \(Z_e\) be the value at the equator of the same field. The signed formula can cancel between the two sides. Instead use
\[
 \int_{D_R}|v|E\,dA=\pi\big[(Z_e-1)+(Z_e-Z_R)\big].                     \tag{5}
\]
Under (1), \(Z_e=Z_R=1\) suffices for \(E=0\) on the entire disk; necessity follows from the exact Gauss equation. The equatorial value is another quadratic datum unless the equatorial traces are fixed too.

For an estimate which remains valid up to either side of the equator, suppose \(0\le E+\eta\le U\) on the disk. Let \(J_w=\int |v|(E+\eta)\,dA\) as given by (5) plus \(\eta\int|v|\,dA\), or by (2) plus that term for a disk ending at or before the equator. For every \(0<\nu<1\),
\[
  \int(E+\eta)\,dA\le J_w/\nu+4\pi U\nu/K .
\]
The band \(|v|<\nu\) has area at most \(4\pi\nu/K\), since \(dv=-Kp\,dt\). Use this unweighted bound in (4) when a bound on \(L\) is available. For a fixed core, or with uniformly bounded \(U,K^{-1},q_{\max},L\) and \(r_R\) bounded below away from zero, small \(J_w,\eta\) control the full supremum even across the equator. The argument applies to the constant-curvature core of a mixed-curvature dome. The transition region retains its full Gauss and registration conditions.