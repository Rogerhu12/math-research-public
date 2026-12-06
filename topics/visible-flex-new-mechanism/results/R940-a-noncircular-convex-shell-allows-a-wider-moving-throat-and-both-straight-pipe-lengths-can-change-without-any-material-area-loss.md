# A convex eccentric exterior and two area-exchanging straight sleeves

Let \(r_0\) be the outer radius of a rotational inward collar with a fixed planar boundary circle, and let \(g>0\). Instead of centering that circle inside a larger translated *round* exterior, take the planar convex body
\[
 K=(r_0+g)\overline B_2+\big(M e+
       \{M\cos v\,e+m\sin v\,e^\perp:0\le v\le2\pi\}_{\rm conv}\big),
 \qquad 0<m\le M .
\]
The ellipse contains the origin. In normal direction \(n\), with \(c=n\cdot e,\ s=n\cdot e^\perp\), its complete support and curvature radius are
\[
 h=r_0+g+Mc+\sqrt{M^2c^2+m^2s^2},\qquad
 h+h''=r_0+g+\frac{M^2m^2}{(M^2c^2+m^2s^2)^{3/2}}.
\]
In particular \(K\) contains the whole opening and its width-\(g\) collar. Its extent, its supporting tangent and its transverse curvature can all change independently of the circular material opening. Both the exterior and the inward collar are actual parts of the new initial induced metric.

With \(X_K=h n+h'n^\perp\), sweep the same smooth unit-speed half-roll used in [the closed handle](R940-three-closed-rolling-spheres-with-a-clamped-oscillatory-opening-pass-the-whole-diameter-reach-and-both-motion-tests.md). Write its planar primitives \(A'=\cos\theta,\ B'=\sin\theta\), with \(0\le\theta'\le1\) and the symmetric turn from 0 through \(\pi\). For external roll scale \(r_o>1\), all signed parallels with \(|d|\le1\) have
\[
 X_d=X_K+(r_oA+d\sin\theta)n+(-r_oB+d\cos\theta)e_z .
\]
Their heights strictly descend in the interior since the derivative is \(-(r_o+d\theta')\sin\theta\). Symmetry about the half-turn station and \(0\le\theta'\le1\) give \(A\ge\sin\theta\) on both halves. Thus each horizontal support is that of \(K\) enlarged by a nonnegative disk. All levels are embedded strictly convex circles, with the correct norm and full period. The upper plane sheet occupies \(K\setminus B(r_0)\) and the lower disk fills \(K\). The generator has \(\theta'=0\) at both ends, so the complete sheets join in \(C^2\). This proves the global signed-offset assertion for the stationary exterior. Joining it to a wider flare and handle still requires the separation of the moving parts from all the stationary ones on the very same signed parallels.

For a moving straight sleeve, then a circular elbow of radius scale \(R\), then another straight sleeve of the same tube radius \(a>1\), release the **length of the upper straight sleeve as well as the lower**. The end of the lower elbow has no hard material position. The next genuinely specified upper boundary is the entrance into the curved nose. If the smooth elbow turns through \(\beta\), its physical centerline length is \(R\beta/(1-e_0)\) with the selected turn taper \(e_0=.024\). Fix the single centerline length
\[
 S=L_-(t)+R\beta(t)/(1-e_0)+L_+(t)
\]
and keep both straight lengths positive. Prescribing \(\beta(t)\) and \(L_+(t)\) then gives \(L_-(t)\) exactly. All three pieces together have area \(2\pi aS\), since the area density in centerline arclength and actual angular bearing is \(a(1-a\kappa\cos\phi)\). The rest of the shape has fixed area. The old single-sleeve contraction lost \(2\pi a\cdot .96\). Releasing \(L_+\) provides a new family of actual upper nose positions and length schedules, in addition to varying the curve of the elbow.

The [two-stage material area map](R940-a-complete-moving-circular-pipe-can-be-registered-at-exactly-common-area-in-its-original-two-true-collar-frames.md) applies on the whole interval \([0,S]\). For clarity write \(B_t(s)\) for the cumulative true turn, choose a smooth \(k_t^*(x)\) supported in the interior with integral \(\beta(t)\) and \(a\sup|k_t^*|<1\), and set \(B_t^*(x)=\int_0^x k_t^*\). The angular clock \(\alpha_t(x)\) is constant on both true end collars with the required external rotation and terminal material phase. Solve
\[
 \phi-a k_t^*(x)\sin\phi=u+\alpha_t(x),\qquad
 s-a B_t(s)\cos\phi=x-a B_t^*(x)\cos\phi .
\]
Both equations are strictly monotone in the unknown variable. Holding \(\phi\) fixed, the second equation gives \(h_t\,ds\wedge d\phi=h_t^*\,dx\wedge d\phi\), where \(h_t=1-a\kappa_t\cos\phi,\ h_t^*=1-ak_t^*\cos\phi\). Holding \(x\) fixed in the first equation gives \(h_t^*\phi_u=1\). Hence every time has the identical pulled-back area form \(a\,dx\wedge du\). At the two ends the cumulative turns agree in open collars, so \(s=x\) and the specified material bearing matches each adjacent surface. The initial pulled-back tensor includes this initial coordinate change. Relative eigenvalues of the full two-dimensional metric must still be measured or enclosed on the resulting body, as must thickness and both motion witnesses.

The new numerical source is `7cc5a980be6aed208aba53fc3aa5376c56c1b7bd`. It uses the actual support of each noncircular shell in each sampled spatial direction, evaluates true endpoint positions and transfers the six diagonal path templates to the new reference radii and lengths before screening poses. The first numerical search is a finite screen.

## Return on the three wider openings

Run 47610718544, job 145959540457, evaluated all 7,410 new terminal poses. The throat scale, actual initial radii, material path lengths, noncircular exterior and trading lengths belong to the new input in each row. No pose passed the numerical mouth-free, whole-nose necessary route screen at the tolerance .01. The counts for the three throat scales were 2,490, 2,460 and 2,460. Among geometries within the numerical diameter screen, 72, 24 and 0 exterior/initial-length combinations remained respectively. For scale 1.115 the best combined numerical margin was −.284845, with a true-nose route gap .284845, weighted marked lower value 2.71760, diameter estimate 9.99397, two-point unmarked lower estimate .12206 and tube sample margin .03595. Scale 1.195 reached only −.438480. These are finite candidate measurements. The present result does not rule out a deforming terminal nose or all registrations. The stored universal geometry description remains usable independently.

Artifact 15971518104, 4012 bytes, SHA-256 `f4ecd4172c2e4051822f1d4221ad3fd6092264e7a6b2af71a21e8518dae7bcb4`, contains the per-scale counts and the selected poses in `wider-shells-and-two-changing-straight-lengths.json`.

## The two straight widths in an exact common metric

The area registration above admits each positive straight length separately. On the stated physical images an exact intrinsic isometry also recovers both straight lengths separately, including when arbitrary material coordinates can be chosen. Consider the connected components of the interior of \(\{K=0\}\). The upright straight sleeve and the terminal straight sleeve are flat annuli. Their intrinsic completions have two smooth closed geodesic boundary components, since in developed coordinates each is a quotient of \([0,L_\pm]\times\mathbb R\) by a translation in the second coordinate. Their two boundaries are separated by intrinsic distance \(L_\pm\) in the component completion. The lower disk and the eccentric planar annulus have curved boundary components. Each flat conical annulus of the positive-slope entrance tail has boundary parallel circles of nonzero geodesic curvature, since its meridional radius derivative is nonzero. The positive outer roll, strict negative part of the flare, mixed-curvature elbow, and positive nose have no two-dimensional flat portions in their interiors. For the original elbow curvature ramp the bending is positive between its two ends. Its two zero-curvature generators do not form open flat subsets.

The upright and terminal components are distinguished without a choice of names. The non-elbow neighbor of the upright sleeve has \(K<0\) throughout its interior next to the sleeve, since \(R''>0\) on the flare, and the non-elbow neighbor of the terminal sleeve is the positive-curvature nose. The elbow has both signs directly adjacent to either boundary circle. Exact isometries preserve these components, their adjacent sign patterns and their complete intrinsic boundary distances. Thus an image in which the two circular straight sleeves actually exchange a nonzero amount of length cannot have precisely the original first form, even in a separate independent registration. When the total-centerline constraint in this example is imposed, keeping the two lengths also keeps the total turn for fixed \(R,e_0\). This argument concerns the physical shapes specified above. A noncircular rectifying developable of the original material width and changing spatial boundary curves has additional geometric freedom. The boundary-distance argument uses the exact intrinsic curvature and does not give a numerical lower tolerance for an individual approximate metric.
