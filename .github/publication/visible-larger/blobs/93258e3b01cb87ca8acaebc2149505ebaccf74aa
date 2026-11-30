# R1066. Exact all-time tests for the complete roof and rounded wall against a point of the Run125 moving annulus

This calculation completes the elimination of phase and the exterior angular label for the interactions between the Run125 terminal normal-budget annulus and its rigid exterior. For the bottom use the tests in [R1064](R1064-continuous-ordered-normal-balls-on-the-complete-marked-outer-body-and-cross-regions.md) and [R1065](R1065-two-joined-collars-and-an-exact-lower-plate-test-for-the-actual-terminal-annulus.md). The formulas below handle the flat roof, the raised roof, and both source orders on the entire wall. They can be checked at one stationary annulus position and normal at a time. The remaining universal quantifier over the actual two-dimensional annulus is essential.

Use the real Run125 source `df04d8ca30c062ea1990ee8da3f406cae061da2d`, with the exact cap geometry and terminal finite input identified in R1064. The ellipse \(E\) has semiaxes \(a=4.38,\ b=3\) and centre \((c,0)=(2.42,0)\). Denote the roof hole radius by \(b_0=1.90\). Let \(p=(p_h,p_z)\), \(n=(n_h,n_z)\) be an actual point and unit normal of the annulus in the frame holding it still, and \(0<R\le.29031\). The exterior rotates by \(R_z(-\alpha)\), \(0\le\alpha\le\pi\). For \(\sigma=\pm1\) put \(C=p+\sigma Rn\) for a ball sourced at \(p\). The bounds \(|p_h|<2.007,\ |C_h|<2.298,\ |p_h|+2R<2.588\) follow from the actual coefficient allowance of R1064. An exterior point which participates in strict intrusion or tangency has horizontal radius less than 2.588 because a signed tangent ball can meet the other point only when their point-to-point separation is at most \(2R\). This statement holds in both source orders and depends only on the two points' planar coordinates.

## Entire flat portion of the roof

Write \((t)_+=\max(t,0)\). For source \(p\), the minimum of the squared clearance to all flat roof points over the full half-turn equals
\[
   (b_0-|C_h|)_+^2+C_z^2-R^2.                                                     \tag{1}
\]
For signed flat-roof centre as source it equals
\[
   (b_0-|p_h|)_+^2+(p_z-\sigma R)^2-R^2.                                         \tag{2}
\]
In each case the closest point in a full horizontal plane with the open radius-\(b_0\) hole removed gives a lower bound. The minimizing planar radius is \(\max(b_0,|V|)\) for \(V=C_h\) or \(p_h\). It is at most 2.298. Some phase of the allowed half-turn places that horizontal ray on the positive or negative \(y\)-axis in the exterior frame. The real ellipse intercept there is \(3\sqrt{1-(2.42/4.38)^2}>2.49\), and the lift vanishes on \(x=0\). Thus the bound is attained inside the actual flat roof at an allowed phase, including a point of the common rim when appropriate. For \(V=0\) select either axis ray. The two choices of source or sign are separate minima; their minimizing phase need not coincide.

The signed-ball nonintrusion statement uses clearance \(\ge0\). If the two pieces share a point, testing that same point gives clearance exactly zero. The local bounds in R1065 cover distinct points arbitrarily close to the two sides of the common rim; equality from a shared copy is not a positive lower bound there.

## Raised roof as a degree-nine scalar calculation

For a planar vector \(V\), let \(I(V)\) denote the closed range of the scalar \((R_z(\alpha)V)_x\) on \(0\le\alpha\le\pi\). Evaluate its endpoints from the two end phases and any allowed parallel or antiparallel direction to the positive \(x\)-axis. Retain a zero interval for \(V=0\). Write \(h(x)=.32S((x-2.05)/4.55)\), the clamped quintic lift of the physical source. Only \(2.05\le x\le2.588\) needs a further roof test: above that range horizontal separation excludes both signs and orders. On this slab every point with \(|y|\le2.298\) belongs to the genuine ellipse since \(|x-2.42|\le.37\) and \(3\sqrt{1-(.37/4.38)^2}>2.98\). The hole is absent there because \(x>b_0\).

For an annulus source at \(C\), the additional test is nonnegativity of
\[
 \min_{2.05\le x\le2.588}
      \left\{\mathrm{dist}(x,I(C_h))^2+(h(x)-C_z)^2-R^2\right\}.                 \tag{3}
\]
For a raised-roof source use its upward normal, preserving both signs, and define
\[
 W=(1+h'^2)^{1/2},\quad x_\sigma=x-\sigma R h'/W,\quad
       z_\sigma=h+\sigma R/W .
\]
The additional test is nonnegativity of
\[
 \min_{2.05\le x\le2.588}
      \left\{\mathrm{dist}(x_\sigma,I(p_h))^2+(z_\sigma-p_z)^2-R^2\right\}.      \tag{4}
\]
Indeed for fixed \(x,\alpha\), choose the free roof \(y\)-coordinate equal to the rotated source centre's \(y\) in (3) or to the rotated target's \(y\) in (4). This is always in the range \([-2.298,2.298]\) just verified. It removes that coordinate exactly. Then a continuous half-turn attains every member of the designated interval.

Equations (3) and (4) also have an explicit finite stationary-point prescription. In (4), \(x_\sigma'=1-\sigma R h''/W^3>0\), \(z_\sigma'=h'x_\sigma'\), since \(|h''|<.09\). Thus there is at most one crossing for each endpoint of \(I(p_h)\). In (3) use \(x\) itself. Split the slab at these crossings and include its two end points. Where the horizontal distance vanishes, the vertical squared difference is minimized at an endpoint or at exact equality of the two heights, since \(h\) and \(z_\sigma\) are monotone here. On an interval with nearest endpoint \(v\), the stationary equations in (3) and (4) are respectively
\[
 x-v+(h-C_z)h'=0,\qquad x-v+(h-p_z)h'=0.                                       \tag{5}
\]
For (4) the common positive factor \(x_\sigma'\) cancels and \(x_\sigma-x+(z_\sigma-h)h'=0\). Thus (5) is polynomial of degree at most nine on the true moving-slope part of this slab, with no division at \(h'=0\). Roots must lie in their own interval. The slab's continuous minimum and every threshold violation are thereby specified by finitely many real scalar candidates, without sampling a tilted target plane.

## Why the entire wall may be tested before the shear

The unlifted wall has planar section \(\partial(E+d(l)\overline{\mathbb B}^2)\) at height \(z(l)\). As in R1064, \(d\ge \rho\sin a(l)\), \(\rho=.41\). Both wall sources and wall targets potentially involved in a failing or touching ball must have horizontal radius below 2.588. If such a point had \(x\ge2.05\), then \(x\le2.588\), \(|y|\le2.588\), and \((x-2.42)^2+y^2\le.37^2+2.588^2<9\). It would be in the interior of the radius-3 disk centred at \((2.42,0)\), hence strictly inside \(E\). No point of the outward parallel wall can have this property. All relevant wall points have \(x<2.05\); the true shear, its gradient and its Hessian vanish there. The same horizontal argument applies when investigating a failure on the hypothetical unlifted wall, so no spurious sign violation is introduced by using it everywhere. This proves equivalence of the nonnegative-clearance tests (and of any negative minimum), without asserting equality of positive clearance values attained by distant lifted or unlifted points.

## A horizontal support value shared by every latitude

For \(\delta\ge0\) denote \(E_\delta=E+\delta\overline{\mathbb B}^2\). Its boundary may be parametrized as \(P_E(e)+\delta e\), with \(e\) its outward unit normal. For \(|V|\le2.298\) define
\[
 s(V)=\min_{|e|=1}\left[h_E(e)-\max_{0\le\alpha\le\pi}e\cdot R_z(\alpha)V\right],
 \quad h_E(e)=2.42 e_x+\sqrt{4.38^2e_x^2+3^2e_y^2}.
\]
There is a phase with \(R_z(\alpha)V\) on the \(y\)-axis and inside \(E\), even for \(\delta=0\). It follows that the exact minimum horizontal distance from the orbit to \(\partial E_\delta\) is
\[
      \min_\alpha\mathrm{dist}\big(R_z(\alpha)V,\partial E_\delta\big)
         =(\delta+s(V))_+.                                                       \tag{6}
\]
For an interior point \(v\) the distance to the boundary of a convex body is the largest centered closed-ball radius, which is \(\min_{|e|=1}(h_E(e)+\delta-e\cdot v)\) by its support halfspaces. If the whole orbit is inside, taking the common minimum proves (6). If this joint support slack is zero, the orbit touches the boundary; if it is negative, some orbit point lies outside and the known interior point forces a crossing by continuity. These cases justify the positive part, including when the unshifted contour is crossed for only some phases.

For completeness, the horizontal support calculation has a finite algebraic description. For \(V\ne0\) let \(U_V\) be the closed semicircle of unit directions swept by \(V/|V|\). When \(e\in U_V\) the maximizing dot product is \(|V|\); outside that arc it is the larger of the values at the two end phases, \(|e\cdot V|\). Thus
\[
 s(V)=\min\left\{\ell(V),\ell(-V),\min_{e\in U_V}h_E(e)-|V|\right\},
 \qquad \ell(v)=\min_e(h_E(e)-e\cdot v).
\]
When \(V=0\), \(s(0)=1.96\). The function \(h_E\) is strictly increasing as a function of \(e_x\): its derivative is at least \(2.42-(4.38^2-3^2)/4.38>0\). The arc minimum is therefore \(1.96\) if the negative horizontal axis belongs to that arc, and otherwise is attained at an end. To compute \(\ell(v)\), let \(e=(u,w)\), \(X=2.42-v_x\), \(Y=-v_y\), \(k=4.38^2-3^2\). The stationary equation is
\[
 (-Xw+Yu)\sqrt{9+ku^2}=kuw.
\]
Square it and use the tangent half-angle substitution, include the missing point \((-1,0)\) and exclude extraneous roots by the original signed equation. The resulting polynomial has degree at most eight. It cannot vanish identically: evaluating at \(u=0\) would force \(X=0\), evaluating at \(w=0\) would force \(Y=0\), and the mixed term \(kuw\) then rules out an identity. This describes the full elliptic angular calculation for endpoints on or inside or outside the unshifted ellipse.

## The two source orders on the complete wall

For the annulus source the resulting wall condition is
\[
 \min_{0\le l\le2m}\left[
       (d(l)+s(C_h))_+^2+(z(l)-C_z)^2-R^2\right]\ge0.                          \tag{7}
\]
For wall source \(\sigma=\pm1\), its unlifted outward normal is \((\sin a\,e,\cos a)\), so the horizontal centre contour at fixed \(l\) is exactly \(\partial E_{d+\sigma R\sin a}\). This is an outward parallel even for the minus sign, since \(d-R\sin a\ge(\rho-R)\sin a\ge0\). Hence the reversed condition is
\[
 \min_{0\le l\le2m}\left[
       (d(l)+\sigma R\sin a(l)+s(p_h))_+^2+
       (z(l)+\sigma R\cos a(l)-p_z)^2-R^2\right]\ge0.                          \tag{8}
\]
Equation (6) eliminated both the half-turn and the angular coordinate of every actual wall point. Signed source centres of outward parallels were used in (8); testing only the wall point distances in this step would miss the normal of the wall source.

There is a bounded stationary-point calculation for (7) and (8), including both short Fresnel end intervals. Write \(\lambda=0\) for (7) or \(\lambda=\sigma R\) for (8), \(s=s(V)\), and \(Z=C_z\) or \(p_z\) respectively. The offset meridian \((d+\lambda\sin a,z+\lambda\cos a)\) has derivative \((1+\lambda a')(\cos a,-\sin a)\) with \(1+\lambda a'>0\). Split at the two endpoints, the two slow-interval joins and the equator; also split where \(d+\lambda\sin a+s=0\). There is at most one such transition on each half because the offset horizontal radius is increasing then decreasing. Where this argument is nonpositive, the vertical coordinate is monotone, so an interval endpoint or zero vertical difference suffices. Where it is positive the stationary equation is
\[
             (d+s)\cos a-(z-Z)\sin a=0 .                                       \tag{9}
\]
The signed offset in (8) cancels identically. On the central circular arc \(d=d_c+\rho\sin a,\ z=z_c+\rho\cos a\) with the constants from the source join; equation (9) becomes \((d_c+s)\cos a-(z_c-Z)\sin a=0\). If both coefficients vanish the objective is constant on that subinterval.

On either slow end \(\cos a\ne0\). Divide (9) by \(\cos a\), and put \(H=d+s-(z-Z)\tan a\). Direct differentiation gives
\[
 H'=[\cos a-(z-Z)a']/\cos^2a .
\]
At interior points \(a'>0\), so its zeros can occur only at \(Z=z-\cos a/a'\). This last function has derivative \(\cos a\,a''/(a')^2\), strictly positive on both slow intervals: at the upper end both factors in the numerator are positive; at the lower end both are negative. Thus each slow interval splits into at most two monotonicity intervals for \(H\), with at most one interior zero on each. Include the endpoints \(a'=0\) directly. Equations (7) and (8) can therefore be tested with the genuine profile, elementary constant-arc extrema and a bounded number of scalar monotone equations on its Fresnel ends. No surrogate wall curvature is used.

## Scope of the spatial reduction

For one given original annulus label and actual unit normal, (1)–(8) together with the appropriate lower-plate result of R1064/R1065 are necessary and sufficient for both signed-ball orders against the complete physical exterior through the half-turn. One tests the flat roof by (1),(2), the lifted roof by (3),(4), the full wall by (7),(8) and the still relevant four radial marks by (1),(2) of R1065. If a source and target coincide at a seam the test allows zero clearance. Orders permitting a zero at a distinct contact are recorded exactly at that threshold and do not prove a strict clearance margin. The offset \(R\) is kept in each plane/curve calculation, including the actual roof Hessian correction to the signed centre.

The original finite coefficients would determine \(p(r,q)\) and \(n(r,q)\); their norm and binary identity alone do not determine those signed values. To obtain continuous coverage for the actual fitted shell, the tests must still be bounded over the as-yet-unpaid annulus labels, along with self-pairs on the free part of \(A\), its immersion/embedding, and the angular/radial strong-metric target. R1064/R1065 already provide unconditional subregions for this word at the stated radius. The full finite Run125 measurement remains a separate recorded result, including its failure of the requested Gram tolerance. The half-turn elimination in this paper uses the specific static registered model, so it does not transfer unchanged to the independently time-dependent Run132 field.
