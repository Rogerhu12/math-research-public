# Negative curvature on moving corners of an opening torus

**Proved.** Replace the [flat moving corners](R940-two-moving-flat-corners-on-each-half-waist-and-eight-wide-shoulder-returns-on-the-revised-torus.md) and change the waist and arm histories. The [joint vector obstruction](R940-a-joint-chord-and-normal-vector-bound-on-a-geodesic-excludes-the-large-flat-corner.md) used the old height $.1648$. The new corner height is $.12$. Two transverse bends now act simultaneously on a piece of intrinsic area greater than $.95$ with strictly negative Gaussian curvature. This includes the entire motion, including both endpoints. The metric there is exact for every sufficiently small **fixed** positive choice of the construction parameters.

Keep the two stationary perforated square shoulders, all four moving arms and the broad exits of the previous construction. With the new corners, these are smooth prescribed pieces with both signed ball tests at $1.001$ on the union, initial diameter less than $9.992$, opposite material half-chord growth greater than $3.009$, and one exact common metric. The eight disks still require filling. The construction does not assert compatibility of their missing interiors.

## Waist interpolation by one tangent component

Use the two endpoint plane curves from the flat corner construction, with its notation $b$ for the terminal hull disk radius. Thus $1.8482805<b<1.8482807$. The initial curve is a disk of radius $3.94$ clipped to $|x|\le2.024$ and rounded by radius $1.004$. The terminal one is the hull of the disk of radius $b$ with $(\pm4.834,0)$ rounded by radius $1.204$. In both cases also add the square $[-.015,.015]^2$ by Minkowski sum. Measure arclength $m$ from the positive $x$ tip to the positive $y$ tip, with common quarter length $P\in(7.11309,7.11310)$. Convolve each lifted tangent angle in arclength with the same even kernel of radius $\nu$ as before. Write the two tangents as $(-f_i,\sqrt{1-f_i^2})$, $i=0,1$.

Take a smooth function $\chi$ equal to one through $3.45$, zero after $4$, decreasing between these values. For small $\lambda_0>0$ put
$$
 a_t=(1-t)(f_0+\lambda_0\chi f_1)+tf_1,\qquad b_t=\sqrt{1-a_t^2},\qquad
 W_t(m)=\left(\int_m^P a_t,\ \int_0^m b_t,\ 0\right).
$$
Reflect in the axes to complete the waist. In particular, with signed $m$ near the positive $x$ tip and the odd extension of $f_1$,
$$
 a_t=\lambda f_1,\qquad
 \lambda=\lambda_0+(1-\lambda_0)t,\qquad |m|\le3.
$$
The true flat intervals on both axes retain half-width greater than $.014$. At the $y$ flat interval the square root is smooth up to and across its start. In a fixed neighborhood the two endpoint functions there are $\cos(q/R_i)$ with $R_0=4.944$, $R_1=b+1.204$, and $q$ the common even-kernel smoothing of $(P-.015-m)_+$. Thus $1-a_t^2$ factors as $q^2$ times a smooth strictly positive function.

The curvature is nonnegative and bounded above by $1/1.0035$. Indeed $f_0'$ is bounded away from zero on $[3.45,4]$ for small $\nu$, since the initial straight portion ends at $.015+\sqrt{3.94^2-2.024^2}<3.396$, followed by an arc of radius $1.004$. The perturbation preserves monotonicity and the upper bound $a'\le \sqrt{1-a^2}/1.0035$ on its support at $t=0$, by the strict radius margin and $a$ bounded away from one. Elsewhere this bound and the one at $t=1$ follow from the endpoint angle smoothing. The region of $(a,a')$ specified by these inequalities is convex. Thus we have a smooth convex curve throughout. Remove radius $s=1.003$ by inward parallel displacement to obtain the planar core $D_t$, as in the preceding construction.

Here and below use limiting data as the small parameters tend to zero to verify strict margins. The core $x$ intercept tends uniformly to $2.040+3.010t$. The corresponding limiting $y$ intercept is between $b+.216$ and $3.956$. The lower bound follows by concavity of the square root as a function of $a$. For the upper bound use its tangent at $f_0$ in the limit. The integral of the linear increment per unit $t$ is the integral of $(f_0-f_1)\tan\theta$ with $f_0=\sin\theta$, zero on the common flat part at the end. Put
$$
 \theta_0=\arccos(2.024/3.94),\quad
 \theta_1=\arccos(b/4.834),\quad
 Q=R_1(\pi/2-\theta_1),\quad
 \theta_m=\pi/2-Q/R_0,
$$
$$
 J(v)=\log(\sec v+\tan v)-\sin v+\sin\theta_1\log\cos v.
$$
During the first arc and the first part of the second arc of the initial curve, $f_1=\sin\theta_1$ until the terminal straight tangent ends at distance $Q$ before the final flat interval. The two contributions are $1.004 J(\theta_0)<-.1885$ and $R_0(J(\theta_m)-J(\theta_0))<.0199$. For the remainder take $l=P-.015-m$. Use
$$
 \cos(l/R_0)-\cos(l/R_1)\le (l^2/2)(1/R_1^2-1/R_0^2),
 \qquad \cot(l/R_0)\le R_0/l .
$$
This gives at most $R_0 Q^2(1/R_1^2-1/R_0^2)/4<.1179$, so the sum is negative.

Each $D_t$ contains the disk of radius $2.035$. To see the margin, take the same limit. For $m\le3.4$ the initial and terminal $x$ coordinates are respectively greater than $3.04298$ and $3.492$, so interpolation suffices. For $3.4\le m\le P$ the position is coordinatewise at least the linear interpolation of the two endpoint positions $W_0,W_1$. On this interval $f_1-f_0$ changes sign just once from positive to negative before the final flat part, by the angles above, including $\theta_0<\theta_1<\theta_m$. Thus each coordinate of $W_0-W_1$ increases then decreases. Its minima are at the ends of this interval. At $3.4$ the positions in the two coordinates are within $.0001$ of $(3.04299,3.40000)$ and $(3.49260,1.87927)$ by the first initial rounding arc and terminal tangent. Hence the coordinate differences are at least $-.451,1.520$ throughout. Since $x_1<3.494$ and $y_1>1.879$, one has $W_1\cdot(W_0-W_1)>0$. The terminal hull gives $|W_1|>3.048$. This proves the disk bound after removing $s$ and taking sufficiently small positive parameters. In particular the previous inner core $D_i$, contained in the disk of radius $2.012+\sqrt2(.0141)<2.032$, stays strictly inside.

## Reciprocal bends

Use $H=2.10$, $C=2.02$, $\rho=C-s=1.017$, $U=.12$, $h_0=.025$. Write $P_t(u)$ for the positive $x$ arm meridian on the final physical surface, in signed arclength from $P_t(0)=W_t(0)$. First prescribe the tangent for $0\le u\le U$,
$$
 P_t'=(\sin\psi,0,\cos\psi),\qquad
 \sin\psi=\mu\sin\Phi_\eta(u),\qquad \mu=\lambda_0/\lambda,
$$
where $\Phi_\eta$ is the even-kernel smoothing of $(u-h_0)_+/\rho$ of radius $\eta$. Extend $\psi$ oddly. In particular $0\le\psi'\le1/\rho$ by differentiation. Take the two reflected rectangles
$$
 F_t(m,u)=W_t(m)+P_t(u)-P_t(0),\qquad |m|\le3,\quad |u|\le U
$$
at the positive and negative $x$ tips. Their common metric has unit diagonal and mixed coefficient $-\lambda_0 f_1(m)\sin\Phi_\eta(u)$ on the upper side, extended oddly in $u$. This follows directly by multiplying the tangent components.

Writing $a_t=\sin\theta$, the second form in this chart has mixed entry zero and diagonal $(-\theta'\cos\psi,\psi'\cos\theta)/\sqrt{\det g}$. In particular
$$
 K=-\frac{\lambda_0 f_1'(m)(\sin\Phi_\eta)'(u)}
 {(1-\lambda_0^2 f_1^2\sin^2\Phi_\eta)^2}.
$$
On $.05\le |m|\le1.40,\ .03\le |u|\le .12$ one has $K<-.32\lambda_0$ from the terminal first arc of radius $1.204$ and the upper bound $.095/\rho$ on $\Phi_\eta$ for positive $u$. These eight pieces have combined area greater than $.95$. The principal curvatures everywhere on the rectangles are bounded in absolute value by $1/1.0035+o(1)$ as $\lambda_0$ tends to zero, by the diagonal formula and the smallest eigenvalue of $g$. In particular the choice of a positive $\lambda_0$ is compatible with a strict curvature margin for radius $1.001$.

## Restoring the exact return lengths

Keep the earlier inner intercept $c$ tending to $2.026$, $e=.0001$, $A=c+2e$, $B=c+e$. Denote the actual outer core intercept on either axis by $a$. Continue the $x$ arm after $U$ at constant angle $\psi_e=\psi(U)$ for length $G=.54t$, then turn with angular rate $1/\rho$ to $\beta$. Write $(x,z)$ for its displacement from the waist after length $V=U+G$, and set
$$
 a_* = a+x+\rho(\cos\psi_e-1),\quad
 Z_* = z-\rho\sin\psi_e,\quad h_* = V-\rho\psi_e.
$$
The interior center of the tangent ball of radius $s$ at the end of the turn is
$$
 X=a_*+C(1-\cos\beta),\qquad Z=Z_*+C\sin\beta.
$$
Indeed the interior center along the rise is the meridian minus $s(\cos\psi,0,-\sin\psi)$, with speed $1+s\psi'$. Its length to the corner is $h_*+C\beta$. For $y$ take the preceding straight rise of height $.36$ then the turn of radius $C$ on the core, so $a_*=a,\ Z_*=h_*=.36$.

Join the core corner to $(A,H)$ by a straight segment, then horizontally to $(c,H)$ and vertically to the inner waist. Use its outward offset with the previous circular joins. The length from waist to inner waist is $H+2e+L+\pi s$ when
$$
 h_*+C\beta+\sqrt{(X-A)^2+(H-Z)^2}=L,\qquad
 L_x=4.052,\quad L_y=2.98. \tag{1}
$$
In particular the same shoulder stations are recovered in material arclength. Up to any upper trial with $Z<H$ the derivative in $\beta$ is $C(1-\cos(\beta+\phi))$, $\phi=\operatorname{atan2}(X-A,H-Z)$, strictly positive for the trials below.

For uniform checks take arbitrary convergent subsequences of $t,\mu$ as the small parameters vanish, writing $T,M$ for the limits. Necessarily $TM=0$.

* If $M=0$, on the $x$ arm $h_*=Z_*=.12+.54T$ and $a_*=2.040+3.010T$. The trial $.02$ gives left side below $4.034$ by convexity and the two endpoint tests. The upper trials, one per successive tenth of the time interval, are
$$
 1.260,\ 1.164,\ 1.071,\ .975,\ .876,\ .771,\ .660,\ .539,\ .403,\ .243 .
$$
They give left side above $4.055$ at the left endpoints and $Z<2.098$ at the right endpoints. These suffice by monotonicity in $a$ and in the common rise. Through $T=.25$ the trial $.98$ gives left side below $3.91$.
* If $T=0$, set $d=.095/\rho$. Here $x=M\rho(1-\cos d)$, $\sin\psi_e=M\sin d$, and $.025+\rho\sin d\le z\le .12$. Thus $.025\le h_*,Z_*\le.12$ and $a\le a_*\le a+.005$ since $M(1-\cos d)+\sqrt{1-M^2\sin^2 d}-1$ is concave with zero endpoints. The lower trial $.98$ gives left side below $3.10$ and upper trial $1.28$ gives above $4.065$, with $Z<2.056$. At the actual initial time $M=1$ the upper trial $1.275$ already gives above $4.0524$.
* On $y$ the intercept bounds give left side below $2.959$ at zero and above $2.995$ at $.90$, with $Z<1.943$ there. At the initial time $.032$ already gives above $2.9809$.

These are direct substitutions. For reproduction of all decimal tests one can bound sine and cosine by alternating Taylor bounds through degrees 18 and 19, invert the cosine by bisection, and bound $\log x$ by $2\sum_{j=0}^{99} v^{2j+1}/(2j+1)$ with error at most $2|v|^{201}/(201(1-v^2))$ for $v=(x-1)/(x+1)$.

Smooth the change of $\psi'$ immediately **after** $U$ by multiplying its continued value by a smooth decreasing cutoff to zero over width $\eta$. After the constant stretch $G$ increase the rate smoothly from zero to $1/\rho$ over width $\eta$, then continue the circular turn. This preserves the rectangles. Compute $a_*,Z_*,h_*$ at the new end of the transition, with its actual angle and arclength in place of $\psi_e,V$. They converge to the above data. The extra turn to $\beta$ has length greater than $.019$ uniformly by the lower trials. Convolve the offset meridians as in the [two-shoulder construction](R940-a-rigid-inner-wall-two-fixed-shoulders-and-four-full-bending-arms-with-common-distances-through-a-large-torus-opening.md), now blending to the convolution by a fixed smooth cutoff zero through $U+.001$ and one after $U+.005$ on the $x$ arms at each outer crossing. In the blend the original and convolved meridians are $C^1$ close uniformly, so the terms from cutoff derivatives in the second derivative are $o(1)$, while both second derivatives have norm at most $1/s$. The blend and earlier transition are independent of $\beta$. Thus the same positive derivative and length restoration argument applies to the exact smoothed return, with a change in $\beta$ tending to zero. Use true arclength after smoothing. For fixed positive parameters all charts are continuous in time in every fixed spatial derivative.

## The joint tube and attachments

Include the complete outer waist cylinder $|u|\le.020$, the four through arms of transverse width $.024$, the stationary inner wall and shoulders including both square annuli with outer half-side $B$, and the eight shoulder exits of width $1.16$ to length $.65$ from the joins. The rectangles coincide with the actual arms on $|m|\le .012$ and with the waist cylinder on $|u|\le.020$, with strict room on each overlap. The same cyclic attachments as in the flat corner construction leave eight disks. The added rectangles and broad exits beyond the cylinder and narrow arms contribute more than $8.27$ in area, since
$$
 8(3-.012)(.12-.020)\sqrt{1-\lambda_0^2}+8(.65)(1.16-.024)>8.27.
$$

First verify the two complete comparison extensions from the two-shoulder construction. The only changed planar argument is for a rising core graph $x=g(z)$ with increasing tangent angle $\psi$ from the vertical. The curvature on this rise, also reflected to negative $z$, satisfies
$$
 0\le \frac{d\sin\psi}{dz}=\frac{\psi'}{1+s\psi'}\le1/C<1/(2s).
$$
A radius-$2s$ exterior tangent disk has left graph with corresponding derivative $1/(2s)$. Integrating on both sides of the contact over the common height range, first in the sine of the angle then in the graph slope, puts the core to the left of the disk. The disk center height $z-2s\sin\psi$ lies between zero and $z$ on the upper rise, so the left disk boundary only moves farther right beyond the height of either end of the rise. The sloped returns move left there. Also the radial center $g(z)+2s\cos\psi$ is at least $a+2s$, by differentiation away from the waist. The supporting line and corner cone arguments are unchanged. Thus each parallel pair with the stationary part still admits its own smooth isometric complete extension with the claimed tube after smoothing.

For cross tests use the two limiting alternatives, before the final smoothing.

* For $M=0$ every rectangle is a vertical waist extension to height $.12$. This does not exceed either straight rise. The waist versus arm argument of the flat corner construction applies directly, using radius $2.035$ in the planar core and the ordinary circular rise after the straight part.
* For $T=0$ each rectangle is part of an actual $x$ arm extruded to transverse distance $3$, still within the initial straight half-width above $3.395$. The remaining waist cylinder has height at most $.020$, below the straight part of every rise. To compare a rising arm interior center of coordinates $(r,w,z)$ with a waist exterior center, take the radius-$2s$ disk just proved at the straight rise point of height $.025$ for $x$ or $.36$ for $y$. The horizontal gap of a waist exterior center to $(a,w)$ is at least $2s$ by the waist core. If $r\ge a$, subtract $r-a$ from this gap and use the disk inequality on the rise. This is valid since $r-a<2s$ by the upper trials. The return decreases $r$ and increases height. For $B\le r<a$ on the narrow strip the core projection already lies in the waist core. In the opposite order the rising exterior centers have axial coordinate at least $a+2s$, and the slope and cone tests hold with the waist interior centers bounded by the straight rise heights. The extra arm interior centers in the rectangles have axial coordinate between $a$ and $2.05$, and height at most $.22$, by $u\le.12$, $\psi\le .095/\rho$ and $s\sin\psi\le .094$. This also covers the opposite $x$ tip by reflection.

For completeness, the fixed inner parts and the broad exits use the same tests as before with the uniform waist height upper bound $.12$. For $x$ the sloped segment exceeds $.65$, by $\beta>.98$ through $T=.25$ and $a-A>.76$ thereafter. For $y$ the height gap $H-Z>.157$ gives length through slope and shoulder turn greater than $2\sqrt{.157s}>.65$. Thus the previous bound on broad exit interior centers holds with height loss at most $.65^2/(4s)$ and radius at most $\sqrt{(A+.65)^2+.58^2}$. These bounds together with waist exterior radius at least $2.035+2s$ give separation greater than $2s$, also for the smaller stationary top radius $\sqrt2 B$. Broad exit exterior heights exceed $3.5$ in absolute value. Perpendicular narrow arms and broad exits still use $c-.012>2s$ and $\sqrt2(B-.58)>2s$. The extra $x$ arm against the narrow $y$ arm has separation at least $a_x-.012>2s$ in $x$, and against the broad $y$ exits use either $a_x+2s-.58$ for the exterior $x$ center or the height separation for the exterior $y$ center. This gives both orders in every case.

There are no coincident feet beyond the attachments. The outer rise has axial coordinate at least $a+s$ until the turn. Its common points with the waist therefore occur in the matching charts on a straight interval. At the end of the rise the offset height exceeds $.12$ strictly on both axes, by the lower trials and the rise formulas, and the corner and return stay above it. In the extruded alternative the extra $x$ points are separated from the perpendicular arm strips and exits by the axial coordinate. Inner, shoulder and perpendicular arm separations are as before.

Consequently for all sufficiently small positive parameters separated feet have strict signed ball inequalities at $1.001$ by compactness and shrinking from $s$ in the limiting comparisons. For nearby feet use the uniform local graph argument of the two-shoulder construction. At a rectangle edge or reentrant corner continue the translation formula to a small neighborhood. Along the outer arm the waist remains straight near the join, and along the waist the arm remains straight near its join. At the other rectangle edges away from both joins simply extend the original reciprocal formula a little beyond the rectangle, using the same sine scaling past $3$ and the same $\Phi_\eta$ past $U$. This supplies the requisite local charts with curvature at most $1/s+o(1)$ even across the switches. It also gives embedding after smoothing.

## End estimates

At $t=0$ the trials $1.275,.032$ give $\sqrt{X^2+Z^2+.012^2}<3.986$ on both axes in the limiting construction. The rest of each narrow core is bounded by its endpoints or the stationary inner region. For the wide exits use $\sqrt{(A+.65)^2+.58^2+H^2}<3.46$. For the added corners use $\sqrt{2.05^2+3^2+.22^2}<3.65$. The waist core fits in radius $\sqrt{(3.941+\sqrt2(.015))^2+.12^2}<3.97$. Adding $s$ and taking sufficiently small smoothings gives initial diameter less than $9.992$. The marked outer $x$ tips have limiting half-chords $3.043$ and $6.053$, so the growth exceeds $3.009$. Any closure retaining the initial diameter cap and these patches therefore gives marked displacement above $3.009$ and unmarked Hausdorff displacement above $1.055$. These end estimates are conditional on such a closure. The exact metric and tube proved here concern the prescribed union.
