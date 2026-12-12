# One initial area form through a complete thick motion of the third pair of mirrored spheres

> **Corrected certificate.** The [order-19 primitive and affected-panel retest](./R940-correct-half-turn-enclosures-for-the-end-disks-and-the-full-thick-paths.md) completes the interval proof below. Use its angular constants and retested panels in place of the original even-order half-turn step.

**Proved.** A $C^2$-continuous family of $C^2$ embeddings of one closed sphere has
$$
 D_0<2.989,\qquad \operatorname{reach}(F_t)\ge .29897\quad (0\le t\le 1),\qquad
 \delta_{\rm mat}(0,1)>.89992111275,\quad \delta_{\rm E}(0,1)>0.
$$
Here the material inequality allows either alignment sign. The induced area form **at every material point** is the initial one at every time. The full tensor agrees with the initial tensor on the entire waist and both poles, and the change of angular connection has zero mean on every latitude in area angle. Another version of the motion keeps both previously verified 3.25 ppm marked ends exactly and interpolates their two area forms pointwise. No full-interior tensor estimate at that tolerance is asserted.

## Physical scaling with a uniform margin

Use the [third pair](./R940-a-third-pair-of-thick-marked-spheres-has-a-complete-common-tensor-within-three-and-a-quarter-ppm.md), specifically the second saved field of run 48840998067. Denote the upper maps in **body longitude** by $Y_0(v,\theta),Y_1(v,\theta)$, before the last label shift. Put
$$
 Z_t=(1-t)Y_0+tY_1,\qquad Y_t^*=\operatorname{diag}(k,k,\lambda)Z_t.
$$
Mirror across height zero. Call the total areas of the ends $A_i$ and their linear interpolation $A_*$. We will use either $A_*$ or the constant $A_0$ as prescribed total area.

At the waist the two unscaled angular velocities have length $C=1.0477$. Their angle difference has absolute value bounded by the sum of the absolute differences of the arclength coefficients divided by the corresponding frequencies. This sum is less than $.023726$. The horizontal scale is $2\pi C$ divided by the length of the waist of $Z_t$. Writing $q=t(1-t)$, the squared length ratio for each interpolated velocity before scaling is $1-2q(1-\cos(\Delta))$. Thus
$$
 1\le k\le(1-.023726^2/4)^{-1/2}<1.000071.
$$
Both endpoints have $k=1$.

For the area proof take $U_i=Y_{i,v}/L$ and $V_i=Y_{i,\theta}/C$, with the additional division of $V_i$ by $1-v$ **only on the last radial span**. All integrals below use $LC\,dv\,d\theta$ multiplied by $1-v$ on that last span alone, times four for the half-turn on the upper disk. Put
$$
 T_i=V_i\times U_i,\quad W=T_1-T_0,\quad D=(V_1-V_0)\times(U_1-U_0),\quad
 S=T_0+tW-qD,\quad J=(1-t)|T_0|+t|T_1|.
$$
Then $S$ is the corresponding unscaled cross product for $Z_t$. The following expression has no division by $q$:
$$
 f=\frac{|W|^2-(|T_1|-|T_0|)^2+2(T_0+tW)\cdot D-q|D|^2}{J+|S|}.
$$
Indeed $J-|S|=qf$ by the difference of squares. With $S_h$ the horizontal part, set
$$
 F=\int f,\qquad B=\int |S_h|^2/|S|,\qquad A=\int |S|.
$$
Thus $A_*-A=q F$. The scaled area is
$$
 \mathcal A(k,\lambda)=\int k\sqrt{\lambda^2 |S_h|^2+k^2 S_z^2}.
$$
It is strictly increasing in $\lambda>0$ since $B>0$. At $\lambda=1.018$, use $k\ge1$ and the tangent lower bound to the convex norm as a function of $\lambda$ at one. At $\lambda=.992$ use the tangent upper bound to the square root at $k^2|S|^2$. These give
$$
 \mathcal A(k,1.018)\ge A+.018 B,\qquad
 \mathcal A(k,.992)\le k^2 A-(k^2-.992^2)B/2 .
$$

Use [the area verifier](https://github.com/Rogerhu12/math-research-public/blob/7252a7ab1a65f8ec0504558f6ee9f50e4afaf022/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/7252a7ab1a65f8ec0504558f6ee9f50e4afaf022/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48868647123. The report area-1024.json has SHA-256 2892c0350979f30ea7e529461cabf8b57c58859616e96e5d8cb1a521728f1bcf, archive 16566242091 SHA-256 70de7f1e45d00f661a7e88580309560c41e0cefde4115b873300325f2f370d80. It uses the [disk Taylor and Bernstein enclosure](./R940-two-actual-arclength-end-spheres-have-a-complete-tube-and-a-common-full-tensor-below-135-ppm.md#whole-domain-verifier) on 1,024 angular panels with order-13 remainder, all 35 radial intervals and four radial bisections. The derivative differences are taken before the interval hull. On each of the resulting 573,440 spatial boxes, enclose the integrands on four equal closed time slabs, allowing $0\le q\le1/4$ throughout. Accumulate each slab separately with the exact weights above. The integral ranges, rounded outward, are
$$
 .50332<F<.91794,\quad 13.67125<B<18.86432,\quad
 24.02272<A<26.25585,\quad 25.03694<A_0<25.47951 .
$$
In particular the upper trial exceeds $A_*$ by more than $.01659$ and the lower trial is below it by more than $.05340$ (even using the displayed rounded bounds). In dimension two the endpoint spectral comparison to their single mean form implies that each area density divided by the density of the mean form lies between $1-\epsilon$ and $1+\epsilon$, $\epsilon=3.25\cdot10^{-6}$. Hence
$$
 |A_1-A_0|\le 2\epsilon A_0/(1-\epsilon)<.00019 .
$$
The strict bracket holds for both targets at every time. The positive solution $\lambda$ in $(.992,1.018)$ is unique and varies smoothly with time. It starts at one. For the interpolated target it also ends at one.

The earlier [trial with a different measure](https://github.com/Rogerhu12/math-research-public/blob/f6fe137a98189e098dc88dd5ac10377879f124ed/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f6fe137a98189e098dc88dd5ac10377879f124ed/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48866574910 used a factor $1-v$ even on spans where $V_i$ was not divided by it. Its three outputs (area-384.json SHA-256 4c15c0f56d3aa7c91c3449753ea594175b511facddc216f3665d3f4ed6c4f2a5, area-1088.json SHA-256 117ecc0e361555670268b0d195db2ecf64e28e59342f9227ceb1cf491c2f5575, area-2304.json SHA-256 e3f26af1b0b04b5714fe2cba317f9eb22c284642b303ef363dd40e6bfa854504, archive 16565712144 SHA-256 8aaceb023543af27d194c9cc78ae2b3b8e0c6650d720c1f4d7d330be2b0a1386) are discarded. Only the corrected whole physical area enters the bracket.

## A whole unscaled tube including the two angular windows

The affine interpolation has vertical upper derivative $L e_z$ at the mirrored seam, zero height there, and horizontal second radial derivative. At each pole the leading horizontal term is $L(1-v)(\cos\theta,\sin\theta)$, and the leading nonconstant height term is quadratic in the polar Cartesian coordinates. The seam and pole charts are therefore regular $C^2$ uniformly in time. The two positive pole heights used before reflection exceed .3045 and hence so does their interpolation.

For the remaining points use the [affine time enclosure](./R940-the-seven-and-a-half-ppm-end-spheres-are-connected-by-a-full-tube-with-the-waist-and-both-polar-metrics-fixed.md) with this third pair. All fields, including the pole-divided derivatives before forming products, are affine in time. Thus the interval hull of the two endpoint ranges at the ends of each subinterval contains the whole time slab. Each radial split uses de Casteljau and each time split averages corresponding polynomial controls. The tests enclose regularity, the strictly positive divided vertical derivative, the horizontal cylinder inequality and the positive definiteness of both signed focal matrices. The upper height axis and mirror satisfy the hypotheses of the [cylindrical tube criterion](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md).

First use [the 4,096-panel computation](https://github.com/Rogerhu12/math-research-public/blob/b0dd8a4488fb7b2f6ba84eda5f392cf095ac8d7c/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b0dd8a4488fb7b2f6ba84eda5f392cf095ac8d7c/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48866273929, tube-4096.json SHA-256 d1fd94b83bdee9a1b12a496ca193f37b303e0620a2133ae332d0a5ddd6d16067, archive 16572070900 SHA-256 5c98c4ff7a9f40625efa5e8d2525d55929ecd3a07ae5dba5c567f99d1a5346e7. Number the angular panels $0,\dots,4095$ in order over $[0,\pi]$. This run reached the last panel. It accepted 11,579,151 leaves at radius .3045, leaving 1,576 unresolved focal tests at depth 17. The cumulative unresolved counts at panels 255, 511, 3583, 3839 and 4095 inclusive are respectively 0, 1169, 1169, 1576 and 1576. Thus it proves the required bounds outside panel indices
$$
 [256,512)\ \cup\ [3584,3840).
$$
These integer ranges describe unions of **closed** angular panels.

Next use [the refined window computation](https://github.com/Rogerhu12/math-research-public/blob/c7f158a9a9f7a10d5e98cea1342ad42f55b767b0/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c7f158a9a9f7a10d5e98cea1342ad42f55b767b0/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48880237100, tube-8192.json SHA-256 d5c0f378d46bb8819dcba9088b94c8e85d72b50f39db2045c48f69dc5f2150de, archive 16570519063 SHA-256 8032a0afb98f88f640edc4d0cd361b67cb8ed9251a666a4ac077168c74828ee6. On a uniform 8,192-panel angular grid it verifies every panel in $[512,1024)$ and $[7168,7680)$, covering these two windows exactly. All radii and all times are included afresh on these panels. At radius .30436 the 1,024 panels give 2,924,391 accepted leaves, maximal depth 16, with no unresolved test. On the complement the earlier .3045 applies. Consequently the unscaled family is embedded with reach at least .30436 throughout.

## Consequences of the scaling and registration

If an embedded surface $X$ has reach at least $r$, then every chord $y-x$ has distance to $T_x X$ at most $|y-x|^2/(2r)$. In fact the open normal balls of radius less than $r$ at $x$ miss $X$ and one may take a limit. Conversely this bound prevents two nearest points at distance less than $r$ by expanding their equal squared distances, using normality at a nearest point. Under an invertible linear map with minimum and maximum singular values $m,M$ the numerator measuring distance to the tangent space grows by at most $M$, and squared chord length shrinks by at most the factor $m^2$ in the sense $|A(y-x)|^2\ge m^2|y-x|^2$. Hence reach is at least $r m^2/M$. For the present diagonal transform split into $\lambda\le k$ and $\lambda\ge k$. The lower bound in either case is at least
$$
 .30436\min\{.992^2/1.000071,1/1.018\}>.29897>.1D_0 .
$$
Here $D_0<2.989$ is the already enclosed initial diameter.

Take the constant total area first. Use [cumulative area and angular transport](./R940-cumulative-area-and-mean-angular-connection-give-two-scalar-equations-for-a-mirrored-disk.md) from the initial upper disk to $Y_t^*$, using the actual area speeds. At the waist the new speed is $C s(\theta)$ with $s>0$ and mean one. The normalized angular primitive there is the arclength angle $\int_0^\theta s(u)\,du$, so the proof for a constant boundary speed applies verbatim in this angle. In detail, the physical upper radial velocity is $\lambda L e_z$, the cross term vanishes and the first radial derivatives of the area densities vanish by the seam jets. The radial change has first derivative $1/\lambda$ and second derivative zero there. Both normalized angular primitives have zero radial derivative, and the mean-connection phase equation gives $c'(0)=0$. Choose $c(0)=\pi t/2$. Thus the full seam form is unchanged, the area pullback is exactly the initial area form at every point, and the difference of angular connections has zero mean in every normalized area angle. The pole has horizontal leading coefficient $kL$, a quadratic vertical jet and no horizontal quadratic term. The radial change has limiting scale $1/k$ and the phase differs from the polar phase by $O((1-v)^2)$. The polar metric and $C^2$ regularity follow as in the cited calculation. The expansions have uniform smooth coefficients near each end and the interior spatial splines are $C^4$. Reflection and these estimates give a continuous $C^2$ path on one double.

For the interpolated total area use the material density
$$
 a_*(v,\phi)=(1-t)a_0(v,\phi)+t a_1(v,\phi+\pi/2)
$$
of the two original ends in their correct markings. Use the same cumulative formulas with this source density, and take $c(v)=t u_1(v,\pi/2)$ for the normalized **body** area angle of the unscaled terminal disk. The source has waist density $LC$ with zero first radial derivative and polar expansion $L^2(1-v)+O((1-v)^3)$. The phase has the required zero waist derivative and quadratic approach at the pole. The same regularity and boundary conclusions apply. At time one the radial change is the identity and the angular equation is exactly the identity of primitives for $\theta=\phi+\pi/2$. Thus this version reaches both original physical **and marked** disks exactly. Relative to the density of their common mean form the density of the pullback remains within $3.25\cdot10^{-6}$ for every time by the two endpoint bounds and convexity.

Both choices start with the same initial map, have the same terminal waist shift and preserve both terminal horizontal half-chords, since $k=1$ there. The marked lower bound $.89992111275$ follows for either sign. In the constant-area version the vertical scale at one can differ from one. A positive vertical scaling preserves the strict saddle sign (the normal component of every acceleration is multiplied by a common positive factor after transporting the normal by the inverse transpose and normalizing). It preserves the horizontal section, the mirror and the inversion center. Thus [recovery of the saddle waist](./R940-the-saddle-sign-recovers-the-moving-oval-from-any-closed-mirrored-image-without-a-common-metric.md) and the different first arclength curvature amplitudes still exclude congruence at the same terminal time. Compactness of orthogonal alignments and boundedness of relevant translations give positive unmarked distance.

The [actual two-field tests](../notes/R940-the-actual-cartesian-polar-disk-on-the-new-five-frequency-oval-and-its-independent-spectrum.md#fixed-initial-density-on-the-third-pair-and-the-cost-of-keeping-latitude-circles) show why the density condition alone cannot close the full metric calculation. There is no claim here of one ppm full relative Gram error throughout this motion.