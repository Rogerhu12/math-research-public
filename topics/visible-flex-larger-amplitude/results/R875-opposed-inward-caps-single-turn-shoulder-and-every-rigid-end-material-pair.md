# R875. Opposite inward cap motion on a single-turn shoulder, with nonexpansion of every chord of the two caps and both rigid ends

The initial surface in this result is a new closed embedded sphere. Its fixed metric is the one induced by the actual parameterization below. The two caps bend in opposite directions towards the interior of the initial body. Both rigid ends have the same axial coordinate as initially. At every phase and for every pair of points on the union of the two complete caps, their full flat lips and the entire prescribed rigid ends, the physical chord is at most the original **Euclidean** chord. This includes every mixed cap–noncap pair in that union. Its two signed surface-normal balls have radius .36. A terminal point of a cap is at distance greater than 2.42 from the whole initial surface. The diameter of that surface is less than 11.91. All these assertions concern the same motion. The curved active shoulder now has negative curvature throughout the interior of its single turn on either concave angular half. A closed embedded guide gives the physical positions on all other material as well; its remaining metric defect is exhibited explicitly below.

## Actual closed reference and its normal tube

In the \(xz\) plane let \(S=3.75,\ \beta_*=.04,\ R_e=.51,\ e_e=10^{-4}\). Starting at the upper midpoint of the section and moving right with actual arclength \(s\), prescribe
\[
 T=q'=(\cos\beta,\sin\beta),\quad j=(\sin\beta,-\cos\beta),\quad
 \beta(s)=\beta_* S_5(s/S),\qquad 0\le s\le S,
\]
where \(S_5(v)=6v^5-15v^4+10v^3\) on \([0,1]\), extended by its two constants. Set \(q_x(0)=0\) and \(q_z(S)=2.86\). Next reduce the angle from \(\beta_*\) to \(-\pi/2\) in length \(R_e(\pi/2+\beta_*)+e_e\). For a turn of angle magnitude \(\omega\), radius \(R\), end-softening \(e\), the signed angular speed at distance \(v\) into the turn is
\[
 \pm R^{-1}S_5\!\left(\min(v,R\omega+e-v)/e\right).
\]
The integral has magnitude exactly \(\omega\), because each softened endpoint loses exactly \(e/2\) of full-speed time. From the end of the corner go vertically down in a straight line to \(z=0\). Reflect in \(z=0\) and \(x=0\) to obtain the whole simple \(C^2\) section. At all material joins the signed curvature matches. Write \(\kappa\) for its curvature in the inward \(j\) convention.

The displacement of each softened turn differs from the ideal radius-\(R\) circular turn between the same tangent angles by at most \(3e\). The two central constant-speed portions use identical tangent angles. Comparing each length-\(e\) soft end to the corresponding circular segment of length \(e/2\) costs at most \(1.5e\). In the upper central graph \(z\ge2.86-.04S/2=2.785\), using \(\int_0^1S_5=1/2\). The angular join has \(x\ge S\cos(.04)>3.747\). Along the corner \(z\le2.86+[.51(\pi/2+.04)+.0001]\sin(.04)<2.894\) and \(z\ge 2.86-.51\cos(.04)-.0003>2.34\) (the minimum is attained at the vertical end). The vertical right side is at a constant abscissa \(X_e\) with
\[
 4.27<S\cos(.04)+.51(1+\sin(.04))-.0003\le X_e
 \le S+.51(1+\sin(.04))+.0003<4.285.
\]
The signed section curvature on its inner top and bottom arcs lies between \(-.04(1.875)/S\) and zero and is strictly negative for \(0<|s|<S\) when measured from the corresponding midpoint. The positive corner curvature is at most \(1/.51\).

Take \(B=2.52,\ \rho=.38,\ e=10^{-6}\). A single softened positive quarter of length \(L=\pi\rho/2+e\) turns the radial tangent angle \(\alpha\) from zero to \(\pi/2\). Append one flat lip of length .006 ending at \(T=L+.006\). Let
\[
 d'=\sin\alpha,\quad p'=\cos\alpha,\quad d(0)=p(0)=0,\qquad Y=B+p(T).
\]
Thus \(|Y-2.90|<.000003,\ d(T)<.386003\). The original entire middle is \((q(s),y)\), \(-B\le y\le B\), with planar coordinates written first. The original rolls are \((q+d(u)j,\ \sigma(B+p(u)))\) for \(\sigma=\pm1,\ 0\le u\le T\). The planar disks inside \(q+d(T)j\) at \(y=\sigma Y\) close them. The two-jets agree on the joins, since the angular speed is zero at the two ends of the turn. The cap and its flat lip together fill the planar region inside \(q+d(L)j\). The metric \(g\) is the true global first form. On the rolls it is \(du^2+(1-\kappa d)^2ds^2\). In the middle it is \(ds^2+dy^2\), and on the caps it is the Cartesian planar metric.

Here are the normal comparisons for the whole initial sphere. Planar section parallels \(q+v j\) are regular and nested through \(-.36\le v\le .387\). Their derivative is \((1-v\kappa)q'\), with positive factor. On the upper right graph their abscissa increases up to the beginning of its vertical part. Their heights there are positive by the preceding estimates. At fixed abscissa in the graph their height decreases in \(v\) with derivative \(-1/\cos\beta\). The vertical sides lie on the disjoint lines \(x=\pm(X_e-v)\); each meets its own curved corner only at their common endpoint. These facts, with reflection, give the nesting also through the upper and lower ends of each vertical side. Thus planar signed normal coordinates are injective on the indicated range.

For any signed three-dimensional offset distance \(|h|\le .36\) the positive roll projects to the section depth \(D_h=d-h\cos\alpha\) and axial height \(Y_h=B+p+h\sin\alpha\). Along a rising meridian their derivative pair is \((1+h\alpha')(\sin\alpha,\cos\alpha)\), with \(1+h\alpha'>0\). Hence \(D_h\) increases and the derivative of \(Y_h\) in \(h\) at fixed \(D_h\) is \(1/\sin\alpha>0\) on its interior. For \(D_h\le .36\) and before the flat part, \(Y_h\ge B\): directly \(Y_h(0)=B\) and \(Y_h'\ge0\). The central strokes \(D_h=-h,\ |y|\le B\) therefore meet these rolls only at their common seams. The lower offsets arise by reflection, at negative heights. The cap offset disks fill the inner parallel at depth \(d(T)\) and height \(\pm(Y+h)\), joining the corresponding flat lip. Since \(-.36\le D_h\le d(T)\) and the entire nested section parallels are regular, this proves injectivity of the signed normal tube for \(|h|<.36\). The compact initial surface has reach at least .36 and is a closed connected embedded sphere. Every planar projection lies in the original section region, so its diameter satisfies
\[
 D\le 2\sqrt{4.285^2+2.894^2+2.900003^2}<11.91,\qquad .36>.03D .
\]

## The two opposed cap fields

Use \(l=3,\ d_r=.52,\ a_*=1.28\). On \([0,1]\) use the increasing slope ramp \(S_r\) obtained by normalizing the integral from 0 to \(v\) of \(S_5(v/.02)S_5((1-v)/.02)\). The normalizing total is .98, the ramp is symmetric about its midpoint, \(0\le S_r'\le1/.98\) and \(|S_r(v)-v|\le.021\) (on the middle interval \(S_r=(v-.01)/.98\), and on the two length-.02 end intervals use monotonicity). On an interval of length \(l\), let \(P\) rise with this ramp over length \(d_r\), remain one over length \(l-2d_r\) and fall with the reflected ramp over the final \(d_r\). Write \(a(t)=a_*S_5(t/.9)\) for the full phase range. The signed cap angle \(h(x,t)\) equals \(+aP\) on \([-l,0]\), \(-aP\) on \([0,l]\), and vanishes elsewhere, using translated copies of \(P\). Integrate
\[
                  X'=\cos h,\qquad H'=\sin h.
\]
Register \(X=x\) on the right tail and take \(H=0\) on the left. Reflection of the two pulses gives \(H=0\) also on the right. It increases to \(H_a\) and returns monotonically to zero. If \(D_a=\int_{-l}^0(1-\cos h)\,dx\), then \(X=x+2D_a\) on the left tail and \(X(0)=D_a\).

At \(a_*=1.28\), the bound on \(S_r-v\) gives
\[
 \begin{split}
 (l-2d_r)\sin a_*+2d_r[(1-\cos a_*)/a_*-.021a_*]
       &\le H_{a_*}\le
 (l-2d_r)\sin a_*+2d_r[(1-\cos a_*)/a_*+.021a_*],\\
 (l-2d_r)(1-\cos a_*)+2d_r[1-\sin a_*/a_*-.021a_*]
       &\le D_{a_*}\le
 (l-2d_r)(1-\cos a_*)+2d_r[1-\sin a_*/a_*+.021a_*].
 \end{split}
\]
The constants imply \(2.429<H_{a_*}<2.486,\ 1.631<D_{a_*}<1.688\). Both integrals increase with \(a\) in this range. In particular \(Y-H(x)>.4139>.36\) throughout.

On the real two cap/lip sheets define
\[
            C_\sigma(x,z)=(X(x),\ \sigma(Y-H(x)),\ z).
\]
Each is an isometric cylindrical development of the entire planar sheet, since its two Cartesian tangent columns are orthogonal unit vectors. On all original central and rolled material with \(|q_x|\ge3.73\), use the translation of the corresponding straight tail (identity on the right). For every such original point its actual planar abscissa has magnitude at least 3.73, at every depth \(0\le v\le d(T)\). On the right the parallel increases in abscissa until its vertical side, and the inward \(j_x\) is nonnegative at the first label with \(q_x=3.73\). This proves the assertion there, and reflection gives the left one. Therefore the two prescribed motions agree on open overlaps of all cap and end pieces, including their complete material two-jets. The region includes the full geometric corners, vertical sides and open concave-side collars. The right rigid end is a pointwise fixed open area grip. It contains central points on a common vertical material line with axial coordinates arbitrarily close to \(-B,+B\), so its diameter is at least \(2B=5.04>.2D\).

## Every pair on the exact moving set

Same-cap pairs satisfy ordinary Euclidean chord contraction by unit speed of \((X,H)\) and preservation of \(z\). For opposite caps the original axial gap was \(2Y\) and the new one is \(2Y-H(x)-H(x')\), between zero and \(2Y\). Also \(|X(x)-X(x')|\le |x-x'|\). Thus every such Euclidean chord is nonincreasing.

For a cap point \((x,\sigma Y,z)\) and any rigid end point \((b,y_b,z_b)\), use \(H(b)=0,\ |y_b|\le Y\). Subtracting the original squared distance from its new value gives
\[
 [X(x)-X(b)]^2+H(x)^2-(x-b)^2-2H(x)(Y-\sigma y_b)\le0.
\]
The first three terms sum to a nonpositive number by unit speed of the *same* \((X,H)\) across the entire material longitudinal interval from \(b\) to \(x\), including its straight tail. The last term is nonpositive by the actual global height bound of the monotone shoulder. This covers all mixed pairs, even on distant end faces and curved corner interiors, with no restrictions on angular or radial labels. Within each rigid end all distances are preserved. Across two different ends the separation in \(x\) is reduced, stays positive by monotonicity, and the other two coordinate differences are unchanged. These cases exhaust the union. In particular all pair distances there are bounded by their true original material distances, including paths that leave that union.

On one cap \(|h'|\le 1.28/(.52\cdot.98)<1/.398\). Each of its infinite normal offsets \(|v|\le .36\) has strictly increasing longitudinal projection since \((1\pm vh')\cos h>0\). At fixed longitudinal coordinate its offset height changes strictly with signed offset, with absolute derivative \(1/\cos h\). The associated proper graph therefore has an injective signed normal tube of radius .36. The same holds for each infinite cylinder, hence for its true cap subset. Opposite sheets have vertical gap at least \(2(Y-\max H)>.8278>2(.36)\) even for different \(x,z\) labels. For a variable-region cap point \(|x|\le3\) and a rigid end point, their horizontal distance is at least \(3.73-3=.73>2(.36)\): \(X\) is increasing and is a translation beyond either support edge. A point of the cap straight tail next to a given end shares that end's original rigid pose, where the full reference tube applies. A cap point on the opposite straight tail is even farther from that end than the variable region at its own nearest support edge. Two opposite rigid end points are separated longitudinally by at least \(7.46-2(1.688)>2(.36)\). These comparisons prove both signed radius-.36 surface-normal ball inequalities for every pair on the real exact cap/end union, and its embedding at every phase. They do not assign the same radius to unspecified shapes on the rest of the material.

## A true cap witness in the interior of the whole original body

At terminal time take the upper cap point with material Cartesian \(x=z=0\). It is in the interior of the true disk because the original inner parallels surround the origin. Its final location is \(w=(D_{a_*},Y-H_{a_*},0)\), with \(0<w_y<.472\). Every original upper cap/lip is at height \(Y\), hence at distance at least \(H_{a_*}>2.429\); the lower cap/lip is farther. In projection to \(xz\), the distance of \((D_{a_*},0)\) to the whole initial section curve is greater than 2.58: the upper and lower central graphs have \(|z|\ge2.785\), the two vertical end lines satisfy \(|x|\ge4.27\), and every corner has both \(|x|\ge3.747\) and \(|z|>2.34\). These bounds give respectively \(2.785,\ 4.27-1.688>2.58,\ \sqrt{(3.747-1.688)^2+2.34^2}>3.11\). This handles all original central-band points. The original rolls have planar projections within .387 of this actual section and have \(|y|\ge2.52\), so their distance from \(w\) is at least \(\sqrt{(2.58-.387)^2+(2.52-.472)^2}>2.99\). Thus \(\operatorname{dist}(w,F_0(M))>2.42>.2D\), using the entire initial image. This directed Hausdorff witness applies to every completion retaining the stated cap point, including the closed guide below.

The only planes containing a two-dimensional open patch of the initial image have normals \(e_x\) and \(e_y\), up to sign. The cap/lips and the straight vertical sides of the central cylinder supply these two possibilities. All other open central intervals have nonzero section curvature on a dense open subset, and all curved shoulder intervals have nonzero radial normal curvature on a dense open subset. At terminal time the cap disks have genuine open planar patches at both slopes \(+1.28,-1.28\) and at zero. Real cap neighborhoods in each plateau exist, for example at \(z=0\). These are three different unoriented normal lines. Thus no Euclidean motion can match the whole initial image to a completion retaining them. Compactness of the orthogonal group and boundedness of translations along a Hausdorff-matching sequence imply strictly positive Euclidean-quotient displacement.

## All material charts, fixed metric and remaining shoulder equations

One explicit closed guide acts on the entire original ambient space by
\[
            \Phi_t(x,y,z)=\big(X(x),m(x)y,z\big),\qquad m=1-H/Y.
\]
Since \(X'=\cos h>0,\ m>0\) and \(X\) is a translation on both tails, this is a global \(C^2\) diffeomorphism, depending continuously in \(C^2\) on phase and equal to the identity at zero. Hence the full material sphere \(\Phi_t\circ F_0\) is embedded and closed throughout, recovers both exact cap and end maps with their true two-jets, includes the grip and has the whole-image witness above. In Cartesian differential variables its exact metric change is the quadratic form
\[
  -[1-(y/Y)^2]\sin^2h\,dx^2
       -2m(y/Y)\sin h\,dx\,dy+(m^2-1)dy^2 .
\]
This is to be pulled back on each original chart, including all mixed entries. It vanishes on the real caps (\(y=\pm Y,dy=0\)) and on both rigid ends. In the middle where \(H>0\), the material unit axial direction has squared length \(m^2<1\). This guide does not solve the global metric condition. The all-pairs Euclidean-chord result and the radius-.36 proof apply to the exact cap/end subset, with the whole-image witness for the guide or any completion as above.

On each active true roll, \(U=1-\kappa d\) yields
\[
             K=-U_{uu}/U=\kappa\alpha'\cos\alpha/U .
\]
Both \(\alpha'\) and \(\cos\alpha\) are strictly positive for \(0<u<L\). Hence the entire radial open interval on each concave half of the upper and lower active angular graphs has \(K<0\). The two midpoints and terminal parabolic seams are retained. On the convex angular ends the curvature is positive and both real end poses are already paid on open collars. The R874 middle positive-curvature strip cannot occur in this new metric. A true global solution still requires the same field on all remaining shoulders and the middle, including the indicated limiting seams, the nonlinear isometry equations and the normal pairs of those material regions.

The complete reference, two cap maps, true rigid ends, one full closed guide and its physical differential are implemented in `scripts/resume_20261126/r875_opposed_inward_caps_and_single_turn_closed_guide.py`. The Cartesian chart on each disk is nonsingular at its center. The auxiliary polar disk sampler uses the true boundary \(q+d(T)j\). This boundary is star-shaped about the origin: \(q\cdot(-j)>2.6\) on the inner upper graph by its height and angle bounds, it exceeds 2 on the rounded corners by the component sign and size bounds, and equals \(X_e\) on the vertical side. Subtracting \(d(T)\) leaves a strictly positive radial outward component throughout. The opposite arcs follow by symmetry. Radius fractions thus sweep the actual entire disk at every phase.
