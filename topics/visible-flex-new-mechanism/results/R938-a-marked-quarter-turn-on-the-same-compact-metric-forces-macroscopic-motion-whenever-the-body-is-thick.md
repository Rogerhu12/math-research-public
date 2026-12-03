# A physical waist on the existing compact rotational metric makes the material-motion bound follow from thickness

Keep the material metric $dt^2+p(t)^2du^2$, period $2\pi$, and the complete meridian, polar radius, two transitions and two flat intervals of [the compact input](R938-a-small-round-polar-metric-with-a-physical-two-axis-bridge-of-common-length.md). Change only the physical planar waist curvature. Set
$
 R=8/25,\qquad k_H=25/8,\qquad k_L=4/25,\qquad \epsilon=1/25,\qquad
 \theta_L=\frac{k_L(1-R)\pi}{2(1-k_LR)}=\frac{34\pi}{593}.
$
In one quarter of arclength put $s_*=R(\pi/2-\theta_L)$, take curvature $k_H$ on $[0,s_*]$ and $k_L$ on $(s_*,\pi/2]$, extend evenly and with period $\pi$, and convolve with the normalized even $C^\infty$ bump supported in $[-\epsilon,\epsilon]$. Both constant intervals have open interiors after smoothing. Use the arclength parametrization beginning at the positive long-axis tip, with increasing tangent initially pointing along the positive short axis.

For any closed $C^2$ embedded physical realization containing an open band of this cylinder with these material labels, let $D$ be its own initial diameter. If its reach is at least $D/10$, the quarter-shifted material configuration satisfies
$
 \delta_{\rm mat}>0.961>0.3D .
$
The same conclusion uses only the two distances of the marked pair at the initial and terminal time, so it continues to hold for a separately constructed moving family with these endpoint distances and an untouched open high-curvature portion at the initial time.

## Four true material labels and a bound uniform under smoothing

Before convolution, each quarter has total turning $\pi/2$. Indeed the lengths of the high and low regions are $R(\pi/2-\theta_L)$ and $\theta_L/k_L$, whose sum is $\pi/2$ by the displayed definition. Each of the two axes is a reflection and the curve is centrally symmetric. The even periodic convolution preserves the quarter-turn integral. The smooth turning angle with zero constant at the long tip is the convolution of the unwrapped original angle (the even kernel has zero first moment). Strictly positive curvature and total turn $2\pi$ give a simple closed strictly convex curve, since the tangent directions cover their unit circle once and the support line in each normal direction is unique.

On the first quarter the tangent is $(-\sin\Theta,\cos\Theta)$. If $a_0,b_0$ are the unsmoothed semiaxes, direct integration of the two circular arcs gives
$
 a_0=R+(k_L^{-1}-R)\sin\theta_L,\qquad
 b_0=R+(k_L^{-1}-R)(1-\cos\theta_L).
$
The true smooth semiaxes $a,b$ are the corresponding integrals with the convolved angle. On the $\epsilon$-neighborhood of this quarter the unsmoothed angle is an affine function minus $(k_H-k_L)(u-s_*)_+$. There are no other kinks in this enlarged quarter. The convolution leaves the affine part unchanged. For any even probability distribution of mean zero supported in $[-\epsilon,\epsilon]$,
$
 \int_{\mathbb R}\left(\mathbb E[(x-V)_+]-x_+\right)\,dx=\tfrac12\mathbb E V^2 .
$
The integrand is nonnegative by convexity, supported in $[-\epsilon,\epsilon]$. To check the integral, integrate both terms on $[-C,C]$ with $C>\epsilon$, obtaining $\tfrac12\mathbb E[(C-V)^2]-\tfrac12C^2$. Thus the exact integral of the absolute angle change on this quarter is $(k_H-k_L)\mathbb E V^2/2$. Since both sine and cosine are 1-Lipschitz,
$
 a-b\ \ge a_0-b_0-(k_H-k_L)\epsilon^2 .
$
The rational estimates $0.1801<34\pi/593<0.1802$, $\sin x\ge x-x^3/6$, $\cos x\ge1-x^2/2$ yield
$
 a-b\ge\frac{593}{100}\left(.1801-\frac{.1802^2}{2}
                   -\frac{.1802^3}{6}\right)
        -\left(\frac{25}{8}-\frac4{25}\right)\frac1{625}>.961.
$
All labels remain on the actual protected cylinder. The two initial labels $0,\pi$ on one latitude are separated by $2a$; after the quarter shift their distance is $2b$. For every orthogonal map and translation, the discrepancy between these two distances is at most twice the largest material pointwise displacement. This proves $\delta_{\rm mat}\ge a-b$, including the full $O(3)$ quotient. The open high-curvature cylinder has principal curvatures $0$ and $1/R$. The normal focal-radius bound gives $\operatorname{reach}\le R$; hence thickness forces $D\le10R=3.2$, measured on this same embedded realization. Combining the two bounds proves the assertion.

## Which parts of the physical problem change

The intrinsic circumference and the fixed meridian $p$ are unchanged. The negative entrance still has its smooth positive waist curvature data, and the maximum increasing slope of $p$ before the first flat interval is $0.15<k_L=0.16$; this leaves the constant-state denominator $k_L^2-(p')^2$ positive throughout that entrance. The low circular arcs have length at least $2\theta_L/k_L-2\epsilon>2.17>\pi/2$. A protected open interval remains on each arc under every shift from zero to $\pi/2$. The outgoing spindle and its separately recovered positive and flat portions depend on the fixed $p$ and the single polar placement; they can be retained. Earlier lower shape traces for $k_L=0.30$ belong to the former physical waist and cannot serve as exact traces for this one.

The unknown is a full nonaxisymmetric closed embedding on that metric with the specified new waist and the required global reach. The normal-curvature inequality is an upper bound on reach, not a proof that such an embedding exists. A full material shift of a single sphere preserves its unmarked image. A construction for $\delta_E>0$ must additionally move genuine geometric features, for example on protected rigid subarcs with adequate clearance; the four-point estimate itself does not provide those features or any reach stability of the modified surface.

## Status of this particular physical waist

The conditional chord theorem above remains valid. The registered smooth negative shoulder for this intermediate waist fails the required curvature bound, as proved in [the complete constant-sector comparison and replacement waist](R938-the-constant-low-sector-selects-a-macro-waist-for-the-actual-compact-meridian.md). The actual replacement uses $R=.299$ and $b=.275$ on the same intrinsic meridian. No numerical run is proposed for the excluded $.16$ entrance.
