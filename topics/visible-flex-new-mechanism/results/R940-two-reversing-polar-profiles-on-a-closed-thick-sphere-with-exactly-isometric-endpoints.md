# Two reversing polar profiles on a closed thick sphere with exactly isometric endpoints

**Proved by construction.** There are two choices of a smooth embedded sphere moving continuously in spatial $C^2$, with the following simultaneous bounds in each row. The diameter and reach bounds are global, with diameter measured at the initial pose and reach measured over the entire time interval. Both displacement bounds hold at the final pose, even allowing reflections in the registration.

| Initial angle control | $D_0$ | Reach | $\delta_{\rm mat}$ | $\delta_{\rm E}$ | Uniform relative metric error |
|---|---|---|---|---|---|
| $.436$ | $<9.985$ | $\ge1.001$ | $>3.002$ | $>1.16$ | $<.0651$ |
| $.640$ | $<9.985$ | $\ge1.001$ | $>4.020$ | $>1.16$ | $<.261$ |

In **both** rows the initial and final induced metrics coincide exactly at every material point. In the second row the marked change exceeds $.4026D_0$. At intermediate times every meridian has its exact original arclength coordinate, the common metric is exact on a connected network outside four disks, and an explicit second correspondence on the same physical surfaces makes every material area element constant. The last column is for the first correspondence. The size of the metric error in that column is a limitation of these constructions. Neither row gives a $10^{-6}$ movie or convergence to one by refining the sampling.

The [five-face torus](R940-a-cross-disk-test-forces-seventeen-percent-strain-or-eight-missing-balls-at-the-outer-shoulder.md) required a large physical change inside the remaining disks. Here the positive and negative ends use opposite spatial orders of the same moving bend. This gives a new physical shape and a cancellation of the changes of area. The polar angle of the tangent changes sign between the endpoints while its cosine returns exactly.

## Fixed numerical data and moving angle

Set
$$
 U=3.985,\qquad k=.998,\qquad r_0=1.0015,
$$
and let $a$ be one of the angle controls in the table. On an interval of length $l$ define a truncated triangular pulse
$$
 p_{l,c}(s)=\min(ks,k(l-s),c)\quad (0\le s\le l)
$$
with value zero outside. Its integral of $1-\cos p$ is
$$
 D(l,c)= l-2\sin b/k-(l-2b/k)\cos b,\qquad b=\min(kl/2,c).
$$
Put
$$
 D=D(U,a),\qquad B=U-D,\qquad M=\sqrt{U^2-B^2},\qquad A=M+1.004 .
$$
The angular integral giving the initial height loss is
$$
 h=2(1-\cos a)/k+(U-2a/k)\sin a.
$$
Time $t$ increases from zero to one. Put $w=(1-t)U$ and take on $[0,U]$
$$
 \theta_t(s)=p_{w,c}(s)-p_{U-w,c}(s-w),\qquad
 D(w,c)+D(U-w,c)=D . \tag{1}
$$
For fixed $c$, $D(l,c)$ is convex in $l\in[0,U]$. Its derivative increases up to $1-\cos c$ and then stays constant for the values of $c$ used here. Thus the sum in (1) lies between $2D(U/2,c)$ and $D(U,c)$. In each column below one has $2D(U/2,b_*)>D$ and $b_*<kU/4$, so the longer pulse gives strict increase throughout $[a,b_*]$. This proves existence, uniqueness and continuity of the chosen $c$, with $a\le c<b_*$.

| Quantity | First choice | Second choice |
|---|---:|---:|
| $b_*$ | $.4932$ | $.944$ |
| $D$ | $.31848406$ | $.62060400$ |
| $2D(U/2,b_*)$ | $.31850870$ | $.62071352$ |
| $B$ | $3.66651594$ | $3.36439600$ |
| $M$ | $1.56105280$ | $2.13566490$ |
| $h$ | $1.50141361$ | $2.01048347$ |

The rounded entries here are within $10^{-7}$. All scalar checks in this proof can use the alternating sine and cosine polynomials through degrees 19 and 18 with the next term as error, and squaring bounds for positive square roots. The arguments for these checks have magnitude at most $1.1$.

Use one fixed sufficiently small smoothing of (1). For explicit choices of the smoothing procedure, compress the two-pulse function to $[\epsilon,U-\epsilon]$ by an affine change of variable, extend by zero, and convolve with an even nonnegative smooth kernel of integral one supported on $[-\epsilon/2,\epsilon/2]$. For instance rescale and normalize $\exp(-1/(1-x^2))$ on $|x|<1$, zero outside. Choose $c$ anew by the equation
$$
 \int_0^U \cos\theta_t(s)\,ds=B .
$$
These smoothed roots exist continuously and converge uniformly to the old ones. Indeed the deficit functions converge uniformly on the compact parameter rectangle. One can lower the starting $c$ bound to $a-.01$ to get strict bracketing at both ends, still with $b_*<kU/4$. A change of $c$ affects an unsmoothed pulse only where both endpoint distances are at least $(a-.01)/k$. In that region convolution mixes only one sign, giving monotonicity of the smoothed deficit. There is strict increase by the plateau of the longer pulse, of length uniformly bounded below before smoothing. This proves the assertion by compactness. After this choice $\theta_t$ is smooth in $s$, continuous in time with all spatial derivatives and identically zero near the two ends. Moreover $|\theta_t'|\le k/(1-2\epsilon/U)<1/1.001$ and $|\theta_t|<1$. At $t=1$ the function is the negative of its value at $t=0$, exactly. Its initial sine integral $h_\epsilon$ tends to $h$.

## The closed surface

Work with one axial coordinate $x$ and a two-dimensional transverse plane. In that plane let $C_0$ be a centrally symmetric smooth convex body of maximum radius below $.005$, centered at zero, with four flat sides separated by four arcs. For example start with a square rounded by a smaller disk, smooth its periodic tangent angle in arclength by a narrow even kernel, integrate the tangent and scale down. Quarter-turn symmetry preserves closure and open straight sides. Write $p(v)$ for its boundary in arclength, $n(v)$ for the outward normal and $\kappa(v)\ge0$ for curvature with $n'=\kappa p'$. The transverse coordinate
$$
 Y(v,r)=p(v)+r n(v)
$$
is single valued as a parametrization of the closed exterior for $r\ge0$ by convex nearest projection. The flat sides can be replaced by a circular base if one does not require the exact strips.

Construct the two caps using $\Theta(s)=\theta_t(s)$ on the positive end and $\Theta(s)=\theta_t(U-s)$ on the negative end. Use
$$
 r(s)=\int_0^s\cos\Theta,\qquad
 x(s)=A-\int_s^U\sin\Theta,\qquad
 X_\pm(s,v)=(\pm x(s),Y(v,r(s))). \tag{2}
$$
Fill each $r=0$ boundary by the translated planar copy of $C_0$. The seam is smooth because $\Theta=0$ on an open end interval. At the other end both caps finish at $(x,r)=(A,B)$ in absolute axial coordinates. The cap always stays well away from the middle plane. Indeed
$$
 \int_0^U |\sin\Theta|\le\sqrt{U^2-B^2}=M
$$
by integrating the unit vectors $(\cos\Theta,|\sin\Theta|)$. Thus $x\ge1.004$ on each cap.

From $(A,B)$ continue the meridian by the quarter circle
$$
 (x,r)=(A-r_0+r_0\cos\alpha,\ B+r_0\sin\alpha),
 \qquad 0\le\alpha\le\pi/2 .
$$
Use a stationary smooth adjustment of this turn so the angle joins smoothly to the two straight ends and its arclength derivative is between $0$ and $1/r_0$. One prescription is to convolve the angle $\min(\pi/2,\max(0,s/r_0))$ on the real line with the same kernel of small support, then start just before its first turn and end just after its last turn at symmetric distances. Integrate the unit tangent $(-\sin\alpha,\cos\alpha)$ from $(A,B)$. The two changes in coordinates have equal magnitude $m_0\to r_0$ by symmetry. Connect the positive and negative ends by the stationary cylinder at radius $B+m_0$ over $|x|\le A-m_0$. Use the same $Y$ throughout. This gives one smooth connected sphere, with fixed material charts including both planar caps.

## Full normal tube at every time

It suffices to check all signed normal depths $|\tau|\le1.001$. On either cap the outward unit normal has components $(\pm\cos\Theta,-\sin\Theta\,n(v))$. In absolute axial and transverse coordinates the normal displacement is
$$
 x_\tau=x+\tau\cos\Theta,\qquad r_\tau=r-\tau\sin\Theta.
$$
Use the same formula with $\Theta=-\alpha$ on the stationary bend. Along both parts,
$$
 (x_\tau',r_\tau')=(1-\tau\Theta')(\sin\Theta,\cos\Theta).
$$
The first factor is strictly positive. Hence $r_\tau$ increases from zero to $B+m_0+\tau$, strictly before the final straight cylindrical portion. In particular the normal displacements remain in the unique transverse exterior chart. At fixed transverse radius below that last value,
$$
 \left.\frac{\partial x_\tau}{\partial\tau}\right|_{r_\tau}=\frac1{\cos\Theta}>0 .
$$
Thus these surfaces of different depths are disjoint over their common open radial range. At the maximal radius of a smaller depth, its straight cylindrical part has axial coordinates between the two end values. The larger depth has strictly larger absolute axial value there by the same monotonicity and a one-sided limit. The two cap signs stay separate, since $x_\tau\ge1.004-1.001$ on the moving caps and the fixed bend has $x\ge A-m_0>1.001$. The planar interiors over $C_0$ have strictly ordered translated copies as well. These facts prove injectivity of the full signed normal map, including the joins. Every point at distance below $1.001$ from the closed surface has a nearest foot with normal displacement equal to that distance up to sign. This proves the claimed reach as well as embedding and, by the construction, continuity in $C^2$.

## Initial diameter and the two motion witnesses

At $t=0$ the cap angle is nonnegative and $x\le A$. All cap radii from the origin are bounded by $\sqrt{A^2+(B+.005)^2}<4.606$. For the stationary return and cylinder the unsmoothed radial bound is
$$
 r_0+\sqrt{(A-r_0)^2+(B+.005)^2}<4.9921.
$$
Indeed in an axial plane including the transverse radius, the quarter circle is a radius-$r_0$ arc about $(A-r_0,B)$, with the additional $.005$ allowed in the transverse coordinate. The cylinder uses the endpoint bound. The strict diameter margin remains after smoothing.

The two material centers of the planar ends change their distance from $2(A-h_\epsilon)$ to $2(A+h_\epsilon)$. Any rigid registration therefore has maximum discrepancy at least $2h_\epsilon$. This gives the marked bounds.

For the unmarked test the initial image has width $2A$ in the axial direction. In any direction with absolute axial component $c\in[0,1]$, write $d=\sqrt{1-c^2}$. The terminal half-width is at least
$$
 \max\big\{(A+h_\epsilon)c,\ Ac+B d,\ (A-m_0)c+(B+m_0)d\big\}. \tag{3}
$$
These bounds come from the two centers, the two end circles of the moving caps in the transverse normal coordinates, and the two ends of the stationary cylinder. The base contains the origin, so its support contributes a nonnegative additional term. On $[0,.5]$ use the third expression, on $[.5,c_1]$ the second, and on $[c_1,1]$ the first, with $c_1=.92$ and $.84$ respectively. The first two interval checks use concavity and endpoint evaluation. Every bound exceeds $A+1.16$ with slack at the limiting parameters. This remains true after smoothing. Since directional widths differ by at most twice the Hausdorff distance, this proves the claim for every placement.

## Common metric at the ends and uniform control in between

In the direct material coordinates of (2), the first form on a moving cap is exactly
$$
 ds^2+(1+\kappa(v)r(s))^2\,dv^2 . \tag{4}
$$
It is independent of time at the flat sides. At the two time endpoints both signs have exactly the same radial profile everywhere, since negating the tangent angle preserves its cosine and the initial pulse is symmetric. Thus the endpoint isometry includes the whole sphere. The common part over all times includes the two planar end disks, the complete stationary return and cylinder, all flat-sided meridian strips and collars at both ends of the moving intervals.

We bound the variation of $r$ before smoothing. Set $b=b_*$ and
$$
 L_c(s)=\int_0^s (1-\cos(\min(kx,c)))\,dx .
$$
This equals $s-\sin(ks)/k$ for $ks\le c$ and $(1-\cos c)s-(\sin c-c\cos c)/k$ thereafter. Each of the two orders of the pulses satisfies
$$
 r(s)\ge l(s)=s-\min(D,L_b(s)).
$$
Indeed $|\Theta(x)|\le\min(kx,b)$ and the total deficit is $D$. For $s\le U-a/k$ one has the upper bound
$$
 r(s)\le u(s)=s-3L_a(s/3).
$$
If the split point lies beyond $s$, the deficit up to $s$ is at least $2L_a(s/2)$ by shortening the first pulse. Otherwise the two contributions are at least $2L_a(w/2)$ and $L_a(s-w)$, using the actual first pulse length $w$ in the selected order. The second pulse has at least $a/k$ still to run. Convexity of $L_a$ proves the bound in both cases. Beyond this range use $u(s)=s-D+L_b(U-s)$ by reversal.

Here are details for the uniform ratio estimate $u\le\Lambda l$, with $\Lambda=1.0673$ and $1.305$ respectively. Let
$$
 s_0=\frac{D+(\sin b-b\cos b)/k}{1-\cos b}.
$$
In both cases $3a/k<s_0<U-a/k$. Up to $b/k$ the ratio $3\sin(ks/3)/\sin(ks)$ increases by the triple-angle identity, with endpoint values below $1.038$ and $1.147$. On $[b/k,s_0]$, $l$ has slope $\cos b$ while $u'$ decreases as $\cos(ks/3)$ down to $\cos a$, then stays constant. In the first case the minimum of $\Lambda l-u$ occurs at $s=3x/k$ with $x=\arccos(\Lambda\cos b)\in(.3478678,.3478680)$. The minimum is
$$
 \big[\Lambda(\sin b-b\cos b)+3x\Lambda\cos b-3\sin x\big]/k>.000061 .
$$
In the second case $\Lambda\cos b<\cos a$ and the minimum at $s_0$ is above $.0051$. For these checks $s_0$ lies within $.000002$ of $3.000459$ and $2.121970$, respectively. From $s_0$ to $U-a/k$ the lower function has slope one while the upper has slope at most one. Finally the reversed bound has ratio at most $1+L_b(a/k)/(U-a/k-D)<1.016$. This proves the estimates.

The same ratio bounds hold up to an arbitrarily small increase under sufficiently small fixed smoothing. Indeed for the radial integrals the approximation error is at most $s$ times the uniform error in the cosines, and $l(s)\ge s\cos b$. At each material point use the arithmetic mean of the smallest and largest squared angular factors in (4) as the target angular coefficient. The ratio of the unsquared factors is at most $\Lambda+o(1)$ since $\kappa\ge0$. This gives relative error at most
$$
 \frac{\Lambda^2-1}{\Lambda^2+1}+o(1),
$$
strictly below each of the table entries for small fixed smoothing. A smooth target works with the same strict bounds. In more detail the target coefficient has the form $1+2\kappa\mu+\kappa^2\nu$, where $\mu$ is the average of the two extremal radii and $\nu$ the average of their squares. They are continuous functions of $s$, with their exact smooth values on end collars. Approximate these two functions uniformly by smooth functions in the interior, using a cutoff within the collars. The fixed curvature $\kappa$ of the base is bounded. The flat strips and the stationary portions still have the exact common metric.

## Area cancellation across the two caps

For the direct material meridian running from the positive end to the negative end let $q$ be total arclength and $r_t(q)$ the transverse radius including the stationary parts. Its entire length is constant. On corresponding cap intervals the relation is
$$
 r_t^-(s)=B-r_t^+(U-s).
$$
Consequently the sum of the two integrals of $r_t$ over the caps is $BU$ for every time. At each $v$ the cumulative area coordinate
$$
 F_t(q,v)=\int_0^q(1+\kappa(v)r_t(q'))\,dq'
$$
has the same total value at the end of the meridian for all $t$. Use the unique new longitudinal parameter $q_t$ satisfying $F_t(q_t,v)=F_0(q,v)$ and keep $v$ fixed. The derivative of $F_t$ in $q$ is at least one. The resulting smooth diffeomorphism is the identity on the flat-side strips and on both end collars, including the final one by the equal totals. Extend it by the identity over the planar ends. Its Jacobian gives exactly the initial area element at every point throughout the motion. It is the identity again at $t=1$.

In this second correspondence the possible variation of the metric lies in four open disks, one for each of the four curved intervals of the base between adjacent flat sides, running between the two end collars. The intervening cylinder need not be stationary as a material map there. The connected complement has exact common metric. The reach and the two endpoint witnesses are unchanged. The outstanding quantitative issue is the two-dimensional metric between the exactly isometric endpoints. The direct radial bound is a fixed nonzero estimate and the area correspondence alone does not resolve the shear.
