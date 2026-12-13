# A moving rigid saddle joining both roof arcs on an inward-turning U

**Proved.** Use one larger turn on each arm in place of the [pair of short cells](./R940-four-independent-copies-of-one-translating-radian-sleeve-with-only-local-normal-tests.md). The entire arm extends from the center plane to the terminal collar, with
$$
  B=2.24,\quad b=1.01,\quad\beta=1.95,\quad P=1.29,\quad
      L=2.2,\quad E=1.24,\quad H=1.30 .
$$
There are smooth closed moving spheres, also with independently driven arms, satisfying
$$
 D_0<9.97,\qquad {\rm reach}>1,\qquad
       \delta_{\rm mat}>3.014,\qquad\delta_{\rm E}>1.75 .
$$
The displacement bounds use both arms moving from clock zero to one.

One common metric holds on the two caps, a full central annulus, two longitudinal passages $|v|\le .10$ and an additional moving **saddle extending from the lower roof to the upper roof** on each inner wall. Specifically one can take the whole region with initial axis angle $[1.84,1.90]$ and inner profile arclength $|v|\le 1.401$. It rotates relative to the fixed center through an angle greater than $1.788$ radians. Its transverse width is $2.802$ and it contains two portions of negative curvature bounded away from zero independently of the small smoothing parameters. The moving part of the inner longitudinal wall can also have strictly negative curvature off this region. Material area form, volume and total signed mean curvature are constant. The remainder of one upper disk with a recess along its inner side is still unpaid. The two arm reflections and two height choices use the same construction.

## Room at both ends

Measure axis station $s$ from the middle. The limiting right axis at clock $q$ comprises a straight of length $P+Lq$ in direction $T_0=(1,0)$, then a circular turn of radius $B$ through angle $\beta$, then a straight of length $E+L(1-q)$ in direction $T_\beta=(\cos\beta,\sin\beta)$ in the $xz$ plane. The full length is $S=9.098$. Use $W$ in height and $N_\theta=(-\sin\theta,\cos\theta)$ in the plane. The terminal center has first coordinate
$$
       P+Lq+B\sin\beta+(E+L(1-q))\cos\beta ,
$$
which starts above $2.097$ and increases by $L(1-\cos\beta)>3.01439$. Use the two rigid cap marks to obtain the material estimate. At the last clock the outer equator at angle $\pi/2$ has first coordinate tending to $P+L+B+b=6.74$. The separation from the reflected point exceeds $13.47$ for sufficiently small changes, giving the image estimate by the diameter difference.

For the initial diameter the [integer calculation](../scripts/r940_inward_arms_and_common_turn.js) uses 128 chords on the turn. As in the four-cell calculation, the coordinate error is less than $10^{-16}$ by the factorial series on $[-2,2]$ with terms through degree 40, rounding unit $10^{-24}$. The 131 vertices and their reflections have maximum computed squared distance times $10^6$ rounded down equal to $56259152$. Their diameter is below $7.502$, and each arc deviation is at most $B(\beta/128)^2/8$. The limiting axis diameter is therefore below $7.503$ by convexity on segments. Including the height interval and the round offset gives
$$
                  D_0\le\sqrt{7.503^2+2.60^2}+2.02+o(1)<9.97 .
$$

For smooth axes convolve the box curvature in $s$ with a very short even kernel and take a convex mixture with small weight $\eta>0$ of a fixed smooth density of integral $\beta$. Use a density positive on $(.001,S-.001)$, zero outside and equal to a positive constant $k_0$ on $[.01,S-.01]$. This keeps common straight germs at the center and terminal collars and strictly positive curvature throughout the working interval. It preserves the total angle, with curvature below $.45$. The terminal frame is fixed and positions differ from the limiting ones by $o(1)$ uniformly in the clock.

The normal tube is valid here even though the arms lean inward. On a single arm use the auxiliary segment of height $2H$ above each axis station and a radius $\rho=2.015$. Its metric is the flat rectangle. Between any two points the developed straight runs at constant height speed, with horizontal tangent turning through at most $\beta$. In the plane the normal strips are embedded up to $\rho$: for stations $s_1<s_2$, subtract the offsets and project on $T_{(\theta_1+\theta_2)/2}$. The axis increment is at least $2\sin((\theta_2-\theta_1)/2)/.45$ by integrating against $d\theta$ with the curvature bound. Two offsets perpendicular to their tangents can contribute adversely at most $2\rho\sin((\theta_2-\theta_1)/2)$. For equal angles the projection is strictly positive as well.

For the **open** axis we give a direct check including all outward end vectors. Against a point earlier on the same arm, take the difference of their centers in the frame at the endpoint, expressed as the forward increment $(a,-d)$ from earlier to later. If $a\ge0$, allowing an extra forward component in the terminal normal can only improve the squared distance inequality relative to the plane normal alone. The plane normal inequality follows also by integrating the arc at fixed normal offset through the earlier angle, as detailed below. If $a<0$, the angle range $\gamma$ exceeds $\pi/2$. The forward increment is the sum of the contribution of a radius $r=1/.45$ arc and a nonnegative combination of vectors $(\cos t,-\sin t)$ for $0\le t\le\gamma$. To cancel $r\sin\gamma$ in the first coordinate costs at least $r\sin\gamma\,\sin\gamma/(-\cos\gamma)$ in the second, because $\sin t\ge(-\cos t)\sin\gamma/(-\cos\gamma)$ whenever $\cos t<0$. Hence $d\ge r(1-1/\cos\gamma)\ge 2r$.

For the plane normal inequality with either station as origin, a chord in its tangent frame is likewise the increment of an $r$-arc plus such an extra combination (with transverse sign adjusted). The arc displacement minus $r$ times the starting inward normal is perpendicular to the ending tangent and has nonnegative scalar product with every tangent of the arc, since $\sin(\gamma-t)\ge0$. Its length is $r$. Thus the inward ball is empty, and the outward one is empty by convexity. This proves the required normal chord inequalities on one arm, also for the opposite orientation. Adding the height interval preserves uniqueness of projection by the product formula.

The two arms do not interfere. At nonterminal sections the horizontal projection of every offset of length $\le\rho$ lies strictly in $x>0$ on the right, except at the join. Indeed $x(s)-\rho\sin\theta(s)$ increases up to the vertical tangent and then decreases to a strictly positive terminal value. Forward terminal cones also stay in $x>0$ since the terminal first coordinate exceeds $\rho$. Reflection gives the other half. Thus this distance check only needs a common axis tangent at the center, even for independent clocks.

## Jointly exact arc and walls

Use the smoothed radius $b_*\to b$ and the transverse stretch of the [tall U](./R940-two-isometric-corridors-join-both-complete-caps-of-a-tall-closed-moving-U-through-one-negative-and-one-flat-side.md) with a long constant stretch plateau. The limiting extrusion is the boundary of the $b$-neighborhood of the rectangular core just checked. Its offset interval reaches a distance strictly greater than one on either side since $\rho-b=1.005$ and $b=1.01$. The round cap smoothing and stretch preserve a strict margin: the unstretched curvature bound is at most $\max\{1/b, .45/(1-.45b_*)\}+o(1)<.992$ for sufficiently small changes. The logarithmic transition can be chosen to give bound $.995$ afterwards. Local $C^1$ graph convergence first for cap rounding and then for height stretching, together with these strict curvature margins, gives the distant and local normal checks as in the tall U proof. All smallness choices are uniform on compact clock intervals. The same argument tolerates the small surgeries below.

Write $\alpha_q(s)$ for the tangent angle. Away from the ends of the moving arc, including the whole part needed below, the smooth angle is **affine**:
$$
 \alpha_q(s)=K_* s+c_*-(1-\eta)Lq/B,\qquad
                K_*=(1-\eta)/B+\eta k_0.
$$
On the inner wall use the material coordinate $x=s-b_*\alpha_q(s)$. When a material label stays in this affine region its angle is
$$
 \alpha_q=\alpha_0-\omega q,\qquad
 \omega=\frac{(1-\eta)L}{B(1-b_*K_*)}\ \longrightarrow\ 2.2/1.23 .
$$
This is greater than $1.788$ and less than $1.790$ for sufficiently small changes. The labels with initial angles in $[1.82,1.92]$ remain strictly in the moving arc: their limiting angle stays above $.030$ and below $1.921$. This checks the assumption in deriving the affine formula, by direct substitution or first exit.

For the entire upper and lower profiles through these labels take the same registration $x$ up to $|v|=1.42$ from the inner equator, where $v$ is arclength of the profile. In the original tube with profile $(a(v),d(v))$ the points are
$$
 O_q-(1/K_*-a(v))N_{\alpha_q}+d(v)W
$$
with $O_q$ the center of the circular part of the axis. They are all moved by the **same rigid motion**, of translation of centers and rotation $-\omega q$. In particular both halves of the raised profile belong to this one body. Its portions with $1.36\le |v|\le1.40$ are on translated circular arcs for small smoothing. Their radii in the horizontal plane tend uniformly to $B-b\cos((|v|-H)/b)$. Their Gaussian curvature tends to
$$
 -\frac{\cos((|v|-H)/b)}{b(B-b\cos((|v|-H)/b))}<-.79.
$$
Thus the arc contains a true negatively curved region of fixed area on **each** roof. For example each of those two rectangles has area $>.0029$ by integrating $(1/K_*-a(v))\,d\alpha_0\,dv$.

On the remainder of the inner wall use the [scaled Cauchy construction](./R940-macroscopic-exact-walls-up-to-the-roof-of-the-U-by-uniform-hyperbolic-scaling.md) with common positive $j(x)$ equal to $K_* /(1-b_*K_*)$ on the above interval and equal to the common longitudinal curvature in the end germs. The actual longitudinal curvature in $x$ is $\kappa/(1-b_*\kappa)$, strictly positive on the chosen working interval. Take all splices in the constant stretch part, using inner and outer walls through $|v|=.10$. The widths of the inner Cauchy domains in $x$ consumed by the propagation tend to zero with inverse stretch. On $[1.84,1.90]$ and a neighborhood the solution therefore agrees with the original profile at that clock: their metric and Cauchy data agree on the larger arc. The transition there changes nothing. The flat moving portion of the outer wall and the rigid cutoffs at the ends work unchanged.

The original area, volume and integrated mean curvature separate into terms depending on constant length and total turn on each arm. Use the three reflected upper controls of the tall U proof in a common end region above the stretch, away from the rotating arc. They apply independently to the two arms: plane closures at the central sections are fixed, and each right or left arm is changed by a uniformly small splice. In particular one can use fixed end stations between $.003$ and $.009$ from the terminal section with a common strictly positive curvature germ and a narrower retained terminal collar. A fixed preliminary bump varies the transverse curvature at one of the three points to obtain the independent rows $(1,2\mathcal H,K)$. The other two may be chosen on the round part with distinct longitudinal curvatures. The implicit restoration of the three integrals can thus be performed while preserving all the exact pieces.

For a global registration, interpolate $b_*$ on the inner region through $|v|=1.42$ to $-b_*$ at the outer wall by a smooth function $\hat a(v)$ between these two values. At each transverse level keep $s-\hat a(v)\alpha_q(s)$ fixed. Its derivative in $s$ is positive. This agrees with both wall labels, all designated end identifications and the rotating arc. Use the interior divergence adjustment in the remaining upper domain and reflect below. This domain is a disk: in material rectangle coordinates a single protrusion of the lower boundary is reserved for the arc. For example take a smooth graph above the inner wall, identically at $1.405$ on the required angular range, coming back down within the slightly larger agreement interval. Use an arbitrarily small trimming of the two fixed-width walls and the end collars within their equality neighborhoods. The area difference is supported away from this graph and the other three sides, and has integral zero by reflection and the arm area identity. Straightening the graph reduces the divergence step to the usual rectangle. This proves all the simultaneous claims, leaving a specific initially curved roof and the rotating part as data for the free problem.
