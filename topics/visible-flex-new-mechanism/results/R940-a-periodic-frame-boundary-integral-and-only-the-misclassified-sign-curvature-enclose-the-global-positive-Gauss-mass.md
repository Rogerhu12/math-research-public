# A boundary integral and the opposite-sign errors enclose the positive Gauss mass

On an oriented immersed periodic torus let $u,v$ denote material coordinates and $D=K\sqrt{\det g}$. For any union $U$ of registered grid rectangles, irrespective of how its cells were selected,
$$
\int_{T^2}D_+=\int_{\partial U}\omega+\int_U(-D)_++\int_{T^2\setminus U}D_+.
$$
Use the global oriented orthonormal frame starting with $e_1=F_u/|F_u|$ and put $\omega=-e_2\cdot de_1$. Direct differentiation of the orthonormal frame gives $d\omega=K\,dA$. The other two terms charge only the places where the signed curvature disagrees with the chosen mask. In particular $\int_{\partial U}\omega$ alone is a lower bound independently of every sampled sign.

Write $E=F_u^2$, $S=F_u\cdot F_v$, $G=F_v^2$, $J=\sqrt{EG-S^2}$ and $v_\perp=F_v-(S/E)F_u$. For the original quintic position $\omega_i=-v_\perp\cdot F_{ui}/J$. The actual positional conformal map scales the metric by $1/w^2$, where $w=1-2b\cdot F+|b|^2|F|^2$. Thus its frame connection is $\omega+*d\log w$. For $l=\log w$, the two components of $*dl$ are $(S l_u-E l_v)/J$ and $(G l_u-S l_v)/J$. A common positive spatial scale does not alter the connection. An odd normal support preserving the material Gauss map also preserves the signed Gauss measure. These last statements do not transport the numerical measure to a world operation which changes the Gauss map.

For the actual endpoint computation, a numerical midpoint chooses a periodic $154\times174$ mask on each surface. Its value serves only to select the trial domain. Opposite orientations cancel at every internal mask edge, including both material periods. On each remaining edge the original six interval Bernstein jets give an outward interval for the displayed one-form on a true one-dimensional segment. The only two-dimensional intervals accumulated are those for the opposite-sign density. Every original pixel has its own refinement allowance, so resolving an early small patch does not leave all later pixels at their initial hulls. The directed output is the boundary interval plus the opposite-sign interval, including all unresolved widths. The earlier direct integral on these surfaces left the positive masses overlapping.

## The actual endpoints have different positive curvature masses

The initial boundary integral lies in $[20.90899026462439,21.15078989706543]$ and its opposite-sign contribution in $[.00078054907870,.25311355510456]$. The terminal boundary integral lies in $[18.05742363672979,18.29813716614782]$ and its opposite-sign contribution in $[.00071804457537,.16032673116256]$. There were 916 and 862 surviving periodic edges respectively. Every sign error, including all wide local intervals, contributes to these bounds. The full material torus therefore has positive mass in $[20.90977081370302,21.40390345217006]$ initially and $[18.05814168130511,18.45846389731044]$ finally. Their strict separation exceeds **2.45130691639259**.

The [thick-surface comparison under arbitrary registration](R940-a-uniformly-thick-gauss-support-family-approaching-an-intrinsic-isometry-must-match-the-signed-curvature-measure-and-its-components.md) now applies to these actual surfaces. No sequence of regular changes preserving their material Gauss maps with the stated uniform derivative control and a fixed positive reach lower bound can attain common-metric errors tending to zero, even when both material registrations vary. This includes all uniformly bounded regular Gauss-support changes of these original endpoints. Ordinary quadrature is unnecessary for this conclusion. The mass separation itself does not specify a numerical relative tensor tolerance. A position-dependent conormal change or another deformation changing the Gauss map needs its own endpoint comparison.

The external directed endpoint intervals are preserved in run 48560325013, artifact 16412661765, SHA-256 `b5ee50d8f5abdabef3702368401776e4c607871b72596e75713553fa01fcc1ff`.

## A numerical tolerance from the perimeter of the initial mask

Use the ball-deficit kernel of the preceding comparison at intrinsic radius $s$, and write $\kappa=r^{-2}$, $c=s/r$, $a_s=1-c^2/30$, $b_s=1+c^2\cosh(c)/30$. For the initial mask $U$ one has
$$
 W_s(h_0)\ge \int_U K\,dA-(b_s-a_s)\kappa A_0-b_s\kappa\,A_0(\{d(\cdot,\partial U)\le s\}).
$$
Indeed the positive part of the signed ball deficit is at least its signed value times $1_U$. Interchanging its two integrals, away from the boundary strip the normalized radial kernel applied to $1_U$ lies between $a_s1_U$ and $b_s1_U$. Inside the strip its deviation from $1_U$ is at most $b_s$. With $m$ edges of total length $L_U$, the strip area is bounded by
$$
 \pi(2L_U s+4m s^2)\frac{\sinh(2c)}{2c}.
$$
Subdivide each edge into at most $1+\ell/(2s)$ pieces of length at most $2s$. Their midpoint balls of radius $2s$ cover the strip. The radial upper Jacobi bound controls each area for $2s$ below the injectivity radius.

The length test uses the largest 916 edge upper bounds on the entire initial pixel grid. Every oriented horizontal or vertical half-edge from a pixel vertex lies in its original knot rectangle. Its length is at most half the supremum of the corresponding conformally transformed tangent there, times the physical initial scaling. The full physical computation uses the initial size and reach to bound the area by the volume of the torus tube inside a world ball. Support Hessian bound $L$ and raw reach $R$ enlarge lengths by at most $1+L/R$ and areas by at most its square. If a common tensor error were at most one ppm, the end-to-end length factor would be below 1.000002, so the initial area bound also gives one joint area bound. Combining the lower bound for $W_s(h_0)$ with $W_s(h_1)\le b_sP(h_1)$ and the two-metric ball comparison yields an explicit lower bound on that relative tensor error. This requires only new initial tangent lengths; the directed positive masses and focal cover are reused.

For the actual endpoint pair, the initial 916 mask edges have total length below $73.510573$ before the normal support and below $113.328800$ after a regular support with $\|\nabla_{S^2}^2h+hI\|\le .13$. The raw initial diameter lies strictly between $2.58503851148$ and $2.58641502817$. Take candidate reach at least $.24$ at both ends and restrict to supports preserving their respective Gauss maps. This reach restriction follows from the required tube ratio for the odd supports with the unchanged initial diameter. The upper estimate on initial area is $468.312918$. With $s=9/65536$ the boundary strip has area below $.098004470$. After subtracting its contribution, the measured curvature and ball comparison retains a margin above $.7488821932$. The coefficient of the relative tensor error is below $1.191945\,10^{12}$. With any common positive tensor and any two material registrations, the error is therefore strictly greater than $6.28285\,10^{-13}$. This numerical lower bound excludes refinement to zero on this bounded support class. The one-ppm threshold is larger.

The directed perimeter and final scalar comparison are preserved in run 48562023209, artifact 16413880421, SHA-256 `1ff7830440325faa09b5e7d951472c9d9f6af4cb38e9c429d6814212c48db015`.


## How much affine anisotropy can remove the endpoint mass separation

For a compact embedded oriented surface in $\mathbb R^3$ with outward Gauss map $N$, let $\mu=N_\#(K_+dA)$. For almost every $v\in S^2$ the height $v\cdot F$ attains its maximum at a point with outward normal $v$. At a regular value of the Gauss map, that maximum has both principal curvatures of the same sign. The area formula gives $\mu=d\omega+\mu_{\rm exc}$ with $\mu_{\rm exc}\ge0$, where $d\omega$ is round area. Only this excess mass can be redistributed relative to the uniform spherical covering.

For an invertible ambient linear map $L$ of condition number $\kappa=\sigma_{\max}/\sigma_{\min}$ the spherical Jacobian of the normalized inverse-transpose map lies between $\kappa^{-2}$ and $\kappa^2$. In fact the endpoint values are $\sigma_{\min}^3/|\det L|$ and $\sigma_{\max}^3/|\det L|$. The image of the uniform measure under this map need not be uniform, but its Jacobian integrates to $4\pi$. The positive Gauss mass $P_L$ on the transformed surface therefore satisfies
$$
\kappa^{-2}(P-4\pi)\ \le\ P_L-4\pi\ \le\ \kappa^2(P-4\pi).
$$
A regular material Gauss-support change or a regular signed parallel preserving the normal leaves the entire measure $\mu$ available to this calculation. Changing the normal by a different spatially varying operation requires its own measure.

Use the two numerical endpoints above. For the transformed initial and terminal positive masses to agree, their affine condition numbers must satisfy
$$
(\kappa_0\kappa_1)^2\ \ge\
\frac{20.90977081370302-4\pi}{18.45846389731044-4\pi}>1.4160325.
$$
The last rational comparison uses $\pi>3.14159$ and monotonicity of the ratio. Thus $\kappa_0\kappa_1>1.1899716$ and at least one condition number exceeds $1.0908582$. An affine change of the terminal surface alone needs condition number greater than $1.1899716$. This is a necessary amount of affine deformation for exact common first forms on these two specific endpoints under arbitrary material registration. The conclusion uses their given directed positive masses, and supplies no new one-ppm lower bound. A regular support after the affine change also preserves its transformed positive mass.


The full attainable interval for this single scalar also follows from the normal count. Let $m(v)$ be the number of positive-curvature preimages of a regular normal and $\bar m(v)=(m(v)+m(-v))/2$. Regular pairs have full measure. An affine spherical Jacobian is positive, even, and integrates to $4\pi$. If $\bar m$ is constant, every invertible affine map gives that same total positive mass. Otherwise the masses under all invertible affine maps fill the open interval
$$
4\pi\big(\operatorname*{ess\,inf}\bar m,\ \operatorname*{ess\,sup}\bar m\big).
$$
To see that the ends of this interval are sharp, stretch by a factor $t$ along any regular axis $v$, leaving the other two world directions fixed. The Jacobian on input normal $u$ is $[t(1-(u\cdot v)^2+(u\cdot v)^2/t^2)^{3/2}]^{-1}$. Outside any two fixed polar caps this tends to zero uniformly. It has integral $4\pi$ and symmetry gives equal weight to the two poles. The compact regular Gauss inverse has a locally constant number of positive sheets near both poles. Therefore the mass tends to $4\pi\bar m(v)$. Approximating the essential extremes with regular normal pairs proves sharpness, including an unbounded upper endpoint if present. Continuity on the connected positive affine tensors gives every intermediate value. Positive similarities can then assign any prescribed total area without altering this mass.

In the stated endpoint enclosures, the initial mass is strictly between $6\pi$ and $8\pi$ and the terminal mass lies strictly between $4\pi$ and $6\pi$. Half-integer normal counts force some initial regular axis with $\bar m\le3/2$ and some terminal regular axis with $\bar m\ge3/2$. Both attainable intervals therefore contain $6\pi$ in their closures. Their scalar mass difference can be made arbitrarily small by separate unrestricted ambient affine maps, while preserving equal area by subsequent similarities. Whether bounded condition numbers suffice for a specified discrepancy, and whether these changed surfaces still meet the full physical tube and motion conditions, are separate questions.
