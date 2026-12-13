# A short-chord upper bound using both endpoint normals

**Proved.** The [whole-motion chord intervals](R940-common-whole-motion-chord-intervals-on-all-the-prescribed-pieces-of-the-bending-arm-torus.md) on the first fixed-shoulder construction survive every time and the entire strip widths. A sharper **upper** test using the two tangent planes excludes a common metric with relative error even $.006$ on any closed filling of those pieces with the required tube. This uses just $t=.68$ and $t=1$. The upper comparison below is independent of the proposed construction.

## Midpoint comparison with one or two normals

Let a complete $C^2$ embedded surface with reach at least $r>0$ have two points at chord distance $0<d<2r$. Write $l$ for their intrinsic distance and $h=l/(2r)$. Put $\alpha_i=\arcsin |N_i\cdot e|$, where the $N_i$ are the two unit normals and $e$ is the directed unit chord. Then $h\le\arcsin(d/(2r))$, and there is a $\delta\in[0,\pi/2)$ such that
$$
 d\cos\delta \ \ge\
 r\left(2\sin h + E(h,\alpha_0+\delta)+E(h,\alpha_1+\delta)\right), \tag{1}
$$
where
$$
 E(h,a)=
 \begin{cases}
 \frac14\sin(h+a)(1-\cos(h-a)),&0\le a<h,\\
 0,&a\ge h.
 \end{cases}
$$
An unavailable endpoint normal can simply be dropped. For each $a$, the right side contributions increase weakly with $h$ on $[0,\pi/2]$ and decrease weakly with $a$. Therefore an attempted lower bound on $l$ can be tested directly against (1).

For the ordinary short-chord estimate, project the chord to the surface in the open $r$-tube. The projection stays within $d$ of the starting point by using the nearer endpoint as a competitor. If intrinsic distance from the start ever reached $\pi r$ along that continuous projection, a minimizing geodesic of length $\pi r$ would have chord at least $2r$. Indeed along a unit-speed geodesic the tangent turns at speed at most $1/r$, giving that inequality by integration of its projection on the middle tangent. The same argument then gives the stated inverse sine comparison for the actual shortest geodesic.

Take $V$ to be the oriented middle tangent of a shortest geodesic, $\delta$ its angle to $e$, and $T,B=N\times T,N$ the moving frame along the geodesic. The comparison just given yields $d\cos\delta\ge 2r\sin h>0$. Work on either half in the dimensionless arclength $v$ measured from its midpoint, $0\le v\le h$. Keep $T$ oriented in the original direction along both halves. As the path is a geodesic, $T',B'$ are normal and
$$
 |T'|^2+|B'|^2=|N'|^2\le1 .
$$
The two components $V\cdot T,V\cdot B$ thus have joint derivative of norm at most $|V\cdot N|$, which is at most $\sin v$ because $N(0)\perp V$. Integration and orthonormality give
$$
 \big|(V\cdot T-1,V\cdot B)\big|\le1-\cos v,
 \qquad
 V\cdot T\ge\cos v+\tfrac12\big(\sin^2 v-(V\cdot N)^2\big).
$$
This is where the surface normal rotation bound improves the usual middle tangent projection.

Measure $\lambda=h-v$ from endpoint $i$. For $a=\alpha_i+\delta$ the angle of $V$ with the moving tangent plane is at most $a+\lambda$ by the normal speed bound. In particular for $0\le\lambda\le(h-a)/2$ we have $|V\cdot N|\le\sin(a+\lambda)$, when $a<h$. Integrating the extra nonnegative term there gives
$$
 \frac12\int_0^{(h-a)/2}
   \big(\sin^2(h-\lambda)-\sin^2(a+\lambda)\big)\,d\lambda=E(h,a).
$$
This proves (1) and the monotonicities, since both sine squares in the integral are on $[0,\pi/2]$.

## A material pair on the $x$ side

Use the [rigid square shoulders and four moving arms](R940-a-rigid-inner-wall-two-fixed-shoulders-and-four-full-bending-arms-with-common-distances-through-a-large-torus-opening.md) with their first profile parameters. Choose the outer waist point at arclength $m=1.49$ from its positive $x$ tip and height $z=.059$, and the upper positive $x$ arm point at arclength $u=1.96$ from the outer crossing and transverse coordinate $w=.011$. Both labels are in the interiors of the prescribed widths. We verify
$$
 d_{.68}>2.355,\qquad
 d_1<1.879,\qquad \alpha_0(1)<.507,\qquad\alpha_1(1)<.889. \tag{2}
$$
Only the terminal tangent planes are needed.

Here are explicit formulas to check the margins in the zero-width **smoothing limit**, keeping the material strips themselves at full width. Use $s=1.003,C=2.02,H=2.07,A=2.0262$. At either time put $a=2.071+3.015t,\ h_*=.075+.32t$, and
$$
 X=a+C(1-\cos\beta),\qquad Z=h_*+C\sin\beta,\qquad
 \phi=\operatorname{atan2}(X-A,H-Z).
$$
The equation $h_*+C\beta+\sqrt{(X-A)^2+(H-Z)^2}=4.01$ places $\beta$ within $(.5911114,.5911116)$ at $.68$, and within $(.1058644,.1058646)$ at $1$, by substitution. At $.68$ the arm point is on the round corner with $\psi=(u-h_*-C\beta)/s$ and coordinates $(X+s\cos\psi,w,Z+s\sin\psi)$. At $1$ put $v=u-h_*-C\beta-s\phi>0$. The point is
$$
 (X+s\cos\phi-v\sin\phi,w,Z+s\sin\phi+v\cos\phi)
$$
with normal $(\cos\phi,0,\sin\phi)$.

For the waist at $.68$ put $R=1.004,\ b_0=\sqrt{3.92^2-2.055^2}$, $j=.015+.32 b_0$, $\theta=(m-j)/R$. The position is
$$
 (a+s-R(1-\cos\theta),j+R\sin\theta,z).
$$
For the terminal waist put $\theta=\arccos(b_*/5.07)$ with $2.07599945<b_*<2.07599946$ as in the chord calculation. With $v_*=m-.015-R\theta>0$, the position is
$$
 (a+s-R(1-\cos\theta)-v_*\sin\theta,\ .015+R\sin\theta+v_*\cos\theta,\ z)
$$
with normal $(\cos\theta,\sin\theta,0)$.

For example these give the following enclosures for the vector from waist to arm.
$$
\begin{array}{c|ccc}
t&\Delta x&\Delta y&\Delta z\\ \hline
.68&(.31438,.31442)&(-1.46798,-1.46794)&(1.81527,1.81532)\\
1&(.12578,.12584)&(-1.05163,-1.05159)&(1.55012,1.55019)
\end{array}
$$
At $1$, $1.12660<\phi<1.12662$ and $1.14892<\theta<1.14894$. The terminal absolute normal projections divided by chord are below $.485$ and $.775$ respectively, which imply (2). These decimal bounds follow by the alternating sine and cosine series through degrees 16 and 17, comparing angles by their sines and cosines in the first quadrant. Both terminal labels are in the interiors of straight sectors away from the transition stations. Their normals therefore converge to the stated normals as the positive smoothing widths decrease. For the waist this also follows from uniqueness of the limiting support normal and convergence of the convex bodies. The previous uniform position convergence and the strict margins give (2) for all sufficiently small positive smoothing widths.

## No closed filling within the required tolerance

The initial opposite $y$ waist marks force $D_0>9.87$, so any filling with the required reach has $r=.987$ available. Suppose its terminal intrinsic distance for this pair is at least $2.34$. Apply (1) with $h_0=2.34/(2r)$ in place of $h$ using monotonicity. The function
$$
 F(\delta)=r\big(2\sin h_0+E(h_0,.507+\delta)+E(h_0,.889+\delta)\big)-1.879\cos\delta
$$
would be nonpositive somewhere in $[0,\pi/2]$. For $\delta\ge .3$ the first sine term alone beats the cosine term by more than $.034$. On $[0,.3]$ the function is convex. Indeed for $.507\le a<h_0$ the second derivative in $a$ of $E$ is $(2\sin(2a)-\sin(h_0+a))/4>0$, and its first derivative tends to zero at $a=h_0$. Direct substitution gives
$$
 F(.1)>.0026,\qquad 0<F'(.1)<.005 .
$$
The same alternating series bounds suffice here. Its tangent line proves strict positivity throughout. This contradiction gives terminal intrinsic distance below $2.34$.

At $.68$ the intrinsic distance exceeds $2.355$ by the chord alone. If the Gram tensors were all within $.006$ relative error of one common metric, distances could change by at most the factor $\sqrt{1.006/.994}<2.355/2.34$. This excludes every such filling, with arbitrary free interiors. In particular a replacement must release the coupled exterior turn or the physical waist data. This restriction does not affect the independent isometric extensions of each pair of parallel arms with the fixed shoulders.
