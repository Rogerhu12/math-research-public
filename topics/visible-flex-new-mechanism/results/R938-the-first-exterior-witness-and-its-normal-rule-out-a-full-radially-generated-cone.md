# The first exterior witness and its returned normal preclude radial rulings across the whole middle band

Use the real [half-disk metric and end collars](R938-the-half-radius-disk-a-wider-wall-and-both-interior-ball-budgets.md). The first passing exterior point of [public run 46420725066](https://github.com/Rogerhu12/math-research-public/actions/runs/46420725066) has
$$
 W=(5/256,455/256,-5/128),\qquad n=(4e+3e_z)/5,\qquad e=W_h/|W_h|.
$$
The source pose can be rotated by any yaw if $W,n$ are rotated together. Take the source middle radius $m=1/200+.42(15/4)$ and the material angle through the point. The constant-slope component has radial extent $[1/200+1.25,1/200+2.75]$. From its right edge to the prescribed flat opening of radius $R_b-1/32$ the remaining material length is exactly one.

A cone $X=A+(d/u)\gamma(\phi)$ on this entire component has every fixed-angle meridian on one straight line. Its continuation from the witness to the right edge therefore stays in the affine tangent plane $H$ at the witness. This is true irrespective of the chosen closed spherical directrix and even if the generator has any bearing in $H$. For any point $B$ of the prescribed opening, using $R_b-1/32<1.34$ and $Z_t<-1.2999$ gives
$$
 n\cdot(W-B)\ \ge\
 \frac45(455/256-1.34)+\frac35(1.2999-5/128)>1.10.
$$
The estimate only uses the radius of the opening and includes every material angle and every relative azimuth. Every possible right-edge point in $H$ lies more than $1.10$ from $B$. The intervening material meridian has length one. Its spatial length is at most $\sqrt{1+10^{-6}}<1.000001$ even with the allowed componentwise strain, since its prescribed $g_{ss}$ equals one. The two endpoints cannot be so joined. The conclusion requires the ruling through the actual $W$ to remain in its indicated tangent plane through the right edge; outside the conical piece only this one upper radial Gram bound was used. The result still holds if that right-edge point lies less than $.09$ from $H$. A different normal, a different placement, or a local patch that stops before this edge requires its own comparison. The [short flat material sector](R938-a-flat-material-sector-at-a-hard-ball-witness-location.md) keeps its original scope.

The full-width marked cone construction itself was developed for other hard data in [R884](R884-a-full-marked-cone-transfer-and-two-complete-shoulders.md); [R897](R897-an-exact-oblique-cone-annulus-and-a-movable-common-metric-bridge.md) also treats a full annulus with an oblique spherical ruling and its developed material center. The obstruction here comes from the measured position, returned normal, and remaining unit length of this particular target.

## The same witness with a freely chosen normal

Even an arbitrary normal at this **first spatial point** cannot occur for the full radial cone with the prescribed middle metric. Let $e=W_h/|W_h|$ and $\rho=|W_h|$, and let $T$ be the outward material unit generator at this angle. The downward or upward direction of $T$ is unrestricted. The distances in material coordinates from $m$ to the left and right edges of the constant-slope annulus are $h_-=.325$ and $h_+=1.175$. The left connecting interval from the authentic Enneper opening to this left edge has length $1.25$. All authentic Enneper endpoints have horizontal radius at most $r_a+r_a^3/3<.548$. Project the chord inequality from such an endpoint to $W-.325T$ onto $e$. Since the connecting length is at most $1.25\sqrt{1+10^{-6}}<1.250002$,
$$
 T\cdot e\ge\frac{\rho-.548-1.250002}{.325}>
 \frac{455/256-.548-1.250002}{.325}>-.064.
$$

On the other hand the common apex is $C=W+R T$, where $R=d(m)/|u|$, for **every** closed spherical directrix in this cone class. To bound $R$, use the radius $d_0<1.02$ and initial slope $v<1.56$ after the first buffer, and $-.40<u<-.35$ on the affine component, as in the source material formula. The first unit transition has mean slope $(v+u)/2$, and $m$ lies $.325$ into the following affine segment. Therefore
$$
 d(m)=d_0+(v+u)/2+.325u <1.02+(1.56-.35)/2-.325(.35),\qquad R<4.32.
$$
The entire right material edge has distance **exactly** $R-1.175$ from $C$. Each point of the complete planar opening is joined to some such edge point by its actual remaining material meridian. Hence the entire hard opening circle lies in the ball of center $C$ and radius $R-\delta$, with $\delta=.174999$; this statement uses arbitrary endpoint correspondence and only the radial tolerance on the right shoulder. Write $b=R_b-1/32$ and use the true opening point $B=-b e+Z_t e_z$. Put $z=W_z-Z_t$, so $1.260<z<1.2611$. Squaring $|W+RT-B|\le R-\delta$ and canceling $R^2$ gives
$$
 (\rho+b)(T\cdot e)+z T_z
 \le -\delta-\frac{(\rho+b)^2+z^2-\delta^2}{2R}
 < -.174999-\frac{3.115^2+1.260^2-.175^2}{8.64}< -1.47.
$$
But $\rho+b<3.12$, $T_z\ge-1$, and the left-shoulder inequality give the strict lower bound $-.064(3.12)-1.2611>-1.461$. This contradiction uses the first exterior location and the entire right hard circle. It applies to every normal and every relative azimuth at this location. Other witness locations and flat strips with nonradial rulings require their own analysis.
