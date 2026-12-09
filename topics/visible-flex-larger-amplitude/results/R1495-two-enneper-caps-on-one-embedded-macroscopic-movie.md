# R1495 — a closed embedded two-Enneper-cap movie with macroscopic material and image motion

All angles are defined on the mathematical circle, with its usual mathematical pi. This is a new continuous physical input. The construction pays embedding and macroscopic motion, while the exact obstruction below proves that this particular cap and diameter input cannot pay the requested thickness. The whole common metric is also unpaid.

Put a=7/10, Z=47/50. On the northern material disk |z|<=a take w=bar(z)-z^3/3 and height Z+Re(z²). On a second copy reflect only the height in zero. These regular minimal disks have metric (1+|z|²)^2|dz|² and K=-4/(1+|z|²)^4 as follows directly from the derivatives; the three coordinates are harmonic and conformal. At z=0 their common tangent direction is horizontal and the unordered curvature lines are the two horizontal coordinate axes. In disk polar coordinates (r,theta), write phi0=arg(w)=-theta+arg(1-r² exp(4i theta)/3). For r<1 the real part inside arg is positive and the numerator of the derivative of arg(w) is -r²+r^6/3-(2r^4/3)cos(4theta)<0. Thus this is a diffeomorphism of the angle circle of degree minus one. The cap projection is injective: if z!=v and |z|,|v|<=.77, |(z^3-v^3)/(3(z-v))|<=.77²<1, whereas equality of the two horizontal positions requires modulus one.

Use cylindrical variables rho=|w|, phi=arg(w), U=zheight/rho^3, D=sqrt(rho²+zheight²). Subscript h means evaluate these cap functions at the unique theta giving physical azimuth phi, even when r is continued slightly beyond a. The flow of Q=diag(1,1,3) preserves U and phi. With upward normal on the northern disk we have (1+r²)QX·N=3Z(1-r²)+(1-7r²/3)r²cos(2theta)>0 for 0<=r<=.77 since |1-7r²/3|<=1 there. The Jacobian of (U,phi) restricted to the cap is nonzero away from the center: the common kernel of their ambient derivatives is the line QX. Since phi_theta<0 there, the derivative of U_h in r at fixed phi never vanishes and has the negative sign from U_h~Z/r³ at the center. Thus each cap fills exactly U>=U_h(a,phi). For r<=.77, rho<=.77+.77³/3<.923 and zheight>=Z-.77²>.347 so U_h>.44; also D_h²<.923²+(Z+.77²)^2<1.8².

Use shoulder x in [0,1], increasing from each hard cap to the joint equator, and the original material longitude q. Set b=x³(10-15x+6x²), r=a+.06x and phi=(1-b)phi0(r,q)-bq, using the equivariant real lift above. Its longitude derivative is negative. Set c=.24, R=1.42,
  U=(1-b)U_h(r,phi)+bc(1-x), D=(1-b)D_h(r,phi)+bR.
At fixed physical phi the x-derivative of U is (1-b)r' (U_h)_r+b'[c(1-x)-U_h]-bc<0, including both ends. The desired rho is the unique positive solution rho²+U²rho^6=D². Set shoulder X=(rho cos(phi),rho sin(phi),U rho³) and reflect its height for the southern half. This defines connected real-analytic open shoulders. Each shoulder has all Q ray labels 0<=U<=U_h(a,phi) exactly once and transversally. Including the cap centers and the common equator yields a complete embedded sphere. In particular the degree and radial monotonicity here pertain to actual point positions. No surface equation was used to synthesize these positions.

At the cap seam use the common chart r=a+.06x across zero. The first two derivatives of b vanish at zero and the shoulder position has the same full two-jet as the disk continuation. At x=1, D=R, D_x=D_xx=0, phi=-q, phi_x=phi_xx=0, U=0,U_x=-c,U_xx=0. Thus the two-jet is that of the radius-R sphere parametrized by phi=-q, zheight/rho³=c(1-x); the reflected hemisphere has the same two-jet in the oriented latitude. The equatorial circles and both of their material two-jets are preserved by the transformation X(x,q)->R_sigma X(x,q+sigma), where R_sigma rotates about the vertical pole axis. Poles are regular in Cartesian cap coordinates. Consequently the following time path consists of C² maps with continuous time dependence in the strong C² topology. Its regularity also includes spatially Lipschitz second derivatives.

Set sigmaN=3pi t/8 and sigmaS=5pi t/8, 0<=t<=1. Apply the displayed transformation separately to the northern and southern halves with their respective sigma. Each of the two images remains a graph over its own signed Q-ray labels and they agree on the equator. The whole movie is embedded. On each true disk the metric is identical at all times. At every time the entire sphere remains strictly inside |X|<1.8, so D0<3.6 by compactness. The two fixed material labels on the upper and lower at r=a,q=pi/2 start at distance 2(Z-a²). At t=1 their vertical separation alone equals 2(Z+a²/sqrt(2)), using cos(2q+2sigmaN)=cos(2q+2sigmaS)=1/sqrt(2). Any Euclidean motion including reflections preserves pairwise distances. Hence its optimal maximum discrepancy over material labels is at least half the change in this chord, which is a²(1+1/sqrt(2))>.83648>.23235 D0.

At a point of either shoulder, the mean curvature cannot vanish on any neighborhood. Otherwise analytic continuation on its connected open shoulder would make it vanish everywhere there, whereas its equatorial limit has absolute value 1/R. No seam point can have a minimal open neighborhood either. Therefore the complete image has exactly two points that both admit a minimal open neighborhood and have K=-4, namely the cap centers. This characterization uses only the geometric image, not the material labels. Their unordered principal lines lie in the same horizontal unoriented plane. If Delta is the angle between their unordered crosses, cos(4 Delta) is unchanged by arbitrary coordinate-axis choices, interchanging poles, or an ambient reflection. It is 1 initially and -1 at the end, because the physical cap-image yaw difference is sigmaS-sigmaN=pi t/4. Thus the two entire endpoint images are noncongruent. Their optimized Hausdorff distance is strictly positive: an approaching sequence of rigid motions has bounded translations by compactness of the images, and orthogonal parts have a convergent subsequence. Zero limit would give an exact congruence.

The terminal program computes all six true Cartesian derivatives by a second order differential algebra, including implicit azimuth/radius derivatives. For the unaltered baseline the 24x48 radial/physical angle error of the Gram matrix relative to its angle mean reaches 1.94376, and the sampled absolute principal curvature reaches 260.95. These values are diagnostics of this material word and rule out reporting it as a successful curvature or common-metric fit. Q-ray embedding alone does not prove a .1 D0 normal tube. The half-rotation movie is entirely isometric if the achieved static half-body metric becomes independent of q in its own specified material coordinates. Its common metric may then have a radial mixed coefficient. The current formula does not impose that condition.

Optional bounded radial shape changes in the included code replace R with R+(1-x)^3 A tanh(P(x,phi)), where P is any of the program's finite trigonometric polynomial fields and |A|<=.37. The resulting D is positive and <1.8 everywhere, and the equatorial two-jets are unchanged. All geometric statements above continue to apply for these exact changes. They leave U and phi unchanged.

## Exact scope, source and independent root checks

This is R1495. The particular baseline has no optional controls, with exact rational a=7/10, Z=47/50, dr=3/50, c=6/25 and R=71/50. The optional family retains those constants, uses finite real coefficients, positive integer kq and |A|<=37/100. Other unrestricted opt values accepted by the numerical helper are not covered by this theorem. All angles in the definition use mathematical pi.

The complete standalone evaluation modules are [enneper_jets.js](../scripts/r1495/enneper_jets.js), [enneper_star_half.js](../scripts/r1495/enneper_star_half.js), and [enneper_closed_movie.js](../scripts/r1495/enneper_closed_movie.js). The last gives the Cartesian disk charts (including both regular poles), both annular charts and the actual time path. Its capInSeamChart is the analytic disk continuation expressed in the common seam chart; only the proper disk side is part of the material domain. Values computed by JavaScript Number are numerical evaluations, not replacements for the exact implicit azimuth/radius definitions or interval certificates.

Root independently checked the global Q-ray coverage, all seam/tube qualifications, the pair-distance lower bound, and the image invariant. The 12027-byte complete original proof/source package is immutable Git blob 4ca2bf0e029240d33b808eb3ce0f7ed6480f0b00. Original full finite budgets are retained in [the complete two-window/Enneper ledger](../notes/2026-12-09-complete-two-window-physical-budgets.md).

Direct root execution of the actual three numerical modules compared all six seam derivatives at five times and five longitudes: maximum cap-shoulder discrepancy 1.532107773982716e-14; reflected equatorial discrepancy 1.1102230246251565e-15. The whole hard-disk Gram entries at both poles and other Cartesian samples differed from (1+u²+v²)² times identity by at most 4.440892098500626e-16. Three independent centered finite-difference checks with step1e-5 gave first-derivative discrepancies at most8.260682804461794e-9 and second-derivative discrepancies at most1.6864181021314373e-5. These checks validate the implemented charts and implicit six-jet evaluation; the continuous geometry assertions above follow from the exact argument.

## Paid weighted normal support on the complete hard-cap extension

For Q=diag(1,1,3), upward N and s=r², direct differentiation gives

m_Q=(QX dot N)/(N dot QN)
=(1+s)[(141/50)(1-s)+(s-7s²/3)cos(2theta)]/(3-2s+3s²).

For every r<=77/100 this is strictly greater than1/2. Subtracting half the positive denominator from the minimum numerator yields, on 0<=s<=3/7,
p1=33/25-(224/75)s²+(7/3)s³ >=27/35>0.
On 3/7<=s<=5929/10000 it yields
p2=33/25+2s-(424/75)s²-(7/3)s³.
Here 75p2'=150-848s-525s²<0, so its minimum is the last endpoint. Exact integer evaluation gives
p2(5929/10000)=2412189644425/75000000000000=96487585777/3000000000000>0.
The cap principal curvature magnitudes are2/(1+s)²<=2. Ambient rotations and reflection preserve these inequalities because Q commutes with them.

The weighted normal-flow criterion already proved in R1489 applies to a complete Q-ray sphere if its actual whole-body curvature bound C and pointwise m_Q obey C*tau<1 and m_Q>tau. Indeed Q(X+uN) dot N=QX dot N+u N dot QN stays positive for |u|<=tau; parallel surfaces keep degree-one Q-ray projections, and their radius along each ray increases strictly with u. This section pays those inequalities on the hard cap and its r<=.77 continuation, in particular for tau=.36. It does not pay either inequality on this shoulder. No cap-only support estimate is reported as a whole-surface reach.

## Why this finite analytic shoulder cannot have an exactly radial metric

There is a further exact restriction on the particular shoulder class defined above. Every finite optional control gives an immersion real analytic in a neighborhood of x=1, as well as on the connected open shoulder. The positive implicit radius and nonzero azimuth derivative give this analyticity up to and across the waist. Its waist two-jet is spherical, with nonzero circumferential normal curvature.

Suppose its three metric entries were independent of q. Set
ds=sqrt(E-F²/G) dx, theta=q+integral(F/G) dx, and lambda=sqrt(G).
This analytic change makes g=ds²+lambda(s)²dtheta² near the waist. In its orthonormal frame write the second form as (ell,m;m,n). The actual Gauss-Codazzi equations are
ell n-m²=K(s),
m_s=ell_theta/lambda-2lambda' m/lambda,
n_s=m_theta/lambda+(lambda'/lambda)(ell-n).
At the waist m=0 and ell=n=plus or minus1/R, independent of theta, so n is nonzero. Substitute ell=(K+m²)/n in the two evolution equations. Induction on s derivatives shows that every Taylor coefficient of m,n at this circle is independent of theta. Analyticity in a neighborhood of the waist therefore makes m,n and ell independent of theta on an open collar.

The first and second forms there are radial. The actual circular waist positions and tangent/normal frame determine the Euclidean realization: integrating the Gauss-Weingarten frame equations in s shows that theta shifts are precisely rotations around the original vertical axis, with the sign imposed by phi=-q. Hence X(x,q+alpha)=R_{-alpha}X(x,q) on this collar. Both sides are analytic on the entire connected open shoulder, so the identity continues there even if n later vanishes. Continuity then makes the cap-rim image a circle. This contradicts the actual Enneper rim, whose horizontal radius is sqrt(a²+a^6/9-2a^4 cos(4q)/3) and whose height is Z+a²cos(2q).

Thus no finite member of this analytic-at-the-waist control class has an exactly radial Gram matrix. This argument does not cover all C² shoulders, nor shoulders analytic only in their open interior without the requisite boundary analyticity, nor different boundary motions. It gives no finite ppm or1e-11 lower bound. The complete geometry construction remains valid, while a successful exact static-rotation construction must change the relevant input or regularity structure.

## A strict initial reach obstruction for this actual cap and diameter input

This obstruction uses true cap positions and normals, not sampled curvature. At time zero the surface contains opposite cap points X=(1757/3000,0,143/100) and -X, with their actual outward unit normals N=(-140/149,0,51/149) and -N. Direct rational arithmetic gives
v=|X|²=21491149/9000000,
d=X dot N=-2719/44700<0.

For a closed embedded C² boundary with reach at least tau, the two open interior tangent balls of radius tau at these points are contained in the bounded interior. This follows first for every smaller radius from the unique normal projection, and then by a limit. Their centers are plus or minus(X-tau N). The diameter of a bounded region equals the diameter of its boundary: a maximizing chord can be extended in its own direction until both ends reach the boundary. Hence
D0/2 >= |X-tau N|+tau.
If tau=D0/10 and D0<18/5, this would imply |X-tau N|<36/25=1.44, but d<0 gives |X-tau N|>=|X|>1.54. This is impossible.

More quantitatively, squaring the same necessary inequality gives
tau <= (D0²/4-v)/(D0-2d).
For D0>0 the derivative of the right side is (D0²/4-dD0+v)/(D0-2d)²>0. At D0=18/5 its exact value is1142658799/4990740000<.229. The actual D0 is at least2|X|>3.08, so the requested D0/10 exceeds.308. Equivalently reach>=D0/10 requires
3D0²+4dD0-20v>=0,
whose positive root exceeds4.0306.

Every optional bounded radial control allowed in this theorem retains these actual oriented cap jets and D0<3.6. It is therefore excluded by this exact inequality before any metric fitting. The same exclusion applies to any other closed completion retaining those oriented jets and that diameter bound. No central symmetry of the rest of the body is assumed. The cap weighted support bound above is consistent with this result: a successful global tube would require the missing shoulder conditions, which this cap/diameter input cannot satisfy. A continuation of this route must change its physical cap/diameter input, in addition to addressing the analytic waist obstruction and the whole metric.

## Current task status

This one actual strong-C² embedded movie has strict full-E(3) material displacement>.23235D0 and positive quotient Hausdorff image displacement. Its hard caps have exactly common metrics. The current whole body fails the sampled whole-metric test, and the exact interior-ball argument excludes reach>=.1D0 for this entire bounded-control cap/diameter class. Changing only the shoulder within that class cannot complete the task. No whole common-g tolerance, precision refinement, or final task mesh is claimed.
