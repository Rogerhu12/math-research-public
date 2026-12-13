# A projected length deficit across the transverse corner on the wide-belt torus

**Proved.** On the [raised circumferential belt motion](R940-a-complete-wider-circumferential-crossing-on-the-closed-torus-with-fixed-material-area.md), the geometry of one transverse corner forces common metric error **above $.0015$**. This concerns the particular physical disks with the prescribed correspondence on the common part. It holds for sufficiently small smoothing and area adjustments, sufficiently high fixed bending frequency, and arbitrary choices of correspondence in the eight free disks fixing that common part. The two states used are $t=.65$ and $t=1$, with any admissible values of $d$ at those states. Every crossing in the area construction visits both. A different physical extension across the transverse corner is needed.

The proof compares a whole interval of projected lengths with a planar diagonal. The penalty from stretching around the curved part of the projection is first order in the horizontal excess distance.

## A projection bound

Let a rectifiable path project horizontally into the closed exterior of a convex planar domain $B$ with piecewise smooth $C^{1,1}$ boundary. Write $w$ for lifted arclength of nearest projection to $\partial B$, $\delta\ge0$ for horizontal distance to $B$, and $z$ for height. Suppose that $\delta\ge f(w)\ge0$ and the boundary curvature is $\kappa(w)\ge0$. Let the endpoints have coordinate differences $D=w_1-w_0>0,\ Z=z_0-z_1$, and set $L^2=D^2+Z^2$. The length $\ell$ satisfies
$$
 \ell^2\ \ge\ Z^2+\left(D+\int_{w_0}^{w_1}\kappa(w)f(w)\,dw\right)^2. \tag{1}
$$
For bounded piecewise continuous $f$ on that interval extend by zero. On each smooth piece the horizontal length element squared is $(1+\kappa\delta)^2 dw^2+d\delta^2$. Thus the map to the plane with coordinates
$$
 w+\int_{w_0}^{w}\kappa(v)f(v)\,dv,\qquad z
$$
does not increase path length, even when the projection backtracks. The formula applies almost everywhere on the path since nearest projection is Lipschitz and the derivative of $w$ vanishes almost everywhere on any preimage of a fixed join or jump. This proves (1). The same argument without the extra integral bounds the length in $(w,z)$ by $\ell$.

The bound can be used with $f$ deduced from an assumed upper bound on $\ell$. In fact at all visited $w$,
$$
 \left|z-z_0+\frac{Z}{D}(w-w_0)\right|
 \le \frac{L}{2D}\sqrt{\ell^2-L^2}. \tag{2}
$$
The distance to the endpoint line in $(w,z)$ is bounded by $\sqrt{\ell^2-L^2}/2$ from the sum of the two segment lengths. Multiplying by $L/D$ gives (2).

## Two labels and the shorter state

Use the coordinates of the linked motion, $s=1.001$ and $b_0=.12$. Write $b=a_y$ and $v=(c-b)/m$ for the transverse extent of the $y$ tip of the core waist. Use positive $x,y$ and let $w$ run from the $y$ tip toward the $x$ tip. Choose the two material labels

* $P$ on the transverse arm at signed meridian station $.54$ and transverse distance $1.08$,
* $Q$ on the waist at $w=2.18$ and height $.118$.

These are interior labels of the prescribed part. At each state used below $P$ is on the vertical portion with coordinates $(1.08,b+s,.54)$. Define
$$
 D=1.10,\qquad Z=.422,\qquad L^2=D^2+Z^2=1.388084 .
$$

We first work before smoothing. At $t=.65$, $b=2.6587$, $h_y=.5405$, $m=.765$, $1.8158<v<1.8160$, and $-.15<d<0$. Start with the vertical extrusion of the actual waist arc between the two $w$ labels. Its diagonal in $(w,z)$ has length $L$. Project the diagonal by Euclidean nearest projection onto $K'+B_s^3$ where $B_s^3$ is the closed radius-$s$ ball and
$$
 K'=\{y\le b,\quad mx+y\le c+d(|z|-b_0)_+^2\}.
$$
This is convex. The entire original diagonal is outside or on its enlargement since $K'$ is contained in the extrusion of the unshifted wedge $y\le b,\ mx+y\le c$. The waist arc used here lies on the radius-$s$ parallel of that wedge. Indeed its last station is on the arc about $(v,b)$ since $2.18-v<s\arctan m$.

Each nearest foot on $K'$ of the diagonal also belongs to the true core. To check this, a point on the diagonal has $1.08\le x\le2.18$, $y>3.58$ and $0<z\le.54$. A candidate foot is the corresponding unshifted wedge foot at the same height lowered in the $y$ coordinate by $.15(.54-.12)^2$. This bounds distance by $s+.02646$. The nearest foot therefore has positive $x$ and $y>2.55$, outside the hole. Its first coordinate does not increase under this projection, and its height is in $[0,.54]$ since decreasing absolute height increases the allowed horizontal set. The $x$ axial bound has $a_x>3.99$, the $y$ bound holds by $y\le b$, and $x+ky\le2.18+.46 b<3.99$. These give all remaining core conditions. Conversely the true core lies in $K'$. The projection to the enlargement, along the same nearest-foot segment, consequently lies on the actual closed parallel surface. Both endpoints are fixed by projection. Convex projection does not increase distances, as follows by adding its two support inequalities. The intrinsic distance in this state is therefore at most $L$.

## The longer state

At $t=1$ we have $b=2.028,\ m=.52,\ 1.1700<v<1.1701$ and $.20\le d\le.229$. Suppose a joining path has length
$$
 \ell\le L\sqrt{\frac{1+.0015}{1-.0015}}<1.180 .
$$
Its horizontal point stays at distance above $2.017$ from zero since the initial horizontal radius is $\sqrt{1.08^2+3.029^2}>3.21$. Moreover $|z|<.635$ throughout. Indeed $Q$ has $x>2.10,\ y<2.68$ by the waist formula
$$
 (v,b)+s(\sin\theta,\cos\theta)+
 (2.18-v-s\theta)(\cos\theta,-\sin\theta),
 \qquad \theta=\arctan m .
$$
If the path reached height of magnitude $.635$ its total vertical variation would be at least $.612$. Together with the horizontal endpoint chord this gives length at least $\sqrt{1.02^2+.349^2+.612^2}>1.18$. All the numerical coordinate bounds above follow by substitution, using for example the alternating arctangent series at $.52$ through degree 19.

At these heights both axial rises are vertical. Every horizontal section contains the waist polygon outside the fixed hole because the diagonal moves outward. Hence the path projects horizontally into the closed exterior of the waist polygon enlarged by $s$. If a horizontal point were inside the waist polygon it would be outside the hole by the radius test. Otherwise its nearest polygon foot is on the boundary, away from the hole. In either case horizontal distance below $s$ to the polygon would contradict membership in the parallel surface. Thus we may use (1) and (2) with $B$ the enlarged waist. The lifted stations have no extra winding by the length bound and circumference $4(5.55+s\pi/2)$.

Take $w=1.171+\xi$ for $0\le\xi\le.475$. All these stations lie on the round of curvature $1/s$ about $(v,b)$. The angle $\theta=(w-v)/s$ satisfies $\sin\theta\ge.96\xi$ by the cubic sine bound. The right side of (2) is less than $.03459$, giving
$$
 z-b_0\ge .350-.384\xi>0 .
$$
Define $\Delta=.384(.350-.384\xi)^2$. At every such crossing the core contains the point $(v+\Delta,b,z)$, since $m\Delta\le.20(z-b_0)^2$ and the first oblique plane and axial bounds have room at these coordinates. Comparing distance to that point gives
$$
 (s+\delta)^2-2(s+\delta)\Delta\sin\theta+\Delta^2\ge s^2 ,
$$
and therefore $\delta\ge f(w)=\max(0,\Delta(.96\xi-\Delta/1.99))$ because $s+\sqrt{s^2-\Delta^2}>1.99$. Taking zero elsewhere,
$$
 \int\kappa f\,dw\ge
 \frac1s\int_0^{.475}\Delta(.96\xi-\Delta/1.99)\,d\xi>.00204
$$
by direct polynomial integration. Formula (1) implies
$$
 \ell^2\ge(1.10+.00204)^2+.422^2>1.39255,
$$
while the assumed bound gives $\ell^2<1.39226$. This proves the claimed separation before smoothing.

## Persistence

The smoothed and area-adjusted family can be taken arbitrarily close to these original surfaces in local $C^1$ graphs, uniformly in both parameters. The prescribed correspondence keeps both labels. The shorter paths above can be carried to smooth approximations with length at most $L+o(1)$ by the graph maps, and any sequence of bounded-length competitors at the longer state has a uniformly convergent subsequence after constant-speed parametrization. Take convergent subsequences of the endpoint parameters as well. The limit lies on the corresponding parallel surface and length is lower semicontinuous, so the strict distance contradiction persists. The interior area transport changes no physical images or prescribed labels. Finally a common relative metric error $\epsilon$ bounds the ratio of any two intrinsic distances of the same pair by $\sqrt{(1+\epsilon)/(1-\epsilon)}$. This proves the stated obstruction for the actual wide-belt construction.
