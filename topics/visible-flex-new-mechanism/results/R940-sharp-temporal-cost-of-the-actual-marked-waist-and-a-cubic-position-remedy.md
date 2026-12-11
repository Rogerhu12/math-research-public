# Optimal affine time cost of the marked waist and polynomial motions at a fixed metric

**Proved.** For the symmetry-exchanging ends of the [37-control design](../notes/R940-the-frozen-physical-center-on-enlarged-real-disks-and-full-spatial-time-tests.md), 36 straight pieces will not suffice at the waist, even with freely redesigned interior poses and a freely chosen static comparison tensor. In the following theorem we retain the **endpoint maps in their specified spatial frames**. With the actual central comparison metric, the necessary number of affine pieces at one ppm is at least 496. The matching minimax calculation motivates a polynomial design. One degree-eight physical polynomial passes the entire waist test with nine control times. Below we also derive a continuous-time test for the full interior. This addresses the time representation of the disks. The estimate does not extend automatically to their open interiors.

## Exact minimum for affine position interpolation

Consider two centrally symmetric plane waists with the same angular speed $C$ and normal angles $\alpha_0,\alpha_1$. Suppose the angles increase, satisfy $\alpha_i(\theta+\pi)=\alpha_i(\theta)+\pi$, and agree at every multiple of $\pi/2$ with the angle there. Define
$$
 A=\|\alpha_1-\alpha_0\|_\infty\le\pi/2,\qquad s_N=\sin^2(A/(2N)).
$$
Use the doubled disk chart with waist transverse derivative $L e_z$. In the waist test consider the two-dimensional Gram matrix at every point of that circle. Require the end maps and the time breakpoints to be attained and interpolate **positions** affinely on each of $N$ intervals.

* Against the fixed diagonal comparison $(L^2,C^2)$ the best maximum relative error is $s_N$ if each breakpoint has angular speed $C$.
* Allowing an arbitrary stationary comparison tensor, the best error is $s_N/(2-s_N)$, even if the intermediate speeds are free and the intermediate tangent directions are allowed in three dimensions.

For the lower bounds fix a material angle attaining $A$. The list of normalized nonzero angular derivatives at the breakpoints joins two points at spherical distance $A$ on the unit sphere. One adjacent pair must make angle $\beta\ge A/N$. In the first problem the squared relative speed at the corresponding midpoint equals $\cos^2(\beta/2)$.

For the second problem write $w=g_{\theta\theta}^{1/2}$ at the selected point. If the error is $\epsilon<1$, then both velocities have norm at most $w\sqrt{1+\epsilon}$. For $\beta\le\pi/2$ their mean has norm at most $w\sqrt{1+\epsilon}\cos(\beta/2)$. For larger angles the squared norm of the mean is at most $w^2(1+\epsilon)/2$, still at most $w^2(1+\epsilon)(1-s_N)$. The lower bound on the relative Gram at the midpoint now yields $1-\epsilon\le (1+\epsilon)(1-s_N)$. Larger errors need no separate argument.

For equality take the centrally symmetric primitive of $C(-\sin\alpha,\cos\alpha)$ with
$\alpha=(1-j/N)\alpha_0+(j/N)\alpha_1$ at knot $j$. Half-turn antisymmetry ensures closure. Keep the same vertical first derivative, for instance by using product cylinders near the waist. Every squared angular speed divided by $C^2$ lies between $1-s_N$ and 1 by the chord formula. In the second problem take $g_{\theta\theta}=C^2(1-s_N/2)$ and leave the transverse component unchanged. These bounds are attained. The intermediate planar curves are strictly convex for positive endpoint turns, since the cross of the interpolated velocity with its derivative is a positive combination of the endpoint turn rates with nonnegative cosine factors.

## Consequence for the 37-control sphere

Use the end map obtained from the initial one by increasing longitude by $\pi/2$ and rotating space by $-\pi/2$. For the arclength harmonics of the initial waist,
$$
 \alpha_0-\alpha_1=\sum_{j\ {\rm odd}} w_j\sin(2j\theta)/j .
$$
The first sine coefficient implies $A\ge\pi|w_1|/4$. The saved first coefficient exceeds $1.26161$. The [regeneration script](https://github.com/Rogerhu12/math-research-public/blob/8e2e414ef65a281e303c793d7d6ce2af6ec92ac4/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/8e2e414ef65a281e303c793d7d6ce2af6ec92ac4/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48880689466 records $1.2616107488277093$ in HALF_TEST. The same number is obtained directly as rows[0,0] of half-1.npz, SHA-256 df785c2ca8347dd805369d9bdc535fc63919d32936eb0d10131c2c38964468c0 in archive 16573706414 SHA-256 fbc39fba492499f8bc633e49913ee0488f942fdebbf482255698902af13a2aa1. Consequently $A>.99086$. At $N=36$ the first bound exceeds .00018937, and the second exceeds .00009469. At one ppm the two necessary counts are respectively
$$
 N\ge \left\lceil\frac{.99086}{2\arcsin(.001)}\right\rceil=496,\qquad
 N\ge\left\lceil\frac{.99086}{2\arcsin\sqrt{2\cdot10^{-6}/(1+10^{-6})}}\right\rceil=351.
$$
The first applies to the actual constant-speed node waists and their equal-speed central metric. These statements do not cover moving spatial frames at the ends or nonaffine temporal interpolation.

## Cubic positions with a fixed target

Take the same continuously interpolated angle $\alpha(t)$ and its centrally symmetric arclength primitive. On each of $n$ equal time intervals interpolate the **physical positions** at local fractions $0,1/3,2/3,1$ by the cubic through those four values, keeping the transverse first derivative unchanged. This uses $3n+1$ physical maps. Write $V(t)$ for the ideal unit tangent and $P(t)$ for its cubic interpolant. Angular differentiation commutes with interpolation. In local time the fourth derivative of $V$ has norm at most $(A/n)^4$. Apply the scalar interpolation remainder in the direction of $P-V$ at each test point. The maximum absolute value of
$$
 u(u-1/3)(u-2/3)(u-1)
 =((u-1/2)^2-1/4)((u-1/2)^2-1/36)
$$
on $[0,1]$ is $1/81$. Thus with $b=(A/n)^4/1944$ we have
$$
 |P-V|\le b,\qquad \big||P|^2-1\big|\le 2b+b^2.
$$
The latter is the full relative Gram error on the waist. At $n=9$ it is below $.955\cdot10^{-6}$ even with $A=\pi/2$. It goes to zero at fourth order with **the same** angular law, geometry constants, time interval and comparison. Coordinate-axis symmetries are preserved. For a half-time design agreeing exactly with the central pose one can instead use ten pieces with a break at half-time, giving less than $.627\cdot10^{-6}$.

The waist argument only requires the angular and transverse first jets. The remaining disk fields at these same times can therefore be varied independently subject to matching the jets. Checking the entire tensor and both sides of the normal tube in the interior is still required.

## Only eleven controls with quintic time pieces

Use one quintic on each half with six equally spaced nodes, sharing the central pose. For $y=(2u-1)^2$ the absolute node product on a local unit interval is
$$
 \left|\prod_{j=0}^5(u-j/5)\right|
 =|(y-1)(y-.36)(y-.04)|/64\le .00128.
$$
For $y\le .04$ bound the numerator by $.36\cdot .04$, and on $[.04,.36]$ use $.16^2$. For $.36\le y\le .84$ use $.32^2\cdot .8$, and on $[.84,1]$ use $.16\cdot .48\cdot .96$ since $(1-y)(y-.36)$ is decreasing there. The sixth derivative argument now gives $b\le .00128(\pi/4)^6/720$, hence the complete waist error is below $.835\cdot10^{-6}$. Under subdivision the same argument yields sixth order. In particular the time representation at the waist can be far smaller than the existing 37 controls while leaving degrees of freedom on the open disks.

## A single polynomial compatible with the quarter symmetry

For an even degree $d$ use $s=1-2t$ and the Lobatto points $s_j=\cos(j\pi/d)$, interpolating physical positions. The node polynomial is $2^{1-d}(s^2-1)U_{d-1}(s)$ with $U_{d-1}(\cos x)=\sin(dx)/\sin x$. Its absolute value on the whole interval is at most $2^{1-d}$. The unit tangent derivative of order $d+1$ in $s$ has norm at most $(A/2)^{d+1}$. The entire waist bound therefore holds with
$$
 b_d=\frac{2^{1-d}(\pi/4)^{d+1}}{(d+1)!}.
$$
All of these are upper bounds in exact arithmetic for the same angular prescription, with the same comparison metric.

|degree|controls|upper bound for $2b_d+b_d^2$|
|---:|---:|---:|
|6|7|$2.287\cdot10^{-6}$|
|8|9|$4.897\cdot10^{-9}$|
|10|11|$6.865\cdot10^{-12}$|
|12|13|$6.786\cdot10^{-15}$|
|14|15|$4.983\cdot10^{-18}$|

The ideal angle law and the discrete nodal set respect quarter exchange under $s\mapsto -s$. Uniqueness of the interpolant preserves that identity. In particular, let $P$ act by the quarter shift and inverse spatial rotation and let $P^*$ denote the induced action on Gram matrices. For any degree-$d$ physical polynomial with this symmetry, write
$$
 Y(s)=S(s^2)+sZ(s^2),\qquad PS=S,\quad PZ=-Z.
$$
With $G(s)=dY(s)^T dY(s)$ and $g=G(0)$, the two regularized tests
$$
 \frac{G(s)-P^*G(s)}{2s}=dS^T dZ+dZ^T dS,\qquad
 \frac{(G(s)+P^*G(s))/2-g}{s^2}
 =\frac{dS^T dS-g}{s^2}+dZ^T dZ
$$
are polynomials in $s^2$, including their values at zero. Both vanish for an exact solution. These identities permit a simultaneous price for the leading odd and even residuals, while the actual full tensor has to be checked separately. The high order waist estimate uses the specified nodal angle law. It need not hold when those coefficients are released in a numerical joint fit.

### Strict image change near the initial and final knots

There is a useful witness even when the two prescribed end images are congruent. For the Lobatto law let $p(s)$ interpolate the unit tangent at any angle, and project onto its exact value at $s=1$. The scalar function being interpolated is $f(s)=\cos(\omega(s-1))$ with $|\omega|\le\pi/4$. At the right endpoint of the interpolation interval the scalar error derivative is
$$
 f'(1)-(I_df)'(1)=
 \left(\prod_{s_j\ne1}(1-s_j)\right)\frac{f^{(d+1)}(\xi)}{(d+1)!},
 \qquad -1<\xi<1.
$$
This follows by subtracting the appropriate multiple of the node polynomial to produce a double zero at 1 and applying Rolle's theorem with multiplicity. Since $d$ is even, the derivative on the right has one strict sign, depending only on $d$, whenever $\omega\ne0$. Thus $\partial_s|p|(1)=(I_df)'(1)$ has the opposite strict sign there, and vanishes where $\omega=0$. The two ends have distinct velocity fields on an open interval. Integration proves a nonzero one-sided derivative of the waist length. By reversal the same holds at $s=-1$.

Consequently, for any extension by mirrored embedded disks satisfying the [mirror recovery hypotheses](./R940-the-saddle-sign-recovers-the-moving-oval-from-any-closed-mirrored-image-without-a-common-metric.md) near the ends, the image changes at all sufficiently late nonterminal times. If the terminal half-chord witness is strictly above $.3D_0$, it stays so at some of those same times. This argument requires no bound on the tiny unmarked distance beyond strict positivity.

The ideal limiting angle law itself also changes the unmarked waist. In constant-speed angle, its first nonconstant curvature harmonic has amplitude $|s w_1|/C$, a Euclidean invariant of the oval since arclength origins and orientations only change phase or conjugate the coefficient. It differs from its initial amplitude for every $|s|<1$. Thus under the same recovery hypotheses an exact extension of the limiting law has noncongruent images as well.

## Full-interior time checks for this representation

Here is a finite conversion for physical position polynomials on an entire disk. It does not need an angular law. Suppose $Y(s)$ has degree $d$ and the target $g$ is fixed. If the relative Gram error on a given material set is at most $a$ at $s_j=\cos(j\pi/n)$ for $0\le j\le n$ and $n>2d$, then throughout that same material set and all times the error is at most
$$
 a\sec(d\pi/n).
$$
For example, with 13 physical controls it suffices to check 49 Lobatto test times to within $10^{-6}/\sqrt{2}$, provided the spatial bound is valid everywhere. If $P$ preserves that set and $g$, reversal reduces these to the first 25 times. No frame or maximizing material direction has to be continued in time.

Indeed, for a real polynomial $p$ of degree $\le k<n$ let $M$ be its uniform norm on $[-1,1]$. If $M>0$, $p(\cos x)/M$ is a real trigonometric polynomial bounded by 1. After sign change and translation it has value 1 at zero. On $|x|\le\pi/k$ it is at least $\cos(kx)$ when $k>0$. To see this directly, subtract $\cos(kx)$. The difference has a double zero at zero and alternating weak signs at $j\pi/k$ for $1\le j\le 2k-1$. Equality at such a point is a zero of multiplicity at least two since both functions have derivative zero there. Unless the difference vanishes identically, these points and the intervening intervals account for at least $2k-2$ zeros counting multiplicities, one for each intervening closed interval. A negative value on $(0,\pi/k)$ adds one more between that value and $\pi/k$, including a possible second use of the zero at $\pi/k$. This contradicts the degree bound of $2k$ zeros in a period after the double zero at zero is included. Reflection proves the other side. The nearest uniform angular sample to a maximum is within $\pi/(2n)$, proving $M\le\max_j|p(s_j)|\sec(k\pi/(2n))$. Apply this with $k=2d$ to the relative quadratic form along each **fixed** material direction.

The same estimate applies to the time tube tests. For a positive-definiteness check on a symmetric matrix polynomial $B(s)$ of degree $k$, enclose all samples between time-independent matrices $B_-$ and $B_+$ in quadratic-form order. For $n>k$ a sufficient test is
$$
 B_- - \tfrac12(\sec(k\pi/(2n))-1)(B_+-B_-)\succ0,
$$
by centering at $(B_++B_-)/2$. The two bounds may depend on the spatial cell. Use time-independent material frames with any removable polar factors cancelled. For $G$ the physical Gram matrix, $T=V\times U$, $q=\det G>0$, and $B_{ij}=T\cdot Y_{ij}$ with the corresponding second derivative scales, both strict focal inequalities are equivalent to
$$
 q^2G-R^2 B\operatorname{adj}(G)B\succ0 .
$$
This follows by conjugating by $G^{-1/2}$ and comparing squared eigenvalues. The horizontal cylinder condition amounts to $a=T_h\cdot Y_h>0$ and
$$
 q a^2-R^2 |T_h|^4>0 .
$$
Both displayed tests have degree at most $10d$ in $s$, and $a$ has degree at most $3d$. At a pole divide $T_h$ and $Y_h$ by the same vanishing radial factor before the horizontal test. These statements reduce the time part of the tests, leaving spatial enclosures and the actual margins to be verified for each candidate.
