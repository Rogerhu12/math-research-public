# The 4.24 seat: a complete new negative belt, full transverse ramp and regular terminal normal graph

**Proved for the actual Cauchy solution.** Use the [new nonconstant strong shoulder](../notes/2026-12-10-a-new-radius-424-seat-through-the-complete-ramp-and-opposite-signed-full-rim-donors.md) with the unique exact root there. The full width is $|z|\le b=.31+1/8192$, original waist arclength $u$, $d=.7$, $r=.295$. Let $a=.31$, $K=-d^2$ up to $a$ and $K=-d^2(1-\tau^4)$ on $\tau=8192(z-a)$ from zero to one. Put $J''=-KJ,\ J(0)=1,\ J'(0)=0$. The common metric is $dz^2+J^2du^2$. We obtain on the true belt, with $A=\operatorname{diag}(1,1,.05)$,
$$
 |X|<1.457,\qquad \|dN\|<3.34,\qquad N\cdot A(X-rN)>.010 .
$$
The upper terminal normal has strictly increasing horizontal azimuth of degree one and stays below the equator; its inward center has positive height. The position has two continuous derivatives across the waist and up to both parabolic circles, with two angular derivatives of shape at the ends. The protected seat covers the whole quarter sweep but its forced circular domain ends in the negative part. This does **not** yet enclose all ordered terminal center contacts, a smoothed positive completion, or the full common metric of a closed surface.

## Existence and control in the rapid terminal ramp

Use the characteristic equations, common coordinates and differentiated continuation argument of the [transverse belt proof](R940-a-genuine-swept-circular-sector-on-a-thick-beta-belt-reaches-a-complete-transverse-parabolic-rim-with-two-continuous-shape-derivatives.md), with the constants and derivative bound changed as follows. Here $c=.322,\ R_0=4.24$ and $\|\rho_\theta\|_\infty<67$: use $2.1875(4.24-.322)/(.3268-.84/4.24)+6(.027)$. In particular the data remain $C^3$ in curvature. Write
$$
 E(t)=1-d^2 R_0^2\sinh^2(dt),\qquad P(t)=R_0\cosh(dt)/\sqrt{E(t)} .
$$

The usual comparison gives $c\le p,q\le P(t)$ up to $a$, where $p=(m+d)/(dk),\ q=(d-m)/(dk)$ and $k,m,n$ use the inward frame. On the final ramp put $D=\sqrt{-K},\ R=(m+D)/k,\ S=(m-D)/k$. The absolute bound on the characteristic pair is $M(t)=dP(t)$, valid also on the constant part in these variables. Use this time-dependent upper bound in the weighted differentiated system for $(R-S)(R_u,S_u)$. Its logarithmic row bound is $2D'/D+(J'/J)(2+4M(t)^2)$, where $0\le J'/J\le d\tanh(dt)$ by scalar comparison. Keeping $M(t)$ **inside** the integral gives the improved estimate
$$
 \|(R-S)(R_u,S_u)\|_\infty\le D G,\quad
 G=2d\,(67)\cosh^2(db) E(b)^{-2}<295,
$$
since $4d\tanh(dt)M(t)^2=-2(\log E)'$. The fixed terminal maximum in this exponent would lose useful clearance.

Use $E(b)>.578$, $\cosh(db)<1.024$, $P(b)<5.708$, $M(b)<4$, $d\sinh(db)<.154$. On the temporary box $.299<h=1/k<6$ use $C=m/k$ and the common characteristic with speed $-C/J$. The common-coordinate identities give
$$
 |h-h_a|\le (295/2+.154\cdot35\cdot6)/8192<.022,\qquad
 |C-C_a|\le (.7\cdot295/2+.154\cdot35\cdot4)/8192<.016 ,
$$
where $1+M^2+d^2 6^2<35$. Thus $h>.300$ and $h<5.73$, closing the continuation. As in the cited argument the weighted derivative induction up through order three is valid since $R-S=2Dh$ and the initial curvature is $C^3$. Here $D^2$ has a finite ramp-end derivative; the traces of $h,C$ through two angular derivatives and the mixed equations give the required limiting two-jets. Interior compatibility and radial uniqueness recover the closed immersed position on the material cylinder, with reflected jets at the waist.

The constant-part principal curvatures lie in $[-d^2P,1/c]$ by the determinant and trace. In the ramp the negative curvature has magnitude at most $d^2 h$, while the positive one is bounded by
$$
 \max_{p,q\in\{.322,5.708\}}\frac{1+(.35|p-q|+.016)^2}{(p+q)/2-.022}<3.34
$$
using convexity as in the preceding transverse proof. The mixed entry is bounded in magnitude by .65 by the same four corners with numerator $.35|p-q|+.016$.

## The azimuth and the weighted support inequality

Use the following positive upper functions up to $a$:
$$
 m_*(t)=d(P(t)-c)/(P(t)+c),\quad n_*(t)=d^2P(t),\qquad
 \gamma(t)=\int_0^t\sqrt{m_*^2+n_*^2}.
$$
The constant-part formulas give $|m|\le m_*,\ c d^2\le -n\le n_*$. Since $N_z=mT+nV$ in derivative notation, the normal turns by at most $\gamma(t)$, so $|N_3|\le\sin\gamma$ and $V_3\ge\cos\gamma$ by the corresponding speed bound for $V$. Integrating $T_z=-mN$ gives the stronger vertical estimate
$$
 |T_3|\le H(t)=\int_0^t m_*\sin\gamma.
$$
The change of horizontal normal angle from its own waist angle is at most
$$
 \eta=\int_0^a \frac{m_*+n_*H}{\cos^2\gamma}<.253 ,
$$
because the azimuth derivative is $(mV_3-nT_3)/|N_h|^2$. Here $\gamma(a)<.732,\ H(a)<.064$. In particular $\partial_z N_3\le .626(.064)-.49(.322)(.742)<-.076$. The final ramp changes the normal by at most $3.34/8192$, so its third component stays strictly negative at the upper exit.

The initial support in every horizontal direction is at least the short intercept $B>.4598$. Indeed in the first quadrant the tangent components give $X_1\ge\rho\cos\theta$ and $X_2\le\rho\sin\theta$ because $\rho$ increases there; the support decreases to $B$. The loss in evaluating it at the original point instead of the new support point is at most $R_0(1-\cos\eta)$ by integrating the normal-angle tangent. The horizontal displacement from the waist is the integral of $(z-t)(-n)N_h(t)$; its projection on the terminal horizontal normal is nonnegative since even $2\eta<\pi/2$. Thus on the whole constant part
$$
 N\cdot A(X-rN)\ \ge\
 \min_{.742\le x\le1}\{x[.4598-4.24(1-\cos(.253))]-.295 x^2\}-.05(.670)[.31+.295(.670)]>.011 .
$$
Here $x=|N_h|$, and the concave minimum uses only the two endpoints. The ramp decreases this by less than $.001$ using $(1+3.34(1.457+2r))/8192$ and the position bound below. At the terminal circle $V_3>.741$, $|T_3|<.065$ and $k>1/5.73$. Hence the azimuth derivative in material direction, $J(kV_3-mT_3)/|N_h|^2$, is positive. The horizontal normal stays nonzero throughout, so the turn number stays one. The height is positive by integration of $V_3$, and the inward center has still greater height.

## Position and sector

The planar waist norm decreases towards the short intercept by the same tangent comparison used for support. Outside the two angular neighborhoods of halfwidth .55 about the long tips its norm is at most
$$
 \sqrt{(1.3457-.322(1-\cos(.55)))^2+(.349\sin(.55))^2}<1.313 .
$$
Here $\rho\le .349$ through angle 1.2 from the long tip. Over the constant part the horizontal displacement is bounded by $\int_0^a(a-t)n_*(t)\,dt<.105$. Within .55 of the long tips, every backward characteristic up to depth .056 stays under the improved initial bound .349, because its excursion is at most $.056dP(.056)<.168$ in material length, whereas $.322(1.2-.55)>.209$. Thus replace $R_0$ in $P(t)$ by .349 on that initial time interval for these rays, obtaining $P_{\rm local}<.350$. The early contribution to the displacement is at most $.056(.31)d^2(.350)<.0031$, and the remaining integral with the full $P$ from .056 to $a$ is below .072. Since the waist norm is at most 1.3457, the two cases give
$$
 |X|\le\max\{\operatorname{hypot}(1.313+.105,.31),\operatorname{hypot}(1.3457+.0031+.072,.31)\}+1/8192<1.457 .
$$
This includes the transverse ramp and also holds on the lower reflected half.

At depth .002 the lost material halfwidth of the circular sector is at most
$$
 .002\,R_0d/\sqrt{E(.002)}<.006 .
$$
It is within the strict spare length in the waist bracket, leaving room for a halfwidth .01 perturbation and an off-center shift .001 for the whole quarter travel. By depth $a$ the characteristic angular loss is at least $da=.217>.84/4.24$. This verifies that no protected circular portion is still forced at the parabolic exit.

## Directed scalar checks

The [integer checker](../scripts/r940_certify_the_new_protected_424_cauchy_belt_and_weighted_flow_bounds.cjs) uses units $10^{-12}$, ceiling for positive products and quotients, and an integer upper square root. On $0\le x\le .218$, $1+x^2/2+.042x^4$ and $x+x^3/6+.0084x^5$ bound $\cosh x,\sinh x$ from above by their series with geometric tails. For $x\le.74$ the alternating degree-five sine and degree-six cosine bounds apply; the subtractions of five and six integer units before floor divisions cover the accumulated rounding in the lower powers. In particular an upward-rounded square is less than one unit above its exact value; multiplying that by $x$ or squaring it costs fewer than three further units. The square root minus one unit rounds down. The integration uses 256 panels, increasing bounds at right endpoints, and decreasing displacement factors at left endpoints. Rounding the equal widths upward enlarges the interval; for the factor $a-t$ take its left value on each enlarged panel (still positive there). The final partly excess interval can be dropped after the upper sum. All direct decimal comparisons in the proof have slack; the simple trigonometric comparisons can also use alternating series through degree ten.
