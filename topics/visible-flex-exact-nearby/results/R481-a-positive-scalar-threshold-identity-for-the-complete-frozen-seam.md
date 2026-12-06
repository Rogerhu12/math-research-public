# R481. A positive scalar threshold identity detecting the entire frozen circular seam

Fix every true disk of [R422](R422-two-pulse-positive-metrics-with-common-whole-cap-budgets.md), including its regular positive pole and the complete true boundary primitive $Q=Q_*$ of [R407](R407-complete-frozen-negative-mixed-curvature-attained-by-a-genuine-positive-cap.md). Use its inward coordinate $0\le y\le L$, angular radius $a(y)$, $v=a_y$, $b=v/a$, and $\langle u\rangle=\pi^{-1}\int_0^\pi u\,d\theta$. Normalize its true primitive by $q(0,\theta)=Q(\theta)$, with the same additive constant on all disks. Denote its positive circular curvature at the rim by $C_g$ and the frozen donor's by $C_*$.

For $m=Q(0)$, $M=Q(\pi/2)$, $x\in[m,M]$ and $l=L-.20$, put
$$
 V_g(x)=\int_0^l a^2K\langle(x-q)_+\rangle\,dy
 +\frac16\int_0^l(K+b^2)\langle(x-q)_+^3\rangle\,dy .
$$
All weights are positive on the strict interior. On the entire interval one has the exact identity
$$
 V_g(x)=\frac{a_*}2\langle C_g(x-Q)_+^2\rangle+
 \frac{b(0)}6\langle(x-Q)_+^3\rangle .                       \tag{1}
$$
The integrals already end at the earlier circle $a_y=.403$, at distance $<.238035$ from the seam. A supremum error $\epsilon_+$ in the collar primitive, clamped below by $m$, costs $<.220644\epsilon_+$ in the entire threshold curve. The frozen negative body supplies its target as two positive volume terms and a subtracted $b^2$ term in (5), with corresponding cost $<.669\epsilon_-$.

Replacing $C_g$ on the right by $C_*$ defines one fixed scalar target $V_*$. Then $V_g=V_*$ on $[m,M]$ if and only if $C_g=C_*$ on the whole material circle. The same genuine positive disks have strictly increasing $q(y,\cdot)$ between the two reflection axes at every strict interior radius. Thus the angular sublevel in either integral is a single initial interval on the symmetry quadrant, and its endpoint decreases weakly toward the pole.

On the fixed genuine metric, increasing a comparison primitive at every point decreases its volume expression at every threshold. If a trial obeys $q_{\rm tr}\ge m$ and $|q_{\rm tr}-q|\le\epsilon$ on $[0,l]$, its volume expression differs from $V_g$ in supremum norm on all of $[m,M]$ by at most $2.183\epsilon$. Replacing a trial by its pointwise maximum with $m$ preserves that error bound. The assertion concerns the entire threshold curve with one trial.

## Strict increase of the true boundary and interior primitives

In R407's [384-coefficient dyadic input](../notes/2026-12-05-a95a6ced-exact-384-mixed-cap-input.json), write $B_{384}=\sum_{j=1}^{384}b_j\sin(2j\theta)$ and $Q_{384}'=-a_*^2B_{384}$. With $\alpha=2\theta$, the quotient $-B_{384}/\sin\alpha$ extends to the two axes as a polynomial $\sum_{k=0}^{383}c_k\cos(k\alpha)$. Indeed $\sin(j\alpha)/\sin\alpha=\sum_{k=-(j-1),\,{\rm step}\,2}^{j-1}e^{ik\alpha}$, so each $c_k$ is a signed integer sum of the dyadic inputs.

The [integer checker](../notes/2026-12-06-e68bc6c3-matching-threshold/threshold.mjs) bounds the polynomial at 1025 nodes on $[0,\pi]$. At scale $D=10^{24}$ its angle step $\lfloor\lfloor D\pi\rfloor/1024\rfloor/D$ is within $2/D$ of $\pi/1024$. It uses the sine and cosine Taylor sums through degree nine. Both remainders are below $1/(100D)$ since the angle is below $1/300$. After rounding, the complex step differs from the unit rotation by less than $5/D$. Integer complex multiplication rounded toward zero costs less than $2/D$ in Euclidean norm. Induction through $2\cdot1024$ steps gives error at step $j$ below $10j/D$: the preceding approximate norm is at most $1+10j/D<1.01$. The between-node linear interpolation error is at most $(\pi/1024)^2\sum k^2|c_k|/8$. The [outward receipt](../notes/2026-12-06-e68bc6c3-matching-threshold/threshold.json) gives a uniform lower bound $.141745239196$ for the quotient.

R407 gives $\|(Q-Q_{384})''\|_\infty<.020582$ for weak derivatives. By reflection the derivative difference is zero at both ends of the quadrant. If $d$ is the distance to the nearer endpoint, its magnitude is at most $.020582d$. Since $\sin(2\theta)\ge4d/\pi$ and $a_*>1.14$, we get
$$
 Q'(\theta)\ge .168047047860\sin(2\theta),\qquad 0\le\theta\le\pi/2.      \tag{2}
$$
The exact odd-index endpoint sum $-a_*^2\sum_{j\ {\rm odd}} b_j/j$ for $Q_{384}$, the root-radius bracket of R422, and the full R407 oscillation error $.00000001823609$ give $.215333425580<M-m<.215333462055$. In particular $Q$ is one-to-one on the closed quadrant. Its inverse obeys
$|\theta_2-\theta_1|\le\pi\sqrt{|Q(\theta_2)-Q(\theta_1)|}/(2\sqrt{.168})$, by integrating (2) and using $\int_\theta^{\theta+d}\sin(2r)\,dr\ge\sin^2d$ for $0\le\theta\le\theta+d\le\pi/2$.

For fixed $0<h<\pi/2$ compare $q(y,\theta+h)$ and $q(y,\theta-h)$ on $0\le\theta\le\pi/2$. Both are genuine rotated solutions of the same radial metric. Their difference vanishes on the two sides by material reflection and half-periodicity and has common pole limit zero. Its rim difference is strictly positive in the open quadrant because $\cos(2(\theta-h))-\cos(2(\theta+h))=2\sin(2\theta)\sin(2h)>0$ and (2) orders the folded angles. As in the genuine sector comparison of [R410](R410-actual-nonumbilic-pole-and-fixed-complete-mixed-curvature-controls.md), the difference solves a homogeneous locally strictly elliptic equation without a zeroth-order term in the strict interior. A negative minimum would be attained inside, contradicting the minimum principle. The strict boundary difference and the strong principle now give positivity throughout the open quadrant. Any two distinct quadrant angles are the pair $\theta-h,\theta+h$ for admissible midpoint and half-distance. This proves strict angular increase at each strict radius, including comparisons with an endpoint. Interior $q_y=aA>0$ gives the asserted nesting in $y$.

## Exact all-angle conservation at every scalar threshold

Write $P=aC(y,\theta)$ and $p=q_\theta$. The genuine [Codazzi equations](R413-classical-root-curvature-and-strong-continuity-of-the-complete-mixed-chart.md) give
$$
 P_y=q_{\theta\theta}/a^2+bq_y,\qquad Pq_y=a^2K+q_\theta^2/a^2 .
$$
For any smooth $H$ and its primitive $J$, angular integration by parts on a strict circle yields
$$
 \partial_y\{\langle P H(q)\rangle-b\langle J(q)\rangle\}
 =a^2K\langle H'(q)\rangle+(K+b^2)\langle J(q)\rangle.          \tag{3}
$$
The $\langle H'(q)q_\theta^2\rangle/a^2$ terms cancel exactly. Also $b'=-K-b^2$. Taking $H(u)=(x-u)_+$, $J(u)=-(x-u)_+^2/2$ gives
$$
 a_*\langle C_g(x-Q)_+\rangle+\frac{b(0)}2\langle(x-Q)_+^2\rangle
 =\int_0^l a^2K\,\langle{\bf1}_{q<x}\rangle\,dy+
 \frac12\int_0^l(K+b^2)\langle(x-q)_+^2\rangle\,dy.              \tag{4}
$$
Indeed smooth approximations with bounded first derivative pass through (3) on closed strict bands. On every strict circle the level has angular measure zero by angular monotonicity and the two reflections. Uniform boundedness on the truncated band allows dominated convergence; the classical root trace of R413 and $q(0)=Q$ give the root boundary term. Alternatively one can obtain (1) directly from (3) using $H(u)=(x-u)_+^2/2$ and $J(u)=-(x-u)_+^3/6$, both continuously differentiable. Formula (4) integrates from $m$ to $x$ to give (1).

For the outer cutoff, the shape bound $H_0=7.27$ and Gauss positivity imply $K/H_0\le A\le H_0$. Let $q_p$ be the single pole value. Along the meridian from the maximum of $Q$,
$$
 q_p-M\ge H_0^{-1}\int_0^L aK\,dy
   =(1+v(0))/H_0>.21 .
$$
Here the regular pole has $v(L)=-1$, and [R471](R471-averaged-shape-transfer-for-the-genuine-double-pulse-family.md) gives $.567<v(0)<.568$. Concavity and $|v|\le1$ give $a(y)\le L-y$. Thus $q_p-q(y,\theta)\le H_0(L-y)^2/2\le.1454$ on the final $.20$ of arclength. Every threshold used above is strictly below every value of $q$ there. All terminal terms of (3) vanish already at $l$, before the polar coordinate singularity.

## Exact recovery and numerical cost for the full threshold curve

The third distributional derivative in $x$ of the difference of the two sides defining $V_g-V_*$ is the signed measure
$$
 a_*\,Q_\#\big((C_g-C_*)\,d\theta/\pi\big)
$$
on $(m,M)$, with material measure taken on a full period. Both rows and $Q$ obey the same reflections. The measure is twice the pushforward from $[0,\pi/2]$. Equation (2) makes $Q$ a homeomorphism there. Vanishing of this measure annihilates the integral of $C_g-C_*$ on each interior material subinterval; continuity gives equality there and at both axes. The converse is immediate in (1). No derivative of measured data is needed to define $V_g$ or $V_*$.

For $q,q_{\rm tr}\ge m$, both positive parts are between zero and $M-m<.216149$. Their difference is bounded by $\epsilon$ and the difference of their cubes by $3(.216149)^2\epsilon$. R427 and R471 give
$$
 \int_0^l a^2K\,dy\le(\max a)(v(0)-v(l))<1.31(1.568).
$$
R422 supplies $K=.025$ for $y\ge.72$ and $L>1.12$, so $l$ lies in the regular spherical region and $b(l)=-\sqrt{.025}\cot(.20\sqrt{.025})>-5$. Therefore
$$
 \int_0^l(K+b^2)\,dy=b(0)-b(l)<5.5 .
$$
The common scalar error gain is bounded above by $1.31(1.568)+5.5(.216149)^2/2<2.182561073053$. Positivity of both weights proves the stated pointwise ordering for lower and upper trial primitives after clipping to $m$. Changing the metric also changes these weights. Establishing $V_g=V_*$ for an actual permitted metric remains necessary for the complete seam.

## Localization to the expanding-radius collar

On the **same** selected R422 metric, the rotational disk has circular curvature $\sqrt{1-v^2}/a$ and radial curvature $aK/\sqrt{1-v^2}$. Normalize its true primitive to $m$ at the rim. Since $Q\ge m$, the R399 primitive comparison gives, simultaneously at every material angle,
$$
 q(y,\theta)\ge m+\int_{v(y)}^{v(0)}\frac{a(v)\,dv}{\sqrt{1-v^2}}.
$$
This comparison uses the regular pole and the constant-input disk of the identical metric. While $v>0$, $a(v)\ge a_*>1.1498$. R422 gives $v(0)>.56709$. At the unique $y_c$ where $v=.403$, the integral exceeds $.21634805$ by integrating the first six positive binomial terms of $(1-v^2)^{-1/2}$ on $[.403,.56709]$. As $M-m<.216149$, no integrand in (1) or (4) is supported beyond $y_c$. R427 gives $K>2.494$ on $[.18,.43]$. If $y_c>.18$, then $a\ge1.14$ until that crossing, so $y_c<.18+(.568-.403)/(2.494\cdot1.14)<.239$. The same bound trivially holds if the crossing is earlier.

On this shorter interval, $\int a^2K\,dy<1.31(.568-.403)$ and $\int(K+b^2)\,dy=b(0)-.403/a(y_c)<.5-.403/1.31$. Thus if a trial is clamped below by $m$ its uniform error $\epsilon$ on the true collar $0\le y\le y_c$ costs at most
$$
 \left[1.31(.568-.403)+\tfrac12(.216149)^2(.5-.403/1.31)\right]\epsilon
 <.220644\epsilon
$$
in the entire curve (1) evaluated only through $y_c$. The [rational arithmetic](../notes/2026-12-06-e68bc6c3-matching-threshold/collar.mjs) and its [receipt](../notes/2026-12-06-e68bc6c3-matching-threshold/collar.json) check the strict numbers. The restricted field in this formula is the interior of the genuine full-cap solution; its values can depend on the rest of the metric.

## A common radial coordinate for the positive volume weights

Set $\sigma=-b$, $\sigma_0=-b(0)$, $r=a^2$ and $\mu=rK/(K+\sigma^2)$. Then $\sigma_y=K+\sigma^2>0$ throughout the open disk, with common range $[\sigma_0,\infty)$, and
$$
 \mu=r+\frac{\sigma}2r_\sigma,\qquad
 \sigma^2r(\sigma)=\int_0^\sigma 2z\mu(z)\,dz .
$$
In particular $\int_{\sigma_0}^0(-2z)\mu(z)\,dz=v(0)^2$ and $\int_0^\infty2z\mu(z)\,dz=1$, since $\sigma^2r=v^2$. Away from zero, $0<\mu<r$. The second positive volume measure in (1) is exactly $d\sigma$, while the first is $\mu\,d\sigma$. The cutoff $\sigma=-.307$ is common to all R422 metrics: there $v=.307a<.403$, so the previous localization applies. Thus the entire response can be measured using
$$
 V_g(x)=\int_{\sigma_0}^{-.307}
 \left[\mu(\sigma)\langle(x-q)_+\rangle+\tfrac16\langle(x-q)_+^3\rangle\right]\,d\sigma .
$$
In particular, in these variables all direct weight dependence occurs in one positive scalar density on a common interval strictly before the maximum of $a$. Modifying a later density can still change the true potential on this interval.


On the actual active interval $v\ge .403$, let $\rho=dy/(a^2d\sigma)=(r-\mu)/(\sigma^2r^2)$. The complete interior Codazzi flow in this common coordinate reads
$
 r_\sigma=2(\mu-r)/\sigma,\qquad
 q_\sigma=(\mu+\rho q_\theta^2)/P,\qquad
 P_\sigma=\rho q_{\theta\theta}-\sigma q_\sigma .
$
At fixed $(r,q,P)$ each right side is affine in the scalar control $\mu$. The coefficient of $\mu$ in $q_\sigma$ is $(1-q_\theta^2/(\sigma^2r^2))/P$. The angular-translate comparison in the [R471 supplement](../notes/2026-12-06-e68bc6c3-matching-full-sides/interior-latitude-prices.md) gives $|q_\theta|\le.237$. Here $|\sigma|r=va>.403(1.14)$ at strict earlier radii, and $P<1.31(7.27)$. Thus that coefficient exceeds $.0769$ throughout the true active collar. This is an instantaneous coefficient of the full system; the state and $r$ also evolve when its control is changed.

## The very same target from the actual negative body

Use arclength $s$ from the frozen negative waist to its true root, continuing in the inward direction of the positive cap. Orient the negative tensor by $C_->0$ and normalize its Codazzi primitive $q_-$ at the root to $Q_*$. The inward mixed entry supplies $\partial_\theta q_-=a^2B$ in this orientation, since R407 prescribes the opposite, outward entry on the positive disk. Formula (3) uses only Gauss and Codazzi and holds along the same smooth strict negative band even though $K<0$. R392/R395 give $a(0)=1$, $v(0)=0$ at the waist, $a\le a_*<1.15$, and the actual negative shape bound $H_-=6.866$. The waist mixed row vanishes identically, so $q_-$ has one value $q_w$ there. Reflection makes its mixed row zero on the whole axis $\theta=\pi/2$. Thus along that meridian $A=K/C_-<0$ and
$$
 q_w-M\ \ge\ H_-^{-1}\int_{\rm neg}a|K|\,ds
   =v_*/H_->.0825,\qquad v_*=a_s\big|_{\rm root}>.567 .
$$
By $|\partial_sq_-|\le1.15 H_-$ all thresholds already vanish on $0\le s\le .01$. Throughout the band $q_-\ge m$. Indeed the angular minimum is Lipschitz in $s$. Its derivative almost everywhere is $\partial_s q_-$ at an angular minimizer (use compactness of the minimizing circle and the two one-sided difference quotients). At each minimizer $q_\theta=0$, hence $\partial_s q_-=aK/C_-<0$ on every strict negative radius. The minimum therefore decreases to $m$ at the root.

With $u_\pm=(x-q_\pm)_+$, the comprehensive target equality is the following **positive volume comparison** for every $m\le x\le M$:
$$
 \int_{\rm neg}a^2|K|\langle u_-\rangle\,ds+
 \frac16\int_{\rm neg}|K|\langle u_-^3\rangle\,ds
 =
 V_g(x)+\frac16\int_{\rm neg}b^2\langle u_-^3\rangle\,ds .        \tag{5}
$$
Specifically $V_*$ always equals the left side minus the last term. To see this, use $H(u)=(x-u)_+^2/2$, $J(u)=-(x-u)_+^3/6$ in (3) and integrate from the waist toward the root. The initial term vanishes by the axial estimate. The final term is exactly $V_*$ by the common radius, slope, primitive and positive-orientation donor row at the seam. Strict bands exhaust the endpoints, where all fields used in the boundary expression have their established continuous traces. Identity (1) and injectivity of the threshold transform prove the assertion for an actual positive cap.

A trial for the negative primitive, clamped below by $m$ and within $\epsilon_-$ in supremum norm, prices its whole contribution by less than $.669\epsilon_-$. In fact $\int a^2|K|\le a_*v_*<1.15(.568)$ and $\int|K|\le v_*<.568$ since $a\ge1$. Also $b'=|K|-b^2$ and $b(0)=0$ on the negative side, whence $\int(|K|+b^2)<2(.568)-.567/1.15$. Both positive parts are bounded by $M-m<.216149$, giving a gain below $1.15(.568)+(.216149)^2[2(.568)-.567/1.15]/2<.669$. Combined with the positive collar price this controls the entire defect in (5) by $.669\epsilon_-+.220644\epsilon_+$ when comparing trial fields on the true two intrinsic metrics. All terms of (5) use only the genuine primitives and intrinsic scalar weights; searching for a positive metric attaining every equality remains open.

## The complete frozen target has a small-input enclosure

The [target calculation](../notes/2026-12-06-e68bc6c3-matching-threshold/target.md) encloses the genuine right side of (1) with $C_*$ at all thresholds from $0$ through $M$. It uses the true donor mean and sixteen certified cosine rows, R407's uniform curvature bound, and a paid whole-tail estimate for the threshold kernels. Its 432 knots have maximum radius $<1.115411\cdot10^{-6}$. Linear interpolation of the upper endpoints remains an upper bound; interpolation of the lower endpoints with $3.0\cdot10^{-8}$ subtracted remains a lower bound. For example
$$
 .005602279499\le V_*(.2)\le .005604264094 .
$$
The [integer source](../notes/2026-12-06-e68bc6c3-matching-threshold/target.mjs) and [complete short target table](../notes/2026-12-06-e68bc6c3-matching-threshold/target.json) use the archived small inputs and include all unresolved donor frequencies in the enclosure.


## The returned row is the source on a common level graph

In the coordinate $z=\int_0^y a^{-2}$ let $h=1/a$, $\kappa=h''/h=a^4K$ and $G'=\kappa$, $G(0)=0$. Invert the genuine strictly increasing primitive in radius at fixed $(x=q,\theta)$ and extend the inverse $U=z$ by zero below $x=Q(\theta)$. On the common subcylinder $x<M$ the true distributional equation is
$$
 U_{\theta\theta}+(G(U))_{xx}=-h(U)h'(U){\bf1}_{x>Q}+
 a_* C_g(\theta)\delta_{x=Q(\theta)} .
$$
The two terms on the right are positive. Cropping gives the entire interface coefficient $(Q_{\epsilon,\theta}^2+\kappa(z_\epsilon))U_x=a_\epsilon C_\epsilon$ before passage to the true axes and the weak rim. The [full proof](../notes/2026-12-06-e68bc6c3-matching-level-source/proof.md) integrates this identity twice in the level and twice in angle, giving a state-and-control order-preserving expression for the complete seam. Its value at the single upper level $x=M$ and all angles already detects equality to the donor. A further positive angular integration gives the equivalent condition with target $a_*\int_\theta^{\pi/2}(\eta-\theta)^3 C_*(\eta)(M-Q(\eta))\,d\eta/6$. The [complete target table](../notes/2026-12-06-e68bc6c3-matching-level-source/force-cubic.json) has 1025 angular knots, each of radius below $3.552132\cdot10^{-6}$, with continuous lower interpolation cost below $7.2948\cdot10^{-8}$. An actual radial control still has to produce the required level field and its regular polar extension.

[R486](R486-a-compact-measure-family-of-genuine-positive-caps-with-ordered-active-curvature.md) constructs an actual infinite-dimensional weak-* compact family of positive radial controls on this common level graph. It pays the full R399 primitive barriers, the R367 shape inequality, the regular pole, and a uniform finite intrinsic control increment on the single-level expression. The corresponding change of its genuine inverse level field remains part of the physical output.
