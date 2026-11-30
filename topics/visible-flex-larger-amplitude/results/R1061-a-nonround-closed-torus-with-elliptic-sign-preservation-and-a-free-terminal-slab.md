# R1061. A nonround torus with a free terminal slab, preserved signs on every elliptic component, and a full-space three-row problem

This is a new fixed initial metric. A complete comparison family on it has a stationary open grip, whole-image held distance at least \(2.60\), reflection-quotient distance at least \(0.15\), initial diameter below \(12.60\), and a uniform two-sided normal tube of radius \(0.387\). The last radius belongs to the continuous comparison surfaces at every phase. Two of their three Gram entries, including a nonzero mixed entry, are exactly the original ones. We give the actual remaining first-form error. The terminal constraint for the ensuing three-dimensional problem is a slab, so the nonisometric last comparison embedding is not prescribed.

R1032 and R1034 used short maps and a moving marked point. R1020–R1021 also used axial compression as a comparison. R1056–R1058 treated spatial loops on a different annular torus; the two specific exact ends of R1058 lie on opposite definite branches at an original positive-curvature material mark. Here the original horizontal sections have second and third Cartesian harmonics, their centers vary nonlinearly with height, and the reference itself has a nonzero mixed coefficient. One ambient map pays all material chord tests, both actual angular entries, the complete reach test and every oriented elliptic sign simultaneously. The entire upper end, lower complement of the grip, two sides and both material periods are available for correction at the terminal phase. The support argument for the two image distances applies to all fields respecting the slab and the same initial surface.

## 1. One finite-description closed body

Use the coordinates \((r,z)\) of a meridian half-plane. Let \(d=.08\), \(h_r=.15\) and \(h_z=2.65\). The compact convex planar core \(C\), centered at \((2.95,4)\), is defined by
\[
 \bigl((|r-2.95|-h_r)_+\bigr)^8+
 \bigl((|z-4|-h_z)_+\bigr)^8\le d^8 .
\]
Equivalently it is the sum of its centered rectangle of half-widths \(h_r,h_z\) and the closed planar \(\ell^8\)-ball of radius \(d\). The equivalence follows by clipping each coordinate of a point to the rectangular interval before computing the two residuals. The defining function is \(C^7\) near its level boundary and its gradient there never vanishes. Let \(C_R=C+\overline B_{R}\) for a Euclidean disk of radius \(R=1.27\). Its entire boundary is the outward parallel
\[
 p(\sigma)=c(\sigma)+R n_c(\sigma),
 \qquad \sigma\in\mathbb R/(2\pi\mathbb Z),
\]
where \(c\) is the unique intersection of the ray of angle \(\sigma\) from the center with \(\partial C\). Convexity and the strictly positive inradius make the outward normal's dot product with the ray strictly positive. The positive radial root is \(C^7\) and its outward unit normal is \(C^6\). Its offset stays regular, since in increasing arclength the speed multiplier is \(1+R\kappa_c\ge1\). The boundary is simple by the uniqueness of Euclidean projection onto \(C\) and the support lines of \(C_R\).

The exact meridian bounds are \(1.45\le r\le4.45\), \(0\le z\le8\). Its whole horizontal bottom and top each contain the radial interval \([2.80,3.10]\); both vertical walls include \(1.35\le z\le6.65\). Define the bare embedded torus \(P=(r\cos\theta,r\sin\theta,z)\) with independent material circles \(\sigma,\theta\) of period \(2\pi\). Put
\[
 \eta(y)=.04y+.003y^2+.00055y^3,\qquad a(z)=.18\sin(\pi z/4),
 \qquad T(x,y,z)=(x+\eta(y)+a(z),y,z).
\]
The reference, its one metric, and the comparison for the entire time interval are
\[
 F_0=T(P),\qquad g_0=dF_0^{\,T}dF_0,\qquad
 F_t=L_c F_0,\qquad L_c=\operatorname{diag}(1,1,c),\quad
 c=1-.325t,\quad 0\le t\le1.                                      \tag{1}
\]
Each ambient map is a smooth global diffeomorphism. The bare immersion and its two material periods give embeddings throughout, jointly continuous in \(C^2\). Positive radius preserves the longitudinal coordinate on the bare torus. There is no angular seam in (1). The quadratic and cubic give nonzero second and third harmonics in the first Cartesian coordinate at all positive slice radii. In fact the constant-height plane sections are noncircular. Their two extreme \(y\)-values are \(\pm r\); a circle through those extrema at that radius would have the same \(x\)-coordinate at both. Here those two coordinates differ by \(2(.04r+.00055 r^3)>0\).

This instance also gives genuine new positive and negative curvature on a formerly straight vertical wall. Write \(X=x+\eta(y)+a(z)\) for the first Cartesian coordinate. On \(r=4.45\) its angular dependence \(h(\theta)=r\cos\theta+\eta(r\sin\theta)\) has a strict nondegenerate maximum in \(|\theta|<.15\). The angular derivative divided by \(r\) is \(-\sin\theta+\eta'(r\sin\theta)\cos\theta\), positive at \(-.15\) and negative at \(+.15\). Its derivative there is \(<-.85\), using \(|\eta'|<.10,\ |\eta''|<.021\). At this mark, \(a'(2)=a'(6)=0,\ a''(2)<0<a''(6)\). The Hessian of the height \(X\) in wall coordinates \((\theta,z)\) is diagonal with entries \(h''\), \(a''\). Its determinant is positive at \(z=2\) and negative at \(z=6\). Both are regular physical points with normal parallel to \(e_x\). A rigid circular wall with zero intrinsic curvature is not the input on this band.

## 2. Diameter, a pointwise grip and both distances between whole images

On \(|y|\le4.45\), \(|\eta'|<.10\), since \(\eta'=.04+.006y+.00165y^2\). A horizontal shear \((x,y)\mapsto(x+dy,y)\) with \(|d|\le.10\) has operator norm at most \((\sqrt{4+.10^2}+.10)/2<1.052\). Any horizontal pair difference across \(\eta\) uses just such a secant slope. The original centers contribute at most \(.36\) further horizontally. Consequently
\[
 D_0\le\sqrt{(8.9(1.052)+.36)^2+8^2}<12.60 .
\]
Take the closed set \(H\) in the lower horizontal face defined by
\(2.99\le r\le3.09,\ |\theta|\le.52\). It has open interior in this two-manifold. Formula (1) fixes every point of \(H\); two points of radius \(3.05\) at angles \(\pm.51\) already have \(y\)-difference \(2(3.05)\sin(.51)>2.97>.2D_0\).

The initial image contains points at height exactly \(8\). At \(t=1\) every point of the comparison lies in \(0\le z\le5.40\). The distance from any such original top point to the *entire* new image is at least \(2.60\). This one directed distance is a lower bound on the symmetric Hausdorff distance in the topic definition; there is no correspondence or rigid alignment in this comparison. Thus \(\delta_{\rm hold}\ge2.60>.20D_0\).

The closed material circles \(r=3.08\) in the top and bottom faces project to the same Jordan curve at heights \(8\) and \(0\), because \(a(0)=a(8)=0\). In the plane it is the shear by \(\eta\) of the circle centered at the origin of radius \(3.08\). The shear fixes the origin, maps the disk homeomorphically, and moves that circle by at most
\(.04(3.08)+.003(3.08)^2+.00055(3.08)^3<.17\).
Its disk therefore contains the centered closed disk of radius \(2.85\). The convex hull of the two marked images contains the product of this disk with \([0,8]\), hence a closed Euclidean ball of radius \(2.85\), centered at height \(4\). This is a statement about the convex hull; the surface has a bore.

Every directional width of \(\operatorname{conv}F_0(M)\) is at least \(5.70\). Any set in the terminal slab has some directional width at most \(5.40\), including after an arbitrary translation and orthogonal map when one uses the rotated slab normal. Hausdorff error \(d_H\) bounds each support-function difference in absolute value by \(d_H\), by taking suprema of the 1-Lipschitz linear functional over both compact sets. Width differences are thus bounded by \(2d_H\). Equivalently one may first take convex hulls, which contract Hausdorff distance. This gives \(\delta_{\rm E}\ge (5.70-5.40)/2=.15\) with reflections included. Both bounds hold for *any* terminal image in the same closed slab with this reference, independently of its parametrization and of the other phases.

## 3. All pairs in the normal tube

The bare plane boundary \(\partial C_R\) has reach at least \(R\). For an exterior point, projection onto the convex body \(C_R\) is unique. If an interior point is within distance \(<R\) of that boundary, it is outside \(C\): every point of \(C\) carries a full closed centered disk of radius \(R\) in \(C_R\). Write \(x=c_0+d_0v\) using its unique nearest point in \(C\), \(v\) unit and \(0<d_0<R\). The distance to \(\partial C_R=\{d(\cdot,C)=R\}\) is \(R-d_0\), attained at \(c_0+Rv\) on the same outward ray. Equality in the triangle inequalities \(R\le |y-c_0|\le |y-x|+d_0\) for any minimizing boundary point forces this point and this ray. This proves the stated reach, also through every straight-to-curved join.

In three dimensions, a nearest point of \(P(M)\) to a point off the vertical axis has the same polar angle, since all material radii are positive. The minimization then reduces to this one planar problem. Points on the axis have distance at least \(1.45>R\) from the torus. Therefore the bare closed surface has reach at least \(1.27\), including pairs on separate shoulders and walls.

Here is the quantitative change-of-position argument used for the actual nonround surface. If an ambient \(C^2\) map \(U\) has a lower secant Lipschitz constant \(m>0\) on the surface, an upper differential bound \(\Lambda\) on it and a bound \(J\) on its Hessian on *all intervening Euclidean chord segments*, then
\[
             \operatorname {reach} U(M)\ \ge\
             \frac{m^2}{\Lambda/R+J}.                              \tag{2}
\]
For any ordered pair \(p,q\) and unit normal \(n\) at \(p\), the two tangent balls of the original tube give \(|n\cdot(q-p)|\le |q-p|^2/(2R)\). The new unit normal is \(n'=DU(p)^{-T}n/|DU(p)^{-T}n|\). Taylor's integral remainder gives \(|n'\cdot(U(q)-U(p))|\le(\Lambda/R+J)|q-p|^2/2\) because \(1/|DU^{-T}n|\le\Lambda\). The lower secant bound gives the corresponding two new normal-ball inequalities. For a compact \(C^2\) embedded surface these inequalities imply uniqueness of every closest point at distances \(<m^2/(\Lambda/R+J)\): two closest distinct points would give equality with a smaller supporting radius by subtracting the two squared distances. This is a two-point plus limiting-curvature argument on the entire surface.

Here \(U=L_cT\). All secants of \(T\) have the form of a linear shear in direction \(e_x\) with transverse row norm at most \(p=\sqrt{.10^2+(.18\pi/4)^2}<.174\). Its extreme singular values are reciprocals, bounded above by \((\sqrt{4+p^2}+p)/2<1.092\) and below by \(1/1.092\). This applies also to its derivative. The outer linear map has lower singular value \(c\ge.675\) and norm one. All chords lie in the box with \(|y|\le4.45,\ 0\le z\le8\), where \(D^2U\) has just one Cartesian output and the diagonal \(\eta''(y),a''(z)\) in the variables \(y,z\). Its bilinear norm is \(<.112\). In (2) we may consequently use \(m=.675/1.092,\ \Lambda=1.092,\ J=.112\). The result exceeds \(0.392>0.387>0.03D_0\). There is no sampling, seam exception, or assumption about the nearest chart in this bound.

## 4. Common metric, oriented signs, and the amount left for the solve

Write \(V=(x+\eta(y)+a(z),y)\) for the common two-vector. In the actual material coordinates
\[
 g_0=dV\cdot dV+dz^2,\qquad g_t=g_0-(1-c^2)dz^2.                 \tag{3}
\]
Since \(z=z(\sigma)\), both entries containing \(\partial_\theta\) are *exactly* preserved over the entire closed body. The mixed entry is genuine. For example, on the exterior straight wall at \(\theta=\pi/2,\ z=4\), in the regular chart \((\theta,z)\) it is \(-4.45\,a'(4)\ne0\). Formula (3) computes the radial and angular derivatives of the same position. The comparison is short in every material direction, not just along selected paths. Every Euclidean chord shrinks or remains constant, hence all actual hard marks satisfy all pairwise intrinsic upper bounds, also for diagonal paths between different angular labels.

For orientation fixed by any ordered chart, the new normal for the ambient *positive determinant* map \(L_c\) is \(L_c^{-T}N_0/|L_c^{-T}N_0|\). Thus
\[
       b_t=\frac{b_0}{|L_c^{-T}N_0|}
\]
for all three coefficients of the actual second fundamental form. Every original definite component keeps its same oriented sign at every point and phase; every kernel or indefinite signature is also retained. This relation is stronger than only testing signs at the terminal time and makes no assumption that the intermediate metrics equal \(g_0\). The independent angular corrections are not required to follow this affine branch in the search.

The rank-one relative error in (3) is \((1-c^2)|dz|_{g_0}^2\). It is at most \(1-c^2\), because \(z\) is the restriction of a unit linear functional to \(F_0\). This bound is attained on the real vertical wall at \(z=2\): at that height \(a'=0\) and its material height derivative is exactly \(e_z\). The supremum at \(t=1\) is exactly \(1-.675^2=.544375\). Thus, despite the complete geometry, the seed misses a full metric requirement by a large factor. No refinement of (1) alone changes this value.

## 5. Fixed spatial positions, true jets and the independent terminal problem

The core requires only the positive root of a one-dimensional monotone algebraic equation. It can alternatively be specified by the two flat-slice tests and the unique mixed-corner root. In a mixed corner let \(w_r,w_z>0\) be the two coordinate excesses over their respective rectangular limits. Then \(w_r^8+w_z^8=d^8\), and the normal components are the signed seventh powers divided by \(\sqrt{w_r^{14}+w_z^{14}}\). These formulas, the implicit derivatives of the same root and (1) specify one actual Cartesian field and its six jets \(F,F_\sigma,F_\theta,F_{\sigma\sigma},F_{\sigma\theta},F_{\theta\theta}\). There is also a direct finite expression with no numerical inversion. In the first quadrant of a curved core corner relative to the adjacent rectangle vertex, put \(U=d\cos q/(\cos^8q+\sin^8q)^{1/8},\ V=d\sin q/(\cos^8q+\sin^8q)^{1/8}\), \(0\le q\le\pi/2\). Its outward normal is \((\cos^7q,\sin^7q)/(\cos^{14}q+\sin^{14}q)^{1/2}\); rotate this formula successively through integer quarter turns. Add the fixed outward offset. The four straight parts use signed unit arclength. On each corner use material clock increment \(d q\). At a join the core speed with respect to this clock is exactly one along the common tangent, its second derivative is zero, and both normal derivatives up to order two from the curved side vanish. Thus the complete finite position and its first two clock derivatives match without any spline or smoothing of jets. Normalize the total clock \(L=2(.30+5.30)+2\pi d\) to a period of \(2\pi\). This piecewise regular \(C^2\) coordinate is an orientation-preserving reparametrization of the earlier polar material circle, fixed at every phase before forming the numerical reference. Both exact analytic real representations give the identical physical surface, tube, image distances and the pullbacks (3) in their own fixed coordinates. The numerical search uses this direct clock for both the field and the target, with no comparison between different clock slots. Its sole noninteger power is evaluated on \(\cos^8q+\sin^8q\ge1/8\), and the normal denominator squared is at least \(1/64\); no nearly singular eight-by-eight interpolation or small cutoff normal must be supplied. The visible piecewise coordinate has exact two jets as verified above. All decimal bounds in the preceding sections are strict bounds on this very finite real expression; separate floating evaluations approximate the expression rather than defining a new interpolated shell. Both wavelengths and times of all searches use this same initial metric. There is no reference reconstructed from the current trial coefficients.

The choice to leave the entire terminal shape free inside its genuine slab can be enforced without locking either flat face to a specified terminal height. Let
\[
 \phi_0(\sigma)=\arcsin\sqrt{z(\sigma)/8}.
\]
This function is at least \(C^3\) across a flat horizontal boundary. Indeed near such a corner the bare distance to the nearest extreme plane is
\[
 d-w_z+R(1-|n_z|)
 =\frac{w_r^8}{d^7+d^6w_z+\cdots+w_z^7}+
   R\,\frac{n_r^2}{1+|n_z|}.
\]
The first denominator is strictly positive while \(n_r=O(w_r^7)\). Hence its square root is \(w_r^4\) times a smooth positive factor on the curved side and is zero on the adjacent face. The positive-part fourth power has three continuous derivatives. At the opposite end use \(\pi/2-\phi_0\) and the identical upper-plane distance. Elsewhere ordinary composition or the flat formula applies. These expressions remove a cancellation of two numbers near 8 from a physical six-jet evaluator.

With one common smooth mask \(M\) vanishing with two derivatives on \(H\), let \(A_1,A_2,B_1\) be independent periodic angular and meridional fields, allowed independent time coefficients. One admissible parametrization keeps two genuinely free horizontal Cartesian additions \(t M A_1,t M A_2\). A simple slab-safe vertical coordinate is \(8c\sin^2(\phi_0+tM B_1)\); the elevation at either flat face can move towards the slab interior even at time one. One can additionally use the conjugate horizontal elevation in subspaces to improve first variations; the essential point is to assess the actual resulting position with all its differentiated entries. At zero coefficients the vertical coordinate is *identically* \(cz\) by the defining identity. A cancellation-free implementation may use \(cz+8c\sin b\sin(2\phi_0+b)\), \(b=tMB_1\). Positive time grants three Cartesian components on all unheld open regions; at the slab boundary a vertical variation is necessarily one sided. The hard input is the entire initial map, the marked grip, periodic closure and the terminal slab. The parameterization just displayed enforces the slab at earlier phases as well, a choice of search family. It can instead use a linearly blended free vertical term vanishing at time one to release these earlier phases; such a term must be included in the differentiated field and in all merit and geometry tests. There is no prescription of the complete terminal comparison map or its first jets.

Normal clearance and positive branch signs established above belong to (1). A corrected closed surface needs its own first and second forms, all ordered normal chords, contacts and actual full mesh at all tested times. The fixed-\(g_0\) refits and independent native/doubled evaluations of computation 133 are an independent finite search for those corrections. This analysis yields no scientific run, all-three-row convergence, or qualifying exact path.
