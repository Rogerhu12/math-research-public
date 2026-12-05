# Smoothing the maximum of polar section gauges keeps the actual wide polar openings and enforces the global initial size and motion budgets

**已证明。** The ring-23 waist, the $S=1.10$, $q=.83$ polar disks with $h=.69$ through $1$, and the pole heights $1.39$ through $1.27$ admit a continuous family of complete $C^2$ embedded spheres with strictly convex horizontal sections about a common vertical axis. The motion keeps both original hard material registrations on open neighborhoods. Its initial diameter is at most $3.00$, its material displacement exceeds $.9323$, and its unmarked displacement exceeds $.071$. This establishes geometry and displacement for a complete family at these poses. The curvature budget on its two free joins and a common material metric remain additional requirements.

## A smooth intersection in horizontal position coordinates

For a strictly convex horizontal section containing the origin, let $R(z,\beta)$ be its radial function in horizontal position bearing $\beta$. Its gauge on unit vectors is $g=1/R$, the support function of the polar section. It satisfies $g>0$, $g+g_{\beta\beta}>0$ when the original section has positive finite curvature. To see the sign directly, the planar curvature numerator of $R(\cos\beta,\sin\beta)$ is $R^2+2R_\beta^2-RR_{\beta\beta}=R^3(g+g_{\beta\beta})$.

Take a smooth even probability density on $[-\eta,\eta]$, $0<\eta<1$, flat enough at the two ends for two continuous derivatives. For $a,b\ge0$, $a+b>0$, set
$$
 M_\eta(a,b)=\int\max((1+t)a,(1-t)b)\,d\nu(t).
$$
This function is convex, nondecreasing in both variables, positively homogeneous of degree one and at least $\max(a,b)$. It agrees exactly with $a$ on $(1-\eta)a\ge(1+\eta)b$ and with $b$ under the interchanged condition. For explicit evaluation put $d=(b-a)/(b+a)$. Then $M_\eta=a+(a+b)\int(d-t)_+\,d\nu(t)$, giving a $C^2$ expression on the stated domain.

If $a,b$ are positive-curvature planar support gauges, $M_\eta(a,b)$ is again one. Indeed Euler's identity and the chain rule give
$$
 M_\eta+(M_\eta)_{\beta\beta}=
 (M_\eta)_a(a+a_{\beta\beta})+(M_\eta)_b(b+b_{\beta\beta})
 +\begin{pmatrix}a_\beta&b_\beta\end{pmatrix}D^2M_\eta
       \begin{pmatrix}a_\beta\\ b_\beta\end{pmatrix}>0 .
$$
The coefficients in the first two terms are nonnegative and at least one is positive. Thus taking the reciprocal radius after this operation preserves positive curvature of the entire physical section. It also preserves the exact full jets on any protected open set satisfying the strict ratio condition.

To impose an origin-ball budget $M$ use the second gauge $1/\sqrt{M^2-z^2}$, and to impose a weak half-width budget $W$ use
$$
 \sqrt{\cos^2\!\beta/L^2+\sin^2\!\beta/W^2}.
$$
The second function is the gauge of a strictly convex ellipse even when $L$ is large. Applying the smooth maximum twice therefore keeps all of the resulting section in the ball at height $z$ and inside $|y|\le W$. It only uses $|z|<M$ on the region of application. The pole neighborhoods are unchanged if the hard pieces satisfy the strict inequalities there.

## Complete moving bodies at the new two pole heights

At the initial time the complete two hard pieces have a strict origin-ball margin at $M=1.50$ and a strict half-width margin at $W=.740$. Compactness first gives a finite $L$ large enough that they are strictly inside the ellipse, and then gives a single positive $\eta$ so the two operations are identities on open neighborhoods of those pieces. This argument uses a margin in the physical dimensions, including the cap extension actually being preserved. The true polar estimate $|X|<1.4993$ supplies the origin-ball margin. [Translated hard pieces with their signed tubes](R939-the-translated-initial-spindle-and-the-lower-terminal-pole-meet-the-hard-size-width-material-motion-and-signed-tube-budgets.md)

For an explicit initial positive-sectional joining construction, use a constant lower joining height $.112$ above the material rim. The original waist height plus the ring-23 arc length bounds that entire rim by $.01+.096576<.107$. The certified retained shoulder reaches every angle at an inward-center height above $.211$ with $|N_z|<.309$, so its outer physical chart extends past $.211-.2997(.309)>.118$. Its longitude Jacobian at offset zero is positive by affinity between the two certified signed endpoints. The physical height derivative in the original radial coordinate is positive since the inward derivative exceeds $.99999988$ and the correction is bounded by $.2997(2000/601)$. The horizontal sectional tangent is nonzero and retains its orientation on decreasing the inward distance to zero. The resulting signed support is positive by the lower bound on the inward-center support. [Native shoulder and offset charts](R939-the-original-wide-shoulder-has-two-positive-center-height-and-longitude-charts-and-fits-a-smaller-initial-diameter-budget-on-every-retained-normal.md)

For the cap use the constant height $z_R=H-Sh(1-\cos(q/h+.030))$. It is below the true material disk and below the protected center-cut extension, whose heights are at least $H-Sh(1-\cos(q/h+.012))$. The complete horizontal cap section at $z_R$ is smooth and strictly convex. In the spindle formula the auxiliary sphere latitude angle there is $q/h+.030<1.24<\pi/2$. The section is the boundary of
$$
 \sin^2(E^{-1}(x/S;h^2))+(y/(Sh))^2\le \sin^2(q/h+.030)
$$
on its central branch, where $E(v;h^2)=\int_0^v\sqrt{1-h^2\sin^2t}\,dt$. Equivalently it is a transverse horizontal slice of the strictly convex spindle portion with meridian $x=SE(v;h^2)$ and radius $Sh\cos v$ about the horizontal axis. This radius as a function of $x$ has strictly negative second derivative for $|v|<\pi/2$. The same statements hold on a uniform neighborhood of $z_R$ and at all intermediate parameters. The unmodified material disk and its protected extension remain in the original spindle there.

Extend each endpoint section into the free height interval by a smooth stopped-height map. This map is the identity on its own open donor collar, then becomes constant inside the domain of that donor. Mix the two complete support functions using a smooth weight of physical height alone, constant at zero and one on the respective collars. At fixed height this is a Minkowski combination, so its support and its horizontal radius are strictly positive. With the lower waist, upper polar cap and their reflections this supplies a complete embedded sphere. Dependence on time is continuous in $C^2$. Material embeddings of the two hard collars extend across each complementary annulus. For example identify their level circles with an oriented circle, continue each given boundary collar map to a product collar using its transverse coordinate, and interpolate the two degree-one angular lifts at constant transverse coordinate. Their angular derivatives stay positive; the transverse collar coordinates can be extended by monotone maps across the middle. Equivalently the smooth isotopy extension theorem on an annulus extends these prescribed moving collar identifications. The true labels on the hard pieces are thereby retained.

Apply the two gauge operations with the chosen margins at time zero. For all sufficiently early times the same two strict hard inequalities persist by compactness. Multiply both target gauges by a smooth common time cutoff equal to one initially and decreasing to zero within that open time interval. The target terms only decrease, and the hard neighborhoods stay unchanged there; subsequently $M_\eta(a,0)=a$. The construction preserves the genuine change of the polar disks and the marked waist in the same family. Initially the entire actual body lies in the ball and slab. At the terminal time the two spherical rim circles of radius $1.10\sin(.83)$ bound a convex hull containing the centered ball of that radius. It follows that $\delta_E\ge1.10\sin(.83)-.740>.071$, and the two original waist marks give $\delta_{\rm mat}>.9323>.3D_0$. [Material and image displacement bounds](R939-two-fixed-poles-and-a-spindle-opening-from-a-narrow-section-to-a-spherical-disk-pay-a-registration-independent-image-displacement.md)

Individual hard shape and hard-cap isometry continue to hold. Achieving a uniform free-region principal curvature limit $1/.30$ would certify the complete normal radius by the common-axis theorem. Matching the full material tensors at every time is a separate condition on those same surfaces. [Common-axis focal reach](R939-convex-horizontal-sections-turn-the-inward-principal-curvature-bound-into-global-rolling-balls-and-give-focal-reach-on-a-common-axis.md)
