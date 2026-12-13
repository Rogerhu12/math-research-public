# A meridional shape-operator change exceeding .48 is necessary for a macroscopic Airy angular motion

On the [thick exact angular Airy sphere](R940-an-exact-nonrotational-embedding-of-a-thick-rotational-sphere-and-a-continuous-material-motion.md), simultaneous registration of both poles and the reflecting waist gives a test on **all** material points. For two angular phases to witness marked discrepancy \(>.30D_0\), some meridian must have
\[
             |(S_1-S_0)\dot\gamma|>.48
\]
somewhere, with unit material arclength and the two oriented shape operators acting on the same tangent plane. In particular many elementary bends individually remaining below that bound at every material point cannot together make the required amplitude within this fixed-metric registration and these polar, waist and length budgets. The directional change uses both the normal curvature and the geodesic torsion entries along the meridian.

### An exact two-pose integral

For any two oriented isometric immersions of the same metric into three-space, let \(Q(p)\in SO(3)\) be the unique rotation taking the entire first tangent isometry and its unit normal to the second. Along a unit curve choose an intrinsic parallel orthonormal frame. In the two spatial Gauss--Weingarten systems the tangent connection is identical and cancels; the difference of the remaining skew matrices has operator norm exactly \(|(S_1-S_0)\dot\gamma|\). It follows that \(Q'\) has this operator norm and the same angular speed. Write \(X_i(s)=X_i(\gamma(s))\). Align by \(Q(0)\) and translation at \(\gamma(0)\). At the other end the position error is exactly
\[
       \int_0^s Q'(v)\,[X_0(s)-X_0(v)]\,dv .
\]
This follows from \(X'_1=QX'_0\) and integration by parts. In particular it costs at most \(\int_0^s (s-v)|(S_1-S_0)\dot\gamma(v)|\,dv\). A different initial frame adds its mismatch applied to the true endpoint chord and the initial position error. This identity holds without any rotational assumption.

### The entire half-meridian length

In the [directed rotational reference](R940-a-thick-Airy-sphere-with-two-simultaneous-arithmetic-gaps-and-a-bounded-geometric-Green-operator.md), the meridian radius and height on the Airy interval are \(r=1/F\), \(z=G/(1.6F)\), and \(FG'-F'G=1\). Consequently \(|dr/dz|=1.6|F'|\). The sign of \(F''=tF\) and the enclosed endpoint slopes give \(|F'|<.205\) on the whole interval. Its length is at most \(1.175\sqrt{1+(1.6\cdot .205)^2}<1.237\). In the ellipsoid write \(r=L\cos\beta,z=z_c+M\sin\beta\), where \(L<1.216,M<.996\). Its first angle exceeds .139 because \(z(T)>1.174,z_c<1.035\). With \(v=\pi/2-.139\), Cauchy--Schwarz bounds the remaining meridian length by
\[
 \left[v\left(\frac{1.216^2+.996^2}{2}v
         +\frac{1.216^2-.996^2}{4}\sin(.278)\right)\right]^{1/2}<1.607 .
\]
In applying the last bound enlarge the interval to \([.139,\pi/2]\) and the two squared semiaxes separately before integrating. Every prepared half-meridian has length less than \(2.85\) for the sufficiently small metric preparations of this angular family.

### One rigid comparison from both ends

Use the [waist and polar alignment](R940-all-waist-labels-and-the-negative-belt-of-the-Airy-sphere-stay-below-the-required-quarter-turn-motion.md). The two mirror planes at right angles, the horizontal reflection, and continuity from the rotational embedding make the same horizontal rigid rotation \(O\) register the angular shifts at both poles, including the complete tangent isometry and normal. The waist position error in that alignment is at most \(b=.47\pi/2\). Both true meridian velocities at the waist are vertical and agree after applying \(O\). The initial diameter is greater than \(4.05\) and the common two-sided radius is at least \(r=.53\).

Suppose that the directional shape difference is at most .48 on each half-meridian. At any point of distance \(s\le2.25\) from its pole the integral based at the pole gives an error at most \(.48s^2/2\le1.215<.30D_0\). Else its distance \(d\) from the waist along that meridian is less than .60. The rotation \(O^{-1}Q_{\rm waist}\) fixes the initial vertical tangent, and its angle is at most \(.48\cdot2.85\), by integrating \(Q'\) from the pole. Hence the residual \(Q_{\rm waist}-O\) only acts on the horizontal component of the true endpoint chord. The meridian is a unit space curve of curvature at most \(1/r\) with vertical initial velocity. Since \(d\le.60<\pi r/2\), its horizontal chord has norm at most \(\int_0^d\sin(s/r)\,ds=r(1-\cos(d/r))\). Applying the same integral from the waist now gives the error bound
\[
 b+\tfrac12(.48)d^2+2\sin(.48\cdot2.85/2)\,r(1-\cos(d/r))
                      <1.210<.30D_0 .
\]
This proves the assertion simultaneously over the entire material sphere.

For a second, symmetry-breaking parameter the exact [image-changing path](R940-an-exact-image-changing-continuous-isometric-motion-of-one-thick-Airy-sphere.md) is close to this angular family at fixed small waist parameter. The strict physical displacement inequalities persist under sufficiently small uniform changes of the compared embeddings whenever the .48 test has been established on the limiting angular pair. For arbitrary changing backgrounds, without simultaneous polar frame registration, the first integral remains valid along any material curve in the common metric and the actual initial frame and position errors must be included. No measured value of the full nonlinear shape-operator oscillation is needed or asserted for this necessary test.