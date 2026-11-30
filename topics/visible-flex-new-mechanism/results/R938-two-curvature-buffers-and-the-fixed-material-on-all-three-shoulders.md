# Two curvature buffers with prescribed open ends on the three-shoulder material

## A second obstruction in the former material

Write the active metric as $ds^2+D(s)^2d\phi^2$ and $U=D'$. Use the actual widened stationary rim from R910, the lengths and the second Enneper ring from R917, and the true hard collars described in R924. The first-bridge obstruction is proved in *Two transported curvature integrals exclude an exact R924 bridge at the required reach*. There is an independent obstruction at the beginning of its second bridge. The real stationary circular edge has radius $\operatorname{fl}(1.02)+3/10$, so the required reach obeys $\tau\ge .03D_{\rm body}>.0791$. On an exact embedded $C^2$ solution, the orthonormal second form has entries $(k,\omega,a)$ with all magnitudes at most $1/\tau$. Weak Codazzi gives
$$
 (Da)_s=U k+\omega_\phi.
$$
For a fixed angular interval $I$, integrating against smooth approximations to its indicator and using continuity of $II$ gives
$$
 \left|\int_I[Da(s)-Da(0)]\,d\phi\right|
 \le \frac{2s+|I|\int_0^s |U|\,dt}{\tau}.
$$
Tilt and uniform scale preserve the signed angular integral on the held Enneper rim up to orientation. There the angular second form times $D$ is $\pm2r\cos(2\phi)/(1+r^2)$ with $r=65/2048$. The two sectors of width $\pi/3$ centered at 0 and $\pi/2$ have integrals of opposite sign and magnitude greater than $.054$.

With $H=13/20$, $x=s/H$, the former polynomial has coefficients $D_0,H U_0,H^2 A_0/2,c_3,c_4,c_5$. Its actual R917 endpoint data give $1.218<D_0<1.220$, $1.291<D_1<1.307$, $1<U_0<1.01$, $U_1=-3/4$, $0<A_0<.004$, $A_1=0$. The cone value here is the widened R902 radius plus $3/32$ at the left cone boundary. Substitution of the two endpoint jets gives $c_3=10(D_1-D_0)-H(6U_0+4U_1)-3H^2A_0/2<-1.06$, $|c_4|<3$, $|c_5|<4$. On $[0,1/2048]$ the slope magnitude is less than $1.1$ and at $1/2048$ the second derivative is negative by inserting these bounds into $A_0+6c_3s/H^3+12c_4s^2/H^4+20c_5s^3/H^5$. The two integral changes are less than $.020$, hence both signs survive. On that circle $K=-D''/D>0$, so a continuous second form with determinant $K$ is definite with one sign throughout, a contradiction. This excludes an exact solution with the required reach. It provides no numerical lower bound of $10^{-6}$ on metric strain.

## Prescribe both radial metrics by acceleration and two moments

Use the original first length $L=47/40$, second length $H=13/20$, full positive material clock, and all the original radial marks. Each change below is to $D$ inside one of these two lengths. Use local arclength $t\in[0,l]$, $e=1/2048$, $h=1/32$. The coordinate and scale at the left hard end of the first bridge are those of the original extended disk, and at its right hard end those of the inner tilted ring, $r_-=63/2048$. At the second left end use the outer tilted ring $r_+=65/2048$. On an Enneper collar solve $r+r^3/3=r_*+r_*^3/3+(t-t_*)/\lambda$ with its original positive radial orientation. Its true jets are
$$
 E=\lambda r(1+r^2),\qquad E'=(1+3r^2)/(1+r^2),\qquad E''=4r/[\lambda(1+r^2)^3].
$$
The first left collar can equivalently start at the true disk radius $3/4$ a distance equal to the original disk extension before the local origin. The second right jets are $(D_1,-3/4,0)$ at the actual short cone. No hard radius, angle label, spatial pose or endpoint second jet changes.

Define a positive acceleration $\beta$ on the interior. On each Enneper endpoint collar take $E''$ to distance $e$, then interpolate linearly to $1/4$ at distance $h$. Elsewhere take $1/4$, except on the second bridge's last $h$, where $\beta=(l-t)^2/(4h^2)$. Define the unit-mass symmetric pulse $f_{a,b}=30v^2(1-v)^2/(b-a)$ for $v=(t-a)/(b-a)\in[0,1]$ and zero outside. Its barycenter is $c=(a+b)/2$ and its maximum $15/[8(b-a)]$. The negative and positive pulse intervals, in units of the actual full length, are respectively
$$
 ([1/8,5/8],[5/8,15/16]),\qquad
 ([3/8,3/4],[3/4,15/16]).
$$
For either bridge set $\mu_0=\int_0^l\beta$, $\mu_1=\int_0^l(l-t)\beta(t)\,dt$, $d=U_1-U_0-\mu_0$, $h_1=D_1-D_0-lU_0-\mu_1$. The unique coefficients fixing endpoint slope and endpoint radius are
$$
 A=\frac{d(l-c_+)-h_1}{c_+-c_-},\qquad B=A+d.
$$
Integrate $D''=\beta-Af_-+Bf_+$ twice from the actual left jets. The right jets follow from the two exact moments and the prescribed endpoint acceleration. Having the same second derivative as the authentic hard collar and the same end position and slope gives exactly its radius on the entire designated open interval. The second right acceleration tends to zero and hence joins the outgoing cone in $C^2$. The metric stays radial and is fixed for every physical phase.

## Positive radius, intrinsic curvature and the full-circle transport check

The following loose bounds can be reproduced with rational endpoints. The two Enneper formulas above give the first $D_i>1.179$, $|D_1-D_0|<.01$, $1.72<U_0<1.73$, $1<U_1<1.01$. Its base acceleration on the open endpoint pieces lies between 0 and $.81$; on the central segment it is exactly $1/4$. In particular $.27<\mu_0<.33$, $0<\mu_1<.20$, $-1.06<d<-.98$, $3.5<A<4.4$, $2.4<B<3.5$. For example, use the first length $h$ to bound the excess over $1/4$ by $(.81-.25)h$ in $\mu_0$ or by $(.81-.25)hl$ in $\mu_1$; the other hard end lies below $1/4$. For bridge two, $0<\beta\le1/4$ in the interior. The missing mass and first weighted moment may be bounded on the left by $h/4$ and $hl/4$ and on the right by $h/4$ and $h^2/8$. Retaining the central constant interval gives $.146<\mu_0<.163$, $.047<\mu_1<.053$, $-1.923<d<-1.896$, $2.18<A<2.56$, $.25<B<.67$. All scalar statements use the same true cone datum. No pointwise choice inside an enclosure defines a different metric.

The only positive-$K$ interval is the interior of the negative pulse where $Af_->1/4$. Its two ends in pulse coordinates are $(1\pm\sqrt{1-4\sqrt{(b-a)/(120A)}})/2$. Acceleration is positive before and after it, except at a glued flat endpoint. Before its first zero $D$ increases. After the last zero convexity supports $D(t)\ge D_1+U_1(t-l)$. On the intervening concave interval the minimum is at an end. Its final end lies past the negative pulse center. Consequently $D>.43$ on the first bridge and $D>1.21$ on the second. The pulse maxima give $|D''|<19,20$ respectively, hence $|K|<45,17$, both below $1/.12^2$.

The two actual transport directions must use their own distance from the two ends to the elliptic band. For either edge, either end of either elliptic circle, and every angular interval of length $w$, the obstruction's allowance is $(2\ell+w\operatorname{TV}(D))/\tau$. Evaluate it along the interval between that hard edge and that circle. On an Enneper edge the maximum absolute initial integral over any one interval is at most $2r/(1+r^2)\le1$. For the original two opposite-sign integrals to conflict on a definite circle, both sign witnesses would have to survive. At $\tau=.12$, even the $2\ell$ contribution exceeds 1 for every such path: on the first bridge the distances to the early and late edges exceed $l/8$ and $3l/8$, and on the second they exceed $3l/8$ and $l/4$. These are lower bounds on the allowance, not a claimed amount of actual curvature transport. The other end of bridge two is a cone with angular curvature of a single sign on its circular branch. It supplies no opposite-sign pair. The computation reports enclosures for both root circles, both distances and the variation integral. On a left convex piece it is its radius increase; on a right convex piece split at an interior zero of $D'$ if present and sum the two monotone variations. This comparison removes the identified sign obstruction. It does not construct a second form.

The actual third reference keeps the entire widened R902 outside, including the short flat cone, the two smooth ramps, and every original deep collar. On the turn $D'=\cos\Theta$ and $K=\sin\Theta\,\Theta'/D\le0$. On the physical deep meridian the original signed curvature product is retained with the azimuthal denominator increased by $3/10$, so its absolute value stays within the original squared curvature bound. The R902 two-sided geometric proof applies to that reference portion. Every noncircular physical trial and its mixed contacts still require measurement. The same arclengths and held spatial endpoints also retain the R917 path-based conditional diameter estimate under the same whole-material Gram hypothesis. The bound $D_{\rm body}<3.99$ in that estimate is a conditional geometric conclusion.

## One represented world and its open tests

Retain the genuine measured central curve and directed hard frames as a spatial seed. The first bridge now uses the new radius inside the actual three-moment primitive $X=\gamma+D\,G\int \rho U\,d\theta$, its first two radial derivatives in all six Cartesian jets, and its inverse registered angle. The algebra $\int\rho=2\pi$, $\int\rho U=0$ and $|U|=1$ gives closed angular circles and $|X_\phi|^2=D^2$ for this seed. The old axis's Gauss or curvature measurements do not transfer. On the second bridge the inherited finite physical controls can be acted on directly and every candidate is compared with the new material radius. The other shoulder, all held patches, the static markings, and the complete physical phase plan are observed on the same shell. Both mixed and radial metric equations on the first bridge, the second bridge equations, the all-phase normal-ball and separation conditions, and the existence of an exact full shell remain open.
