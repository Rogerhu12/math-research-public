# The flat polar part of the frozen metric and an exact nonplanar replacement

**Structural statements proved under the stated hypotheses. The official return below has now certified the original finite polar curvature and the complete meridian curvature enclosure; no whole closed completion is asserted.**

Let $T$ be the full upper meridian parameter of the single-patch sphere and let $\sigma=1.032563069536256$ be its stored positive polar factor. At $s\ge .94T$ the published reference has the exact form
$$
g=\sigma\left[ ds^2+(T-s)^2d\theta^2\right].
$$
Indeed the compact radial basis in `Space.reference` vanishes there, and the scalar transition equals one. Coordinates $x=\sqrt\sigma(T-s)\cos\theta$, $y=\sqrt\sigma(T-s)\sin\theta$ exhibit an ordinary Euclidean disk including its center. The same chart with reflected height is used at the other pole. [Frozen material reference](../scripts/r938_release_the_material_latitudes_and_radius_against_one_frozen_metric_on_the_single_patch_sphere.py)

## The old germ

Write $t$ for the original poleward material coordinate; the final clocks agree with $s=t$ near the pole. Let $G_0$ be the constant polar value of the regularized Green field and put $H=\sqrt{2w(T)}$. The stored angular map tends to the identity at the pole. Its first radial correction vanishes. The physical height is $\sqrt{2w}\tanh\eta$, with $\eta=-\log((T-t)/T)-G_0+O((T-t)^2)$ and $w_t(T)=0$. At $d=T-t$, in the physical horizontal unit direction $(\cos\theta,\sin\theta)$, the horizontal tangent speed in $d$ is $\sqrt\alpha=2H\exp(G_0)/T$. The physical height expands as
$$
 H+\frac{w_{tt}(T,\theta)-\alpha}{2H}d^2+o(d^2).
$$
The scalar construction retains only constant and real quadratic angular terms at this order after the two mirror projections. Thus the principal curvatures with the sign positive on the outer convex sphere are
$$
k_x=\frac{1-w_{tt}(T,0)/\alpha}{H},\qquad
k_y=\frac{1-w_{tt}(T,\pi/2)/\alpha}{H}.
$$
The fifteenth physical return reported the sorted pair $0.2178022375066904,2.0171640190540083$, whose product is $0.4393428367679513$. These decimal values are numerical. For an exact finite-coefficient check, binarize no new geometric sample. For each stored coefficient of the terminal scalar Bernstein cell of width $h$, the second derivative at its right boundary is $20(C_5-2C_4+C_3)/h^2$. The retained scalar Fourier transform stores the positive non-Nyquist coefficients already doubled, and its evaluator takes the real part of the resulting one-sided series. Mirror projection removes the odd and sine terms. The two real traces use the sum and difference of modes zero and two. The positivity check reads the dyadic $H^2$, both endpoint derivatives, the common dyadic $G_0$, and $T$. For $x=2G_0$ with $|x|\le8$, the Taylor polynomial through degree 95 bounds $\exp x$ from below, with upper correction $3^8 |x|^{96}/96!$. Substitution bounds each curvature and detects the stronger physical axis even under Cartesian sign convention reversal. The first twenty runs supply the geometric input, and the new receiver program includes this bounded rational arithmetic before its independent new shape work. The official [twenty-first return](../notes/the-twenty-first-sphere-replaces-both-polar-disks-and-fits-the-full-cartesian-latitude-fields.md), run 47190432185, passed those rational checks on the authenticated bytes: the two curvatures exceed .21 and 2, so their product exceeds .42. The same run encloses the complete frozen reference by $|K|<6.022755$; neither its sampled Gaussian gate nor its sampled signed-waist gate excludes it. [Returned pole](../notes/R938-one-transported-waist-patch-on-the-fourteenth-physical-radius-sphere.md) · [Scalar polar atom](../scripts/r938_measure_the_global_Green_uniformization_of_four_frozen_plateau_radius_metrics.py) · [Physical reconstruction](../scripts/r938_keep_only_a_transported_true_waist_patch_on_the_frozen_complete_Green_sphere.py)

An open surface germ with $k_x k_y>0$ anywhere cannot pull back the flat metric under a material diffeomorphism. In particular this applies to a germ of a smooth graph with these two nonzero curvatures at the center. One may use the intrinsic Gaussian curvature of the induced metric, or the classical local rigidity of the Gaussian curvature of a $C^2$ isometric immersion of a Euclidean domain. In this particular construction the finite scalar and angular interpolants are smooth on a punctured first radial cell, and their true Cartesian two-jet extends to the center. Thus one can first take a regular point arbitrarily near the center where the curvature remains positive, entirely inside the common smooth punctured target chart. If both the physical germ and its material labels stay fixed up to one rigid motion, its Gram error there is a fixed continuous function which is not identically zero. Its supremum on a compact subdisk containing a point of nonzero error is strictly positive. Sampling on dense refinements cannot send that supremum to zero. The argument does not give the size of the supremum; the finite program also records the actual worst untouched polar station. For a general sequence of different labels one additionally needs registration/compactness to claim a uniform lower bound. These observations apply only to the protected positive germ and to the frozen flat polar target.

## An entire, exact physical replacement on the same metric

Take $e_f,e_c$ to be the orthogonal horizontal coordinate directions, with $e_c$ the direction of the larger old polar curvature. Write the above flat Cartesian coordinates as $a e_f+b e_c$. At the upper pole let $H_0$ be the actual archived physical height (the program reads the last component of the frozen material state). It was displayed as $1.26$ and the new program requires $1.25<H_0<1.27$. Use
$$
 X_c(a,b)=a e_f+\frac{\sin(kb)}{k}e_c+
 \left(H_0-\frac{1-\cos(kb)}{k}\right)e_z,\qquad k=2.
$$
Both coordinate derivatives have unit length and are orthogonal, including at the center. The induced metric is exactly $da^2+db^2$, in the same labels and with the specified $\sigma$. Relative to the upward unit normal $N=\sin(kb)e_c+\cos(kb)e_z$ the outward-convex curvatures are $0,k$. Taking $k=2$ retains the dominant old bending to within its observed difference of about $.0172$. Horizontal half-turn and both vertical mirrors preserve the image. Rotating the material angle fixes the origin and is an intrinsic isometry of this cap.

Let $r_p=.06T\sqrt\sigma$. The entire disk has $|a|,|b|\le r_p$. For $r_p<1/4$, the offset $X_c+\delta N$ has horizontal coordinate $a$ in the flat direction, while the other two coordinates relative to the cylinder axis are $(k^{-1}+\delta)(\sin kb,\cos kb)$. They determine $b$ and $\delta$ uniquely for all $|\delta|<1/k$. The outward support and radial bound satisfy
$$
 X_c\cdot N=H_0\cos(kb)+\frac{1-\cos(kb)}k\ge H_0\cos(kr_p),\qquad
 |X_c|^2=H_0^2+a^2+2(k^{-2}-H_0/k)(1-\cos(kb))\le H_0^2+r_p^2 .
$$
This proves injectivity of the material normals of this complete disk. An estimate on the whole closed surface still has to include the free annuli and cross-piece pairs.

To define one full position, choose a lower join $s_0<.94T$ above the true marked waist sweep and put $s_1=.94T$. Let $q=10v^3-15v^4+6v^5$ for $v=(s-s_0)/(s_1-s_0)\in[0,1]$, extended by zero and one at the two ends. Set $X=(1-q)X_{\rm old}+q X_c$. Both derivatives of $q$ vanish at the ends. Consequently the complete material position and all five first/second derivatives agree with the old body at $s_0$ and with the new disk at $s_1$. A free two-dimensional Cartesian correction can be added provided it is $C^2$, it leaves the swept patch fixed, and its full two-jet vanishes at $s_1$. Reflection defines the lower join. Throughout the two full polar disks the Gram equals the original target at every material angle. The transition's immersion, curvature, global thickness, and metric errors require independent evaluation; blending preserves matching traces but does not bound those quantities. [Complete Cartesian join and finite guards](../scripts/r938_fit_full_nonrigid_physical_latitudes_to_the_same_fixed_sphere_metric.py)

## Screening the same complete reference before fitting a new bridge

Let $A(s)=g_{ss}$ and $p(s)=\sqrt{g_{\theta\theta}}$. In meridional arclength $d\ell=\sqrt{A}\,ds$, the curvature of $d\ell^2+p^2d\theta^2$ is $K=-p_{\ell\ell}/p$. In particular
$$
K=-\frac{p_{ss}}{Ap}+\frac{A_s p_s}{2A^2p}.
$$
For an exact material isometry, the Gauss equation imposes $K=\kappa_1\kappa_2$. Reach at least $0.1D$ bounds each absolute principal curvature by $10/D$. Both prescribed new poles are exactly at heights $\pm H_0$ on the same vertical axis, so $D\ge2H_0$ for this initial sphere and $B=5/H_0$ is a conservative upper bound on each absolute principal curvature. Hence even one concrete material point with $K>B^2$ or $K<-B^2$ excludes this reference for every exact completion with those two positions and that reach. This exclusion does not require an upper bound on the diameter, an estimate of the actual maximum chord, or any assumed optimum rigid pose.

There is a second check if the full initial material waist remains the fixed planar closed convex curve with the vertical reflection symmetry used here. At $\ell=0$ the warp radius is one. Exact equality with the reference makes the waist parameter unit-speed; its surface normal in the equatorial plane is, up to one sign, the closed curve's planar normal. Its signed total curvature is then $\pm2\pi$. The angular mean of the azimuthal normal curvature is $\pm1$. With $J=p\langle\mathrm{II}(e_\theta,e_\theta)\rangle$ the mean Codazzi equation gives $J'=p'\langle\mathrm{II}(e_\ell,e_\ell)\rangle$ in arclength, so $|J|\le 1+B\int_0^\ell |p'|\,d\ell$. At a full latitude with $K>0$ the principal curvatures, and hence the directional azimuthal curvature, share a single sign around the circle. Their magnitudes are at least $K/B$. Thus the further necessary condition is $pK\le B(1+B\operatorname{Var}_{[0,\ell]}p)$. The total variation can equally be integrated in the stored increasing parameter $s$. For a different construction keeping only a small waist sector, this signed initial mean requires a separate argument. [Mean Codazzi gate for an entire waist](R938-the-mean-latitude-shape-excludes-the-short-broad-pulse-before-any-spatial-fit.md)

For the stored chart put $p=h\exp(Z/2)$, $A=\exp(P)$ with $h=1+w(T-s-1)$ and $w=x^3(10-15x+6x^2)$ on its active interval. Its two cubic B-splines add to $P=w\log\sigma$ and $Z=w\log\sigma$. Differentiation gives
$$
 K=-e^{-P}\left[\frac{h''}{h}+\left(Z'-\tfrac12 P'\right)\frac{h'}h
              +\tfrac12 Z''+\tfrac14 Z'(Z'-P')\right].
$$
The program evaluates each active spline span in 64 physical subintervals, with interval de Boor evaluation of the original real dyadic coefficients and their first two derivatives. It bounds $\int |p_s|\,ds$ upwards by the sum of the subinterval widths times the derivative magnitude enclosures. At exact rational interior locations it checks the two strict inequalities above. Both outward endpoints include at least one additional decimal ulp after correctly rounded arithmetic. The constant and flat terminal pieces have zero curvature outside the active spans. A strict witness ends the calculation before any physical LP. When no witness is found, the all-angle nonlinear position problems remain. No finite one-point curvature violation, by itself, gives a specific $C^0$ metric error tolerance on an unrelated approximate immersion.
