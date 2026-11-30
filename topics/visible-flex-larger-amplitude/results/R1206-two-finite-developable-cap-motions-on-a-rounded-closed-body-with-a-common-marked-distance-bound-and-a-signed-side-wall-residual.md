# R1206. Two finite developable cap motions on a rounded closed body with an open grip, a common marked-distance bound, and a signed side-wall residual

This construction releases both *whole* boundary traces of the cap problem. They move in space, already start on a nonplanar initial cap, and agree to second order with the same closed side at every time. The accepted input is a single smooth closed sphere with its actual initial metric. There is no parameter to send to zero in the grip size or in the cap motion. The open grip here lies on one side of the body. Its diameter alone exceeds one fifth of the initial diameter. The result pays all three metric coefficients on both complete caps, the angular coefficient on the entire remaining surface, the full signed tube and the global visible-motion requirements. Two side coefficients still need changing. A pointwise lower bound below records their actual size. The following estimates concern the continuous material surface, independently of sampling.

Let $S$ denote the abstract sphere obtained by putting two disks on the ends of a cylinder with rounded rims as described below. For maps $F_t:S\to\mathbb R^3$, put $D_0=\operatorname{diam}F_0(S)$ and $g_0=(dF_0)^TdF_0$. The held displacement is measured in the fixed spatial frame by the Hausdorff distance of the whole images, maximized in time. Congruence in checking shape allows all Euclidean motions, including reflections.

## 1. Fixed reference body and its two distinct initial surfaces

Use the following exact rational lengths:
$$
 R=0.55,\qquad c=0.01,\qquad e=0.0003,\qquad d=R\pi/2+e .
$$
Write $Q(v)=10v^3-15v^4+6v^5$ on $[0,1]$, extended as zero to its left and one to its right. On $0\le v\le d$ set
$$
 \psi(v)=R^{-1}\int_0^v Q(w/e)Q((d-w)/e)\,dw.
$$
Its endpoint value is $\pi/2$, because the two end losses each integrate to $e/2$. The right and left endpoint derivatives of the turning rate up to order two are zero. The baseline upper quarter in cylindrical coordinates is
$$
 r(v)=1-\int_0^v\sin\psi(w)\,dw,\qquad
 z(v)=c+\int_0^v\cos\psi(w)\,dw .
$$
Reflect it across $z=0$ to obtain the lower one, join the vertical cylindrical part $r=1$, $|z|\le c$, and insert the two complete flat disks of radius $b=r(d)$ at heights $\pm Z=\pm z(d)$. We call the resulting surface $B$. Its material labels on a disk are the ordinary horizontal $(x,y)$, with $x^2+y^2\le b^2$. On the side use $(u,\phi)$, where $u$ increases by baseline meridional arclength from the bottom disk to the top disk. The side length is $L=2d+2c$. Disk and side coordinates agree in the smooth Cartesian surface atlas, including both rim jets. At the cylindrical joins the curvature tends to zero on the rounded side. At the flat-disk joins write the surface as a graph in the radial variable, whose derivative there is zero and whose second derivative is zero from both sides. These are actual $C^2$ joins. The indicated clamped polynomial gives additional derivatives; analytic regularity at a clamp is unnecessary.

The baseline $B$ specifies labels, integration and elementary convex geometry. The surface at time zero of this study is a different, already bent body $F_0(S)$, defined in §2. The sole target in every phase and in any discretization is its first form $g_0$.

For fixed $v$, the positive measure $dE=dw-R\,d\psi(w)$ has total mass at most $e$ on $[0,v]$. Writing the two integrals first against $R\,d\psi$ shows that the baseline quarter is within Euclidean distance $e$ of
$$
 (1-R+R\cos\psi,\ c+R\sin\psi).
$$
In particular $1-R-e\le b\le1-R$, $c+R\le Z\le c+R+e$. The whole surface belongs to the Minkowski sum
$$
 K=(D_{1-R}\times[-c,c])+B_R+B_e,
$$
where $D$ is a planar disk and the last two summands are spatial closed balls. For the curved arcs use the preceding Euclidean bound. For the two disks use $b\le1-R$, $Z\le c+R+e$. Thus
$$
 \operatorname{diam} B\le\sqrt{4(1-R)^2+4c^2}+2R+2e<2.001.
$$
Every principal curvature of $B$ in absolute value is at most $1/R$. A global normal estimate is needed in addition. Along a rounded quarter the outward unit normal in the meridian plane has components $(\cos\psi,\sin\psi)$ with the sign of the height assigned on the corresponding half. In going from the rim at $v=d$ toward the equator,
$$
 r(v)-b=\int_v^d\sin\psi\,dw\ \ge R\cos\psi(v).
$$
At signed normal distance $\ell$, the upper meridian has radius $r+\ell\cos\psi$ and height $z+\ell\sin\psi$. Its derivative is $(1+\ell\psi')(-\sin\psi,\cos\psi)$. For $|\ell|<R$, it is an embedded convex curve together with the cap, the cylinder and the bottom reflected arc. Its nonflat parts have radius bounded below by $b>0$ and are height graphs except for their flat terminal tangent. For distinct offsets the normal support lines of the convex meridian move by exactly the difference in $\ell$: the normals run monotonically through the entire unit circle on reflecting the meridian through its axis, and at straight portions the common support has the same translation. Taking the intersection of supporting half-planes, distinct offsets are strictly nested. Rotation then gives disjoint embedded offset surfaces also on the flat caps and axis. This proves $\operatorname{reach}(B)\ge R$; equivalently its true unit normals satisfy
$$
 2|n(p)\cdot(p'-p)|\le |p'-p|^2/R.                    \tag{1}
$$

## 2. A single Cartesian map and fixed metric

Let $x_+=0.95$, $W=0.98$, $x_-=x_+-W=-0.03$ and $\epsilon=0.01$. Define
$$
 \rho(v)={Q(v/\epsilon)Q((W-v)/\epsilon)\over W-\epsilon}
 \quad(0\le v\le W),
 \qquad S(x)=\int_0^{x_+-x}\rho(v)\,dv ,
$$
extending $\rho$ by zero elsewhere. Then $S=0$ on $[x_+,\infty)$, $S=1$ on $(-\infty,x_-]$, $0\le S\le1$, and $|S'|\le1/0.97$. Use the full time parameter $0\le t\le1$ and set
$$
 q_*=0.30,\quad q=q_*(2t^2-1),\quad
 \theta_q(x)=qS(x),\quad
 U_q(x)=x_++\int_{x_+}^x\cos\theta_q(v)\,dv,\quad
 V_q(x)=-\int_{x_+}^x\sin\theta_q(v)\,dv .
$$
The actual embedding at every time is the restriction to $B$ of
$$
 \Psi_q(x,y,z)=(U_q(x),y,z+V_q(x)),\qquad F_t=\Psi_q|_B .   \tag{2}
$$
In particular $U_{-q}=U_q$, $V_{-q}=-V_q$. Both complete caps are generalized cylinders. Each has generated curves of arclength $dx$ in planes of constant $y$, and the $y$ rulings have unit speed and are perpendicular to those curves. Its complete marked metric is $dx^2+dy^2$. All four nonlinear rim traces in the initial and terminal bodies, including the normals, come from (2). On a given rim they are generally nonplanar: where $S$ varies, the circle includes $(U_q(x),\pm\sqrt{b^2-x^2},\pm Z+V_q(x))$. A containing plane would first have zero $y$ coefficient by the paired labels, and then $(U_q,V_q)$ would be collinear on an interval of nonzero turning. This is impossible if $q\ne0$. The ring degenerates to a planar circle at the single interior phase $q=0$. The map and its spatial two-jet depend continuously on time across that phase, with no inverse of $q$ used.

In the single atlas, the exact metric is
$$
 g_q=g_B-2\sin(q S(x))\, dx\,dz.                       \tag{3}
$$
Here a product of differential forms in a metric formula denotes the symmetric quadratic expression, so that its coefficient on $(v,v)$ is the ordinary product of their values on $v$. In particular $g_0$ as a time label means (3) with $q=-0.30$, not $q=0$. Differentiation of (2) gives the full Hessian by adding $(-\sin\theta\,\theta',0,-\cos\theta\,\theta')\,x_i x_j$ to $D\Psi_q$ applied to the baseline Cartesian Hessian. No normal or metric is interpolated separately from its position.

The initial metric has genuine negative-curvature reserve. On the lower outer graph close to the lower flat cap write $z=-Z+f(r)$, $f_r=\cot\psi>0$, $f_{rr}>0$ at ordinary rounded points. At $x=0$, $y=r$ consider the actual graph over $(X,y)=(U_{-q_*}(x),y)$. Its lower height is $-Z+f(\sqrt{x^2+y^2})+V_{-q_*}(x)$. Its mixed second derivative is zero there, its $yy$ second derivative is $f_{rr}$, and its $XX$ second derivative is
$$
 {\ f_r/r-\theta'_{-q_*}(0)/\cos\theta_{-q_*}(0)\ \over
          \cos^2\theta_{-q_*}(0)} .
$$
On the fixed interval $0.03\le\pi/2-\psi\le0.05$ the axial window satisfies $\theta'_{-q_*}(0)=0.30/0.97$, while $f_r/r<\tan(0.05)/0.4497<0.112$. These stations are inside the ordinary part of the rounded arc and $f_{rr}>0$. The determinant of the true graph Hessian is negative. Compactness on a slightly smaller closed interval gives an open angular neighborhood of positive width on which $K_{g_0}<0$. The initial surface has an actual negative-curvature region of fixed size, against a background that also contains a planar and a developable region.

## 3. Whole signed reach, whole images, and a fixed open grip

Put $s_*=\sin(0.30)$, $m=\sqrt{1-s_*}$ and $M=\sqrt{1+s_*}$. The three singular values of $D\Psi$ at $x$ are $1,\sqrt{1+\sin\theta},\sqrt{1-\sin\theta}$, in some order. As $U'>0$ and $U$ has full range, (2) is a spatial diffeomorphism. The derivative of its inverse has norm at most $1/m$ on *all* of space; apply it along a straight chord in the image to obtain the global lower Lipschitz bound. Taylor's inequality gives
$$
 |\Psi(p')-\Psi(p)-D\Psi(p)(p'-p)|
 \le {B_2\over2}|p'-p|^2,\qquad B_2={0.30\over0.97}.
$$
For either actual unit normal $N$ at $\Psi(p)$, the vector $D\Psi(p)^TN$ is a multiple of the corresponding baseline normal, of norm at most $M$. Combining with (1) gives
$$
 2|N\cdot(\Psi(p')-\Psi(p))|
 \le (M/R+B_2)|p'-p|^2
 \le {M/R+B_2\over m^2}|\Psi(p')-\Psi(p)|^2.
$$
This ordered two-point bound is valid on every pair of charts, including caps, both seams and pairs far apart. It implies uniqueness of the nearest surface point at signed distances less than $m^2/(M/R+B_2)$: a second nearest point would give the equality of the two squared distances and contradict the bound. Therefore
$$
 D_0\le2.001M<2.28,\qquad
 \min_t\operatorname{reach}(F_t(S))\ge {1-s_*\over M/0.55+B_2}>0.295>0.1D_0 .
$$
Take the material grip to be the closed set $H=\{p\in B:x(p)\ge.95\}$. Its relative interior contains $\{x>.95\}$. Since $S=0$ also on the boundary $x=.95$, all of $H$ is pointwise fixed in space for the entire time interval. At $z=0$ it contains $(0.96,\pm0.28,0)$, two true cylinder labels, so $\operatorname{diam}F_0(H)\ge0.56>0.2D_0$.

For the held displacement use the unnormalized linear functional $-X+Z_{\rm world}$. On $B$, support maximization reduces to maximizing $-U(x)+z+V_q(x)$. On $x\ge-.03$ the derivative of $-U+V_q$ is strictly negative at both endpoint phases. The largest available $z$ is constant for $|x|\le b$ and nonincreasing for $x\ge b$. A point with $x$ just left of $-.03$ on the same flat upper cap improves on the maximum for $x\ge-.03$. It follows that the maximizing points for both endpoint phases have $x<x_-$, where $U,V$ are affine. Put $C=\cos .30$, $s=\sin .30$ and $V_-=V_{+.30}(x_-)>0$. Symmetry gives $S(x_++x_--x)=1-S(x)$ on the transition, so $\int_{x_-}^{x_+}S=W/2$. Concavity of $\sin$ gives the lower bound $V_-\ge Ws/2$. In the distal region
$$
 -U(x)+V_{\pm .30}(x)
 =-U(x_-)\pm V_- -(C\pm s)(x-x_-).
$$
To compute the support there one uses $h_B(k)=\max_B(z-kx)$ with $k=C+s$ or $C-s$. Its unrestricted maximizing point has $x\le-b<x_-$ by the same flat-top argument. The Minkowski upper estimate and the corresponding actual quarter station in §1 give
$$
 \left|h_B(k)-\{c+k(1-R)+R\sqrt{1+k^2}\}\right|
 \le e\sqrt{1+k^2}.
$$
The normalized terminal-minus-initial support is consequently at least
$$
 {2V_-+2s(x_-+1-R)+
 R\{\sqrt{1+(C+s)^2}-\sqrt{1+(C-s)^2}\}
    -e\{\sqrt{1+(C+s)^2}+\sqrt{1+(C-s)^2}\}
  \over\sqrt2}.                                        \tag{4}
$$
The intercept term $2s x_-$ is included. In particular $2V_-+2s x_-\ge (.98-.06)s=.92s$. Using $.2955<s<.2956$, $.9553<C<.9554$, one has $\sqrt{1+(C+s)^2}>1.601$ and $\sqrt{1+(C-s)^2}<1.199$. The positive numerator in (4) exceeds $1.82(.2955)+.55(.402)-.0003(2.81)>.758$. The directed support difference exceeds $.535$, hence the fixed-frame Hausdorff distance of the whole endpoint images exceeds $.535>.2D_0$.

There is a real change of shape even after reflections and translations are quotiented out. At $q=0$ the enclosed volume equals the volume of the baseline body. At the initial phase it is the integral over that body of $\cos(.30S(x))$, and is strictly smaller, as the subregion with $S>0$ has positive volume. The bounded components therefore have different volumes and the compact surfaces at these two times cannot be congruent. If their Hausdorff distance modulo Euclidean motions had infimum zero, translations in a minimizing sequence would stay bounded and orthogonal matrices have a convergent subsequence, giving a congruence. Thus the maximum of the shape change over the family is strictly positive. The two *endpoint* images happen to be reflections of one another. The volume argument uses the interior time $q=0$ to pay the quotient requirement; (4) uses the endpoints to pay the held requirement.

## 4. All labels on both caps and actual marked distances

Shortness of a Euclidean chord relative to the target intrinsic distance is necessary for a completion preserving the two prescribed cap positions. Here it holds uniformly at all times for every pair of cap labels, across the two caps as well as within a single cap. Both assertions use the actual bent initial metric.

First define a continuous map $P:S\to D_b$ by sending either disk identically to its planar material labels and sending the side $(u,\phi)$ to $b(\cos\phi,\sin\phi)$. On either disk this is an isometry of tangent metrics for $g_0$. On the side use tangent components $(v,w)=(du,r\,d\phi)$ with $r'^2+z'^2=1$. In these variables $dz=z'v$, $dx=r'\cos\phi\,v-\sin\phi\,w$. The difference $g_0-|dP|^2$ has entries
$$
 A=1-2\sigma r'z'\cos\phi,\qquad B=\sigma z'\sin\phi,\qquad
 C_0=1-b^2/r^2,\qquad \sigma=\sin(-.30\,S).
$$
Here $A\ge1-s_*$. The relation $r-b\ge R|z'|$ holds on either round by §1, and on the cylinder by $1-b\ge R$. Since $r\le1$,
$$
 C_0\ge(r-b)/r\ge R|z'|,\qquad AC_0-B^2\ge
 \{(1-s_*)R-s_*^2\}|z'|\ge0 .
$$
Thus $P$ is length nonexpanding in the original metric, also through a seam by local Lipschitz continuity and the tangential agreement. For two material points of the same disk at planar separation $\rho$, their intrinsic distance on the entire original closed surface is exactly $\rho$: $P$ is a lower bound, and the material straight chord stays on the disk and has length $\rho$ in the actual original embedding. On every moving cap its spatial chord remains at most $\rho$, including all different angles, with no estimate involving a thin transition.

For opposite disk labels, consider $(P,u):B\to D_b\times[0,L]$, setting $u=0,L$ on the lower and upper disks. With respect to the *baseline* metric this map is length nonexpanding, since the side metric is $du^2+r^2d\phi^2$. The actual initial metric dominates $m^2 g_B$ as quadratic forms. Consequently the true original distance between any two such labels satisfies
$$
 d_{g_0}^2\ge m^2(\rho^2+L^2).                          \tag{5}
$$
The spatial terminal chord, or the chord at any time, has squared norm at most
$$
 \rho^2+(2Z)^2+4Zs_*\rho.                               \tag{6}
$$
Indeed $(U,V)$ is a unit-speed rail, and $|V(x')-V(x)|\le s_*|x'-x|$. The $(\Delta U)^2+(\Delta V)^2$ term costs at most $(\Delta x)^2$; only the cross term $4Z|\Delta V|$ is additional to the old squared axis separation. With $L>1.748$, $2Z\le1.1206$, $\rho\le.90$, $s_*<.2956$, the right side of (5) minus the right side of (6) is at least
$$
 (1-.2956)(1.748)^2-(1.1206)^2-.2956(.90)^2
            -2(1.1206)(.2956)(.90)>.060 .
$$
This bounds every opposite-cap pair on the two full closed disks. Positions and labels in (5) and (6) are precisely those at the two physical cap interfaces of (2).

Finally even the length of *each full material meridian* between cap boundaries agrees at the two extreme phases. For its fixed angle $\phi$ the side metric evaluated on the material meridian tangent has squared norm $1-2\sin(qS(r\cos\phi))\,r'z'\cos\phi$. Under reflection about the equatorial material height, $r$ is even, $r'$ is odd and $z'$ is even. At $q$ versus $-q$ this pairs the two integrands at complementary material arclengths, also on the cylinder. The integral agrees over the entire meridian, for each $\phi$ separately. This equality is between the two extreme phases; it does not assert constancy of the integral at intermediate $q$ or equality of pointwise radial speeds.

## 5. The remaining coefficients and a one-sided sign test on the actual upper seam

Write $(r(u),z(u))$ for the entire baseline side. Let $\sigma_q=\sin(qS(r\cos\phi))$. Substituting $dx=r'\cos\phi\,du-r\sin\phi\,d\phi$ into (3) gives
$$
 (g_q)_{\phi\phi}=r^2,\qquad
 (g_q)_{u\phi}=\sigma_q r z'\sin\phi,\qquad
 (g_q)_{uu}=1-2\sigma_q r'z'\cos\phi.                  \tag{7}
$$
At the actual cylinder label $(x,y,z)=(0,1,0)$, $S(0)=(.95-.005)/.97$ and $\sin(.30S(0))>.287$. The original time has $(g_0)_{u\phi}=-\sin(.30S(0))$ and terminal time has the opposite value. Applying the difference to the tangent vector with $(du,d\phi)=(1,1)$ gives relative absolute error $2\sin(.30S(0))/(1-\sin(.30S(0)))>.80$. The radial discrepancy is nonzero also at ordinary stations of the left quarter with both $r'$ and $z'$ nonzero and $\cos\phi=-1$. The full meridian integral symmetry in §4 coexists with this pointwise discrepancy. It cannot be used as a new material angular or radial coordinate while promising to preserve the other coefficient.

There is a stronger exact obstruction for these prescribed complete nonplanar caps. Take the true upper seam label
$$
 p=(0,b,Z).
$$
Use the upward graph normal for the initial upper cap and choose the compatible orientation of any continuous family starting from $F_0$. Along the upper shoulder at $x=0$, $y>b$ approaching the same seam, the baseline upper height is $Z-f(r)$ with the same $f$ as in §2. In the actual initial horizontal world graph coordinates its Hessian is diagonal there with entries
$$
 {-f_r/r-\theta_{-q_*}'(0)/\cos\theta_{-q_*}(0)\over
      \cos^2\theta_{-q_*}(0)}
 \quad\hbox{and}\quad -f_{rr}.
$$
Both are strictly negative for every regular interior quarter label sufficiently near $p$. Regular points with $f_{rr}>0$ approach the seam even inside the small curvature easing interval, since $\psi'>0$ at every interior $v$ and $f_{rr}>0$ there. At each such fixed label an exact $C^2$ isometric immersion has positive Gauss curvature for $g_0$ by the intrinsic Gauss equation. This use of intrinsic curvature for a $C^2$ isometry follows also in distributions directly: for $C^2$ graph immersions mollify the position on a chart; their metrics converge in $C^1$, the induced Christoffel symbols in $C^0$, and determinants of the second forms uniformly. The distributional curvature written as derivatives of Christoffel symbols plus their continuous quadratic terms, with the metric factors passed through differentiation by the product rule, has the classical intrinsic limit for the smooth fixed metric, giving equality pointwise by continuity. The definite sign of the oriented second form at each of these fixed labels is consequently constant along a strongly time-continuous $C^2$ isometric family. At terminal time every one of these forms must still be negative definite. Taking limits in the fixed material atlas gives a negative semidefinite form at $p$.

But the prescribed upper cap at terminal time has a strictly *positive* second form in the $x$ direction at $p$. Indeed on the complete cap its upward normal is $(\sin\theta,0,\cos\theta)$, its generating rail tangent is $(\cos\theta,0,-\sin\theta)$ and its rail second derivative has upward normal component $-\theta'_{q}(0)$. The tangent here may be defined by one-sided cap jets, or along the true rim, whose material tangent at $p$ is parallel to the $x$ direction. The cap/rim second form is continuous from the interior. One has $\theta'_{-.30}(0)=+.30/.97$ at the initial cap and $\theta'_{+.30}(0)=-.30/.97$ at the terminal cap. The given time-dependent caps prescribe their upward coorientation throughout by continuity from the initial immersion (alternatively fixing the orientation by their labeled $(x,y)$ chart). This contradicts semidefiniteness at the very same material point. In fact no positive endpoint $q$ can be reached with these fixed compatible cap motions. This uses a strictly positive-curvature *interior* sequence and continuity at each time. It requires neither unique continuation across a parabolic line nor derivatives of an arbitrary competing immersion beyond $C^2$.

The contradiction concerns the hard terminal cap curvature and continuous exact isometries, including all choices of the intervening side in three-space. It gives no numerical lower bound at $10^{-6}$ for arbitrary spatial motions, and makes no assertion against free endpoint caps of other shapes. The quantitative $.80$ above applies to the specific field (2). An initially shallow nonzero bend and a terminal bend of the same signed normal curvature at this seam, or a true release of that terminal rim two-jet, are distinct boundary conditions for any successor. Such a change must also preserve the actual cross-cap path comparisons, and its signed reach and held distance require estimates on the new field.

## 6. Reconstructible input and scope

The accompanying source defines the initial body and (2) as one set of scalar primitives. It evaluates position and both first and all three second Cartesian derivatives, including on the two cap charts and on the single oriented side chart. Its scalar quadratures are finite evaluations of the formulas, not interval certificates; the inequalities in the text are analytic. Coordinates, meshes and sampled arrays are not inputs.

This fixed family supplies $\operatorname{reach}>.295$, $D_0<2.28$, a pointwise fixed closed grip with nonempty interior and diameter at least $.56$, held whole-image distance $>.535$ and strictly positive shape change modulo all Euclidean motions. Both complete moving cap metrics and the full side angular metric equal those of the same initial embedding. The end-to-end chords on all cap labels satisfy the actual initial intrinsic-distance constraints. The meridian totals agree at the two extreme times. Equations (7) leave nonzero side-metric errors, and the upper seam shows why holding these endpoint curvatures would prevent a continuous exact repair even by changing the whole intervening side. No convergent full-metric refinement or solution of the whole-topic completion criterion follows from this construction.
