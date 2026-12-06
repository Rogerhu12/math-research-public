# A closed rectifying developable on the upper straight sleeve

Use the horizontal material cylinder of length \(L=.7\) and radius \(a\) between the nonaxisymmetric elbow and the curved nose of [the two-witness eccentric sphere](R940-the-complete-curved-nose-can-release-its-rigid-pose-and-retain-the-two-certified-motion-witnesses-while-fitting-one-closed-reference-metric.md). Its original material metric is \(ds^2+a^2du^2\). Use \(x=au\) modulo \(2\pi a\). Allow the entire two bounding curves to change, and keep the two known material witnesses further along the nose. The classical rectifying developable gives a way to remove all three metric residuals on this complete finite sleeve before fitting either neighboring piece.

Choose a smooth closed space curve \(b(v)\) parametrized by arclength with period \(2\pi a\), positive Frenet curvature \(\kappa\), torsion \(\tau\), and periodic Frenet frame \(T,N,B\). Let \(q=\tau/\kappa,\ D=B+qT\), so \(D'=q'T\). Set
\[
 x=v+sq(v),\qquad Y(s,x)=b(v)+sD(v).
\]
If \(1+s q'(v)>0\) on the required interval, the degree-one lift has a unique inverse \(v(s,x)\). For fixed material \(x\), the derivatives are \(Y_s=B\) and \(Y_x=T\); in particular \(I_Y=ds^2+dx^2\) everywhere, including the full original angular seam. For the convention \(II=N\cdot D^2Y\),
\[
 Y_{xx}=\frac{\kappa N}{1+sq'},\qquad
 Y_{sx}=-\frac{\kappa qN}{1+sq'},\qquad
 Y_{ss}=\frac{\kappa q^2N}{1+sq'} .
\]
Thus one principal curvature vanishes and the magnitude of the other is \(\kappa(1+q^2)/(1+sq')\). A whole-sleeve bound of \(1/r\) follows from the two inequalities
\[
 r\kappa(1+q^2)\le 1,\qquad r\kappa(1+q^2)\le 1+Lq'
\]
at every \(v\). For an extension in \(s\) replace \(0,L\) with the two actual bounds of the extended interval. These are exact local curvature and regularity tests. They alone do not establish global injectivity or any cross-contact with the adjoining nose and elbow.

The average with respect to original material arclength \(x\) has a simple finite expression. With \(\langle\cdot\rangle\) the arclength average in \(v\),
\[
 c(s)=\langle b\rangle+s\langle B\rangle+\tfrac12 s^2\langle\kappa q^2 N\rangle .
\]
Indeed \(dx=(1+s q')\,dv\), \(\langle bq'+D\rangle=\langle B\rangle\), and periodic integration by parts gives \(\langle Dq'\rangle=\langle\kappa q^2N\rangle/2\). At \(s=0\) the curvature bound above and the total curvature lower bound \(2\pi\) imply
\[
 |c'(L)-c'(0)|\le L(1/r-1/a),\qquad
 |c(L)-c(0)-L\langle B\rangle|\le\tfrac12L^2(1/r-1/a).
\]
These are necessary budgets for this exact finite-band construction, independent of how many directions are sampled.

## Whole signed-ball comparisons across the strip

For fixed generating labels \(v,w\), all possible ordered comparisons with source sign \(\sigma\) reduce to a distance between two straight segments:
\[
 \min_{0\le s,t\le L}
 \left|b(w)-b(v)+tD(w)-sD(v)-\sigma rN(v)\right|^2-r^2 .
\]
The normal is independent of \(s\). This is a convex quadratic on an ordinary square. A numerical center \((s_*,t_*)\) can yield a rigorous lower bound by enclosing its value and both first derivatives and then minimizing the affine tangent on the whole square. Near coincident generating labels one can instead join the material points by the straight geodesic in the developed cylinder, with length \(d_g=\operatorname{hypot}(\Delta s,\operatorname{dist}_{2\pi a}(\Delta x,0))\). For \(d_g\le\pi r\) the already established curvature bound suffices for both rolling signs. In detail, along this unit-speed geodesic let \(F=|Y-Y_0-\sigma rN_0|^2/2-r^2/2\). The curvature bound gives \(F''+F/r^2\ge0,\ F(0)=F'(0)=0\), using the elementary square \((|Y-Y_0-\sigma rN_0|/r-1)^2\ge0\). The sine kernel up to \(\pi r\) is nonnegative. The same short curve has a positive endpoint chord for distinct material endpoints by bounded-curvature chord comparison. Strict positive far-pair margins and the short-pair argument therefore suffice for this strip's own injectivity and ordered normal balls. The end rims have boundary, so a full closed-body reach result additionally needs the adjacent pieces and their cross pairs.

## Replacing the finite sleeve in an actual surface

On a neighborhood where the inverse material coordinate remains regular, extend the true strip a short distance beyond each end. Let \(Y_o\) be the stored whole Cartesian shape. On each adjoining part take \(Y_o+\chi(Y-Y_o)\), with a quintic cutoff whose endpoint values are one at the material seam and zero at the far end, both with vanishing first and second derivatives. The cutoff is strictly between zero and one inside the transition. The resulting complete position map has the exact two boundary jets of the strip and the original far jets, in the same original material coordinate. At the upper end use a transition shorter than the distance to either required nose witness. Then both marked and unmarked motion lower bounds of the reference case persist under the two-point correction already given there. This construction transfers the fit residual to two explicit neighboring bands. Their true metric, curvature, immersion and ordered balls must be checked independently.

The physical inputs here are the fitted whole images in run 47610258865. The fitting source recovers the two original rim curves and their two material tangent columns from the saved coefficients. A periodic trigonometric curve is scaled to period \(2\pi a\) in true arclength; the numerical implementation uses a sampled Fourier primitive of its speed and rechecks the derivatives and the mean formula on a separate layout. The analytic definition uses the exact integral. The two coordinate conventions are kept separate in all reported finite numerical values.

## Physical return and retention of the two original nondevelopable bends

Run 47613297672, job 145967666066, found genuinely nonplanar generators in all five retained fields, with maximum \(|q|\) from .00342 to .01650. On each exact central sleeve both independent finite layouts gave Gram error below \(2.1\times10^{-15}\), with principal curvature below .990. Its center identity agreed within \(10^{-14}\). Extending the straight developed wall directly into both neighbors changed the initial shape away from the seam. At time .001 the held curvature rose to 12.4913 despite a boundary fit error below .000375. Artifact 15972795910, 7,462,549 bytes, SHA-256 `676986f5c5b211202b332386d25ad07ebdaa1cbf936ca27ccbad64a0579a1fef`, stores the five curves, poses and full actual jets.

To keep the intended initial surface at every point, add to the fitted straight continuation the term \(Q(Y_0-Y_{\rm flat,0})\), with \(Q\) the one proper frame rotation and \(Y_{\rm flat,0}\) the original straight cylinder extended beyond both ends. This difference and its first and second derivatives vanish on the two actual interface circles because the physical curvature ramps there have zero value and first derivative. Choosing the identity frame at the initial time restores the original surface throughout both transition regions. Only then apply the cutoff to the difference from the old spatial world. The central sleeve and the five required terminal points retain their definitions.

Run 47613854973, job 145969402917, used the saved five curves without refitting any of the original 165 candidates. Six actual interface derivatives matched within \(8.9\times10^{-16}\). In time order the new independent held Gram and curvature pairs were (0.0017159, 1.0207), (0.023806, 1.3445), (0.29191, 3.4240), (1.4893, 12.200), (2.4692, 246.27). The near-initial sleeve recovers the underlying curvature scale. The terminal neighboring transition still fails severely. Artifact 15972243660, 7,440,271 bytes, SHA-256 `45a00f5c9ff6ca99526628e8b16b5edf61b7f89e870715f5a29e3c10cb2fa2ac`, retains all resulting full jets and both reference frame maps. Full-strip curvature certificates are tracked separately from the neighboring bands.

## Continuous generator and amplitude comparisons

Run 47613747418, job 145969070384, treated each of the five periodic curves as its own full material cylinder throughout a shape-amplitude interval. It interpolated the actual finite Fourier coefficients from the circle formed by the first two harmonic vectors to the recovered nonround curve, scaling by its true enclosed circumference. Velocity, curvature, the ruling-direction derivative, the implicit material inverse and both signs of every potential cross contact were enclosed by directed interval arithmetic. A continuous rigid pose does not affect those strip comparisons. The preceding whole closure and neighboring transitions are separate.

All 40 amplitude cells passed the strict focal and material-coordinate bounds at radius .9854. For each of the first four complete shape paths the focal bound and both signs of all ordered rolling balls passed over the entire continuous two-generator square and the full amplitude interval. Their respective strict upper curvature bounds were .963124, .995484, 1.000431 and .984934. These are four independent, genuinely spatial finite-sleeve changes with exact central material metric and certified local and nonlocal thickness on the sleeve. In the fifth path the curvature was below 1.004713 and the extent of the ordered-ball certificate was 89.6619 percent of parameter measure. The outstanding pairs concentrate near opposite generators. Artifact 15972936932, 250,950 bytes, SHA-256 `d951d4eaa8e2cfa0be7fcdfd9547363b544536f573e593e1097fef2eca5a1af8`, contains the real remaining two-dimensional cells for the fifth path; the earlier four need no further examination.


## All the remaining opposite generators on the fifth exact cylinder

Let \(\delta\in[0,\pi]\) be the shortest difference of the original periodic parameter on its two generator curves. On each amplitude slab split the comparisons at the rational multiple of \(\pi\) listed by the verifier. On the near part the length of the straight material segment in the flat cylinder is at most
\[
 \sqrt{L^2+(\sup|\partial_\phi b|\,\delta+2L\sup|q|)^2}.
\]
It lies inside the flat strip. Its normal-curvature bound and length less than \(\pi r\) give both ordered rolling inequalities by the short-geodesic comparison used above.

On the far part project onto the plane of the first harmonic, with the two real orthonormal axes from its true cosine and sine vectors. That plane remains fixed during the indicated Fourier interpolation. The linear map of the first harmonic has smallest singular value at least \(\sigma\). The higher harmonics have vector norm at most \(E\). If the projection of \(B=(b'\times b'')/|b'\times b''|\) has length at most \(P\), a true pair of spatial rulings has every cross distance at least
\[
 2\sigma\sin(\delta/2)-2E-2L(P+\sup|q|).
\]
Here arclength normalization multiplies the first two terms consistently and leaves the unit binormal unchanged. This bound exceeds \(2r\) on the far part. Absolute complex coefficient norms use outward upper endpoints of the two Cartesian squares. The first-harmonic Gram uses a positive lower bound on its smaller eigenvalue. Any nonfinite value rejects the comparison before the two strict inequalities are evaluated.

Run 47616641312, job 145978160648, certified the seven intervals \([j/8,(j+1)/8]\), \(0\le j\le6\), and both intervals of length \(1/16\) covering the last eighth. The near squared margin exceeded .05162, the far chord margin exceeded .00844, and the entire material Jacobian exceeded .96857 from the preceding focal enclosure. Thus all five actual flat-sleeve shape paths now have their own continuous-material, all-amplitude two-sided rolling inequalities at radius .9854. No evaluation of the first four sleeves was repeated here. Their joins to the complete moving surface still require separate control. The preceding exploratory run 47615396461 returned a nonfinite far comparison; its printed status did not certify any additional pair. The finite directed result is artifact 15973517116, 1273 bytes, SHA-256 `9a77d3cff37a0392be819c3128cefe7718c0b103e74f300f5bed42c5f0a85ed0`, source `6c5904b3fa818f5230db9ed01bee404c52a7e42b`.


## Closing an entire free latitude with a smooth spatial tangent field and one shared point

Let \(X(x,u)\) be a \(C^2\) material annulus, periodic in \(u\), with target angular speed \(p(x)>0\). Let \(W(x,u)\) be a smooth spatial vector field, put \(D=X_u+W\), and take a geometric median \(c(x)\) of the distribution \(D(x,\cdot)\) with uniform angular measure. On any compact band require \(|D-c|\ge\eta>0\) and that the directions of \(D-c\) do not all lie in a single pair of antipodes. The strictly convex distance functional then has one minimizer. Its Euler equation is \(\int T\,du=0\), with \(T=(D-c)/|D-c|\). Write \(H=(I-TT^{\mathsf T})/|D-c|\) and \(J=\int H\,du\). The latter is positive definite by the direction hypothesis.

Choose an angular origin \(b(x)\) and a genuine anchor world point \(A(x)\). Set
\[
 Y(x,u)=A(x)+p(x)\int_{b(x)}^u T(x,v)\,dv.
\]
The result is a closed real spatial curve for every \(x\). It has the prescribed speed and fixes the anchor for all \(x\). Where the original tangent already has length \(p\) and \(W=0\), zero is the geometric median and choosing \(A=X(x,b)\) gives exactly the original image and labels there. This permits both original marked points on different latitudes, a whole exact central sleeve, and a proper regular open polar disk to survive in one construction.

Only two derivatives of the original surface are required. If \(V=D_x-c_x\), first compute \(Jc_x=\int H D_x\) and \(T_x=HV\). Write \(B(V,V)=-2(T\cdot V)T_x/|D-c|-T|T_x|^2\). Then
\[
 Jc_{xx}=\int[H W_{xx}-H_u X_{xx}+B(V,V)]du.
\]
On a subarc \([b,u]\) the integral of \(T_{xx}\) is
\[
 [H X_{xx}]_{b}^{u}+\int_b^u[H(W_{xx}-c_{xx})-H_vX_{xx}+B(V,V)]\,dv .
\]
In the ordinary twice-differentiated integral, moving \(b\) also contributes \(-2b'T_x(b)-(b')^2T_u(b)-b''T(b)\). The boundary term above is the integral by parts of \(H\,\partial_u X_{xx}\); smooth approximation gives the formula on the stated \(C^2\) class. The source direction guard, median invertibility, actual immersion, curvature, pairs and complete radial matching have independent quantitative tests. No estimate on \(J\) alone establishes a normal tube.

For a general reference \(X^0\) replace \(p(x)\) by \(p(x,u)=|X^0_u|\). Use the geometric median with weight \(p\,du\) and set \(Y=A+\int_b^u pT\,dv\). The first-form identity now reads \(|Y_u(x,u)|^2=g_{uu}(x,u)\), with no radial or rotational symmetry. The anchored curve still closes. Let \(U=X^0_u/p\), and set \(L=(|X^0_{xu}|^2-(U\cdot X^0_{xu})^2)/p-U_u\cdot X^0_{xx}\). Then \(p_{xx}=\partial_u(U\cdot X^0_{xx})+L\) distributionally. With \(J=\int pH\),
\[
 Jc_x=\int (p_xT+pH D_x)\,du ,
\]
and let
\[
 M=LT-T_u(U\cdot X^0_{xx})+2p_xT_x+
   pHW_{xx}-(p_uH+pH_u)X_{xx}+pB(V,V).
\]
One has \(Jc_{xx}=\int M\,du\). On each fixed subarc,
\[
 \int_b^u (pT)_{xx}\,dv
 =\left[T(U\cdot X^0_{xx})+pH X_{xx}\right]_b^u+
 \int_b^u(M-pH c_{xx})\,dv .
\]
This weighted primitive preserves an arbitrary common material reference angular coefficient and uses only the two spatial derivatives of both surfaces. When \(X=X^0\) and \(W=0\), its median is zero because \(\int X^0_u\,du=0\). The equality extends over a pole whenever the map agrees with the original pole patch in an open neighborhood. Trial changes of \(X,W\) must maintain the source and median guards on the actual changed bands.


The first whole-elbow Frenet fit used source `8bdf469bb1f6e95cef3b6498d81677e2ce0a286f` and parameter blob `e0b9fa53e6ccc0be79ce98004247a4db882cac71`. Run `47620402786`, job `145989961796`, reached its 45-minute limit before writing its first complete physical field. The run returned no artifact. No additional metric or curvature bound follows from it. The five previously certified central sleeves remain available in their original artifacts.


## A complete terminal state before imposing the exact angular speed

Recover the stored true central sleeve, broaden its restoration of the nondevelopable original elbow and upper cap, and make actual Cartesian perturbations with two disjoint clamped fifth-degree splines. The upper disk has additional polynomial directions in the original regular Cartesian pole coordinates. Both prescribed nose-point evaluations annihilate the perturbation coefficients. The central sleeve and the lower exterior keep their full two-jets. At each trial read the complete first form, both principal curvatures, both signs of rolling ball against the entire cloud, the unit-binormal spatial equation on positively curved geodesic latitudes, and the mixed radial scalar equation on the nonflat meridians. The last two equations are numerical residuals, in addition to the direct geometric measurements. Curvature and ball rows in the table are respectively \(\max(0,r|\kappa|-1)\) and \(\max(0,1-d^2/r^2)\); positive values violate the sampled condition.

| Complete terminal layout | Points | Original metric error | Final metric error | Original curvature excess | Final curvature excess | Final ball excess |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Work | 1547 | 1.015725 | .764833 | 12.612865 | 7.564744 | .999125 |
| Acceptance | 4550 | 1.022737 | .903625 | 12.480006 | 8.609050 | .999777 |
| Independent | 9009 | 1.023231 | .938466 | 12.619921 | 8.835388 | .999901 |

The original failure to save the first complete field was repaired by checkpointing both source layouts before fitting. The terminal fit used three hard-point-clamped 60-dimensional spatial subspaces constructed from the actual violating rays. Accepted amplitudes were \(1,1/2,1\). The independent binormal residual moved from 1.802949 to 1.805499 and the scalar meridian residual from 1.164350 to .726471. Maximum marker drift was \(8.30\,10^{-18}\) and the independent local direction check was below \(1.72\,10^{-8}\). The terminal common metric and tube therefore remain open, and this calculation supplies no time interpolation.

Source b714b440738e8a3ded841f4455fe29727ccd9126, run 47628807360, job 146016317335, stores the coefficients, material grids, original two-jets, trial two-jets and independent full geometry in Actions artifact 15979002121 of 5354672 bytes, SHA256 2645fdd691e3671476f179f8b0f9d4089f893543c86197c999dd612b1cacdd8d. The terminal source and acceptance layouts had both been written after 0.88 process seconds.


## Actual spatial median deformation of every terminal latitude

Fit one proper terminal nose rotation about the prescribed two-point line to the original terminal positions and tangents, restricted to the [necessary free-cap window](R940-the-entire-free-quartically-flat-nose-and-its-two-motion-witnesses-obey-one-intrinsic-pole-frame-budget.md). Its angle is \(-.103540146105\) radians. On the open polar disk use that proper placement itself. Both prescribed marks are on its rotation axis. On each remaining complete latitude add a free vector field to the actual angular tangent of the restored terminal body, choose its geometric median, normalize the tangent and integrate from the prescribed moving angular origin. The correction uses 24 three-dimensional Fourier and radial directions supported on the two sides of the central sleeve. Every actual trial therefore changes the spatial sections while preserving their prescribed material angular speed in the continuously defined model.

The fit differentiated the median, both radial derivatives of the median and the complete spatial two-jet. At the checked material row an independent difference along a full 24-component direction agreed to \(3.83\,10^{-10}\). It also differentiated the full two-sided principal-curvature and ordered moving ball-center residuals. All three accepted steps used their full amplitude. The true angular closure residual on the independent layout was \(1.11\,10^{-13}\). Replayed nose-mark errors were \(3.45\,10^{-13}\) and \(7.70\,10^{-16}\).

| Terminal layout | Final angular relative error | Initial median metric error | After three metric and curvature steps | Final maximum absolute curvature | Final penetration \(1-d/r\) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Work, 96 angles in the primitive | \(3.30\,10^{-8}\) | 1.855147 | 1.025368 | 9.572571 | .969273 |
| Acceptance, 128 angles | \(2.60\,10^{-10}\) | 1.831928 | 1.090925 | 14.510133 | .982076 |
| Independent, 192 angles | \(6.00\,10^{-15}\) | 1.855488 | 1.105278 | 14.997238 | .992313 |

The actual position and its two derivatives were saved on all three layouts before and after these steps. The fine metric peak still exceeds the pre-median terminal value .938466. The large principal curvature and ball penetration violate the requested tube on this terminal field. The construction establishes the prescribed angular metric, leaving the two meridian entries to be solved jointly with geometry.

The true latitude and its derivative kernel is 3f0d3fc7b1cebfb47bfbe14df27c69bad168d29b. The physical solve is 5bc4b98273fbd9582f62d7ccaed593529f136f2c. Run 47629261655, job 146017757873, returned Actions artifact 15979201038 of 4203881 bytes, SHA256 184b8844d23d7125f3d97366cbfb6f63d5da0d479769288630c49148cdf847e2.


## Releasing each spatial circle and its phase

Let \(Y(x,u)\) denote actual registered spatial circles, let \(T=Y_u\), and let \(F=Y_x\cdot T\), \(G=T\cdot T\). Compose at each \(x\) with an independent rigid motion and a shift of the material bearing. In the original section variable the change in the mixed entry belongs to the span of the seven scalar functions given by the components of \(T,Y\times T,G\). More precisely, it is \(T\cdot v+(Y\times T)\cdot\omega+G\beta'\), where \(v,\omega\) are the body translation and angular velocities. Therefore any signed functional annihilating those seven functions also annihilates the change. If the prescribed mixed entry is zero, a nonzero value on \(F\) obstructs an exact match for those fixed section shapes. The observation remains valid through rank loss. A numerical nullspace with a nonzero residual of its own gives a diagnostic.

For the present material form \(h(x,u)^2dx^2+p(x)^2du^2\), the geodesic curvature of a material circle has magnitude \(|p'|/(hp)\). On an isometric realization of reach at least \(r\), its spatial curvature must satisfy
\[
 k_c^2\le r^{-2}+[p'/(hp)]^2 .
\]
This follows by resolving the unit-speed acceleration into its geodesic and normal components. It is invariant under a rigid motion of each curve. The stored 9009-point median layout has \(k_c=2.794368\) on a true upright cylindrical section at \(x=2.87439652\), \(u=1.40534\), where \(p'=0\) and \(1/r=1.014817\) to six decimals. The largest normalized mixed-entry residual after releasing all seven velocities is .05128783 on an upright section at \(x=3.32385545\), with numerical annihilator residual \(8.38\,10^{-16}\). The largest sampled ordered-ball penetration .99231295 has both endpoints on the upright pipe. Source da739ddeee568ccfc61c3d70469bd262c06aff90, run 47629792544, job 146019456515, reads the two saved physical families without repeating their fits. Its Actions artifact 15979561192 has 13109 bytes and SHA256 8f73d91de3361c47d341b317b440b104c10e60317382d34453292c10fb49739c.

On the thick portion of the flare, upright pipe and elbow, replace the section itself. From the two first position harmonics construct an orthonormal frame \(e,f,n\). Put \(v=A\cos 2u+B\sin 2u\), \(\theta=u+C\cos 2u+D\sin 2u\), and
\[
 T=\cos v\,(-e\sin\theta+f\cos\theta)+n\sin v .
\]
This is a closed unit tangent. Its horizontal component changes sign under a half turn and its vertical component changes sign under a quarter turn. The spatial section is its zero-mean periodic primitive times \(p\), plus a center. The exact material speed is \(p\). Set \(\chi=1+.82(a/r-1)>1\) with \(a\) the constant pipe radius. Smooth radial compression of the two coefficient pairs gives
\[
 2\sqrt{A^2+B^2}\le\sqrt{.72(\chi^2-1)},\qquad
 1+2\sqrt{C^2+D^2}\le\sqrt{1+.28(\chi^2-1)} .
\]
Consequently \(|T_u|^2=v_u^2+\cos^2(v)\theta_u^2\le\chi^2\) for every angle. In the region where \(p\ge a\) this gives \(k_c\le\chi/p<1/r\). The two transition bands use the regular median of the blended tangents to restore angular speed. Their full curvatures must be measured separately. Two radial differentiations of the frame and primitive give the full six spatial derivatives. Independent radial rigid motions preserve the entire circle curvature bound. One pose profile is constant on the whole central rectifying sleeve, so it moves the sleeve as one genuine rigid piece while preserving its first form. All five profiles vanish on neighborhoods of the two nose marks and the static exterior.

The finite solve used five independent six-parameter pose profiles. It accepted four increments at amplitudes \(1/4,1/2,1/2,1/4\). A full six-derivative variation check gave \(5.02\,10^{-10}\). At 9009 independent material points there were 80 core sections and 27 transition sections in addition to the unaltered portion. The full angular relative metric error was \(1.01\,10^{-13}\) or less.

| Layout | Seed metric error | Final metric error | Seed maximum principal curvature magnitude | Final maximum | Final penetration \(1-d/r\) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Work, 1547 points | 1.820281 | 1.614136 | 30.399551 | 13.782340 | .889912 |
| Acceptance, 4550 points | 2.000131 | 1.687037 | 41.330761 | 19.855897 | .951824 |
| Independent, 9009 points | 2.124510 | 1.702204 | 43.411979 | 25.886008 | .983328 |

Thus the core sectional curvature restriction has a full-angle proof, while the complete terminal surface still violates its focal, ordered-ball and relative metric requirements. No interpolated movie or exact solution follows from this terminal solve. The source defining the capped material curves is d557b0d67bfef3515eae8d866676ff497f303784. The whole-pose solver is 27bfc58ad1b91558994d5b9ada702d412ce5d36b. Run 47630591654, job 146022003322, saved each source and terminal two-jet layout with the accepted pose increments, sectional reports and ordered contacts in artifact 15979243912, 4218750 bytes, SHA256 c51ab358f7dcb8a32981773f81e3b18bf9390120c6fb4db881011b117598936d.
