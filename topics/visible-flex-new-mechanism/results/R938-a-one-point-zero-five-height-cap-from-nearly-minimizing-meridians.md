# A uniform top-height bound for nearly isometric half-disk connectors of reach one tenth of the diameter

Every qualifying smooth completion of the fixed R938 half-disk, wider wall and $15/4$ connecting metric has maximum vertical coordinate strictly below $1.05$. In the fixed orthonormal frame, the three component tolerances of the topic README bound each entry of the symmetric relative Gram defect by $10^{-6}$. Each absolute row sum is at most $2\cdot10^{-6}$, so every eigenvalue is bounded in absolute value by $\eta=2\cdot10^{-6}$. We use this operator tolerance throughout. The argument uses a shortest geodesic of the **actual closed surface** and accommodates every material angle and phase. It strengthens the necessary hard-piece search region without specifying the form of the free connector.

## A comparison geodesic passes near the actual high point

Use the actual labels $a=1/200$ and $b=a+15/4$ at the two hard openings, $L=b-a$, and $\tau=D_0/10$. The static equator and the genuine shoulder at $\theta=\pi/6$ give $.354<\tau<.405$ as in the phase-uniform hard-ball result. The radius $r_a$ of the actual Enneper end is less than $.505$, its height is at most $.256$, and the planar end height is $Z_t=\operatorname{fl}(-1.30)<-1.2999$.

On the entire strip and the tiny adjacent hard continuations we use $.62<d<2.60$. For clarity, the [fixed material construction](R938-the-half-radius-disk-a-wider-wall-and-both-interior-ball-budgets.md) gives on the buffered initial part $d_a>.624$ and $d_0<1.02$. The first unit slope transition stays above $.79$ and reaches no value above $1.02+1.56$. The constant-slope part is decreasing, with terminal radius greater than $.99+(1.51-.40)/2-1.5(.40)$. The last transition has increasing slope, so its maximum is at an endpoint, and the published lower bound is $.837$. To the left of $a$ the entire opening has $d=r+r^3\geq.625$, and on the right planar opening $d$ is the actual circular radius.

It suffices to consider an actual phase with maximum height $Z>.91$. Its maximum is attained at a moving point $W$ in the interior of the free annulus, since the hard pieces have smaller heights. Write its material coordinates as $(s_0,\phi_0)$. Let $\gamma$ be a minimizing unit-speed geodesic in the complete physical shell joining the actual images of $(a,\phi_0)$ and $(b,\phi_0)$. Such a geodesic exists on the compact $C^2$ embedded shell. A minimizing curve is twice continuously differentiable here by the Euler–Lagrange equation for the $C^1$ induced metric, and its space acceleration is the normal curvature vector. Its length $\ell\leq\sqrt{1+\eta}\,L$ follows from the actual image of the fixed material radial curve, without assuming that curve to be geodesic.

Extend the clipped coordinate $s_c=\min(b,\max(a,s))$ by the two endpoint constants on the rest of the sphere. It is globally Lipschitz and its derivative on $\gamma$ is at most $c=(1-\eta)^{-1/2}$ almost everywhere. Consequently
$$
Q=\int_0^\ell(c-\dot s_c)\,dt=c\ell-L<8\cdot10^{-6}.
$$
For the exact rational $\eta=1/500000$, squaring shows $(1+\eta)/(1-\eta)<(1+21/10000000)^2$ and $1+\eta<(1+101/100000000)^2$. Thus $Q<(15/4)(21/10000000)<8\cdot10^{-6}$ and $\ell<3.750004$. The total physical time outside the strip is at most $Q/c$. It cannot reach the other boundary of either unchanged hard opening, whose radial widths are $1/200$ and $1/32$. Such an excursion alone would take at least its radial width divided by $c$. Thus an ordinary continuous angular lift on the two short extensions covers every excursion. Inside the strip,
$$
d|\dot\phi|\leq\sqrt{c^2-\dot s^2}
                 \leq\sqrt{2c(c-\dot s)};
$$
outside it, $d|\dot\phi|\leq c$. Cauchy–Schwarz gives total angular variation at most $(\sqrt{2c\ell Q}+Q)/.62$. The geodesic crosses $s=s_0$. Join any such crossing point $P$ to $W$ along the actual latitude of that label. Its physical length is at most $\sqrt{1+\eta}\,2.60\,(\sqrt{2c\ell Q}+Q)/.62<.034$, since $c\ell<3.750009$. More explicitly $2(3.750009)(8\cdot10^{-6})<(.00775)^2$ and $(1.000002)(2.60)(.00775+.000008)<(.62)(.034)$. The normal at the global high point $W$ is vertical. The corresponding two-sided reach inequality gives
$$
0\leq Z-P_z\leq |P-W|^2/(2\tau)<.002 .
$$
Here $(.034)^2<2(.354)(.002)$. The actual maximum height $Z_g$ on $\gamma$ therefore exceeds $Z-.002$ and is attained in its interior.

## Necessary arc length on both sides of the peak

A space unit tangent with angular speed at most $1/\tau$ and starting angle at least $\alpha$ to the upward vertical satisfies $T_z(t)\leq\cos(\max(0,\alpha-t/\tau))$. A terminal angle at least $\beta$ adds the analogous backward bound. For an arc of length $l\geq\tau(\alpha+\beta)$ integrating the two separate end bounds gives
$$
\Delta z\leq l-\tau[(\alpha-\sin\alpha)+(\beta-\sin\beta)] .
$$
For any shorter arc the upper envelope is $\cos(\max(0,\alpha-t/\tau,\beta-(l-t)/\tau))$. Its integral is no larger than the value $\tau(\sin\alpha+\sin\beta)$ at $l=\tau(\alpha+\beta)$ for the angles used here. Indeed all these angles lie in $[0,\pi/2]$, the envelope is nonnegative and increases at any fixed $t$ when the length increases. This addresses overlap without assigning the same portion of an arc twice.

The Enneper tangent plane at the first end gives $T_z\leq2r_a/(1+r_a^2)<.81$. Its initial angle to upward vertical is at least $.62$, since $\cos(.62)>.81$. At a maximum of $\gamma$ the tangent is horizontal. On the ascent from the first end use $\alpha=.62$, $\beta=\pi/2$. The vertical increment exceeds $.91-.002-.256=.652$, whereas $\tau(\sin(.62)+1)<.405(1+.59)<.645$. Therefore that ascent is long enough for the separated arc estimate. From the flat end to the peak, traverse $\gamma$ backwards. Its two endpoint tangents both have zero vertical component. The rise exceeds $2.20>2\tau$, so the same estimate applies with $\alpha=\beta=\pi/2$.

Adding the two inequalities gives
$$
2 Z_g\leq \ell+z_A+Z_t-
       \tau[(.62-\sin(.62))+3(\pi/2-1)] .
$$
Using $\ell<3.750004$, $\sin(.62)<.59$, $\pi>3.14$ and $Z<Z_g+.002$ proves, with the diameter retained,
$$
Z<\frac{3.750004+.256-1.2999-1.74\,\tau}{2}+.002<1.05 .
$$
The right side exceeds $.91$ throughout the allowable diameter interval, so the same bound includes the lower-height case. All constants come from the fixed material or elementary scalar inequalities. Apply the same argument to the downward height $-z$. If its maximum is at most $2.20$, the lower bound $z>-2.35$ already holds. Otherwise the maximum is interior to the free surface, since the stationary bottom including its marks is above $-2.20$. Its distance down the comparison geodesic from either endpoint exceeds $2.20-.002-1.3001>2\tau$ and also $2.20-.002-.256>.645$. At the Enneper end the maximum available downward tangent component has the same upper bound $.81$. The other end and the internal extremum again have horizontal tangents. With the signed planar-end height bounded by $1.3001$ this gives 
$
-z<\frac{3.750004+.256+1.3001-1.74\,\tau}{2}+.002<2.35 .
$
This upper expression exceeds $2.20$ throughout the admissible diameter interval, so it covers the lower case as well. The resulting two support planes apply to every phase under precisely the same fixed material and nearly isometric hypotheses. The independent displacement, second-form and other ordered ball conditions still apply.

## Same-angle folded chord for a proposed witness

A hard half-disk point, including the short extension, has Euclidean norm below $.62$; the origin belongs to the hard disk of every phase. The outer planar opening is a common annulus. A witness whose distance to the opposite phase is at least $0.3D_0>1.062$ must therefore lie in the free strip. There is one actual material angle for its two available radial paths. In the source radial and azimuthal frame let $\xi$ be the azimuth of the witness projection relative to this angle, $R$ its horizontal radius and $z$ its height. The two physical endpoints in this frame have coordinates
$$
A=(r_a-r_a^3\cos(4\phi)/3,\ r_a^3\sin(4\phi)/3,\ r_a^2\cos(2\phi)),
\qquad B=(R_b-1/32,\ 0,\ Z_t).
$$
Thus for some **common** $\phi,\xi$ and $W_c=(R\cos\xi,R\sin\xi,z)$ one must have
$$
|W_c-A|+|W_c-B|\leq \sqrt{1+\eta}\,(15/4).
$$
The sum follows by comparing each chord with the length of its own portion of one actual material meridian. With a prescribed phase and physical direction, $\xi$ is the actual relative angle; when allowing all phase differences the existence of a common pair gives a valid relaxation. This inequality holds directly for nearly isometric metrics. It is independent of the two-sided turn estimate on the separate physical minimizing geodesic.
