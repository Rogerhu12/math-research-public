# Two unmarked intrinsic separations on the actual thick bridge spheres

The two endpoints of the [elliptic-section sphere](R940-a-moving-thick-elliptic-tube-sphere-has-an-explicit-optimal-common-metric-even-with-nonplanar-material-latitudes.md) cannot both approximate a common metric with relative squared-metric error .0034, even after independent arbitrary registrations. For a different physical family, the [travelling torsion sphere](R940-one-thick-moving-sphere-keeps-both-pointwise-principal-curvatures-and-all-small-pointed-intrinsic-and-embedded-ball-laws.md), an intrinsic length on a distinguished curve determines the time uniquely. Its two principal values at each original label and all its small pointed-ball laws stay fixed. The two conclusions concern the respective specified physical families.

## A .29 ball in the initial elliptic elbow exceeds every terminal ball allowed by 3,400 ppm

Let \(\sigma=.9975,\ r=.276,\ k=1/.553,\ d=.103,\ a=rk,\ J_c=1-a\). In the terminal side the norm of the axial curvature is bounded by
\[
 k_1=\frac{k-d/r}{1-drk}.
\]
Indeed on the old bend \(W\ge\kappa_0/k\); on either side a negative turning rate has absolute value at most \((d/r)/(1-drk)\). The new middle has curvature at most \(.1285(1+.002)/.352\). The cap has nonnegative Gauss curvature under its transverse linear contraction. Using the ellipse's maximum curvature \(1/(\sigma^2r)\), the full terminal sphere satisfies \(K\ge-k_*=-k_1/[\sigma^2r(1-rk_1)]>-9.458585\).

In the initial surface center a material ball at \(q_c=.43,\vartheta=0\) on one elbow. For length \(s\le h=.29\), all paths from this point satisfy \(|q-q_c|\le s/J_c,\ |\vartheta|\le s/(\sigma r)\). The first bound keeps them within the right half before its cap; the second keeps them in \(|\vartheta|<\pi/2\). Throughout that region, including the straight parts, \(K\le0\). In the constant bend \(e\le q\le b-e\), \(e=.001\), its value is
\[
 -K=\frac{\sigma^2 k\cos\vartheta}
 {r(\sin^2\vartheta+\sigma^2\cos^2\vartheta)^2(1-a\cos\vartheta)}
 \ \ge\ \frac{\sigma^2 k\cos\vartheta}{r(1-a\cos\vartheta)} .
\]

For a unit geodesic making angle \(\varphi\) with the axial direction at the center, put \(\gamma=|\cos\varphi|\). Its axial Killing momentum in the constant part is \(J_c\cos\varphi\). Consequently the constant part persists at least while \(s\gamma\le J_c(q_c-e)\): up to first exit the axial speed is at most \(\gamma/J_c\), and the other end of the constant part is farther. For a quadrant of initial directions use \(\gamma_{\min},\gamma_{\max}\) over each angular sector. Start with \(U(s)=s/(\sigma r)\). On these certified constant portions the bound for \(|\vartheta|\) improves to
\[
 \frac1{\sigma r}\int_0^s
 \sqrt{1-\gamma_{\min}^2
   \bigl[J_c/(1-a\cos U(v))\bigr]^2}\,dv .
\]
The certificate uses five passes of right-endpoint upper sums. On cells beyond the constant portion it uses only the bound \(K\le0\). All four quadrants have the stated estimates irrespective of the actual exit side. The verified reach implies injectivity radius at least \(\pi R>.84\): sectional curvature bounds exclude an earlier conjugate time and a shortest closed-geodesic loop of length below \(2\pi R\) contradicts the space-curve total-curvature bound in the usual injectivity-radius alternative.

With initial radial Jacobi data \(j=0,j'=1\), a sector lower bound \(-K\ge k_i\ge0\) on a radial step \(\Delta\) propagates lower bounds for \(j,j'\) and their area integral. The code uses the positive Taylor lower bounds for \(\cosh(\sqrt{k_i}\Delta),\sinh(\sqrt{k_i}\Delta)/\sqrt{k_i}\), and \((\cosh(\sqrt{k_i}\Delta)-1)/k_i\) with their continuous zero-curvature values. On 512 radial cells and 64 directional sectors per quadrant it gives
\[
 \operatorname{Area}B_0(.29)/\pi>.09111869734 .
\]
The estimates are valid for the actual geodesics until this radius. The body near the initial calculation is sufficiently smooth for the Jacobi equation also across the eased joints; equivalently the piecewise comparisons concatenate there.

Suppose the two endpoint metrics under some registrations are within \(1\pm\epsilon\) of one metric. The implied bijection of the physical surfaces is \(L\)-bi-Lipschitz with \(L^2=(1+\epsilon)/(1-\epsilon)\). Its image of the selected ball lies in a terminal ball of radius \(Lh\), and loses at most \(L^2\) in area. At \(\epsilon=.0034\), the terminal curvature comparison gives the following upper bound on the initial ball's area divided by \(\pi\):
\[
  L^2\,\frac{2}{k_*}\,[\cosh(\sqrt{k_*}\,Lh)-1]
      < .09109546081 .
\]
The strict gap exceeds .00002323653. This argument permits arbitrary placements of the images of all material points.

## An intrinsic clock for the sphere with travelling twist

For this sphere the global minimum of the Gauss curvature occurs on exactly two closed arcs, one in each elbow on its entire constant-curvature part \(e\le q\le b-e,\ \vartheta=0\), now with \(b=.553(1.515)+.001\). The middle curvature is smaller, the cap is convex and the leg is flat. Indeed throughout the circular tube \(K=-\kappa\cos\vartheta/[r(1-r\kappa\cos\vartheta)]\). An intrinsic isometry must send this two-component set to itself. Each arc has an intrinsically distinguished **distal endpoint**. It is at distance at most .001 from the interior of \(\{K=0\}\) because it reaches the straight leg through the last easing along \(\vartheta=0\). The proximal endpoint is at least \(J_c(b-e)>.41965499\) from every such open flat piece: before either straight leg the only zero-curvature labels have empty interior, and variation of signed axial coordinate costs at least \(J_c\) per unit length. There is one distal endpoint on each component, and both components give the same subsequent measurement.

On the interior of a minimum arc, \(K_\vartheta=K_q=0\) and \(K_{\vartheta\vartheta}=k/(rJ_c^2)\). The exact metric
\[
  J^2dq^2+r^2(d\vartheta+\tau_t(q)dq)^2
\]
therefore gives
\[
 \Delta K=\frac{k}{rJ_c^2}\left(r^{-2}+\frac{\tau_t(q)^2}{J_c^2}\right) .
\]
This is intrinsically defined on the regular plateau. The positive surplus over its twist-free value picks out precisely the one open interval of nonzero torsion. The length **along the minimum arc**, from its distal endpoint to the closure of that interval, equals
\[
 D(t)=J_c[b-e-c_2(t)-.028],\quad
 c_2(t)=(b-.013-.028)(1-t)+.013t .
\]
On the intervening arc \(\tau_t=0\), so its length element is exactly \(J_c\,dq\). In particular \(D(0)\in(.00601084,.00601086)\), \(D(1)\in(.39911792,.39911794)\), and \(D(t)\) is strictly affine increasing. These properties survive every re-registration and every Euclidean change of pose. Any two distinct times thus have nonisometric intrinsic metrics. Compactness of uniformly bi-Lipschitz maps and their inverses also gives a positive error floor for any fixed distinct pair: registrations with errors tending to zero would converge to an isometry. This last argument gives no numerical size for the floor on the torsion sphere.

[Directed old-ball and terminal-ball comparison](../scripts/r940_compare_the_actual_elliptic_inner_bend_ball_with_every_ball_of_the_terminal_sphere.js) · [Both physical inputs and the numerical intervals](../computations/20261212-intrinsic-ball-gap-and-oriented-curvature-minimum-clock-of-two-closed-physical-spheres.json).
