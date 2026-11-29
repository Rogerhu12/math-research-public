# R908. Four independently controllable characteristic seams on each full R907 disk

## 1. The marked materials and the width of the deformation

Fix **one** of the two R907 materials. Its marked disk has conformal radius \(R=\rho(.005005)\) for the original R889 protection, or \(R=\rho(.12)\) for the changed coefficient \(2^{-18}\). Keep its entire hard Enneper disk \(T=3/4\), its own \((s,\phi)\) labels and the R901 stationary closure in their original world positions. The two materials give separate families.

On either disk there are infinitely many globally \(C^2\), embedded isometries of the *same* first form that agree pointwise on the hard disk. They obey both ordered open normal-ball tests at \(\tau=.068\) on the whole disk, between the disk and each stationarily held point, and on the stationary piece. Four scalar input functions describe the deformation, one on each characteristic interface. A single scalar adjustment on each restores the straight characteristic data beyond the chosen deformation interval. A small continuous path of choices gives a true family. Its zero and an explicit nonzero direction give noncongruent unmarked disk images. The final outer bridge, a closed moving surface with this disk, and the requested macroscopic displacement remain open.

Use the R907 conformal coordinates in each sector, rotated through \(j\pi/2\), and number sectors modulo four. A sector has its own positively oriented parameter axes. For the second form choose its reference normal with the alternating sign of the hard-disk Enneper formula, so \(L=2,\ M=0,\ N=-2\) on the hard disk in each local chart. Start with four functions \(X_j(y)=y+h_j(y)\). Each \(h_j\) is \(C^3\) with support in the interior of \(I=[531/1000,532/1000]\), and initially require \(\max|h'_j|<1/4096\). The radius of the unperturbed diagonal across this interval is strictly between \(T\) and \(.753\). Both disks have \(R>.753\): the Enneper arclength from .75 to .753 is \(.003+(.753^3-.75^3)/3<.005005\), and \(r\le\rho\). The whole set of seams is outside the hard disk wherever it differs from the original. Indeed \(|h_j|\le.001/4096\), and \(\sqrt{.531^2+(.531-.001/4096)^2}>.75\). The opposite end satisfies \(\sqrt{.532^2+(.532+.001/4096)^2}<.753\). At these radii the material is still the exact Enneper metric, since \(.003+(.753^3-.75^3)/3<.005\).

In sector \(j\) the right boundary is \(x=X_j(y)\) and the left is \(x=-X_{j+1}^{-1}(y)\). Each is in its own open physical quadrant for \(y>0\). They match as unoriented curves between successive sectors. Along every ray-shaped interface the distance from the origin is strictly increasing because \(X_j,X'_j>0\) there. Thus the four sectors partition the conformal disk.

## 2. Solving and matching the four Goursat problems

Use R903 (1) for the two transport sources \(f,g\), with speeds \(Q,-P\), and the characteristic integral system (1) of R907, with \(H=P+Q\) and \(\mathcal J=(f+g)/H\). On the left characteristic \(a=0\) prescribe
\[
 x=-X_{j+1}^{-1}(b),\quad y=b,\quad
 P=(X_{j+1}^{-1})'(b),\quad B=1 .
\]
On the right characteristic \(b=0\) prescribe \(Q=X'_j(a),\ A=1\). These data determine \(x,y,P,B\) by integration in \(a\) and \(Q,A\) by integration in \(b\). Compatibility \(y_b=B,\ x_b=-PB\) follows by the same differentiated integral identities as in R907, now with the indicated nonconstant left derivative. The actual right trace has \(x=X_j(a),y=a\). In particular its other Riemann invariant solves the scalar ordinary equation
\[
 P'(a)=f\big(X_j(a),a,P(a),X'_j(a)\big),\qquad P(0)=1.              \tag{1}
\]

Here are uniform continuation bounds, allowing either sign of each control. Extend \(u,\log k\) smoothly enough beyond \(R\) with \(0\le u_\rho<1.12,\ -.004<(\log k)_\rho\le0\). A \(C^{2,1}\) extension suffices. Both original one-sided endpoint first derivatives are strictly interior to the indicated sign ranges: \(u_\rho=(D_s-1)/\rho>0\) and the strictly negative numerator in R907 §1 gives \((\log k)_\rho<0\). One may continue a derivative \(d\) for a short distance by \(d(R)+d'(R)t\chi(t/\ell)\), where \(\chi\) is a smooth cutoff equal to one near zero, then by the constant \(d(R)\). Choose \(\ell>0\) small enough to keep its range. The hard-disk functions are smooth at the origin. These auxiliary coefficients are used only to set up a common rectangle. Section 3 proves independence from their values outside the physical disk.

While \(m=\max(|P-1|,|Q-1|)\le.04\), \(|1-PQ|\le2.04m\), \(\sqrt{1+P^2},\sqrt{1+Q^2}<1.443\). Consequently \(|f|,|g|\le3.31m+.0061\). The boundary excess of either invariant is less than \(1/4000\), including the inverse derivative. Up to \(y=.83\), Grönwall along the two actual curves gives
\[
 m\le (1/4000+.0061/3.31)e^{3.31(.83)}-.0061/3.31<.033 .
\]
This closes the provisional bound. Positivity of \(A,B\) and the bounds for \(\mathcal J\) enclose \(A,B\) between \(e^{-Cy}\) and \(e^{Cy}\) for a finite common \(C\). As in R907 one can first cut off the integral system outside larger compact boxes, solve there on rectangles by contraction and remove the cutoffs by these strict bounds. The data and coefficient fields are \(C^{1,1}\) or better; the values and their first label derivatives depend continuously on the initial functions in \(C^2\) on the compact truncated rectangles. For detail, on a rectangle where the value integral map has Lipschitz constant less than \(1/2\), its difference is bounded by twice its incoming difference. Differentiating an integral in its own integration variable gives its integrand. Differentiating transversely gives incoming derivatives and integrals of \(DF(Z)Z_i\); the known coefficients \(DF\) are bounded and Lipschitz on the common compact set. The same estimate on sufficiently short rectangles bounds the derivative difference by a constant times the incoming \(C^1\) difference and the value difference. Finitely many rectangles cover the compact label square. The same continuity holds in physical coordinates on smaller \(y\)-slices since \(HAB\) stays bounded away from zero and the data extend a little past their closed intervals.

Indeed \(x_a y_b-x_b y_a=HAB>0\) and for fixed \(y\), \(x\) increases with \(a\) at rate \(HA\). Each horizontal level meets both true axes of labels since \(y(a,0)=a,\ y(0,b)=b\), so its image is exactly \([-X_{j+1}^{-1}(y), X_j(y)]\). No new fold or missing material angle occurs. On the downward closed label set \(2(a^2+b^2)\le T^2\) the incoming data are exactly unchanged. There \(x=a-b,\ y=a+b,\ P=Q=A=B=1\) solve the equations because in these coordinates \(\rho^2=2(a^2+b^2)\) and \(k=2\). Rectangular Volterra uniqueness gives these exact values on that set. Its image covers the full hard-disk sector. This argument fixes *every* hard-disk point even before proving outer radial monotonicity.

It remains to compare all entries of \(II\) at a bent seam. Sector \(j\)'s right characteristic becomes the left of \(j-1\) in coordinates \((\bar x,\bar y)=(-y,x)\); the neighboring local normal has opposite sign. The necessary transformation is
\[
 (\bar L,\bar M,\bar N)=(-N,M,-L),\qquad
 (\bar P,\bar Q)=(1/Q,1/P).                                      \tag{2}
\]
On the right seam write \(q=X'_j(a)>0\). The adjacent prescribed datum is exactly \(\bar P=1/q\). For the remaining value the neighboring trace equation is \(d\bar Q/d\bar y=\bar g\). The rotation gives \((\bar u_x,\bar u_y)=(-u_y,u_x)\) and the same rule for \(k\). Substitution in the actual two sources yields
\[
 \bar g(-a,X_j(a),1/q,1/P)=-f(X_j(a),a,P,q)/(qP^2)
 = {d(1/P)\over d\bar y}.
\]
The two start at 1, so ordinary uniqueness gives the entire second equation in (2). Formula R903 (2) then gives all three second-form components in (2). Each sector's \(I,II\) integrate to the oriented frame and position by Gauss–Weingarten. In common physical coordinates and a common normal the two connection traces along each seam now coincide pointwise. Their frames and positions agree from the hard disk onward by linear ordinary uniqueness. Gauss' formula gives common full second partials on both sides. This applies successively to all four interfaces including the last; all sectors already share their fixed open hard-disk anchor. Thus all periodic spatial two-jets come from a single \(C^2\) immersion. No matching of a transverse third derivative or unsupported extension by symmetry enters this gluing.

## 3. Four free functions with no outer-radius dependency

One may arrange \(P=Q=1\) again on each boundary *after* the control support. This is one scalar equation per seam without restricting the other three. On \(I\) all coefficients in (1) are the strict Enneper ones. Let \(P_h\) denote the solution there and consider \(P_h(.532)-1\). Along \(h=0\) its derivative in direction \(h\), written \(p\), satisfies
\[
 p'=U(p+h'),\quad p(.531)=0,\qquad U(y)=\frac{4y}{1+2y^2}.
\]
The explicit dependence of \(u_x,u_y\) on the moving seam multiplies \(1-PQ=0\) at the base. Integrating once by parts gives the terminal derivative
\[
 \int_{.531}^{.532}\exp\!\left(\int_t^{.532}U\right)
       (U^2-U')(t)h(t)\,dt,\qquad
 U^2-U'=\frac{4(6t^2-1)}{(1+2t^2)^2}>0.                          \tag{3}
\]
Choose a nonzero nonnegative smooth compactly supported \(\psi\) strictly to the right of \(y_0=.5315\) in \(I\). Equation (3) is nonzero on \(\psi\). Ordinary smooth dependence and the implicit function theorem provide \(h=g+\lambda(g)\psi\) solving \(P_h(.532)=1\) for every sufficiently small \(C^3\) function \(g\) supported in a short fixed subinterval around \(y_0\), disjoint from \(\psi\). The map \(g\mapsto h\) preserves \(g\) on that subinterval. Apply this construction independently four times and shrink their norm neighborhood to obey all strict bounds. Beyond .532 the right seam is \(x=y,\ Q=1\), and (1) has the solution \(P=1\). Both adjacent traces are exactly one by (2).

For \(y\ge .532\) the sectors are the original straight sectors. On them compare the new solution to the R907 solution obtained with the same auxiliary coefficients. The latter satisfies \(P_0,Q_0\le1\) by the sign argument of R907, including on the auxiliary part of the compact chart. By the \(C^1\) continuity just proved one can shrink the four-function neighborhood until the \(x\) derivatives of the two differences have absolute value below \(1/2\) there. On the straight left ray \(Q-Q_0=0\), so \(|Q-Q_0|\le(x+y)/2\). Likewise \(|P-P_0|\le(y-x)/2\) from the right ray. For \(x<0\),
\[
 y+xQ\ge(y+x)(1-|x|/2)\ge0.
\]
For \(x\ge0\) the same sign is automatic. For \(x>0\) use \(y-xP\ge(y-x)(1-|x|/2)\), and for \(x\le0\) it is automatic. These are exactly the signs of \(d\rho/dy\) on the two forward characteristics. They prove outward radial monotonicity beyond the perturbed seams. On the entire earlier domain \(y\le.532\), the true sector endpoints enclose every point in \(|x|\le .532+.001/4096\); all radii are below .753, strictly inside both physical materials. Thus the complete backward domains of all points of radius at most \(R\) use only the true material. Global radial monotonicity inside an arbitrarily bent seam was unnecessary. Full-disk uniqueness on the hard part was proved separately.

## 4. Geometry, a measurable deformation, and the remaining bridge

Uniformly in the preceding family \(k\le2\), \( .967<P,Q<1.033\). The formulas in R903 give \(|L|<2/.967,\ |M|<2(.066)/1.934,\ |N|<2(1.033)\). Since \(e^u\ge1\), the absolute principal curvatures are below \(2.15\). Any straight conformal segment has intrinsic geodesic curvature at most 1.12, hence spatial curvature below \(2.43\). For two material positions within distance .75 its length is at most \(1.685(.75)<\pi/2.43\); the true short-curve chord and normal bounds in R903 apply at both ends. Every other pair is at spatial distance greater than \(.8125(.75-2(.078))-.24>2(.068)\) by R907's hard-disk feet. This proves injectivity and the two ordered ball signs on the entire moving disk. Every disk point is still at actual radial distance at most .12 from its hard foot. R901 therefore supplies the two ordered signs against the whole stationary closure at every phase; the diameter upper bound on their union remains \(2.246\). The same bounds continue along a small time-dependent choice of all four controls.

Take three inputs zero, and on the remaining one use \(g=\varepsilon(y-y_0)\chi_0(y)\) with a smooth cutoff equal to one near \(y_0\), supported away from \(\psi\). At the fixed material point \(x=y=y_0\) the changed seam still passes through the same point, but \(Q=1+\varepsilon\). The zero world has null second form on the radial unit material direction at every one of the four diagonals there. In the changed chart
\[
 L+2M+N=\frac{2k}{P+Q}(1+P)(1-Q)\ne0 .
\]
The radial direction at that marked point therefore has nonzero normal curvature. Each sufficiently small nonzero \(\varepsilon\) gives a world different from the anchored zero world.

This distinction also holds for the unmarked embedded disk as a set. Any Euclidean congruence of two such compact disks restricts to an intrinsic isometry sending their boundary to their boundary. For the rotational metric the distance to the boundary at radius \(\rho\) is exactly \(\int_{\rho}^{R}e^{u(t)}\,dt\), by the radial path lower bound and attainment. Thus every material radius is preserved. On its positive-radius circles an isometry acts by \(\phi\mapsto\pm\phi+\alpha(\rho)\); the sign is constant and preservation of the orthogonal radial direction gives \(\alpha'(\rho)=0\). On the common open hard disk the Cartesian second form is \(\operatorname{diag}(2,-2)\) up to a normal sign. The possible constant orthogonal angular actions preserve its two null lines, hence permute the four diagonal rays. The unmarked zero disk has zero radial normal curvature at all four specified points, while the changed disk does not. A congruence is impossible. Compactness of rotations and boundedness of translations of a minimizing sequence give positive distance between this particular pair modulo Euclidean isometries, without a quantitative macroscopic lower bound.

The sector construction supplies its full periodic boundary six-jet by R907 §3 in the original \((s,\phi)\) labels for each parameter. An outer continuation must match these same functions, absorb any nonzero change in the four true spatial and angular traces, and clear all previously constructed points. No closing annulus or whole closed-shell qualification has yet been deduced from these families. 
