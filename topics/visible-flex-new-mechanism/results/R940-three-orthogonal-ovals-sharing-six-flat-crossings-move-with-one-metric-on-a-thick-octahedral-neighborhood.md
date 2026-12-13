# Three orthogonal ovals sharing six flat crossings move with one metric on a thick octahedral neighborhood

**Proved.** There is a motion of a connected sphere with eight triangular openings. All three coordinate planes carry complete, moving, arclength-parametrized ovals. Their cylindrical bands have full widths $.50,.20,.20$, with overlaps of positive area at all six axis stations. The whole material has one fixed metric. The bands alone have area greater than $21.89$. With $D_0$ the initial diameter, the following bounds hold together at $t=25/27$:
$$
 9.61<D_0<9.63,\qquad \delta_{\rm mat}\ge3.00,\qquad \delta_{\rm E}>.19.
$$
The marked lower bound reaches $3.24$ at $t=1$. Throughout the motion the embeddings are $C^2$ and depend continuously on time in $C^2$. Absolute principal curvatures are at most one. At radius $.97>.1D_0$, in fact at any radius below one, **every pair of distinct feet** has strictly separated opposite normal centers.

The motion trades the lengths of two axial supports. On the two other ovals the increasing axis uses up length stored in an inward depression. This construction dispenses with the oblique half-strips that had a [short-geodesic obstruction](R940-one-geodesic-between-the-fifth-bend-and-the-arm-obstructs-the-long-lead-filling-at-the-forced-radius.md). The proof concerns the material outside the eight openings. It does not assert a common-metric filling or reach of a surface with free edges.

The [generator](../scripts/r940_three_orthogonal_ovals_with_six_flat_crossings_and_eight_triangular_openings.js) takes a time and a subdivision count and writes an OBJ mesh of the bands, including the shared rectangular regions only once. With no arguments it reports the end residuals, area, mesh topology and sample radii for six poses. The continuous claims below are proved analytically.

## Three moving plane ovals

Set
$$
 A=4.70,\quad C=1.46,\quad a=A-(A-C)t,\quad c=A+C-a,\qquad
 b=4.10,\quad e=.90,\quad L=6.82,\quad Q=\pi/2 .
$$
Use quarter arcs in each of the three coordinate planes and reflect them in the adjacent axes. The oval in $xz$ joins $(a,0)$ to $(0,c)$ by a vertical segment of length $c-1$, a quarter turn of radius one, and a horizontal segment of length $a-1$. This gives a fixed total length. Smoothing of all three ovals is specified below.

In $xy$ and $zy$ use coordinates $(r,y)$ with $r=x$ or $r=z$, and let $p=a$ or $p=c$, respectively. Join $(p,0)$ to $(0,b)$ with arclength $L$ and directed tangent and inward normal
$$
                 T=(\sin\theta,\cos\theta),\qquad N=(-\cos\theta,\sin\theta).
$$
Start straight with $\theta=0$ for length $e$. Turn to $u$ at angular speed $\operatorname{sgn} u$, continue straight for length $\ell$, turn down to $-Q$ at angular speed $-1$, and finish straight for length $v$. Let $B=b-e-1=2.20$ and $m=2$ for $u>0$, $m=0$ otherwise. The three equations for height, length and the starting coordinate give
$$
 \ell=\frac{B-m\sin u}{\cos u},\qquad v=L-e-Q-mu-\ell,\qquad
                 p=v+m\cos u+1-m-\ell\sin u .                         \tag{1}
$$
In particular $p'(u)=-\ell(1+\sin u)/\cos u<0$. The two branches have the same first derivative at zero. On $[-1,.73]$ one has $\ell>1.15$, $v>.27$, $p(-1)>4.70$, $p(.73)<1.46$. To check these inequalities, $\ell$ decreases on each part by its derivative $(B\sin u-m)/\cos^2u$, and $v'=-\ell\tan u$ so the minimum of $v$ occurs at one of the two ends. Thus the solution is unique in this interval. An important feature is
$$
        u>0\ \Longrightarrow\ p<p(0)=L-b+2-Q<3.15 .
$$
The other radius in the $xz$ plane then exceeds $3.01$. All numerical inequalities in (1) and below can be obtained with $3.14159265<\pi<3.14159266$ and the sine and cosine series through degrees $15$ and $16$ with the first omitted term as error on $[-1,1]$.

## Continuous rounding with exact endpoints

Use $\epsilon=10^{-5}$. Replace every piecewise linear angle by its average over $[-\epsilon,\epsilon]$, extending the initial and final constants. Equivalently replace a ramp $s_+$ by
$$
 P_\epsilon(s)=
 \begin{cases}
  0&s\le-\epsilon,\\
  (s+\epsilon)^2/(4\epsilon)&|s|\le\epsilon,\\
  s&s\ge\epsilon.
 \end{cases}
$$
The resulting curvature is continuous and bounded in magnitude by one. In the $xz$ plane the rounded turn occupies length $Q+2\epsilon$ and has equal displacements $d_\epsilon$ in the two coordinates, in absolute value, by reversal symmetry. Take the two straight lengths $c-d_\epsilon$ and $a-d_\epsilon$, restoring the endpoints with quarter length
$$
                     L_0=A+C-2d_\epsilon+Q+2\epsilon.
$$
Here $|d_\epsilon-1-\epsilon|<4\epsilon^2$ by the angle averaging error.

For (1) use independent parameters $u,d$, with $d=|u|+\ell$ at the trial. Write $j=e+|u|$, $k=e+d$, $l=k+Q+u$. The rounded angle on $0\le s\le L$ is
$$
 \theta_\epsilon(s)=\operatorname{sgn}(u)\big(P_\epsilon(s-e)-P_\epsilon(s-j)\big)
                     -P_\epsilon(s-k)+P_\epsilon(s-l).                  \tag{2}
$$
The two endpoint integrals are $\int(-\sin\theta_\epsilon,\cos\theta_\epsilon)=(p,b)$. We verify uniform exact solvability. Before smoothing their derivative columns in $u,d$ are
$$
       \binom{-\ell\cos u-1-\sin u}{-\ell\sin u+\cos u},
       \qquad \binom{-1-\sin u}{\cos u},\quad \ell=d-|u| .
$$
Indeed the angle derivatives are the interval indicators of $[j,l]$ and $[k,l]$, respectively, in $L^1$. This extends continuously through $u=0$, also after averaging. The determinant equals $-\ell(1+\sin u)$. Its magnitude is greater than $.34$ for $u\le0$ by $\ell\ge2.20$, and greater than $1.15$ otherwise. The inverse maximum row sum is below $30$ by the displayed columns and $\ell<4.08$.

On a ball of maximum radius $10^{-6}$ about the trial the columns change in maximum row-sum norm by less than $20\cdot10^{-6}$ using the unsmoothed formulas. Averaging the angle changes it by at most $\epsilon/2$ and only within distance $\epsilon$ of its four breakpoints, so each integral changes by at most $4\epsilon^2$. Each derivative indicator changes by less than $4\epsilon$ in $L^1$, giving a further row-sum error below $9\epsilon$. Thus subtraction of the endpoint residual multiplied by the fixed trial inverse is a contraction with constant below $.004$ on the ball. Its correction at the trial has norm below $120\epsilon^2$, so it maps the ball inside itself. This gives one continuous choice of exact corrected parameters. The unrounded and corrected positions at corresponding arclengths differ by less than $.00003$ by integrating the angle estimates. For $xz$ one may compare at equal fractions of the quarter length, with the same budget.

In particular the initial straight length on the two transverse ovals exceeds $.899$, the final straight length exceeds $.26$, and the angle is either nonincreasing or first increases and then decreases. If the corrected $u$ is positive, the other $xz$ radius still exceeds $3.01$ since $p(0)<3.14921$ and $|p'|<20$ near zero. Its $xz$ straight length at this shared station exceeds $2.009$. All arcs are straight near the joins to their reflected copies. The curves are $C^2$ and continuous in $C^2$ even through disappearance of the first bend, by (2) with the fixed positive averaging length.

## The material and its gluing

Extrude the $xz$ oval by $|y|\le W=.25$, the $xy$ oval by $|z|\le w=.10$, and the $zy$ oval by $|x|\le w$. The proof also allows $W=.251$, $w=.101$. The metric on every rectangle is $ds^2+dh^2$ for arclength $s$ along the plane curve and extrusion parameter $h$. Identify their overlaps, which are flat with fixed material coordinates measured from the stations.

For instance near the positive $x$ station, the overlap is precisely $x=a$, $|y|\le W$, $|z|\le w$. For an intersection the transverse oval must have $|y|\le W$, hence it is on its first straight. This uses monotonicity of the $y$ coordinate. On the $xz$ oval the straight length there exceeds $.45$. Similarly at the $y$ stations the overlap is the rectangle of half sizes $w,w$, since $r$ on the transverse oval remains above $.26$ until its final straight. Indeed $r$ is decreasing or first increasing and then decreasing, and its value at the start of the final straight is its remaining length. These are all the intersections. There are no triple overlaps. The planar identifications preserve both the metric and the indicated inward normals. They are independent of time, as are all the material lengths.

The resulting surface is a regular neighborhood of the graph with vertices $\pm x,\pm y,\pm z$ and all the twelve edges between different coordinate axes. In cyclic order at each vertex the two perpendicular strips alternate. Equivalently the eight choices of coordinate signs each give one triangular complementary boundary cycle, by following the sides of the three bands facing that octant. The Euler characteristic is $6-12=-6$ and the surface is orientable, so it has genus zero. One may round all free corners by using the slightly larger widths first, retaining the indicated core. The nominal area including each overlap only once is
$$
             2L_0+1.6L-.48>21.89 .
$$
For a numerical reproduction, the script integrates (2) and the central turn by sixteen-point Gauss quadrature on each interval between consecutive ramp breakpoints. It starts Newton's method at the unique solution of (1). At $96$ subdivisions along the central parts of the quarter arcs the joined mesh has $3474$ vertices and $4656$ faces, Euler characteristic $-6$ and eight boundary cycles. The mesh uses the untrimmed nominal widths.

## The rolling comparisons

First consider one of the three plane ovals. Its signed layers are given on a quarter by
$$
           (r_\sigma,y_\sigma)=(r-\sigma\cos\theta,y+\sigma\sin\theta),
                    \qquad -1\le\sigma\le1
$$
and reflections, with the analogous formula for the central oval. Their tangent is $(1+\sigma\theta')T$. For $|\sigma|<1$, $y_\sigma$ is strictly increasing up to the last straight, where it is constant. The function $r_\sigma$ is nonnegative and decreasing or first increasing and then decreasing, by the sign of $\sin\theta$. The initial coordinate is $p-\sigma>0$ and the last straight runs down to $r_\sigma=0$. At fixed interior height the derivative of $r_\sigma$ with respect to $\sigma$ is $-1/\cos\theta<0$. Consequently the reflected ovals are simple and strictly nested. At the height of a terminating straight the same ordering follows by taking the limit from interior heights for its outer endpoint and using the straight to the axis. Thus the normal parametrization is single-sheeted for $|\sigma|<1$. Any strictly nearer foot would also be a normal foot in this range. The centers on opposite sides are therefore separated by at least twice the layer distance, since a segment between them crosses the original oval. Passing to the limit gives separation at $\sigma=\pm1$. All the coordinate monotonicities just used hold weakly at these limiting layers.

A single extruded band inherits this property by projection. We prove the cross comparisons at unit radius as well. We can use absolute coordinate values in the axial planes since all four quadrant offsets have the corresponding weak signs. For a free extrusion coordinate we may take the closest choice in its whole interval. Write $+$ for an inward center and $-$ for an outward one.

### Two transverse bands

Let the shared axis be $y$. The $+$ center has $|y_+|\le b-1$. If $|y_-|\ge b-1$ on the other band, compare that $-$ center in its plane with the $+$ center on its own terminating straight at height $b-1$, using the lateral coordinate of the first band's extrusion. The lateral coordinate has magnitude at most $w$ and hence is available on the straight. The original three-dimensional distance is at least this planar distance, which is at least two.

If $|y_-|<b-1$, the lateral coordinate $r_-$ on the second band's quarter is at least $2+w$. Indeed it starts at $p+1\ge2.46$. At a crossing of height $b-1$ the planar comparison with all points of the terminal straight of the $+$ layer forces $r_-\ge2+w$. Between these endpoints $r_-$ has no strict minimum below both of them, by its monotonicity pattern. This proves the result including all extrusion shifts.

### A transverse band and the central band

Use the common axis $r$, and call the other coordinate in the central plane $z$ for this paragraph. The central band has free coordinate $|y|\le W$ and the transverse one $|z|\le w$. The central oval is the rounded rectangle, with its two positive quarter coordinates monotone.

Suppose the central center is inward. Its $r$ coordinate in absolute value is at most $p-1$. If the transverse outward coordinate $r_-$ is at least $p-1$, use the transverse inward straight at $r=p-1$ with the chosen $y$ shift. This bounds the distance below by the planar comparison. Otherwise, when the transverse outward layer reaches $r=p-1$, comparison with that entire inward straight forces $y_-\ge2+W$. The layer thereafter has nondecreasing $y_-$, giving the required separation.

Now take the central center outward. First suppose the transverse inward coordinate is at most $p-1$. If the central outward coordinate is at least $p-1$ use the central inward straight with the chosen $z$ shift. Below $p-1$ on the central outward layer we have $|z_-|\ge2+w$ by comparison at the crossing and monotonicity. This covers all these pairs.

A transverse inward coordinate greater than $p-1$ requires a positive first turn. The transverse inward center has $|y_+|\ge .899$, since it has left the initial straight. The central outward center on its initial straight has $r=p+1$, and comparison to the transverse outward straight at that coordinate with $|y|\le W$ suffices. Beyond the central straight the outward center has $|z_-|>2.009$ by the other-radius estimate and monotonicity. Now even just the two unshared coordinates give
$$
                        (.899-.251)^2+(2.009-.101)^2>4 .
$$
This proves both orders on the entire material.

For distinct feet $P,Q$ with inward normals $N,M$, the squared separation at signed radius $s$ less $4s^2$ has the form
$$
        |P-Q|^2\ \pm 2s(P-Q)\cdot(N+M)-s^2|N-M|^2 .
$$
It is concave and positive at zero, so all comparisons are strict at $0<s<1$. The curvature bound follows directly from (2) and the central turn.

## Size and two displacements

For the unrounded $xz$ quarter every radius is at most $1+\sqrt{(a-1)^2+(c-1)^2}$ by the corner center and straight interpolation. For either transverse oval the centers of its two unit-radius arcs are $(p-\operatorname{sgn}u,e)$ and $(v,b-1)$. The maximum norm on a straight interval is attained at an endpoint. For the two transverse radii occurring initially and at the test time, direct substitution in (1) gives the following upper bounds.

| $p$ | Interval for $u$ | Upper bound for $v$ |
|---|---|---|
| $4.70$ | $(-.9970,-.9968)$ | $.30$ |
| $1.46$ | $(.7229,.7231)$ | $1.74$ |
| $4.46$ | $(-.8027,-.8024)$ | $1.19$ |
| $1.70$ | $(.6282,.6285)$ | $1.83$ |

Bounding radii by the center norms plus one, adding the smoothing allowance, then including the orthogonal extrusion in quadrature, gives an initial maximum below $4.815$ and a maximum below $4.61$ at $a=1.70,c=4.46$. Initially the first arc on the long transverse side contains the farthest radial point of the circle about $(3.70,.90)$, since the direction $-\arctan(.90/3.70)$ lies between $u$ and zero. Its radius before smoothing is greater than $4.8078$. The opposite point gives the initial diameter lower bound.

Thus at $25/27$ the diameter decrease exceeds $.39$, giving Hausdorff discrepancy greater than $.19$ under any rigid alignment. The two marked $x$ stations move toward one another from distance $9.40$ to distance $3.40$, giving maximum material displacement at least $3.00$ even after alignment. At the final time their distance is $2.92$, giving the larger lower bound $3.24$. The final pair of transverse ovals has simply exchanged roles up to an ambient symmetry, which is why both positive displacement claims use the earlier test time.

The central problem remaining for this configuration is to replace the eight free boundary cycles by disks with the same metric at all times and with the required global tube.
