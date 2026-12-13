# A longer plateau at much lower curvature with a new inclination law

**Proved.** Change both the geodesic curvature $\alpha$ and the two ends of the switch in the [trip through the circle](./R940-four-complete-rigid-meridional-annuli-on-a-moving-tilted-waist-through-a-round-member.md). There is a smooth reflected spine trip with four constant plateaus and
$$
   \alpha=.83,\qquad R=.272,\qquad .5577<k<2.242,\qquad
   \max k\ \text{at the initial end in }(2.24194,2.24195).
$$
It has the following useful property. If the [developed flat ribbon](./R940-a-flat-spine-ribbon-of-prescribed-width-with-bounded-surface-and-edge-curvature.md) on this spine has geodesic widths at most $.032$ on the negative side and $.0125$ on the positive side, with principal norms and both edge curvatures below $1.836$, then its set reach is at least $.543$ and its initial diameter below $2.155$. The bounds persist under sufficiently small axis restorations to common $k_*=.6$ subject to the same curvature tests. With positive width $.012$ at the axes the marks at rounding angle $1.25$ give loss of half-chord above $.824$, compared with $.3(2.155+2R)=.8097$. This allows a different input after the [two angular costs](./R940-paying-for-both-kinds-of-normal-turning-in-a-chord-section.md) excluded the short high-curvature version. The width and curvature hypotheses and the filling of the disks are separate questions.

## Choice of parameters

Use the frame, normalization, shooting function $\Psi$ and placement from the trip through the circle linked above. Keep $P=\pi/2$ and now take
$$
 U_0=\arccos(.83),\quad C_0=U_0-.077,\quad
 z=(s-P+.354+w)/w,\quad w=1.19,\quad r_1=.22,\quad r_2=.17,\quad J=.805.
$$
Start at $t=1$ and run to zero. Put $p=U_0+t d$, $d=B-(B+C_0)F(z)$. Use the primitive from zero of
$$
 F'(z)=J^{-1}\max(0,\min(1,z/r_1,(1-z)/r_2)).
$$
Thus $F=1$ from $z=1$ on. The two plateaus have lengths $P-.354-w>.0267$ and $.354$. The new parameters increase the length of the tight end while reducing its bend. We give details of the changes needed to apply the uniform shooting estimates, including arithmetic bounds. Use [the script](../scripts/r940_longer_low_bend_with_two_unequal_ramps.js) with Node in binary64.

## Shooting through zero

The earlier proof applies with 4608 time boxes, exponent three in the time partition, 4096 midpoint cells and 256 blocks. All trial rectangles have $.15<B<.71$. Replace $.05$ by $.17$ in both bounds on $\kappa_p$, and $.06$ by $.065$ in $J_T$, valid since $|d|/12<.060$. The formula for $K=\kappa/t$ and the other integral and variation-of-constants estimates are unchanged. Here are checks of their hypotheses.

* On $.077\le p\le 1.302$, $\kappa_p=.17/\sin^2 p+.83/(1+\cos p)$ has one minimum. Its maximum is below 30 and its variation below 31. This follows by the sign of $.83\sin^4 p-.34\cos p(1+\cos p)^2$, or cancellation of $(1+\cos p)^2$. It decreases through $p=U_0$, where its value is one, and its minimum occurs later. On the positive side $\kappa_p$ is below 1.01. Thus $|K|<2.19$ by the negative-end value at $t=1$ (the derivative is decreasing up to $U_0$) and the integral from $U_0$, and $\operatorname{Var}K<3$ by monotonicity in $s$. The plateau of length $.354$ gives $X>.17$ on every tested trajectory, with the midpoint boundary cell omitted.
* Since $|d'|<1.28$ and $\operatorname{Var}d'<2.56$, one has $|K'|<39$ and $\int|K''|<118$. Hence the old midpoint estimate (3), $H=185h_0^2+3\cdot10^{-7}$, and the old row bounds apply. For example $145X+X+3.34<185X$ at the new lower bound on $X$. The elementary upper amplitude bound $|\kappa|\le 2.18$ gives $k^2=\kappa^2+1-.83^2$, and direct evaluation of the two endpoint values gives the sharper $k<2.242$. The single minimum is $\sqrt{1-.83^2}$.
* The computation uses $U_0=.5916886424265441$ to less than $2\cdot 10^{-16}$ by the cosine series. The new normalized switch has slopes below 1.25 and the same clamped arithmetic bounds as before. In the block estimates $\sin p>.0769$ makes even the errors of the reciprocal squares less than $2\cdot10^{-9}$ under the old trigonometric and argument bounds. This covers the increased multiplier in $J_T$. All other numerical allowances from the previous proof apply, using $X<1.42$ below.

The new strict box bounds, using notation of the earlier proof, are
$$
 \min(w_j-W_e)>.0311,\qquad D_*>.1650,\qquad
 \rho D_*-|\Psi_*|-E_R>.00012,\qquad X<1.408,\quad G_e<.00177 .
$$
The maximum center change is below $.000132$, the largest right endpoint of any bracket below $.70331$. Thus the brackets overlap at every common edge with positive derivative, giving one smooth branch throughout. At $t=1$ the final bracket center is $.7008023$. Using that center, radius $.00005$, 16384 midpoint cells and 1024 blocks gives $D_*>.4309$, shooting margin above $.000010$ and $G_e<.000036$. The narrow bracket lies within the last wide one.

## Separation including reflected pairs

We have $V<1.65$ since $|h|<1.28$ and $k<2.242$. On each quadrant $\operatorname{Var}V\le R(2.1+2.56)$ by the single minimum of $k$ and single maximum of $h$. Placed center positions differ from the reference by at most
$$
    2(1+R)G_e+R(.71 e+\rho)+.000001<.0054,
$$
and the partial arclength errors are less than
$$
    R(4.66)P/256+R(G_e+1.23 e+\rho)+.000001<.0092 .
$$
Here $e$ is the padded half time width and $\rho=.0025$. Use $|k_p|\le\kappa_p$, and the second parameter term follows by integrating $|\Delta h|$ as before. Every true pair at shorter center separation at least $1.78$ is covered at sampled separation at least $1.715$ since $4(.0092)+1.65P/256<.065$. The minimum squared sampled chord over the four reflected cases is above $1.72722$. Thus the true chord exceeds
$$
       \sqrt{1.72722}-2(.0054)-1.65P/256>1.293 .
$$
This implies chord above $1.183$ for shorter separation at least $1.67$, by extending along the curve by at most $.11$ if necessary (the half perimeter is greater than $\pi$).

For the ribbon, such separated feet give chord above $1.183-.064>2(.543)$. Closer feet give a path of length below $1.734$. Apply the intrinsic minimizer proof for the [rounded ribbon](./R940-four-noncircular-crossings-on-the-boundary-of-a-thickened-flat-ribbon.md), with $1.836$ for its tangent Lipschitz constant. Up to $\pi(.543)$ the pairwise tangent comparison applies, since $1.836<1/.543$. From $\pi(.543)$ to $1.734$ the midpoint tangent projection gives chord at least $2\sin(1.836L/2)/1.836>1.089$. Thus every short chord obeys the arcsine bound at $.543$ and injectivity and set reach follow by the same argument.

## Initial supports and two displacements of the marked axes

At $t=1$ use the [asymmetric support computation](./R940-asymmetric-room-at-the-core-and-a-longer-short-arc-test-for-the-rounded-tube.md) with $z=-.032,.0125$. The largest squared distance of the sampled support endpoints, accounting for both horizontal reflections, is below $4.61946$. The narrow bracket costs less than $.000116$ per placed center and $.0004$ in its unit conormal $Q$. Indeed the inclination error is below $.000051$, the change of $h$ below $.000054$ and the change of $k$ below $.0001$. For the latter use
$$
 \kappa_p(1-F)\le
 \left(\frac{.17}{(.74p)^2}+.66\right)\frac{p-.077}{B+C_0}<1.6 ,
$$
using $(p-.077)/p^2\le 1/(4\cdot .077)$ and $B+C_0>1.21$. Apply normalization to $(1+Rk,Rh)$ and allow the two errors of the frame and its placement. Also $|Q'|<6$. To see this, use the frame speed below $2.72$ and
$$
 |\gamma'|\le R|h'|/V+R^2 h^2|\kappa|/(V^2\sin p).
$$
Here $|h'|<6.34$, $h^2\le12.68(p-.077)$, $V>1.15$ and for $p\le U_0$ use $|\kappa|\le.17/\sin p$ with the same quotient bound. For $p\ge U_0$ use $|\kappa|<.72$. These give $|\gamma'|<2.4$. The diameter of the core is therefore below
$$
 \sqrt{4.61946}+2\left(.000116+.032(.0004)
  +(1.65+.032\cdot6)P/2048+1.836(.032)^2/2\right)<2.155 ,
$$
by interpolation along each support segment and the normal-foot geodesic deviation bound.

The placed coordinates $(m,C,x,Z,n_y(0),U_y(0),n_x(P),U_x(P))$ in the notation of the [shortened trip](./R940-the-shortened-tilted-trip-has-room-for-a-ribbon-at-the-spine.md) are within $.0005$ of
$$
 (.515873,.856665,.994973,.100147,.731372,-.681979,.176387,.984321).
$$
Use the narrow bracket, and divide the final placed complex spine coordinate by $1+R\sin(.077)-iR\cos(.077)$ as there. The two opposite section marks lose in half separation at least
$$
  .99447-.51638+(.98432+.68197-.001)(.012+R\sin(1.25))
     +R(.17638-.73138-.001)(1-\cos(1.25))>.824 .
$$
The two signed half separations in this subtraction are positive by the same bounds.

Smooth the switch by a sufficiently small even convolution, leaving both end plateaus. The normalized shot and its derivative converge uniformly, so the branch persists. All separation, initial support and displacement bounds have strict slack. The actual positions and integrated lengths converge as in the earlier proof. The same applies upon sufficiently small constant-axis adjustments and restorations within the plateaus by the six gap controls. On the rapid portions $Q=U$, converging uniformly, so use the conormal segments of the limiting curve for the support estimate. The curvature hypotheses in this result refer to the ribbon after smoothing and adjustment.