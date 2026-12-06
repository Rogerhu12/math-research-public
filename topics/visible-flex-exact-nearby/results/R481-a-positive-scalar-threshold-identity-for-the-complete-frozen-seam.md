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
Replacing $C_g$ on the right by $C_*$ defines one fixed scalar target $V_*$. Then $V_g=V_*$ on $[m,M]$ if and only if $C_g=C_*$ on the whole material circle. The same genuine positive disks have strictly increasing $q(y,\cdot)$ between the two reflection axes at every strict interior radius. Thus the angular sublevel in either integral is a single initial interval on the symmetry quadrant, and its endpoint decreases weakly toward the pole.

On the fixed genuine metric, increasing a comparison primitive at every point decreases its volume expression at every threshold. If a trial obeys $q_{\rm tr}\ge m$ and $|q_{\rm tr}-q|\le\epsilon$ on $[0,l]$, its volume expression differs from $V_g$ in supremum norm on all of $[m,M]$ by at most $2.183\epsilon$. Replacing a trial by its pointwise maximum with $m$ preserves that error bound. The assertion concerns the entire threshold curve with one trial.

## Strict increase of the true boundary and interior primitives

In R407's [384-coefficient dyadic input](../notes/2026-12-05-a95a6ced-exact-384-mixed-cap-input.json), write $B_{384}=\sum_{j=1}^{384}b_j\sin(2j\theta)$ and $Q_{384}'=-a_*^2B_{384}$. With $\alpha=2\theta$, the quotient $-B_{384}/\sin\alpha$ extends to the two axes as a polynomial $\sum_{k=0}^{383}c_k\cos(k\alpha)$. Indeed $\sin(j\alpha)/\sin\alpha=\sum_{k=-(j-1),\,{\rm step}\,2}^{j-1}e^{ik\alpha}$, so each $c_k$ is a signed integer sum of the dyadic inputs.

The [integer checker](../notes/2026-12-06-e68bc6c3-matching-threshold/threshold.mjs) bounds the polynomial at 1025 nodes on $[0,\pi]$. At scale $D=10^{24}$ its angle step $\lfloor\lfloor D\pi\rfloor/1024\rfloor/D$ is within $2/D$ of $\pi/1024$. It uses the sine and cosine Taylor sums through degree nine. Both remainders are below $1/(100D)$ since the angle is below $1/300$. After rounding, the complex step differs from the unit rotation by less than $5/D$. Integer complex multiplication rounded toward zero costs less than $2/D$ in Euclidean norm. Induction through $2\cdot1024$ steps gives error at step $j$ below $10j/D$: the preceding approximate norm is at most $1+10j/D<1.01$. The between-node linear interpolation error is at most $(\pi/1024)^2\sum k^2|c_k|/8$. The [outward receipt](../notes/2026-12-06-e68bc6c3-matching-threshold/threshold.json) gives a uniform lower bound $.141745239196$ for the quotient.

R407 gives $\|(Q-Q_{384})''\|_\infty<.020582$ for weak derivatives. By reflection the derivative difference is zero at both ends of the quadrant. If $d$ is the distance to the nearer endpoint, its magnitude is at most $.020582d$. Since $\sin(2\theta)\ge4d/\pi$ and $a_*>1.14$, we get
$$
 Q'(\theta)\ge .168047047860\sin(2\theta),\qquad 0\le\theta\le\pi/2.      \tag{2}
$$
In particular $Q$ is one-to-one on the closed quadrant. Its inverse obeys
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
