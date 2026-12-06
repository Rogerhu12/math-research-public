# Two tangent geodesic extensions exclude every near-cylindrical negative-centre Smyth disk through its first zero of curvature

Consider a closed embedded \(C^2\) surface of reach at least \(r\). At two marked points \(x,y\) choose arbitrary tangent vectors \(v,w\) in their respective **actual** tangent planes. Write
\[
 b_* = |y+w-x-v|+\frac{|v|^2+|w|^2}{2r}.
\]
Whenever \(b_*<2r\), the intrinsic distance between the original marks is at most
\[
 U=|v|+|w|+2r\arcsin(b_*/2r).
\]
Indeed the two geodesics starting in these tangent directions exist for the full chosen arclengths by compactness. Their Euclidean accelerations have norm at most \(1/r\). Integrating twice bounds the distance from each actual endpoint to its tangent extrapolation by the corresponding squared length divided by \(2r\). The reach–intrinsic-distance estimate of Boissonnat, Lieutier and Wintraecken, *The reach, metric distortion, geodesic convexity and the variation of tangent spaces* (2019), Theorem 1, bounds the distance between the two new endpoints. Joining the three paths proves the assertion. For a \(C^2\) immersion the geodesic equation has continuous coefficients and a local solution for every initial direction. Unit speed, compactness and chartwise continuation suffice. Uniqueness of a chosen geodesic is unnecessary. [Published theorem](https://doi.org/10.1007/s41468-019-00029-8)

If two marked closed frames have Gram spectra in \([1-\epsilon,1+\epsilon]\) against one fixed metric, the other frame's chord on the two **original** marks is at most \(U\sqrt{(1+\epsilon)/(1-\epsilon)}\). This test applies to any proposed completion even when the two extended endpoints in the first frame lie outside the prescribed hard patch. The construction needs no corresponding extended labels in the second frame. Minimizing \(b_*\) over the two linear tangent planes is a finite convex problem. Any two feasible vectors already give a sufficient upper bound.

## Application to a full interval of metrics and arbitrary closed complements

Take the regular radial \(m=0\) constant-mean-curvature disk with \(h>0\), \(R=(2h)^{-1}\), pole value \(-.01\le W<0\), and the material quarter-turn movie on this disk. In the notation of the [original Smyth disk construction](R938-two-exact-positive-smyth-disks-with-negative-outer-collars-supply-the-quarter-turn-amplitude-before-the-waist-is-chosen.md),
\[
 w''+w'/q=-\sinh w,\quad w(0)=W,\quad w'(0)=0,\qquad
 a(q)=R\int_0^q e^{w(t)/2}\,dt .
\]
The energy \(w'^2/2+\cosh w\) is nonincreasing. In particular \(|w|\le|W|\). The curvatures on the two reflection meridians are \(h(1+e^{-w})\) and \(h(1-e^{-w})\), respectively. These meridians are intrinsic unit-speed geodesics when parametrized by \(a\).

Every disk extending to its first natural parabolic circle contains \(a=2.38R\). To check this, compare \(w/W\) with the Bessel function \(J_0(q)\). Their difference solves the radial Bessel equation with zero initial data and forcing of modulus at most \(W^2\cosh W/6\). Let \(Qf(q)=\int_0^q t\log(q/t)f(t)\,dt\). Iterating \(|e|\le Q|e|+(W^2\cosh W/6)Q1\) and using \(Q^n1=(q^2/4)^n/(n!)^2\) shows
\[
 |w/W-J_0(q)|\le (W^2\cosh W/6)\,[\exp(q^2/4)-1].
\]
On \([0,2.4]\) the right side is below \(.000056\), while \(J_0(q)\ge J_0(2.4)>.0024\). The latter follows from the alternating Bessel series through its negative term of index 5. Monotonicity here follows from \(J_1(q)\ge(q/2)(1-q^2/8)\). Thus the first zero lies above \(2.4\) and its radial arclength exceeds \(2.4Re^{-.005}>2.38R\). A disk truncated later, including any positive outer receiving circle reached beyond this first zero, contains the same two meridians up to the test radius.

Use \(R\) as the unit of length. At \(W=0\) the strong meridian is a unit circle with horizontal and vertical coordinates \(\sin a,\cos a-1\), and the weak meridian is a horizontal straight line. Their relative turning rates for nonzero \(W\) differ from those at zero by at most \((e^{.01}-1)/2\) per unit arclength. At \(a=2.38\) the true unit tangents and normals differ by at most \(e_N<.012\), and the positions by at most \(e_X<.01424\), from these respective comparison curves. This comparison uses the actual two principal geodesics and their actual meridional planes, which exist by the reflection symmetries of the disk.

Let \(r_*=D_0/10\) in these units. A successful closed initial body contains its rolling balls on the interior side. At the two weak antipodes the comparison normals are identical. Whichever sign is interior, the distance between the two true interior centres is at least \(2a-2e_X-2r_*e_N\). The diameter of their union is that distance plus \(2r_*\). Consequently
\[
 r_*\ge\frac{2a-2e_X}{8+2e_N}>.589.
\]
This applies after any ambient rigid placement and any initial angle, since the disk contains the entire material circle. All candidate closed frames must therefore have reach at least \(r=.58\).

At the strong antipodes extend outward using their true meridional tangents, each through \(l=.35\). The linear comparison endpoints differ in their horizontal axis only. Their separation is \(2(\sin a+l\cos a)\), which is positive at \(a=2.38\). Thus
\[
 b_*\le 2(\sin a+l\cos a)+2e_X+2le_N+l^2/.58<1.123<1.16 .
\]
For example \(.6900<\sin(2.38)<.6902\) and \(-.7240<\cos(2.38)<-.7236\) follow from the alternating sine and cosine series through orders 13 and 14. Hence the intrinsic distance between the original strong antipodes is bounded above by \(2l+\pi r<2.523\). After the material quarter turn these very marks form the weak antipodes and their chord exceeds \(2a-2e_X>4.731\). Even multiplication by \(\sqrt{(1+10^{-6})/(1-10^{-6})}\) leaves the intrinsic upper bound below \(2.524\).

This excludes the full stated interval of pole values for a complete marked quarter turn through the natural sign change, with arbitrary \(h\), static lower body, genus and free attachment. In particular it excludes \(R=1,W=-.006,A=2.44,H=3.20,r=.63\), even though the disk by itself passes its ordinary two-sided balls and its two original antipodes pass the bare short-chord test. The argument uses a definite pair of original material marks. It leaves other pole values, non-quarter phases, and replacement of the disk before the stated material radius open.

## The 43 additional negative centres

A separate diagnostic integrated the **actual** meridians to their first zero for 43 further fixed pole values from \(-.015\) to \(-20\). At \(R=1\) let \(t_\pm\) denote the two signed meridian turning angles. The physical equations are
\[
 (t_+)'=\cosh(w/2),\quad (t_-)'=\sinh(w/2),\qquad
 (x_\pm,z_\pm)'=e^{w/2}(\cos t_\pm,-\sin t_\pm).
\]
Integration starts at the regular pole. The two rigid orientations of the interior balls were both considered before claiming a lower bound on \(r_*\). At each radius the two antipodal centres have separation \(2|x_\pm+\sigma r_*\sin t_\pm|\), with one common \(\sigma=\pm1\). This gives four linear radius lower bounds at each radius for each \(\sigma\). The smallest of the two orientation maxima gives a necessary rolling radius. The pole gives \(r_*\le2/(1+e^{-W})\). We then continued the actual tangent directions in the shorter-chord frame, retaining the local Cauchy values and the complete radial fields.

| \(W\) | Necessary radius lower reading | Pole upper reading | Other marked chord | Closed path upper reading, with 1 ppm allowance |
|---:|---:|---:|---:|---:|
| \(-.015\) | .596787 | .992500 | 4.787460 | 1.803833 |
| \(-1\) | .317580 | .537883 | 2.955711 | .599929 |
| \(-2\) | .121262 | .238406 | 1.170570 | .001123 |
| \(-3\) | .048773 | .094852 | .273582 | .001330 |
| \(-3.5\) | .058239 | .058624 | .498921 | .132837 |
| \(-4\) | .063120 | .035972 | .234458 | .113612 |
| \(-10\) | .027440 | .000091 | .003376 | .003373 |

Every one of these 43 inputs hit a positive margin in the radius or the path test. The maximum change in the cut location was \(5.21\,10^{-12}\) between the two ODE solves. Different radial and tangent-step selection grids changed the strongest reported margin by at most .003394. These are finite numerical diagnostics. Only the near-cylinder interval proved above is excluded analytically here.

Run **47631657010**, job **146025373618**. Source commit `e7f2712bdecc2b1d83e07c993da1370057653160`, blob `6140daf4f42df0ebc673f7a0a9dbfb69b6d1b104`. Parameter commit `deed87d5dbc71896818d0f2cabc03696aaaa1cb3`. All 86 independently integrated fields, their physical turns, positions, radial metrics, per-field SHA-256 and the two orientation tests are in artifact **15979149669**, 2,931,825 bytes, SHA-256 `fa18e1feb595e75903117cb9ce94bba8d8aa1d3ab0053fb6067d027dbafec70c`. The solve took 1.363 seconds. [Source](../scripts/r940_continue_two_true_smyth_meridians_to_the_initial_sign_change_and_test_the_intrinsic_shortcut_of_every_closed_completion.py) · [Parameters](../computations/r940-first-parabolic-circle-of-negative-pole-smyth-disks-and-two-sided-tangent-shortcuts-20261206.json)
