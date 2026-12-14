# Two round bounds and smooth recovery of the complete two-axis history

**Proved.** Put $L$ equal to the quadrant arclength and prescribe constant curvature bounds $0<m\le k \le M$, where $m<\pi/(2L)<M$. The exact pair of axis half chords $(X,Y)$ is attainable by a positive-turn mirror waist with measurable curvature in those bounds if and only if
$$
\begin{aligned}
 (X-r)^2+(Y-r)^2 &\le 4(T-r)^2\sin^2(A/2),\\
 (X-T)^2+(Y-T)^2 &\le 4(T-r)^2\sin^2((\pi/2-A)/2),\\
 r=1/M,\quad T&=1/m,\qquad A=(L-\pi r/2)/(T-r).
\end{aligned}                                                    \tag{1}
$$
For strict inequalities a three-variable smooth inverse gives strict rates, with continuous dependence through the entire path. The variable-floor counterpart, with an option to retain prescribed anchor curves, is the [two-intercept theorem](./R940-both-axis-chords-over-an-arbitrary-turning-floor-and-a-continuous-lift-through-prescribed-poses.md).

## Proof and inverse

Use $\theta$ for the increasing turn and put $f(\theta)=(\sin\theta,\cos\theta)$ on $[0,\pi/2]$. The density $ds/d\theta$ has the form $r+(T-r)h$ with $0\le h\le1$ and $\int h=A$. Thus
$$
       (X,Y)=r(1,1)+(T-r)\int f h.
$$
For any unit vector $n$, $\int n\cdot f h\le2\sin(A/2)$. Indeed extend $h$ by zero on the rest of the circle and put unit density on the arc of length $A$ centered at $n$ instead. Subtracting the constant boundary projection $\cos(A/2)$ shows the integral cannot decrease. Use $1-h$ on the same quadrant for the other inequality.

In normalized coordinates $p=((X,Y)-r(1,1))/(T-r)$ the two boundary arcs are exactly traced by $h$ the indicator of an interval of length $A$, or the complement of an interval of length $\pi/2-A$. In the first case $p$ has length $2\sin(A/2)$ and the direction of $f$ at the midpoint of that interval. As its start moves from $0$ to $\pi/2-A$, the two end positions lie on the second circle because the complements are intervals. The middle direction points toward the center $(1,1)$ of the second disk. These are the two intersections of the circles and the circular arc lying in the second disk (the endpoints are distinct since $0<A<\pi/2$). The second family traces the other arc. The image of the admissible densities is convex by linearity, hence contains the full intersection.

For an interior pair take $g(\theta)=(1,\sin\theta,\cos\theta)$ and $d=(A,p_1,p_2)$. The vector $d$ is an interior point of the full three-moment body of densities between zero and one, since both strict inequalities persist under small changes of all three coordinates. Minimize over $\lambda\in\mathbb R^3$
$$
 \int_0^{\pi/2}\log(1+\exp(\lambda\cdot g))\,d\theta-\lambda\cdot d .
$$
The Hessian is positive definite by independence of the three functions. This expression is bounded below by $\int(\lambda\cdot g)_+-\lambda\cdot d$, which grows at least like $\epsilon|\lambda|$ by inscribing a ball of radius $\epsilon$ at $d$ in the moment body. There is a unique minimizer. At its critical point
$$
 h(\theta)=(1+\exp(-\lambda\cdot g(\theta)))^{-1}
$$
has precisely the three required moments. The Hessian gives smooth dependence on the inputs by the implicit function theorem. Integrate $ds/d\theta$ and invert to get the angle, then integrate the unit tangent $(-\sin\theta,\cos\theta)$. Reflection at the two axes extends the resulting arc in $C^{2,1}$, since the rate extends by even reflection with a Lipschitz bound. The uniqueness makes the prescription equivariant under exchange of the two axes.

## One whole macroscopic input

Use the exact **two original half-chord functions** of [p5000](./R940-a-common-positive-turn-and-the-actual-transverse-speed-in-the-eleven-change-position-fields.md#exact-input-and-full-clock-bounds), for all the clocks from $0$ to $142$. These functions are computed at their own original quadrant length $L_0=1.534398$. Keep them unchanged while allowing the *new* quadrant length to be any one fixed $L$ in $[1.534397,1.534399]$. Use
$$
                   r=.319,\qquad M=1/r,\qquad m=.621r .
$$
Both tests in (1) hold strictly over that entire length interval and time interval.

[Source](https://github.com/Rogerhu12/math-research-public/blob/bb52a26f6822bbbe57e7625b4e079fe7985c2eee/topics/visible-flex-new-mechanism/scripts/r940_the_two_complete_axis_histories_and_the_exact_pair_of_round_constraints.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/bb52a26f6822bbbe57e7625b4e079fe7985c2eee/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49420949092](https://github.com/Rogerhu12/math-research-public/actions/runs/49420949092), job 152120896693. Archive 16823202485 SHA-256 027371e511702e18544da6a7d01b5a3d47d454bbafbe7cb184c7ec29105c3a3a.

Here are the directed checks. The input consists of 285 rows of 961 angle controls. Read dyadics with the exact endpoint and middle-row conventions of the cited p5000 definition. In each row the difference quotients divided by $h_0=L_0/960$ lie strictly between zero and $3.33961$. On each cell, in parameter $z\in[0,1]$, the actual angle from four consecutive entries $a,b,u,v$ after odd endpoint extension is
$$
 \frac16\left(a+4b+u+3(u-a)z+3(a-2b+u)z^2+(-a+3b-3u+v)z^3\right).
$$
Expand sine and cosine in the increment from the angle at $z=1/2$ through degree three. The normalized even moments of $z-1/2$ are $1/((j+1)2^j)$ and the odd ones vanish. The uniform absolute remainder is at most $(3.33961 h_0/2)^4/24$ for each component. This encloses the two true intercepts at all stored times.

For a whole link between adjacent rows, let $D$ be their maximum absolute control difference. Odd reflection preserves this bound. The angular splines are convex combinations of the controls, so the norm of the second derivative of the intercept vector in **unit link time** is at most $L_0D^2$. The distance to either fixed disk center is therefore at most the larger of the endpoint distances plus $L_0 D^2/8$, by the linear interpolation remainder for the vector and convexity of the norm. Exchanging the two coordinates preserves both disks. The verified lower margins, radius minus this distance bound over all 284 links, are

| $r$ | Disk centered at $(r,r)$ | Disk centered at $(T,T)$ |
|---:|---:|---:|
| .303 | .0153835 | .0073408 |
| .318 | .0084849 | .0005647 |
| .319 | .0080194 | .00011558 |
| .3191 | .0079728 | .00007068 |
| .3192 | .0079262 | .00002579 |
| .31925 | .00790298 | .000003349 |

Each row uses $M=1/r$, $m=.621r$ and each minimum occurs on the link from zero to the first quarter-clock. The last row therefore allows increasing $r$ to $.31925$ with positive slack.

For $r=.3193$ and also $r=.320$, taking $m=.621r$, the initial intercepts already violate the second test. This latter statement concerns that constant uniform floor only. For a bound independent of the floor, if $k\le1/r$ then
$$
                    |(X,Y)-r(1,1)|\le L-\pi r/2.
$$
Indeed the measure $ds-r\,d\theta$ is nonnegative and the integrand $f$ has unit length. Using just the lower coordinates $1.33520724491,.43875190879$ from the printed row-zero balls in job 152120896693 and $L\le1.534399$, this inequality fails at $r=.3405$ by more than $.000005$. Thus any exact positive-turn realization of this initial pair in the length window has radius of curvature below $.3405$ somewhere.

## Closing with the actual repaired comparison on a uniform open band

Apply this result with $L$ the length of the [repaired middle waist](./R940-a-closed-thick-motion-preserving-the-actual-repaired-metric-on-a-whole-negative-waist.md#turning-with-the-actual-arclength-and-curvature-measure), which lies strictly inside the tested length window. Its [true curvature](./R940-turning-and-the-local-index-of-the-gauss-map-under-metric-refinement-with-thickness.md#the-whole-repaired-waist-has-strictly-negative-gaussian-curvature) obeys $-.621<K_*<0$. The smooth inverse just constructed supplies turns with
$$
          .319|K_*|<.319\cdot .621<k<1/.319
$$
and the **full original p5000 axis history**. Even reflection and compactness give uniform Lipschitz bounds on the spatial rates. The [strip propagation](./R940-a-closed-thick-motion-preserving-the-actual-repaired-metric-on-a-whole-negative-waist.md#extending-the-turns-into-the-unchanged-intrinsic-metric) with longitudinal, mixed and transverse normal coefficients $k,0,K_*/k$ in unit directions gives the original repaired metric $H_1$ on a single open band around the complete waist. We use a new realization of that metric also at the middle clock.

For the two exterior disks use the [thick closure](./R940-a-closed-thick-motion-preserving-the-actual-repaired-metric-on-a-whole-negative-waist.md#closing-the-two-sides-with-their-geometric-bounds) with $\rho=.31895$ and cylinder half-height $.001$. Its raw diameter is at most
$$
           2[L-(\pi/2-1)\rho+.001]<2.70669 .
$$
The initial convex closure has reach at least $\rho$ by the inner ball construction. Smooth away from the exact cylinder with reach greater than $.31892$, then insert the common band on an inner subcollar by the cited logarithmic cutoff. The strict curvature bounds on both sides of the join and the two-sided tangent argument give reach at least $.3189$ uniformly. The two operations can be taken sufficiently small to retain $D_0<2.708$.

The initial half-chord difference is greater than $.8964553$ and the last pair is the exchanged initial pair. On the short-to-long axis choose a half chord increasing the initial one by more than $.331D_0$, with length outside the critical values of the initial distance from the center. Such a choice exists by continuity and Sard's theorem. It gives $\delta_{\rm mat}>.331 D_0$ from the two opposite material labels at that time. Each axis intersection is a critical point of the distance on its own surface by reflection symmetry, and congruence would preserve the center. Hence $\delta_{\rm E}>0$ at the same time, by compactness of rotations after bounding translations. The closed motion has reach greater than $.1177D_0$ throughout. Its cap metrics outside the strip remain uncontrolled.