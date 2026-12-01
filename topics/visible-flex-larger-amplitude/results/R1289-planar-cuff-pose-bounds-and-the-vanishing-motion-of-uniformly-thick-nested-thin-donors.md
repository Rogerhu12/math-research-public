# R1289. Actual radial distances bound every planar-cuff pose, and uniformly thick nested thin donors cannot accumulate macroscopic motion

**Status: proved, within the explicitly stated planar-cuff and nested-donor class.**

This note concerns exact common metrics and actual embedded surfaces. It supplies no macroscopic flexible surface. It closes one possible misuse of the small-amplitude donors R1021 and R1025: the coefficient $I$ of their quadratic tilt grows under a slope rescaling, but the full finite pose is constrained by real material distances. An increasing number of thinner, coaxially nested planar-cuff donors does not evade this constraint when their full surfaces retain a common positive reach bound and bounded diameter.

The single-annulus pose inequality below does not use the donor equation, an infinitesimal approximation, a small slope, or a selected angular mode. The final serial estimate does require the nested planar-cuff assembly specified in Section 5. It is not a statement about arbitrary chains of hinges or arbitrary flexible surfaces.

## 1. The actual annulus and its two rigid planar cuffs

Let $0<a<b$, let $q$ have period $2\pi$, and let

$$
g=\lambda(r)^2\,dr^2+r^2\,dq^2,\qquad a\le r\le b,
\tag{1}
$$

where $\lambda>0$ is sufficiently regular for the following classical curvature formulas. The two ends have actual open planar collars. In particular $\lambda=1$ near both ends. More generally only the corresponding endpoint values and tangent data are needed for Sections 1--3.

Write

$$
w=b-a,\qquad
\ell=\int_a^b\lambda(r)\,dr,\qquad
e(q)=(\cos q,\sin q,0).
\tag{2}
$$

All radial material curves have the same actual length $\ell$. Normalize the outer cuff by a rigid motion. Suppose the embedding has the true boundary values

$$
F(b,q)=b e(q),\qquad
F(a,q)=c+aS e(q),\qquad c\in\mathbb R^3,\quad S\in SO(3).
\tag{3}
$$

The material angular registration in (3) is part of the data. A constant relative clock is included in $S$; it is not discarded during the comparison. The proper extension $S$ includes the oriented normal to the inner plane. A continuous family beginning with the given registration has this convention. No assumption that the inner center remains on the outer normal axis is made.

Let $\|\cdot\|_{\mathrm{op},P}$ denote the operator norm on the horizontal two-plane $P=\operatorname{span}(e_x,e_y)$. Then every such actual annulus satisfies

$$
\boxed{\quad
|c|^2+ab\,\|(S-I)|_P\|_{\mathrm{op}}^2
\ \le\ \ell^2-w^2.
\quad}
\tag{4}
$$

In particular existence forces $\ell\ge w$.

**Proof.** The two endpoints of the radial curve at $q$ are at distance at most $\ell$. At the antipodal material angle $q+\pi$ the corresponding difference is $c-(aS-bI)e(q)$. Averaging their squared distances gives

$$
|c|^2+|(aS-bI)e(q)|^2\le\ell^2.
$$

For every $v\in P$,

$$
|(aS-bI)v|^2
=w^2|v|^2+ab\,|(S-I)v|^2,
\tag{5}
$$

by $S^\top S=I$. Taking the maximum over the actual full material circle proves (4). This uses both antipodal radial curves with their real common length. There is no fit to a single frame or to a selected point. $\square$

For a proper rotation, its full three-dimensional norm equals its norm on $P$:

$$
\|S-I\|_{\mathrm{op},\mathbb R^3}
=\|(S-I)|_P\|_{\mathrm{op}}.
\tag{6}
$$

Indeed, unless $S=I$, the perpendicular two-plane to its rotation axis intersects $P$ in a nonzero line. On that perpendicular plane $S-I$ has constant norm $2|\sin(\omega/2)|$, where $\omega$ is its rotation angle, and this is the full operator norm.

Put

$$
E=\sqrt{\ell^2-w^2}.
\tag{7}
$$

The whole rigid inner disk, not merely its normal, therefore obeys

$$
\sup_{|x|\le a,\ x\in P}|c+(S-I)x|
\le |c|+a\|S-I\|_{\mathrm{op}}
\le \sqrt{1+a/b}\,E.
\tag{8}
$$

The last inequality is Cauchy--Schwarz applied to
$|c|^2+ab\|S-I\|_{\mathrm{op}}^2\le E^2$.
If $\theta\in[0,\pi]$ is the angle between the oriented two cuff normals, then
$2\sin(\theta/2)\le\|S-I\|_{\mathrm{op}}$, so also

$$
4ab\sin^2(\theta/2)\le E^2.
\tag{9}
$$

These are finite-pose estimates. They do not follow by truncating the quadratic tilt expansion of R1025.

## 2. What an actual full reach bound already implies for this metric

Assume the annulus is part of a $C^2$ closed embedded surface with reach at least $R>0$. Its principal curvatures have absolute values at most $1/R$. Consequently its intrinsic Gaussian curvature satisfies $|K|\le R^{-2}$. For (1), set $y=\lambda^{-2}$. The exact curvature identity is

$$
K=-\frac{y_r}{2r},\qquad y(a)=y(b)=1.
\tag{10}
$$

Integrating separately from the two real ends gives the pointwise bound

$$
y(r)\ge
1-\frac{\min\{r^2-a^2,\ b^2-r^2\}}{R^2}.
\tag{11}
$$

In particular, if

$$
d=\frac{b^2-a^2}{2R^2}<1,
$$

then

$$
\ell\le \frac{w}{\sqrt{1-d}},\qquad
E^2\le \frac{d}{1-d}\,w^2.
\tag{12}
$$

This comparison needs no axially symmetric reference embedding. It uses the actual full surface's reach and the actual common metric. It remains valid when $\lambda$ is not the slope factor of a surface of revolution.

For later uniform bounds, suppose $b\le B$ and $w\le R^2/(2B)$. Since
$d=(a+b)w/(2R^2)\le Bw/R^2\le1/2$, (12) yields

$$
\boxed{\qquad
\ell^2\le2w^2,\qquad
E\le \frac{\sqrt{2B}}{R}\,w^{3/2}.
\qquad}
\tag{13}
$$

Thus even the intrinsic Gauss bound alone makes the displacement budget smaller than the first power of a thin radial width. This conclusion does not infer any curvature bound from a small sampled Gram error.

## 3. The stronger exact comparison for a bounded-curvature graph donor

The reference used in R1021 and R1025 is a radial graph. When the actual common metric has

$$
\lambda=\sqrt{1+p(r)^2},\qquad p(a)=p(b)=0,
\tag{14}
$$

suppose its axially symmetric graph reference has meridional principal curvature bounded by $1/R_g$:

$$
\frac{|p_r|}{(1+p^2)^{3/2}}\le \frac1{R_g}.
\tag{15}
$$

This is an additional physical reference bound. It must be checked on that graph if it is used; it is not inferred from the reach of an arbitrary non-axisymmetric embedding of (14).

For $z=p/\sqrt{1+p^2}$, (15) is exactly $|z_r|\le1/R_g$. The zero data at both ends give

$$
|z(r)|\le \frac{\min(r-a,b-r)}{R_g}.
$$

Consequently, for $0<w<2R_g$,

$$
\boxed{\quad
\ell\le 2R_g\arcsin\!\left(\frac{w}{2R_g}\right),\qquad
E^2\le
\left[2R_g\arcsin\!\left(\frac{w}{2R_g}\right)\right]^2-w^2.
\quad}
\tag{16}
$$

The sign of $p$ is irrelevant. The estimate integrates the bound for
$\lambda=(1-z^2)^{-1/2}$ on both halves of the physical annulus.

If $w\le R_g$, the elementary inequality
$(1-u^2)^{-1/2}\le1+u^2$ for $0\le u\le1/2$ gives

$$
\ell\le w+\frac{w^3}{12R_g^2}\le\frac{13}{12}w,\qquad
E\le \frac{5}{12R_g}w^2.
\tag{17}
$$

The last assertion follows by squaring the preceding bound and using
$w^2\le R_g^2$. In particular (9) implies a quadratic-in-width, rather than linear-in-width, normal-rotation bound when $a,b$ are bounded below.

There is also a useful estimate for the moving annulus itself. Normalize its outer position and all its first jets as in (3). Its inward radial material curves, parametrized by their common intrinsic arclength $\sigma$, are geodesics of (1). They start from $be(q)$ with tangent $-e(q)$. On any actual embedding with reach at least $R$, their ambient acceleration has norm at most $1/R$. Therefore

$$
|F(r,q)-(b-\sigma(r))e(q)|\le \frac{\sigma(r)^2}{2R},
\qquad
\sigma(r)=\int_r^b\lambda(u)\,du.
\tag{18}
$$

For two actual embeddings of the same annulus, with that same normalized outer cuff and reach at least $R$, this gives

$$
\sup_{r,q}|F_1(r,q)-F_0(r,q)|\le\frac{\ell^2}{R}.
\tag{19}
$$

The normal curvature bound used here is a consequence of actual reach. The common radial geodesic and its initial tangent are supplied by the true metric and planar collar. No bound on derivatives in the deformation parameter is required.

## 4. A small planar cuff cannot carry an unbounded lever at fixed reach

Here the side and topology matter. Let a $C^2$ embedded surface have reach at least $R$. Suppose it contains a genuine planar collar of the circle

$$
C=\{(a\cos q,a\sin q,0):q\in S^1\},\qquad 0<a<R.
$$

Let $K$ be a connected compact component on the inward side, with boundary exactly $C$, whose collar points into $|x|<a$ in this plane. In the nested construction below this is the entire inner cap, including all of its descendant annuli. The assertion is about this inward component. It is not about the component on the other side of the circle, and the planar collar cannot be replaced by an unproved tangent registration.

Then

$$
\boxed{\qquad K\subset \overline B(0,a).\qquad}
\tag{20}
$$

**Proof with the actual separating pocket.** Choose $R'$ with
$a<R'<R$. At every $P\in C$, the two balls of radius $R'$ centered at
$P\pm R'e_z$ have no point of the surface in their closed balls except $P$ itself. For the open balls this is the signed normal-tube property of reach. For an additional contact on the sphere, the center would have two nearest surface points at distance $R'<R$, again contradicting reach.

Let $\varrho=\sqrt{x^2+y^2}$. The unions of these upper and lower balls have defining inequalities

$$
(\varrho-a)^2+(z-R')^2<R'^2,\qquad
(\varrho-a)^2+(z+R')^2<R'^2.
\tag{21}
$$

Their complement has the bounded inner pocket

$$
\Omega=
\left\{0\le\varrho<a,\quad
|z|<
R'-\sqrt{R'^2-(a-\varrho)^2}
\right\}.
\tag{22}
$$

Its top and bottom boundaries belong to the two closed unions. Its circular edge is $C$; its axis is an ordinary interior part of this three-dimensional pocket, not an exit. Thus the inward planar collar lies in $\Omega$, and the connected set $K\setminus C$ cannot leave this component without meeting one of the forbidden closed balls or crossing its boundary $C$. Embeddedness and the stated boundary of $K$ exclude the latter. Hence $K\subset\overline\Omega$.

For $d=a-\varrho\in[0,a]$ one has

$$
R'-\sqrt{R'^2-d^2}\le d
$$

because $d<R'$. Thus every point of $\overline\Omega$ satisfies
$\varrho^2+z^2\le\varrho^2+(a-\varrho)^2\le a^2$.
This proves (20). $\square$

A center of a planar circle on a surface is in its convex hull. Therefore on a surface of diameter at most $D$ every surface point is at distance at most $D$ from that center. Combining this fact with (20), the entire inward piece has the following sufficient lever bound relative to its own cuff center:

$$
L(a)\le
\begin{cases}
a,&a<R,\\
D,&a\ge R .
\end{cases}
\qquad
\frac{L(a)}{\sqrt{ab}}
\le \max(1,D/R).
\tag{23}
$$

The first alternative is the reason that arbitrarily small planar cuffs cannot be silently used as supports for macroscopic distant rigid bodies in this construction.

## 5. The precise nested serial class and its total displacement

Consider a finite nested assembly of the following kind.

* The outer complementary piece is pointwise fixed after one global rigid normalization.
* Annulus $i$ has its own fixed metric (1), radii $a_i<b_i$, actual round planar collars with their material clocks, and radial length $\ell_i$.
* The planar pieces between consecutive annuli are rigid. Their round radii are nested in the genuine donor sense
  $b_{i+1}\le a_i$. There is a terminal rigid planar disk.
* Every inner piece cut off by a cuff is the inward component of Section 4. The assembly is obtained by composing each annulus's actual inner rigid cuff pose with all of its descendants, exactly as for nested planar-disk donors. It is not an arbitrary spatial chain.
* At every phase the whole closed embedded surface has reach at least $R$ and diameter at most $D$.

No restriction is imposed on the internal nonradial deformation of an annulus, other than exact isometry of its stated metric, the genuine cuff data, and these actual global geometry bounds.

Set

$$
w_i=b_i-a_i,\quad
E_i=\sqrt{\ell_i^2-w_i^2},\quad
M=\max(1,D/R).
$$

For any two phases, after the common outer normalization, the full material displacement obeys

$$
\boxed{\qquad
\sup_p|F_1(p)-F_0(p)|
\le 2(1+M)\sum_i E_i+\frac{\max_i\ell_i^2}{R}.
\qquad}
\tag{24}
$$

**Proof.** In the local outer frame, write the inner pose of annulus $i$ as
$G_i(t)x=c_i(t)+S_i(t)x$. Equation (4), separately at the two phases, gives

$$
|c_i(1)-c_i(0)|\le2E_i,\qquad
\|S_i(1)-S_i(0)\|_{\mathrm{op}}
\le\frac{2E_i}{\sqrt{a_i b_i}}.
$$

For a descendant point, (23) bounds its native distance from the relevant inner-cuff center. The difference of these two poses acting on that actual descendant point is consequently at most $2(1+M)E_i$.

For completeness, these lever bounds are not being asserted for an unverified hybrid embedding. Expand the difference of the two compositions by changing the outermost pose first and proceeding inward. In the term for pose $i$, every deeper pose can be kept at phase zero. The input point is therefore a point of the actual phase-zero inward piece in its own frame, and (23) applies to it. All factors on the outside of that term are rigid and preserve its norm.

A point lying inside one active annulus also has its intrinsic local motion after the ancestor poses are removed. Its contribution is at most $\ell_i^2/R$ by (19). A point on a rigid intervening plane or the final disk has no additional contribution. There is at most one such active-annulus term for a given material point. The triangle inequality proves (24). $\square$

Now consider a sequence of such nested designs, with the same positive $R$, the same finite $D,B$, and

$$
b_i\le B,\qquad
W=\sum_iw_i\le B,\qquad
\delta=\max_iw_i\longrightarrow0.
\tag{25}
$$

The width sum follows from the stated nesting; it is not assumed for unrelated chains. Once $\delta\le R^2/(2B)$, (13) and (24) give the explicit estimate

$$
\sup_p|F_1(p)-F_0(p)|
\le
\frac{2(1+M)\sqrt{2B}}{R}\,W\sqrt{\delta}
+\frac{2\delta^2}{R}
\longrightarrow0.
\tag{26}
$$

This already uses only the actual reach bound and the fixed radial metrics. If all the corresponding radial graph references also satisfy (15) with one $R_g>0$, and $\delta\le R_g$, the stronger version is

$$
\sup_p|F_1(p)-F_0(p)|
\le
\frac{5(1+M)}{6R_g}\,W\delta
+\frac{169\,\delta^2}{144R}
\longrightarrow0.
\tag{27}
$$

Both bounds are uniform over all phases satisfying the hypotheses. Since the identity rigid motion is an admissible comparison after the outer normalization, they also bound the Euclidean-quotient material displacement from above. Thus a fixed positive macroscopic material ratio cannot be obtained by this uniformly thick, bounded-diameter, nested thin-donor limit.

## 6. Consequence for the existing donor and the remaining positive problem

R1021 supplies one finite donor and one fixed set of tail and middle inverses. Under its global slope rescaling, its quadratic tilt has the form
$I=\nu^{-1}I_-+\nu I_+$, with a radius-scaling factor as stated there. R1025 then supplies an actual small nonlinear branch for fixed physical data and yields
$\theta=I\zeta^2+O(\zeta^3)$ at the inner disk. Neither result supplies a uniform allowed $\zeta$ as $\nu$ or the physical widths vary.

Equations (4) and (16), or the actual-reach-only version (12), apply to the complete developed annulus whenever its real common metric and cuffs have the stated form. They therefore constrain every such finite nonlinear branch independently of how its expansion is normalized. A large formal coefficient cannot override the material-distance budget. The argument also explains why an unproved giant lever behind a vanishing planar cuff does not repair the nested construction.

This does **not** exclude a fixed annulus of width comparable to the geometric radius, a different nonnested assembly, a metric without these radial cuff coordinates, or a different fully closed flexible input. It does not assert a lower bound on the Nash--Moser window, and it does not solve the macroscopic common-metric construction. In particular the former fixed 256-piece construction is not identified with an $N\to\infty$ limit without its own widths, references and full geometry satisfying the hypotheses above.

Changing the number and widths of donors would change the input, rather than constitute refinement of one fixed input. Here it was considered only as a possible construction strategy. The resulting obstruction directs the remaining construction toward actual wide shoulders or another common-metric mechanism, with its entire finite geometry and nonlinear return still to be paid.
