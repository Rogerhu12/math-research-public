# A closed thick motion with a common metric on the analytic waist and both dimpled polar disks

**Proved.** The [moving analytic waist with both full positive collars](R940-a-moving-entire-annulus-crosses-two-parabolic-circles-and-turns-into-positive-curvature-on-one-exact-metric.md) belongs to a single $C^2$ motion of a closed embedded sphere with initial diameter $D_0<2.838$, reach at least $.284$ throughout and terminal registered material displacement $>.858$ for either orthogonal sign. The terminal diameter is smaller than the initial one by more than $.0026$. Each of the new polar disks is exactly rigid, contains a whole polar neighborhood and has an open region of negative curvature, as [required for any exact two-disk closure](R940-each-missing-disk-beyond-the-two-positive-collars-must-have-an-open-negative-curvature-region.md). The annulus $|l|\le.310$ and the two new polar disks have exactly time-independent metrics on this same motion. Two intervening annuli still need the common metric. No small metric error is claimed there.

Keep $0\le t\le .995$. All upper-side choices below are reflected for the lower cap. The proof uses support functions to produce the intermediate physical shapes, leaving the material parametrizations there free apart from the joins.

## A supported curve of true inward centers

Use the spatial frame, angular label $u$, $p,q$ and $S_X=dN$ of the analytic waist proof. Take $r=.29$. At $l=.310$ put $Y=X-rN$. Write $\alpha$ for the increasing azimuth of $N_H$, $z=N_z$, $v=\sqrt{1-z^2}$,
$$
 e=(\cos\alpha,\sin\alpha,0),\quad \tau=e_\alpha,\qquad W=-z e+v e_3.
$$
Thus $N=v e+z e_3$. With arclength $s$ on the rim,
$$
 N_s=(T+qV)/p,\qquad
 \alpha_s=(V_z-qT_z)/(p v^2).
$$
The projections of $T,V$ on $\tau$ are $V_z/v,-T_z/v$ respectively, and their projections on $W$ are $T_z/v,V_z/v$. Therefore
$$
 \begin{aligned}
 Y_\alpha&=A\tau+B W,\\
 A&=v\frac{(p-r)V_z+r qT_z}{V_z-qT_z},\qquad
 B=v\frac{(p-r)T_z-r q V_z}{V_z-qT_z}.
 \end{aligned}
$$
The bounds $.303<p<4.82$, $|q|<.076$, $V_z>.99987$, $|T_z|<.0004$, $|N_z|<.015$ give
$$
 A>.0128,\qquad |B|<.024,\qquad
 |z_\alpha|=\left|v^2\frac{T_z+qV_z}{V_z-qT_z}\right|<.0765,\qquad
 |W_\alpha|<.078.
$$
For the last estimate square and use $z^2+z_\alpha^2/v^2$. At two angles separated by $0<|\beta|\le\pi$, integrate the displayed tangent. Because $N(\alpha)\cdot W(\alpha)=0$,
$$
 N(\alpha)\cdot(Y(\alpha)-Y(\alpha+\beta))
 \ \ge\ .999(.0128)(1-\cos\beta)-.024(.078)\beta^2/2>0.
$$
This is strict support of the **center** curve, including remote pairs.

For a radial bound use $I_m,I_n$ of the annulus proof. At fixed material label,
$$
 |N_H-(N_0)_H|\le I_m+.017 I_n,\qquad
 |X_H-\Gamma_t|\le .325\sqrt{1-.99987^2},
$$
where $N_0$ here is the normal on the waist at the same $t$. The planar inward offset of the initial waist at radius $r$ has maximum radius $a_0-r$. The same quadrant argument as for the waist uses $P_0-r>0$ in place of $P_0$. The other endpoint model is rotated, and the intermediate planar offsets are their convex combinations in tangent angle. Consequently
$$
 |Y_H|<1.35901-.29+.325\sqrt{1-.99987^2}+.29(I_m+.017I_n)<1.082,
 \qquad |Y_z|<.31435 .
$$
In particular $|Y|<1.127$ on the rim. For support from the origin use $N_0\cdot\Gamma_t\ge a_1>.49228$. Indeed the initial planar domain contains the centered disk of its minimum radius $a_1$, and in tangent angle its supports interpolate with those of the rotated copy. Throughout the waist this gives
$$
 N\cdot(X-rN)>.49228-.29-1.35901(I_m+.017 I_n)
          -.325\sqrt{1-.99987^2}-.015(.310)>.15.
$$

At the rim $S_X>0$ and $\|S_X\|<3.35$. Hence the center surface there is regular and locally strictly convex with shape $S_X(I-rS_X)^{-1}$. The strict center support extends to a thin closed band around the rim in the extended analytic-waist construction. Use uniform strict local curvature near the diagonal and compact strict separation off it, including the time variable. Take the band thin enough to keep $|Y|<1.127$, $|Y_H|<1.083$, $|Y_z|<.315$, $N\cdot Y>.15$ and $|N_z|<.016$.

## Closing in the normal sphere

Let
$$
 P(t)=1.1285-.0025t,\qquad Z(t)=P(t)-.10 .
$$
Take the support function
$$
 f_t(n)=r+\max\big\{.03,\ .10+ Z(t)n_z,\ \max_{\rm band}Y\cdot n\big\},
 \qquad |n|=1 .
$$
Thus $f_t-r$ is the support of a convex hull. In a neighborhood of the rim normals the last term wins uniquely: at the central rim the other terms are at most $.117$ and the true center support exceeds $.15$. In that neighborhood the regular local Gauss map gives exactly the prescribed surface positions $X$, since the radius-$r$ offset of the center surface recovers them. For tilt from the north pole at most $30^\circ$, the middle term wins with uniform room since $1.083\sin(30^\circ)+.315\cos(30^\circ)<.815$ and $.10+Z(t)\cos(30^\circ)>.98$. In fact the comparison for all smaller tilts follows by monotonicity on this interval. In this region the surface is the sphere of radius $.39$ centered at $Z(t)e_3$.

Smooth this support by convolution on the rotation group with a nonnegative smooth approximate identity and restore the original support by smooth cutoffs on smaller neighborhoods of the rim and of the polar disk. The two original pieces are regular on slightly larger neighborhoods with uniform margins. This is the [support restoration construction](R940-every-normal-of-the-actual-chiral-parabolic-rim-exposes-one-rolling-center-and-admits-a-complete-thick-smooth-positive-cap.md). Explicitly the smoothed radius tensor $\nabla^2 f+f\,\sigma$ is at least $r\,\sigma$ for the round metric $\sigma$, since the constant $r$ is retained and the convolved remainder is convex homogeneous after extension. The two corrections tend to zero in $C^2$ on their supports. Choose one small common smoothing giving a radius tensor greater than $.289\,\sigma$ and uniform support error below $.0001$. The neighborhoods and cutoffs may depend continuously on $t$. For example the union in time of the prescribed graphs is compact in the open region of regularity in time and normal, and cutoffs can be chosen in this product. The known regular bands have the third support derivatives needed for a $C^2$ map. Denote the resulting support by $f$.

Use the part of this convex sphere in the Gauss domain north of the rim graph, which bounds a disk by the increasing azimuth. This is the side agreeing with increasing $l$ because the Gauss map on the matching band has positive orientation. The surfaces agree on an open collar. On the new part $N\cdot X=f>.3198$, and
$$
 |X|\le \max_{|n|=1} f(n)<.2901+\max\{1.127,P(t)\}.
$$
The centered radius inequality follows by testing the support in the direction of $X$.

## One exactly moving dimple inside each polar disk

In the upper spherical patch use horizontal radius $a$ with
$$
 z_0(a)=Z(t)+\sqrt{.39^2-a^2},\qquad 0\le a\le .195.
$$
Put $D_j(s)=(1-|s|/j)_+$ and replace the height by $z=z_0+\psi(a)$, where
$$
 \psi''(a)=4D_{.006}(a-.11)-.4D_{.06}(a-.11),\qquad
 \psi(0)=\psi'(0)=0 .
$$
The two triangles have equal signed area in magnitude. Symmetry also cancels the first moment. Thus $\psi$ vanishes off $[.05,.17]$, with two continuous derivatives. The second derivative is negative on the outside of this interval up to one sign change on each side of the middle. Hence $\psi'\le0$ on the first half, $\psi'\ge0$ on the second half, and $\psi\le0$. We have $|\psi'|\le .012$, $|\psi|\le .00072$. The highest point is unchanged and the centered radial bound persists.

The signed curvatures are
$$
 -\frac{z''}{(1+z'^2)^{3/2}},\qquad -\frac{z'}{a\sqrt{1+z'^2}} .
$$
The latter stays positive, changing by at most $.012/.05$. When $z''\le0$ the first is at most $e^{1.5(.012)}/.39+.4<3.02$, by the bound $1.5$ on the absolute derivative of $\log(1+v^2)^{3/2}$. When $z''>0$ its magnitude is below $3.6-1/.39<1.04$. In particular at $.11$ the first curvature is negative since $\psi''=3.6$ and $|z_0''|<3$. There is an entire open negative annulus on each disk. In the changed region $z>1.37$, $z'<0$ and $|z'|<.51$, so the outward support $(z-az')/\sqrt{1+z'^2}$ is greater than one. All these changes in the polar chart are independent of $t$ up to the translation $Z(t)e_3$. The common metric there is $(1+z_0'(a)^2+2z_0'(a)\psi'(a)+\psi'(a)^2)\,da^2+a^2d\alpha^2$.

## The same material sphere and the entire normal tube

The construction uses the original material seam at each end of the analytic waist. For the new upper disk one may take the initial spherical normal domain as fixed coordinates, using the original unmodified normals also as labels of the dimple. Transport a small seam collar by the Gauss maps of the given spatial bands in their common material coordinates, and fix the polar normal coordinates. These two transports extend to a $C^2$ identification of the intervening annulus, continuous in $C^2$ in time. To see this directly, subdivide time so each consecutive collar transport from the initial time of the subinterval is close to the identity in $C^2$. In the two-sided spherical collar cut off its short spherical displacement vector smoothly to zero outside a slightly larger collar, staying away from the polar disk. The spherical exponential of this field is a $C^1$-small perturbation of the identity, hence a diffeomorphism by compactness and degree. Compose the successive identifications. The fixed coordinate choices on the two disjoint smaller collars agree at every step. Reflection supplies the other disk. This gives one compact material sphere and the asserted regularity, with no claim of metric equality on the intervening annuli.

Every point of the resulting immersion satisfies $N\cdot X>.284$ and $\|S_X\|<1/.284$. For each $|s|\le .284$ the offset $X+sN$ is regular and its outward support stays positive. Radial projection to the unit sphere is therefore a local diffeomorphism and hence a global diffeomorphism by compactness and simple connectivity. At fixed radial direction $\xi$ the radius increases strictly in $s$, with derivative $1/(N\cdot\xi)$. The signed normal map on this whole interval is injective. This proves embeddedness and reach at least $.284$, since a nearest foot realizes a normal displacement.

The true pole positions initially give $D_0\ge 2(1.1285+.29)=2.837$. The support bound above and the original waist bound give $D_0<2(1.1285+.2901)<2.838$. For $.99\le t\le.995$ the diameter is less than $2(1.127+.2901)=2.8342$. In particular the image change cannot be removed by any Euclidean registration. The old quarter-shift half-chords on the waist retain both material bounds above $.858>.30D_0$ in this same time range.

In this construction the unmatched regions are annuli between the actual positive exit circles at $l=\pm.310$ and the rigid spherical circles $a=.195$. Achieving equality of their three metric components and controlling the resulting tube throughout the motion remain necessary.
