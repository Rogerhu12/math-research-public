# A longer outer waist and two material meridians on a smooth torus opening past three tenths

**Proved, with a partial common metric.** The [two-waist length condition](R940-the-waist-amplitude-cost-on-the-shot-torus-and-a-required-length-for-a-radial-material-opening.md) leads to a different family of physical surfaces. These are smooth embedded tori on one material domain for $0\le t\le1$. They have
$$
 D_0\le9.966,\qquad \operatorname{reach}\ge1.003,\qquad
 \delta_{\rm mat}>3.029>.3039D_0,\qquad
 \delta_{\rm E}>1.129>.1132D_0 .
$$
Both displacement estimates use $t=1$. A single smooth material identification gives the same full Gram tensor on **two open waist collars** and **two entire meridian circles** crossing them. The remaining two annular regions have no claimed common metric. The argument concerns new physical bodies and does not use the earlier 435-edge family.

## Two planar cores of one perimeter

Use $R=3.97,\ a=2.08,\ q=5.11$. Let $E^0$ be the disk of radius $R$ clipped to $|x|\le a$, and let $E^1$ be the convex hull of the disk of radius $b$ and the two points $(\pm q,0)$. All disks are centered at the origin. Choose $b$ by equal perimeter:
$$
 L=4\left(\sqrt{R^2-a^2}+R\arcsin(a/R)\right)
  =4\left(\sqrt{q^2-b^2}+b\arcsin(b/q)\right).
$$
The formulas follow by the lengths of the straight and circular pieces. The right side has derivative $4\arcsin(b/q)>0$. At $b=2.15,2.16$ its values lie in $(22.277,22.278),(22.294,22.295)$, while $22.283<L<22.284$. For example these bounds follow by squaring for the radicals and taking terms $j=0,\dots,15$ of
$\arcsin x=\sum\binom{2j}j x^{2j+1}/(4^j(2j+1))$
with remainder at most $x^{33}/(1-x^2)$.

Write $\eta=10^{-4}$. Use a fixed even nonnegative $C^\infty$ mollifier of mass one supported on $[-\eta,\eta]$, for instance the normalized $\exp[-1/(1-(s/\eta)^2)]$ there. Use it to convolve the two angular support functions, periodically. Add $.001$ to each and interpolate the resulting support functions linearly in $t$. Denote the smooth convex bodies so obtained by $E_t$. Explicitly the raw supports in direction $(\cos u,\sin u)$ are
$$
 h^0=
 \begin{cases}
 R,&R|\cos u|\le a,\\
 a|\cos u|+\sqrt{R^2-a^2}|\sin u|,&R|\cos u|>a ,
 \end{cases}
 \qquad h^1=\max(b,q|\cos u|).
$$
The nonnegative curvature measures $h^j+(h^j)''$ give curvature radii at least $.001$ after these operations. Equivalently the convex sum of angularly averaged rotations has been thickened by a planar disk of radius $.001$. The support parametrization $h e_r+h'e_\phi$ has derivative $(h+h'')e_\phi$ and perimeter $\int h$. Thus the new perimeters are all $L+2\pi(.001)$.

Each $E_t$ contains the radius-$2.081$ disk and lies in the disk of radius $3.971+1.14t$. Its positive $x$ intercept $a_t$ is linear by the two mirror symmetries. A support function of a body in a radius-$r$ disk changes by at most $r$ times the angle. Consequently
$$
 2.081\le a_0\le 2.081397,\qquad
 5.110489\le a_1\le 5.111,\qquad a_1-a_0>3.029 .
$$

## Smooth spatial cores

Write $p=(x,y)$ and $\rho=|p|$. The core's height and bounding radius are
$$
 H_t=.12+(a_1-a_t)/2,\qquad B_t=3.98+2t.
$$
For any two reals $u,v$ put
$$
 M(u,v)=v+\int (u-v-s)_+\,\omega(s)\,ds
$$
using the same mollifier. This is smooth, symmetric, convex, nondecreasing in each argument, lies between $\max(u,v)$ and $\max(u,v)+\eta$, and equals the maximum when $|u-v|\ge\eta$. These assertions follow by integration and evenness. Denote by $d_t$ the signed distance to $\partial E_t$, negative in $E_t$. This function is convex: it is the supremum of $p\cdot e-h_t(e)$ over unit vectors $e$, by separation outside and the maximal centered inscribed radius inside. It is smooth near $|d_t|\le 3\eta$ because the inward parallel curves there have positive curvature radius and are support curves of the corresponding smaller parallel bodies.

Take the compact solid $C_t$ defined by
$$
 \begin{aligned}
 M\left(M(d_t(p),|z|-H_t),\sqrt{\rho^2+z^2}-B_t\right)&\le0,\\
 M(r_i-\rho,|z|-H_t)&\le0,\qquad r_i=2.012 .
 \end{aligned} \tag{1}
$$
The first constraint defines a convex body. Its nonsmooth inputs are inactive near its boundary wherever they are nonsmooth: there only distances within $2\eta$ of zero can enter through $d_t$, and near $z=0$ the height constraint cannot be active. The origin is strictly interior to this convex body, so its boundary gradient cannot vanish. The second constraint is the pullback of a convex inequality in $(\rho,z)$; only its part at $\rho\ge r_i$ matters and its active gradient is nonzero. In the region $\rho\le2.05$ where the second constraint rounds the inner corner, the first one merely requires $|z|\le H_t$ since $2.05<2.081-2\eta$ and $\sqrt{2.05^2+1.636^2}<3.98-2\eta$. For $\rho\ge2.04$ the second constraint merely requires $|z|\le H_t$ near its boundary. Hence (1) has smooth joins on an open overlap.

At $|z|\le .11$ the section is exactly $E_t$ with the open radius-$r_i$ disk removed. Indeed $H_t\ge.12$ and
$\sqrt{(3.971+1.14t)^2+.11^2}<B_t-2\eta$.
At each $|z|\le H_t$ the inner hole is a disk of radius in $[r_i,r_i+\eta]$, and the convex outer section contains the disk of radius $2.05$. At the top and bottom one obtains planar annuli smoothly meeting the side walls. These descriptions show directly that the boundary is a connected torus, smooth also in the parameter. They also follow by slicing in any vertical plane through the axis: the positive radial part of the slice is the intersection of two convex sets in $(\rho,z)$ with nonempty interior.

## All signed normal balls

The solid $C_t$ has reach at least $r_i$. For an outer boundary point $P$, every $Q\in C_t$ lies on the inward side of its supporting plane. For a point controlled by the inner constraint the outward unit normal has the form $\nu=(-\alpha e_r,\beta)$, $0\le\alpha\le1$. Convexity in $(\rho,z)$ gives, for $Q$ at radius $\rho'$ and relative angle $v$,
$$
 \nu\cdot(Q-P)\le \alpha\rho'(1-\cos v)
 \le |Q-P|^2/(2r_i).
$$
Here both radii are at least $r_i$. This covers the common planar parts as well. For every $0<b<r_i$ the inequalities give strict nearest-foot uniqueness at $P+b\nu$ by squaring the distance to any other $Q$. Conversely a nearest foot of an exterior point lies on the outward normal.

Now take as physical surface $S_t$ the outward parallel boundary at distance $s=1.003$ from $C_t$. The whole normal map of $C_t$ is injective on distances $(0,r_i)$. It is regular there by the same inequality applied in the limit along tangents, bounding the curvatures in the outward focal direction. The normal map of $S_t$ at signed distances of absolute value less than $s$ stays in that range, since $2s<r_i$. Hence $S_t$ is smooth with reach at least $s$. The initial body bound gives $D_0\le 2(B_0+s)=9.966$.

## One material frame on both collars and both complete meridians

The waist collars $|z|<.10$ are actual vertical cylinders over the outer parallel of $E_t$ at $s$ and the inner circle of radius $r_i-s$. A foot higher in absolute height cannot intervene because the outward normal there has vertical component with the same weak sign as $z$. The two perimeters are constant, namely $L+2\pi(.001+s)>28.59$ and $2\pi(r_i-s)$. Use the oriented arclength on each measured from its positive $x$ axis point, and the physical height, to give fixed material charts with Euclidean metric. The negative $x$ axis points are also fixed labels by symmetry.

The plane $y=0$ gives two closed meridians. On the positive $x$ side the original core's section is a rectangle $[r_i,a_t]\times[-H_t,H_t]$ with the four corners rounded by the same fixed $M$ prescription. Indeed the bounding sphere is inactive since $\sqrt{a_t^2+H_t^2}<B_t-2\eta$ (use convexity of the left side in $t$ and the two endpoints). The signed planar distance on this axis is $x-a_t$ in the outer rounding region, by the regular inward parallels. Away from that rounding region on the axis it stays below $-\eta$ up to $x=a_t-\eta$, by convexity of the distance and the disk contained in $E_t$. The section of the parallel surface is the same rounded curve offset by $s$ in that plane. Reflection gives this from the normals and uniqueness of projection.

The length on the upper half from the outer waist to the inner waist is
$$
 (a_t-r_i)+2H_t+c_M+\pi s,
$$
where $c_M$ is the constant sum of the two corner length changes relative to the unrounded edges. The offset adds $\pi s$ because the convex arc turns through $\pi$. This length is constant by the choice of $H_t$. The other three arcs have the same length. Thus the matching is exact along the material meridians themselves, including the material locations of both waist circles.

To see that these prescriptions can hold in a single smooth motion, extend the identical arclength coordinates on each meridian to a short signed unit-speed geodesic coordinate perpendicular to that curve in $S_t$. Such neighborhoods exist uniformly by compactness and smooth dependence. At the meridian itself the two coordinate vectors are orthonormal. In the vertical cylindrical part these coordinates agree with the collar charts up to fixed choices of origins, signs and interchange of the two variables. Use slightly smaller collars and sufficiently narrow meridian neighborhoods. Their fixed-coordinate velocities therefore agree in the overlaps. Extend these velocities by a smooth partition of unity with any local parametrization velocities off the prescribed regions, keeping the prescribed velocities on neighborhoods of the two meridians and $|z|\le .10$. Every velocity so averaged is tangent to the space-time surface when its time component is set to one. Integrating this smooth field on the compact family gives diffeomorphisms from the initial material surface. This proves equality to the initial Gram tensor on both full curves and throughout the indicated collars.

## The same terminal witnesses

The two opposite outer $x$ labels are at $\pm(a_t+s)$ on their axis. Half the chord-length change is $a_1-a_0>3.029$, valid after any rigid alignment. The terminal diameter is at least $2(a_1+s)\ge12.226978$. Half its excess over the initial diameter is greater than $1.129$, a Hausdorff lower bound with arbitrary rigid alignment. The family now meets the long-waist requirement with two genuine closed collar metrics and two full material longitude crossings.

The free regions still need one metric on their entire area. In particular the perpendicular meridians have not been equalized by the above height formula. Any such change must preserve the tube, the long material opening and a common metric through the full time interval. No exact refinement claim is made for (1).
