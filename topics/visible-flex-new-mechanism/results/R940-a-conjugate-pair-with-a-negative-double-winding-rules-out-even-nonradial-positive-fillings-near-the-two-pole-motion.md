# A conjugate pair with a negative double winding rules out even nonradial positive fillings near the prescribed pole motion

**Proved.** For the [four-mirror thick motion](R940-the-common-jacobi-strips-fit-on-a-moving-thick-sphere-and-the-metric-agrees-to-all-orders-on-every-mirror.md), including the [centered collision](R940-a-scalar-reciprocal-equation-links-the-whole-mirror-to-the-rim-and-a-centered-collision-reverses-the-required-sign.md), there are two stronger exclusions.

1. Retain the rim motion. There is no $C^2$-continuous exactly isometric motion of strictly positive caps having their initial upward normal point sufficiently close to $(0,0,1.3162)$. This permits an arbitrary common metric on the caps, and no motion or material velocity is prescribed at that top point. In particular one cannot solve the open sectors by keeping the given pole region and changing the rest of the positive caps to a nonradial common metric. This is an obstruction to an exact motion, even one that is nowhere differentiable in time.
2. For **radial** metric extensions, no positive filling on both ends of this waist can meet the required reach ratio. The two pole heights would force diameter greater than $3.5$. Here there is no prior constraint on pole positions or normals, no symmetry assumption on the filling and no assumption that it comes from a convex support construction. Curvature at either pole may even vanish. The radial comparison is already a single-pose test.

Both statements concern the small-parameter range of the specified waist and band construction. The first obstruction has a strict first-order margin on the limiting rim. In particular passing it requires more than narrow changes of the second form with vanishing change of all the relevant first-order data.

## A conjugate pair and its only possible interior pole

Use $S=dN>0$, an oriented $C^2$ positive disk, and a $C^1$ infinitesimal bending $B$ with continuous rotation $\omega$ satisfying $dB=\omega\times dX$. Fix an interior point $P$ with normal $e$. In a positively oriented frame with last axis $e$ write
$$
 V=X-P,\qquad z=-V_3,\qquad h=V\cdot N,\qquad
 q=V_H/z,\qquad R=N/h,\qquad t=B-\omega\times V .
$$
Assume $h,z>0$ off $P$, as holds for a strictly supported disk. Define
$$
 f=\frac{V\cdot B}{z},\qquad
 \psi=-(B\times R)_3-z\,\omega\cdot R .                            \tag{1}
$$
These two functions jointly give a nonnegative Jacobian map in the physical orientation. Indeed the [reciprocal calculation](R940-a-scalar-reciprocal-equation-links-the-whole-mirror-to-the-rim-and-a-centered-collision-reverses-the-required-sign.md) gives
$$
 df=t_H\cdot dq,\qquad
 d\psi=-(t\times dR)_3,\qquad D^2_q(1/z)=\mathrm{II}/(zh)>0 .
$$
For the middle identity differentiate (1) using $d(\omega\cdot R)=\omega\cdot dR$ in distributions. The terms with $dz$ cancel by $dB=\omega\times dX$ and $dX\cdot R=0$. In particular $\psi$ is $C^1$ off $P$. The map to $q$ reverses orientation, since its area Jacobian in oriented surface area is $-h/z^3$. In $q$ coordinates
$$
 df\wedge d\psi=
 -\big\langle(\operatorname{cof}D^2_q(1/z))\nabla f,\nabla f\big\rangle
 \,dq_1\wedge dq_2.
$$
The physical Jacobian is therefore strictly positive wherever the differential of the pair is nonzero.

For the moment suppose $S(P)>0$. The winding of the oriented boundary trace of $(f,\psi)$ about every point off that trace is at least $-1$. To see this let $x$ be tangent coordinates, with $X-P=(x,-x^TS(P)x/2+o(|x|^2))$. If $b=B(P)_H\ne0$ then
$$
 (f,\psi)=\frac{2}{x^TS(P)x}
       \big(b\cdot x,-\det(b,S(P)x)\big)+o(1/|x|).
$$
The linear map here has negative determinant, $-(Jb)^TS(P)(Jb)$ for the positive quarter turn $J$. A small positive circle about $P$ thus winds $-1$ about any fixed bounded target. If $b=0$, the pair has a continuous limit
$$
 \big(-B(P)\cdot e,\ \omega(P)\cdot e\big).
$$
Indeed subtract the constant normal velocity and the rigid rotation $\omega(P)\times V$. The remaining velocity is $o(|x|)$, its rotation tends to zero, and $R_H=O(1/|x|)$. The two subtracted fields give exactly the two displayed constants.

Now excise a small disk around $P$. The boundary winding difference on the annulus is nonnegative, by the Jacobian sign. For example, integrate the pullback of a nonnegative smooth area form supported in a small ball about the target, of mass one, and use a primitive and Stokes. This yields the winding difference whenever the ball misses both traces, with the formula at $C^1$ regularity following by smooth approximation on the annulus. In the continuous case take a target different from the limit, then use local constancy of boundary winding for the exceptional target as well. This proves the bound, and also proves the stronger bound zero in the continuous case.

In that latter case, for a nonconstant pair the limiting value cannot lie in the unbounded component of the complement of the rim trace. Otherwise the entire component has winding zero. For a test ball in it avoiding the limiting value the same area argument shows the pair has zero differential wherever it enters the ball. Hence on the preimage of this component the map is locally constant away from its limiting value, and also at points mapping to that value. For the last assertion take a small connected neighborhood mapping into the component. Its image is connected and, apart from the limiting value, at most countable by local constancy and second countability. The preimage of the limiting value would then be both open and closed, proving the assertion.

## The negative winding on the real boundary

Use the period-$2\pi$ field $B=X_\theta=\eta E$ on the upper rim with $D$ pointing into the cap and $N=E\times D$. For $v$ the inward derivative of $\eta$, the old frame equations give $\omega\cdot N=-v$. The pair on this boundary is simply
$$
 f=\frac{\eta V\cdot E}{z},\qquad
 \psi=\frac{\eta e\cdot D+v z}{h}.                                 \tag{2}
$$
No shape entries appear. Here $\eta=J/\sigma$, $v=J'/\sigma$ in the waist coordinate. On the unaltered level take $P=(0,0,1.3162)$ and $e=e_3$. Run the [paired-trace verifier](../scripts/r940_verify_the_negative_double_winding_and_the_three_axial_exclusion_boxes.js), with no arguments and the same V8 mesh as in the [constant negative waist proof](R940-a-constant-negative-waist-with-four-long-geodesic-mirrors-and-a-supported-curve-of-inward-centers.md). It uses the same full between-node enclosures, $1.0518<\eta<1.05183$, $.29277<v<.29280$.

In the quarter from the weak to the strong ray the following are strict enclosures. The column numbers include the half-cells as in the original verification.

| Columns | Comparison |
| --- | --- |
| 0 through 3699 | $f<.70-.0258$ |
| 3700 through 4999 | $\psi>1.10+.0201$ |
| 5000 through 5769 | $f>.70+.0242$ |
| 5770 through 8192 | $\psi<1.10-.0126$ |
| all | $f>-.005$ |

Consequently the winding about $(.70,1.10)$ on the **whole** rim is $-2$. In the indicated quarter the positive vertical ray from the target is crossed with net multiplicity one from left to right. The half-turn repeats this traversal. On the two reflected quarters $f$ changes sign and $\psi$ does not, so they cannot meet that ray. Equivalently one can homotope the four successive pieces within the indicated half-planes. There is a uniform margin greater than $.012$ in maximum norm. It persists on the actual band by the first-order convergence of positions and frames in the earlier wave, flat strip, smoothing and collar arguments. It also persists for $P,e$ close to the displayed pair. Thus (1) already gives a stronger obstruction than the scalar signs for this choice of pole.

## Two nearby times suffice, even without a radial extension

Let the upper sector be replaced by a $C^2$ disk with strictly positive curvature all the way across its interior and a common metric at all times. Keep the given full rim and initial positive collar. Use any nearby times $0,\tau$ and set
$$
 X=\tfrac12(X_\tau+X_0),\qquad B=(X_\tau-X_0)/(\tau\pi/2).
$$
This $B$ is an exact infinitesimal bending of the **mean surface** by subtraction of the two metric identities. It is $C^1$ and its rotation is continuous by elementary frame algebra. No bound on its interior norm as $\tau$ decreases is needed.

The actual positive disk at time zero has a single-sheet Gauss map and is strictly supported by the argument for the [positive transverse port](R940-the-true-beta-rim-forces-global-support-and-uniqueness-of-a-common-positive-filling-and-both-material-mirrors.md). Indeed the normal trace has strictly increasing azimuth of degree one, lies below the equator and bounds the upper normal domain on its left. Gauss–Bonnet gives area $2\pi(1+v)<4\pi$, so there is exactly one sheet on that side and none on the other. The certified strict rim support permits the support-function extension of that argument. In particular for the vertical normal $e=e_3$ there is one point $P$, and $h,z>0$ off it. Alternatively for these last comparisons integrate the positive normal-radius tensor along the normal great arcs from $e$ to each normal in the upper domain, all of length less than $\pi$. At both ends projection onto the end normal gives strict support.

By $C^2$ continuity the mean surface has positive curvature for sufficiently small $\tau$, its upward normal point tends to $P$, and it has the same two strict comparisons relative to that point. Indeed near the point use strict positive curvature and off a neighborhood use compactness. This also proves the comparisons if the positive continuation is only specified from a shorter closed subcollar.

On the rim, the prescribed shift has angular speed $\pi/2$ in the period-$2\pi$ variable. For the pure shift the boundary values and first derivatives of this $B$ tend to those of the angular field. The additional small change of the plane waist curvature contributes $O(\varepsilon)$ there, including first derivatives. Here $\varepsilon$ is the amplitude of the genuine waist variation, taken after fixing the narrow waves. The bound follows by smooth dependence of the initial plane curve, the wave integrals and the frame equations on this one parameter. For the analytic angular continuations one can use the difference estimate on a smaller analytic strip in the waist proof, which is Lipschitz for the fixed initial analytic family. The smooth curvature steps are fixed in this estimate. Thus the mean-surface rotation on the boundary is also close to the angular one, since it is determined continuously by $dB,dX$.

If the upward normal point of the initial cap is sufficiently close to $(0,0,1.3162)$, the actual trace (1) on the mean surface still has winding $-2$ by the uniform strict margin. This contradicts the $-1$ bound for a bending. This proves the nonradial assertion. The same reasoning applies directly to any prescribed motion whose mean first jets and scaled difference first jets on this rim approach the indicated data. In particular no extension velocity at the interior point has been assumed.

## The value at a radial pole even when curvature vanishes there

For a radial regular pole with strictly positive curvature off the pole, assume $h,z>0$ on the punctured disk. Then (2) holds throughout, with $s$ now measured outward from the pole, $D=-X_s$, $v=-\eta'(s)$, and $\eta=s+O(s^3)$. We claim $(f,\psi)\to(0,1)$ even if the shape at the pole is only positive semidefinite.

Write $N_s=nX_s+mE$, $T=V\cdot X_s$, $b=V\cdot E$. On a radial geodesic
$$
 z''=nN_3,\qquad h'=nT+mb,\qquad b'=-mh .
$$
Here $T=s+o(s)$ and $N_3\to1$ uniformly. Put $L(s)=\int_0^s t n(t)\,dt$. Bounded shape gives
$$
 \sup_{t\le s}|h(t)|\le (1+o(1))L(s)+O(s^2)\sup_{t\le s}|h(t)|,
$$
so $h(s)=(1+o(1))L(s)$. Moreover
$$
 |b(s)|\le C\int_0^s L(t)\,dt\le Cs\int_0^s(s-t)n(t)\,dt\le 2Cs z(s).
$$
Thus $f=\eta b/z$ tends to zero. Finally $0\le K\le Cn$ by bounded positive shape, so the derivative of $\eta z'-\eta' z$ is $\eta(nN_3+Kz)=(1+o(1))s n(s)$. This gives $\psi=(\eta z'-\eta' z)/h\to1$. All estimates are uniform in angle. The continuous-case winding and unbounded-component tests therefore apply.

## Three exclusion boxes from first-order data and a short weak-end derivative check

At any zero of $f$ on the rim put $a=V\cdot D$. Since $V\cdot E=0$ there,
$$
 V=aD+hN,\qquad
 \psi=\frac{(\eta-va)e\cdot D-vh\,e\cdot N}{h}.
$$
Hence when $\eta-va>0$,
$$
 h\sqrt{1-v^2}+va>\eta\quad\Longrightarrow\quad \psi<1
 \tag{3}
$$
for every possible pole normal. This follows by the Euclidean two-component norm bound.

Consider the three boxes for $P$, with $H=P_3$ in the band frame,
$$
 (H_{\max},\rho)=(1.46,.07),\quad(1.52,.05),\quad(1.75,.005),
 \qquad H\le H_{\max},\quad |P_H|\le\rho.
$$
For any of these the condition $h>0$ at the weak endpoint gives $H>-.2$, since there $N\cdot X<.061$, $|N_H|<.46$, $N_3<-.89$. In this range $\eta-va>0$ even using $|X|<1.454$, $|P|<1.76$.

The same script tests each box in turn. Use the following three regions on the original quarter, together with their reflected copies.

* On columns 0 through 899 the unaltered $k<.453$ and $|X-He_3|<1.65$. In the actual narrow changes the only new visit near this end is the partner of B in the [eight-site calculation](R940-a-single-positive-jacobi-profile-pays-both-planar-mirrors-the-codazzi-moment-and-the-six-coordinate-hull.md). There the steep part only increases $1/k$ and the amplitude of the auxiliary shape change can be taken arbitrarily small. Thus we can use $k<.46$ and $|V|<1.73$. It follows in increasing angular arclength that
$$
 (V\cdot E)'=1-V\cdot((v/\eta)D+kN)>0,
$$
since $1.73\sqrt{.282^2+.46^2}<1$. All zeros of $f$ there are ascending.
* On columns 900 through 7899 the verifier gives $(X-He_3)\cdot E>\rho$ with gap $>.014$ in all three tests. Thus no zero is present. The reflected quarters give the opposite sign or the same sign according to the orientation.
* On the remaining columns put $c=\sqrt{1-v^2}$, enclosed by $[.95616,.95620]$. The script tests $(cN+vD)\cdot(X-H_{\max}e_3)>\eta+\rho$ with gap $>.0019$, and $(cN+vD)\cdot e_3>.206$. The unit length of $cN+vD$ and the height sign therefore give (3) at every zero in this part.

The value tests persist by uniform convergence of position and frames. In particular this strong-end argument needs no convergence of angular curvature at the self-reflected collision. At any zero of $f$ the possible upper-ray crossings from $(0,1)$ are therefore ascending in the first coordinate. If one reaches height $1$ or more, a vertical ray from $(0,1-\delta)$ for sufficiently small positive $\delta$ counts at least one such crossing and no descending crossings, giving strictly **negative** winding. Indeed the strong-end zeros are uniformly below 1 by (3), and the weak ones are simple. This contradicts nonnegative winding. If there is no such crossing, $(0,1)$ is in the unbounded component, contradicting the interior value at the pole. The pair is nonconstant by the middle-column test. This rules out all three boxes whenever the radial pole has the stated support properties.

## Why no assumed symmetry, support or pole position is needed for the two-end radial exclusion

First establish the single normal sheet as in the two-time argument. The Gauss area is $2\pi(1+v)<4\pi$. If the pole is critical one can count preimages off the rim normal graph and its single critical value. The larger count is one on the upper normal region and the other is zero by the oriented boundary and area argument. The Gauss map is open even at a possible isolated singular pole. Indeed the other preimages of its value are isolated in the punctured interior, hence countable. Take arbitrarily small coordinate disks about the pole whose boundaries avoid those preimages. In a ball about the singular value missing the image of such a boundary, nearby regular values attained inside this disk have strictly positive degree, so the ball lies in its image. Thus the singular normal is interior to the upper region, and cannot also have a regular preimage. This gives the continuous single inverse on the whole closed normal domain.

The normal graph has one point at each azimuth and lies below the equator, so the great arcs from $e_3$ to any interior or boundary normal remain in the upper region up to their endpoints. Along such an arc the positive normal-radius tensor gives strict support in both endpoint directions. In case the arc meets the possible singular value, take limits on its regular pieces and keep the positive contribution on a compact regular subarc. This proves $h,z>0$ relative to the point with normal $e_3$, whether or not this point is the material pole. Moving the origin slightly down from this point gives strictly positive support distance everywhere by continuity near it and compactness away.

Now a radial continuation agrees with the fixed collar and has a regular material pole. Both material reflections of the collar are intrinsic isometries of its radial metric. Compose each with the corresponding spatial reflection. This gives two isometric immersions equal on the collar. By the [positive-disk uniqueness argument](R940-the-true-beta-rim-forces-global-support-and-uniqueness-of-a-common-positive-filling-and-both-material-mirrors.md) they agree throughout. Indeed for the shape difference $D=S_1-S_2$ the two cofactor identities give $\int (h_1+h_2)\det D=0$ with the two strictly positive support distances just obtained. The inner boundary term on excising a shrinking disk tends to zero since the fields are bounded. The equal positive determinants off the pole force $\det D\le0$ with equality only when $D=0$ there. Thus continuity gives equal second forms everywhere, and the matching frame fixes congruence. In particular the pole is on the physical vertical axis, with vertical normal. It must be $e_3$ by the normal-domain description, so the preceding support applies to the material pole.

Apply the third box to the upper disk and its reflected version to the lower disk. Their pole heights in the two frames both exceed $1.75$, hence the physical diameter exceeds $3.5$. A principal curvature in modulus above $3.30$ persists on the middle waist at the weak end. The reach is therefore at most $1/3.30$, below one tenth of this forced diameter.

A way forward must change the rim data substantially in the tested first-order comparisons, change the elliptic continuation itself, or leave the hypotheses of these tests. In particular these arguments alone do not preclude a nonradial positive filling with a sufficiently different vertical-normal point or a filling with further regions of negative curvature.
