# R861. True normal geodesics from the hard Enneper circle and one scalar circumference equation

## 1. The fixed material and the question of coverage

Use the continuum material of R858 §6. The six named binary constants have their specified exact real lifts, and the ten selected native design parameters are fixed. For the active annulus write
$$
 b(t)=\int_0^t m(u)\,du,\qquad L=b(1),\qquad d(\ell)=D(b^{-1}(\ell)),\qquad
 g=d\ell^2+d(\ell)^2d\phi^2 .
$$
Here $m,D$ are strictly positive on the closed annulus. The notation $d\ell^2$ denotes the square of the length differential. The function $d(\ell)$ is a circumference divided by $2\pi$. Neither $d$ nor $L$ is inferred from a trial immersion.

Let $Y(v,s)$ be a regular spatial trial from the R858 shared reconstruction with its complete original spatial vector or a subsequent vector on the same fixed metric. The angle $s$ is the actual raw degree-one angular label. The preserved Enneper side is $v=0$, and the fixed flat circular side is $v=1$. The images of these two sides are prescribed with the full second jets. At the outer side the physical angle is
$$
 \omega(s)=\arg(e^{is}-a e^{-3is}),\qquad a=(3/4)^2/3 .
$$
Use the continuous degree-one lift with $\omega(0)=0$. On the underlying abstract trial annulus the induced metric is $h=(DY)^TDY$. Injectivity of the map on the abstract annulus and embeddedness of its ambient image are separate questions.

Launch each unit $h$-geodesic from the material point $(0,\phi)$ orthogonal to the inner circle and directed into the shoulder. Write $X(\ell,\phi)$ for its world position. If a boundary-preserving orientation-preserving isometry of $g$ onto the trial annulus agrees with the true hard inner marker, its images of the prescribed meridians are exactly these curves. Indeed $\nabla_{\partial_\ell}\partial_\ell=0$ in $g$, the source radial speed is one and the inner angular tangent is perpendicular to it. Uniqueness for these actual induced geodesics is justified below. Thus on any domain of this launch there is no free radial scale, angular drift or unsolved additive boundary constant to choose.

A proper local diffeomorphism on the closed annulus, carrying interior to interior and the two boundary components to their respective components with the required degree-one labels and inward orientations, is a global diffeomorphism. To see this, the image is closed by compactness and relatively open by the local half-space inverse theorem. The finite preimage count is locally constant, also on a collar of each boundary. The designated inner boundary circle has exactly one inverse image per point. In the application one must establish positive signed Jacobian on the closed annulus, interior containment, both edge labels and nonzero inward derivatives. A positive transverse Jacobi field on a short geodesic alone does not establish these other facts.

## 2. Three actual first-order transport equations on the raw radial graph

Write $E=Y_v\cdot Y_v$, $C=Y_v\cdot Y_s$, $G=Y_s\cdot Y_s$ and set
$$
 T=Y_s/\sqrt G,\qquad H=\sqrt{E-C^2/G},\qquad W=(Y_v-(C/G)Y_s)/H .
$$
$W$ is a unit tangent to the surface pointing in the direction of increasing $v$. In this section the unit geodesic direction $U=\cos\theta\,W+\sin\theta\,T$ satisfies $\cos\theta>0$. Parameterize the geodesic by the original radius $v$ and solve for $(s,\theta,\lambda)$, where $\lambda$ is its true accumulated length. The exact equations are
$$
 s_v=-C/G+(H/\sqrt G)\tan\theta,\quad
 \lambda_v=H/\cos\theta,\quad
 \theta_v=W\cdot(Y_{vs}+s_vY_{ss})/\sqrt G.                    \tag{1}
$$
In this display $s_v$ on the right is the first component just computed, and all spatial operands are evaluated at $(v,s(v,\phi))$. The initial values are $(\phi,0,0)$. For the sign in the last equation, $\langle\partial_iW,T\rangle=-W\cdot Y_{si}/\sqrt G$ and the tangential component of $\nabla_U U$ in the unit perpendicular direction is the derivative of $\theta$ plus this connection evaluated on the curve. The first two equations follow by equating $Y_v+s_vY_s=\lambda_v U$. Thus the integration uses genuine meridian length, including the spatial azimuthal motion of the ray.

Each shared central polynomial knot, true taper interface and dyadic tail threshold has a fixed independent coordinate $v$. Formula (1) contains $Y_{vs}$ and $Y_{ss}$ but no third pure radial derivative. All angular derivatives of the finite Fourier material data used here share the same two radial traces. On any compact strip with $H,\sqrt G,\cos\theta$ bounded below, the right side is continuous in $v$, smooth in $s,\theta$ through the needed finite orders, and locally Lipschitz in the state uniformly in $v$. Picard uniqueness and ordinary parameter differentiation follow from the integral equations by Grönwall, across as well as within joins. Exiting this domain is a real failure of this graph representation. No physical obstruction is deduced from one folded material meridian.

Denote a derivative with respect to the initial mark at *fixed raw radius* by a subscript $\phi$. The exact identities
$$
 \lambda_\phi=\sqrt G\,\sin\theta\,s_\phi,\qquad
 j=\sqrt G\,\cos\theta\,s_\phi                                      \tag{2}
$$
hold with the signed transverse stretch $j$. For the first identity differentiate the length of the geodesic segment with its two endpoints. Equivalently integrate $\partial_\phi |Y_v+s_vY_s|$, integrate the covariant derivative of the variation along the curve by parts, and use $\nabla_U U=0$. The inner boundary term is zero; the outer term at the chosen raw $v$ is $U\cdot Y_s s_\phi$. For the second identity use the signed area of the ordered pair $(Y_v+s_vY_s,Y_s s_\phi)$ divided by $\lambda_v$. Its value is $H\sqrt G\,s_\phi/\lambda_v$. At fixed true length the transverse derivative has no component along $U$ by the first identity. These formulas retain the actual zero Fourier mode and prescribe its inner boundary value.

Assume $\lambda(1,\phi)=L$, $s_\phi>0$ throughout, and
$$
 \omega(s(1,\phi))=\phi
$$
as a degree-one lift, including the value at one specified angle. A permitted entire multiple of $2\pi$ is fixed once by that actual boundary label. The two scalar inversions, $\phi\mapsto s$ at fixed $v$ and $v\mapsto\lambda$ at fixed $\phi$, now give a full chart on the original material rectangle with both exact cap identifications. Indeed each fixed-$v$ angle map is strictly increasing of degree one, so no original material point is omitted. Constant true end length and $\lambda_\phi=\sqrt G\sin\theta\,s_\phi$ also imply $\theta(1,\phi)=0$ on this positive graph branch. The full interior metric equation on this domain is precisely
$$
                         j(v,\phi)=d(\lambda(v,\phi)).                 \tag{3}
$$
In particular it is one scalar equation on the entire material annulus, with complete functions of $\phi$ at the outer edge. Its solutions are exactly the same-metric realizations of this boundary-preserving normal launch. The two remaining entries of the metric are $1,0$ in $(\ell,\phi)$ and become $m(t)^2,0$ in $(t,\phi)$. The equality at one rim or on a few meridians does not certify (3).

## 3. The two-hard-edge second jet and the angular derivatives of the geodesic solver

Let $v(t,\phi)$ solve $\lambda(v,\phi)=b(t)$ and set $Z(t,\phi)=Y(v,s(v,\phi))$. At fixed $v$ let $B(v,\phi)=Y(v,s(v,\phi))$. Then
$$
 v_t=m/\lambda_v,\qquad v_\phi=-\lambda_\phi/\lambda_v,\qquad
 v_{ij}=\{b_{ij}-\lambda_{vv}v_i v_j-\lambda_{vi}v_j-\lambda_{vj}v_i-\lambda_{ij}\}/\lambda_v .
$$
On the right the independent external indices on $\lambda$ hold $v$ fixed, so every external $t$ derivative of $\lambda$ vanishes, and only $b_{tt}=m'$ can be nonzero in $b_{ij}$. The actual six measures follow by the chain rule for $Z=B(v(t,\phi),\phi)$, including both mixed terms $B_{v\phi}$ and the change of the evaluated radius. All second raw $v$ derivatives used in those formulas exist: $s_{vv}$ uses first spatial derivatives of $C/G,H/\sqrt G$, $\theta_v$ and $s_v$, and $\lambda_{vv}$ uses $H_v,H_s,\theta_v$. These need at most the true shared spatial second jet. A rim value, a forced-center primitive or the name of a polynomial constructor does not substitute for these measures.

On the true outer seam, $Z_\phi=R_Be_\phi$, $Z_{\phi\phi}=-R_B e_r$, and $Z_\ell=e_r$ follow from the actual endpoint label, the vanishing endpoint $\theta$, and the positive orientation. The ambient normal second form of the source vanishes at the flat join. The geodesic equation therefore gives $Z_{\ell\ell}=0$, and differentiation of $Z_\ell=e_r$ along the actual rim gives $Z_{\ell\phi}=e_\phi$. In $t$ coordinates multiply the first radial trace by $m(1)$ and the mixed trace by $m(1)$, adding $m'(1)Z_\ell$ to $m(1)^2 Z_{\ell\ell}$ for the double radial trace. At the hard inner edge $Z$ and $Z_\ell$ are the actual Enneper curve and its outward normalized meridian. Consequently $Z_{\ell\phi}$ is its true angular derivative. The normal component of $Z_{\ell\ell}$ is the real normal curvature in that direction, shared with the disk by the original second-order attachment. Its tangential acceleration vanishes on both sides, since radial curves of the conformal rotational Enneper material are geodesics in arclength. This proves equality of all six hard traces. The central disk keeps its original source coordinates, and the outer marked lower component keeps its fixed material labels.

For every spatial column $q_i$ differentiate (1) at its original raw $v$, using the same world. Writing $y'=\mathcal F(v,y,q)$ gives
$$
 (\partial_i y)'=\mathcal F_y\partial_i y+\mathcal F_i .
$$
A material $\phi$ variation starts with $(1,0,0)$; a spatial variation starts at zero because the entire hard inner datum is fixed. Differentiating this system once more for $\partial_{\phi i}y$ includes $\mathcal F_{yy}[\partial_\phi y,\partial_i y]+\mathcal F_{yi}\partial_\phi y$. Repeated angular differentiation similarly supplies $\partial_{\phi\phi}y$ and $\partial_{\phi\phi i}y$. All newly required derivatives of the spatial inputs in (1) are **angular** derivatives at fixed $v$ of the actual $Y_v,Y_s,Y_{vs},Y_{ss}$. There is no crossing-time derivative at a fixed radial knot. The rows of (3) for all original parameters are
$$
 \partial_i j-d'(\lambda)\partial_i\lambda ,
$$
with $\partial_i G$ and $\partial_i s_\phi$ both computed along the actual characteristic. The two independent outer functions have variations $\partial_i\lambda(1,\phi)$ and $\omega'(s(1,\phi))\partial_i s(1,\phi)$. Retain them together with the original full Gram and cap match as independent numerical observations. If a derivative of the evaluated second jet at fixed material $(t,\phi)$ hits a knot with different third radial traces, retain its one-sided parameter derivatives. Such an ambiguity does not affect either (1) or the first-jet metric columns.

## 4. Turning rays, genuine Jacobi fields and the infinite physical collar

There is a second equivalent interior equation with initial $j(0)=d(0)$ and $j_\ell(0)=d'(0)$ supplied by the hard inner disk:
$$
 j_{\ell\ell}+K_Y(X) j=0,\qquad K_Y(X)=-d''(\ell)/d(\ell).             \tag{4}
$$
The second equality along every ray and the stated initial data imply (3) by uniqueness for the linear scalar equation. Conversely (3) and the first equation give the second equality. A numerical implementation may read both sides independently. Equation (3) avoids differentiating measured curvature and is well-conditioned even where $K_Y$ changes sign, provided the signed transverse stretch stays positive. The following regularity argument justifies this formulation on this particular space and also describes the nongraph case.

On each compact central cell $Y$ is smooth and its one-sided third traces are bounded. The induced $h$ is $C^1$ across each interface, with bounded piecewise second derivatives there. At the infinite outer end put $e=1-v$. The base horizontal tangent is a radial unit vector times its fixed meridian slope; the hard direction there is independent of $v$. The free perturbations of position are $O(e^{10})$, with each radial differentiation through order three costing one factor $e^{-1}$; any fixed number of angular differentiations has bounded weight. The true axial meridian slope satisfies $Y^z_v=O(e^3)$, $Y^z_{vv}=O(e(1+|\log e|))$, and $Y^z_{vvv}=O(e^{-1}(1+|\log e|)^2)$ on the actual smooth dyadic subcells. These estimates follow by differentiating $d^5(256/d^2)^{H}/32$ with transition lengths of order $d^2$, $0\le H\le1$, and $H'=O(d^{-2})$, $H''=O(d^{-4})$. They also hold as bounds on one-sided traces; $H$ joins with two common derivatives at the true positive breakpoints. Since $Y^z_s=O(e^{10})$, every $Y^z_{vvv}$ in a second derivative of $h$ occurs multiplied by $Y^z_v$ or $Y^z_s$. The product is respectively $O(e^2(1+|\log e|)^2)$ or smaller. The remaining products are bounded. Thus all induced first derivatives are uniformly Lipschitz right through the limiting circle. The elementary concatenation proof first integrates the bounded derivatives through a finite union of cells and then takes its endpoint limit. No assumption that $Y_{vvv}$ itself is globally bounded is needed.

A collar that may be crossed can be extended by the actual disk and by the outer flat annulus while it remains regular. The Christoffel symbols of this induced metric are locally Lipschitz, so its unit geodesic equation in arbitrary regular coordinates has a unique solution with continuous dependence. Its signed $K$ is continuous by the ambient Gauss formula from the shared $Y$ second jet. To justify the actual angular differential, mollify the immersion on a compact regular chart, also mollifying the inner-edge curve and choosing its true normalized normal initialization. The smoothed immersions converge in $C^2$, their metrics in $C^1$ and their curvatures uniformly. Their unit geodesic flows and velocities converge uniformly on each compact time range under consideration: the right sides converge uniformly on bounded velocities and the limiting equation is locally Lipschitz. Overlapping finite charts preserve this assertion. The smooth initial signed stretches and their first length derivatives converge, the latter being given by the true geodesic curvature of the initial curve. The smooth scalar Jacobi equations and parallel transverse unit vectors therefore converge uniformly together with $j_\ell$. Integrating the smooth angular derivatives in $\phi$ shows the limit has the genuine angular derivative $X_\phi=jE_\perp$, where $E_\perp=n\times X_\ell$ for the chosen orientation. The ambient derivative $\partial_\phi X_\ell=j_\ell E_\perp + j\,\mathrm{II}(X_\ell,E_\perp)n$ follows by the same uniform limit. This gives the first equality of (4) without an unverified smooth-flow assumption at a seam.

If all of (4) and the endpoint/degree requirements hold then $j=d(\ell)$, so $j_\phi=0$. The field $E_\perp=n\times X_\ell$ is continuously differentiable in $\phi$, using the actual $C^2$ spatial normal and the preceding mixed derivative. Hence $X_{\phi\phi}=j\,\partial_\phi E_\perp$ exists continuously at the solution. This argument does not assert a classical second angular derivative of every trial through an arbitrary grazing interface. A turning ray must be continued in the full regular geodesic system with both position components and the velocity, or be recorded as leaving the monotone solver's domain. It cannot be stopped, reflected at a marker, or declared an obstructed isometry on account of (1) alone.

## 5. A concrete numerical readout and its limits

A continuation on this input starts with the same complete shared donor modes, complete spatial vector, true positive tail and the independent R858 target. For each actual fixed raw $v$ evaluate $Y_v,Y_s,Y_{vs},Y_{ss}$ at the evolving angle. Integrate (1), its true marked derivative and each spatial column using the same positive domain. Integrate the signed Jacobi equation as an independent check of (2), preserving $\lambda_v$ in the time conversion. Save the entire unprojected functions $\lambda(1,\phi)-L$ and $\omega(s(1,\phi))-\phi$ and their Jacobian columns. At the preimages of the two R851 original peak radii, invert the actual accumulated length to read the complete Cartesian six-jet at the fixed material label. Test cap traces and all three Gram rows there and on independent material and angular grids. The exact theory identifies the two radial/tangential components; finite integration must measure their actual defects, its positivity margin and the endpoint mismatch. An off-solution ray that ends too early has no inverse at an out-of-range length. Retain that failure and its signed length discrepancy.

For each candidate with verified positive $\cos\theta$ and $s_\phi$, the graph coverage argument still needs endpoint equality and the true full-circle mark. Outside that chart the degree test of §1 applies when its hypotheses are verified. The actual held cap, separation of its three markers, closed image, reach, whole-image Hausdorff displacement and complete diameter remain the physical gates. Reparameterizing an already disqualified fixed spatial vector preserves its disqualified image. No new numeric sharp bound or nonzero exact isometry follows from this change of equations alone.
