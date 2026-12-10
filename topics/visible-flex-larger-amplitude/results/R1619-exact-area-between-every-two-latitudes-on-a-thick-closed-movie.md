# R1619. Fixed area between every two latitudes and exact angular speed on a thick closed movie

**Proved on one physical input.** Use the exact initial [R1600 sphere](R1600-a-thick-dihedral-sphere-with-a-macroscopic-material-relabelling.md) and its unchanged metric $g$. There is a closed-surface movie continuous in spatial $C^2$ with reach at least $.329>D_0/10$, actual material distance at least $.664>.20243D_0$ after arbitrary rigid alignment, and genuinely different images. On the same movie the following are exact at every time:

* the whole metric on an open waist belt and two open polar disks;
* angular speed at **each label** on every ring;
* the area of **every** material band $x_1<x<x_2$, and zero circulation of the shear on every ring.

A second labelling of these very images has pointwise area form equal to the initial one, with the same three isometric open pieces. It need not have pointwise angular speed. In the first labelling both the signed shear and the transverse speed itself, after subtracting their initial values, have zero arclength mean on every ring. Pointwise equality of both functions on the intervening annuli and the required same-input refinement are open. [Moving physical two-jet fits](../notes/2026-12-10-r1619-true-rim-and-physical-position-fields.md) test those annuli.

Compare [R1201](R1201-a-spatial-return-with-the-prescribed-angular-metric-closed-ring-circulation-and-both-wall-areas.md), which preserves two half-wall areas on a different body, and [R1609](R1609-exact-angular-metric-and-transverse-energy-on-every-ring-of-a-thick-closed-motion.md), which preserves the mean **square** of transverse speed. The distinction matters even on unlabelled images.

## Why the energy prescription does not already give area

Let $E,F,G_*$ be the $xx,xq,qq$ entries. Write $D=\sqrt{E-F^2/G_*}$. With angular speed already matched, the band area density in $x$ is perimeter times arclength mean of $D$. At the rotational end of the **unpatched** R1609 prescription, $D$ is constant around each ring. Thus its area density is perimeter times the initial root-mean-square speed, never smaller than the initial area density. At $q=0$ and $\pi/4$ the initial shear vanishes and the first squared speed exceeds the second by $e^2(3a'^2/4+b'^2)$, by the metric identity of R1600. This is strictly positive on a nonempty interval. Hence even after arbitrary relabelling that terminal surface has too much total area for an exact isometry. The strict excess persists for the sufficiently small open-piece insertions of R1609 by continuity. No numerical ppm lower bound follows just from this strict sign.

## An equation with the pole cancellation built in

Keep $R,A,D_{\rm osc},\lambda$ exactly as in R1609, writing $D_{\rm osc}$ for its cosine height coefficient, and use the new center height $Z(0)=0,\ Z'=s v$ with $s=r^2$. We will construct $v$ without specifying the angular parametrization: both averages below are invariant under an $x$-dependent angular change since it adds only tangential velocity.

Use $c=\cos 2q,\ y=1-c^2,\ t=\alpha^2w$ and weighted average
$$
 [f]=\left\langle f\sqrt{1+ty}\right\rangle/M(t).
$$
Put $V=[y],\ U=[y/(1+ty)],\ Y=[yc^2/(1+ty)]$, all enclosed by the R1609 moment rule. Let $d=D/r>0$, and $d_0^2=[d_e^2]_e$ denote the initial squared average in the RMS sense. The subscript $e$ means the actual original data, including $v=L$ and the original angular weight.

Define the unknown $f=([d^2]-d_0^2)/s$ and write $d^2=d_0^2+s\,\delta$. The pointwise rationalization
$$
 2d_0(d-d_0)/s=\delta-s\delta^2/(d+d_0)^2
$$
shows the correct area equation is
$$
 f=\mathcal L(f)-\mathcal L_e(0),\qquad
 \mathcal L(f)=s\left[\frac{\delta^2}{(d+d_0)^2}\right]. \tag{1}
$$
Both losses are positive or zero. This scalar correction also allows the initial speed fluctuation to be kept in the calculation rather than attributing it to an integration error.

Here are explicit regular formulas for computing (1). Write
$$
 \rho=R'/r,\quad a_1=A'/r^3,\quad b_1=D_{\rm osc}'/s,\quad
 k=h/s,\quad b_*=b/s,\quad \gamma=\lambda'/\lambda=sT.
$$
In the scaled squared projection use
$$
 C=\alpha k[(v/L-\lambda)(2u+P)+2\lambda\gamma],\qquad
 J=\alpha(3a_1 k s/2+2 b_* b_1).
$$
The unaveraged squared transverse speed divided by $s$ is
$$
 d^2=(\rho+s a_1 c)^2+\tfrac14s^2a_1^2y+s(v+b_1 c)^2
           -s^2\frac{y(C+Jc)^2}{1+ty}.
$$

Thus $[d^2]=\rho^2+s(v_0+2v_1 v+v_2v^2)$ with
$$
 v_0=s a_1^2(1-\tfrac34 V)+b_1^2(1-V)
     -s(U C_0^2+YJ^2),\quad v_1=-sU C_0\,2\alpha b_*,
 \quad v_2=1-s U(2\alpha b_*)^2
$$
where $C_0=C|_{v=0}$. Use the larger root $v$ of this quadratic with right side $d_0^2+sf$, using the R1609 regularized difference $(u^2-\rho^2)/s$. Then
$$
 \delta=f+2(\rho a_1+v b_1)c+
    (\tfrac34s a_1^2+b_1^2)(V-y)
    +s\left(UC^2+YJ^2-\frac{y(C+Jc)^2}{1+ty}\right).
$$
The code factors the first harmonic by
$$
 \rho a_1+v b_1=\alpha\lambda
 \{k[(\lambda-v/L)u(u+2P)+\lambda\gamma(\gamma-2u-2P)]+v\gamma b_*\}.
$$
Consequently when $\alpha=e,v=L$ both this expression and $C$ vanish exactly. For the fixed-point test put $j=v_1+v_2v$ and use
$$
 \partial_f\mathcal L=
 \left[\frac{s\delta}{d(d+d_0)}
 \frac{v+b_1c-2s\alpha b_* y(C+Jc)/(1+ty)}{j}\right].
$$
This follows by differentiating the rationalization, since $dv/df=1/(2j)$.

## Directed validation

The [program](../scripts/r1619/area.py) uses the same propagation, analytic moment remainder, divided difference, tail barriers and tests of the two matrix inequalities and weighted support as R1609, with this replacement inside every meridian-amplitude box:

* Take $|f|\le b$, trying $b=.00028,.002,.012$. Require $v_2>0$, strictly positive discriminant and $v$, and strictly positive pointwise squared speeds. Require the right side of (1) to map this closed interval strictly inside itself, and the displayed derivative to have absolute value strictly less than one.
* For the two losses and the derivative use actual **interval panels**, independent of the moment quadrature. All integrands depend only on $c,y$. In $0\le2q\le\pi$ take $n=2,8,32,128$ equal panels as needed. Each of $c,y$ lies in the hull of its two endpoint enclosures on each panel, since $n$ is even. Average the resulting enclosures, including for the derivatives. The separate original weight, speed and squared average are used throughout for the original loss.
* Take the image interval for $f$; differentiate with respect to $x$ at fixed $f$ and divide the derivative of the loss difference by $1-\partial_f\mathcal L$. Substitute the resulting first jet in the root. This encloses the derivatives for **all** angle tests. The new height is integrated by the same positive interval increments as in R1609, with subdivisions in $x$ and $\alpha$ if necessary. The end enclosure for $s$ includes zero.

Contraction gives existence; the derivative test gives strict increase of the arclength mean speed in $v$ at this solution since $df/dv=2j>0$. That mean is convex in $v$ (average of norms of vectors affine in $v$). Thus two accepted increasing solutions cannot coexist. The local analytic branches join, with no continuation choice depending on the subdivisions. At $\alpha=e$ the original root gives $f=0$ and stays on the larger branch by the same discriminant check starting at the waist.

[Native checks](https://github.com/Rogerhu12/math-research-public/actions/runs/48600581572), Python 3.12, python-flint 0.8.0, 128 bits. AREA_FAMILY=$j$ covers $[ej/16,e(j+1)/16]$. Counts are accepted pieces including the infinite ray, angle tests including subdivisions, and maximum extra bisection depth in $x$ beyond the $1/512$ steps to 12. Digests are for area.json.

|$j$|pieces|tests|depth|SHA-256|
|---:|---:|---:|---:|---|
|0|6145|6145|0|f0031a47e7f2be6ef008e8063f6cf73d7c87cbf96ab23bb929b626dd00559d5d|
|1|6145|6145|0|bb460559050dbf1d23ac2683f6302c0a1bf7e9916bfaf49073f46da08675d589|
|2|6145|6145|0|4c5420a8b2cb68d08b4196526adcec2c90a90fc3a5ff994979da72244156538b|
|3|6145|6145|0|ab7f998343fc060dada4d8e029172687c912a7e619692980d2a257cf905ec6b9|
|4|6145|6497|0|1fb349a0f26668b3137936d49cb28ee2186e8ace79373ec8d9e78312b1cb43d0|
|5|6145|7167|0|262d4572bb24dfd7a0c8914d225ea5faceb2e29399c4778889203cc203bf34a9|
|6|6145|8143|0|21339ea763cf8f7642895103ba9b1c7a929616848bf00407e7a3a49774801d8b|
|7|6145|9823|0|12fb3e6c0f5538b80b63a5a7dec3c691b766420ec6967171d862ff3cf6a60d20|
|8|6145|10923|0|627122ea0edd4427e86fbb6f2d0d10f4a4872c554ae3e4c275c15bdd93c27ce4|
|9|6145|12905|0|ff910f3585d05ad59a15323b24d19a39611dab34e0cf5fafe1bba7c9898b76cf|
|10|6145|15095|0|2bba6e056a155fd40965069aee866d2094a16539859f46715a09c943e1a2e6c4|
|11|6145|17419|0|145b3bd80362286de9ea1bcfb3469581e6281e5dd81c0f7efc1caa98451e2844|
|12|6145|20155|0|2fe02e95b87733cee5ef6f469bd0d048c60de17c01ff48acb63ba4fe74d8c8b2|
|13|6145|26071|0|e455a1e5b387f7cd709a438ba434abe165f49f47a9956c958c7195d4fcc0bb18|
|14|6258|53081|0|011c03ff6a4a86521cc20631dfa67cd5d6d80ebb1c298db37766fa7f7b702e79|
|15|6445|101710|0|c08228b8fec86fc706a159bb88709af8e9a1427a0dce603540bd22fddb58ac29|

## Closure and exact open pieces

At the waist $f=0,v=L$ since both speeds are constant and equal; the root is even there. Thus the same Cauchy data and two-jet agreement hold as in R1609. At the pole $d_0^2\to B^2$. Equation (1) is regular analytic in the regularized tail inputs, including $s=0$, where both losses and their $f$ derivatives vanish. Therefore $f=O(s)$ and $v$ differs from the R1609 value by $O(s)$, also with scaled derivatives. This leaves the same limiting height Hessian $S_\alpha$ and uniform $C^2$ closure as in that proof.

Perform the R1609 insertion of the analytic Cauchy belt and elliptic disks for $S_\alpha$, including its perimeter normalization, now solving for the center derivative by the arclength mean of **speed** before matching the labels by arclength. The new scalar equation has positive derivative at the waist (one in the variable $Z_x$), so the same smooth dependence and small $C^2$ perturbation hold there. At the polar transition $1/3\le r/\epsilon\le 2/3$, with disk radius $\epsilon$, the same perimeter expansion gives
$\Delta\langle e_r\cdot J\rangle=o(\epsilon^3)$ through two scaled derivatives, for horizontal position $r e_r+J$ relative to the free family. The change in vertical oscillation is $o(\epsilon^2)$ in those norms. For trial center derivative $Z_r=\epsilon z$ the **pointwise** transverse square in radial coordinates is $1+O(\epsilon^2)$ through one scaled derivative, uniformly for bounded $z$, also differentiably in $z$. Thus the expansion of its square root has remainder $O(\epsilon^4)$ after the linear term. Twice the new mean speed discrepancy divided by $\epsilon^2$ has the same expansion as the old squared discrepancy divided by $\epsilon^2$:
$$
 z^2-c_\alpha^2(r/\epsilon)^2+o(1)
$$
in scaled $C^1$, with $c_\alpha$ of R1609. The negative branch stays uniformly simple. On the exact disk the derivative of the new mean with respect to $Z_r$ at the old derivative is $-c_\alpha r+o(r)$: dividing the pointwise derivative of the squared speed by twice the speed changes its half by only $O(r^3)$ by the inner estimates of R1609. Thus the chosen increasing branch in $x$ is the old derivative on the true pieces. Convexity again gives consistency. On each free interval the old derivative of the new free family is likewise preserved.

Matching arclength changes the map by the same small orders as in R1609. Only small constant height translations accumulate outside the transition regions. Thus both strict tube inequalities survive, giving the asserted reach by R1600. All the mirror and reversal arguments of R1609 apply, including the separation of the rotational free end from the initial image, and the material displacement. Shear has zero weighted mean by oddness, and the equality of mean speed gives every band area by integration.

Finally, in these arclength labels use any two nonnegative smooth even functions $a_0(x),b_0(x)$ with positive sum. Match instead the cumulative densities
$$
 \sqrt{G_*}\,(a_0+b_0D)
$$
to the initial ones from $q=-\pi/4$ by the unique increasing lift. Total masses agree, the densities transform as one-dimensional densities under such changes of angle, and on the three isometric pieces this is the identity. Away from the poles the inserted maps are smooth (use interior subdisks in the elliptic insertion); hence this change is continuous in spatial $C^2$. The fixed starting angle makes it commute with the terminal mirror there, by symmetry of both densities. Start with the identity at $\alpha=e$ and reflect the reverse path as before. The waist labels are unchanged. Taking $a_0=0,b_0=1$ gives the area-form assertion without changing any images.
