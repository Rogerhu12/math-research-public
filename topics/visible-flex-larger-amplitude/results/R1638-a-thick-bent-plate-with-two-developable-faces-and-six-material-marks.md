# R1638. A thick bent plate with two complete developable faces and six material marks

**Proved.** A different smooth-in-time closed $C^2$ material sphere has actual initial diameter $D_0<9.8$, all-time reach at least $1$, $\delta_{\rm mat}>2$ and $\delta_{\rm E}>.5$. Its two complete large flat-metric faces and both closed end regions preserve one metric throughout. On each remaining side it preserves the full longitudinal entry and the pointwise area form, with a single explicit shear coefficient left. This coefficient does change. The all-time common metric is open.

## Explicit body and motion

Let $L=4.4$, $W=1.25$, $c=.49$, $g=.02$ and $\delta=.005$. On $s\ge0$ take the nonnegative triangular function
$$
 \theta_*(s)=c\max(0,\min(s-g,L-g-s))
$$
and extend oddly to the line. Smooth it by convolution with the even probability density proportional to $\exp(-1/(1-(s/\delta)^2))$ on $|s|<\delta$, zero outside. Call the result $\theta$. At time $t\in[0,1]$ let $\alpha(s)=(1-2t)\theta(s)$. In the $xz$ plane take
$$
 \gamma(0)=0,\quad \gamma'(s)=U=(\cos\alpha,0,\sin\alpha),\quad
 N=(-\sin\alpha,0,\cos\alpha),\quad
 \Phi(s,y,z)=\gamma(s)+y e_y+zN(s).
$$
Then $\alpha$ vanishes on open intervals about $0,\pm L$ and outside those ends, $|\alpha'|\le c$, $|\alpha|<1.07$.

In the auxiliary $sy$ plane let
$$
 K=\{((|s|-L)_+/.04)^4+(y/W)^2\le1\}.
$$
This compact convex disk has $C^3$ boundary and two straight sides. For $\epsilon=.005$ define a solid of revolution $B$ about the $z$ axis with meridional boundary radius and height
$$
 d(\beta)=2\epsilon\sqrt{\sin\beta},\qquad
 z(\beta)=\epsilon\int_\beta^{\pi/2}\sqrt{\sin v}\,dv,\qquad 0\le\beta\le\pi.
$$
The meridian derivative equals $\epsilon(\cos\beta,-\sin\beta)/\sqrt{\sin\beta}$, so the solid is convex and its outward normal has horizontal and vertical components $\sin\beta,\cos\beta$. Put $h_e=z(0)<.008$ and $h=1+h_e$. Write $E=(K\times\{0\})+B$ for the convex sum and $E_t=\Phi(E)$. The desired body is $E_t+\overline B_1(0)$, the closed unit neighborhood in ordinary space.

## Normal injectivity before and after rounding

First, $\gamma$ is a complete graph over $x$ with both tangent disks of radius $1/c$ empty. Indeed along the graph $d(\sin\alpha)/dx=\alpha'$ lies in $[-c,c]$. Compare above and below with the circular graphs through any fixed tangent, on each such disk's horizontal interval. Their sine slopes have derivatives $\mp c$ on the upper and lower circular graphs. The slope is an increasing function of its sine slope, so integrating on each side of tangency gives the two disk inequalities. Thus $\gamma$ has a unique nearest point at distance less than $1/c$ and every normal offset at such a distance has its prescribed foot. This also proves that $\Phi$ on $|z|<1/c$ is injective and regular.

Write $X=\gamma_x(L)$ and $H=\gamma_z(L)$. The two ends are at $(\pm X,0,H)$. For any point $P$ within distance $1/c-h_e$ of $E_t$, its $xz$ projection has unique coordinates $\gamma(\sigma)+\zeta N(\sigma)$ with $|\zeta|<1/c$. Its $x$ coordinate belongs to $[-X,X]$ exactly when $\sigma\in[-L,L]$, since $s\mapsto\gamma_x(s)-\zeta\sin\alpha(s)$ has positive derivative $(1-\zeta\alpha')\cos\alpha$ and fixed endpoint values.

For every $z_1$ with $|z_1|\le h_e$ the nearest point of the parallel curve $\gamma+z_1N$ to that projection occurs at $\sigma$, uniquely. Indeed the signed distance to the whole separating graph is $1$-Lipschitz and takes the value $z_1$ on the parallel. The distance $|\zeta-z_1|$ is attained along the normal. Equality for any other point would force the joining segment to follow that same normal by differentiability of signed distance at the starting point.

If $|\sigma|\le L$, every allowed cross-sectional pair $(y,z_1)$ in the projection of $E$ occurs also at $s=\sigma$, by the rectangular portion of $K$. The nearest-point calculation reduces to ordinary projection of $(P_y,\zeta)$ on that convex cross section. If $\sigma>L$, then $P_x>X$ and $P_z=H+\zeta$. At the auxiliary point obtained by setting $P_x=X$, the nearest section for every admissible pair $(y,z_1)$ is $s=L$, by the preceding argument. Moving $P_x$ farther to the right makes every point with $s<L$ strictly worse than its corresponding point at $L$. The remaining solid $s\ge L$ is rigid and convex. The same reasoning applies at the left end. This proves
$$
 \operatorname{reach}(E_t)\ge 1/c-h_e>2 .
$$

For clarity, the unit level about this solid has reach at least one. For any point within distance less than one of that level, the distance to the solid lies strictly between zero and two. Its nearest solid point is unique. The same ray through the point remains a nearest-point normal until distance two. In the central region this follows directly by extending the normal of the convex cross section in $(y,z)$, with the same $\sigma$ and $|\zeta|<1/c$. At either rigid end the outward normal has longitudinal component pointing away from the middle or zero, so the ray stays on that end and the convex projection applies. The radial level point therefore attains the lower distance bound given by the $1$-Lipschitz distance to the solid. Equality forces the joining segment along the unique distance gradient. This proves the asserted two-sided reach including all cross-piece pairs.

## Actual material coordinates and the remaining metric

In auxiliary coordinates the rounded reference consists of two copies of $K$ at $z=\pm h$, and the strip along $\partial K$ obtained by taking the horizontal outward unit normal $m$ there and adding
$$
 \big((d(\beta)+\sin\beta)m,\ z(\beta)+\cos\beta\big).
$$
In its meridian arclength $v$ the tangent is $(\cos\beta,-\sin\beta)$ and curvature $(1+\epsilon/\sqrt{\sin\beta})^{-1}$ tends to zero at both ends. The strip therefore joins both planar pieces in spatial $C^2$. This is a connected closed sphere. Its image by $\Phi$ is precisely the unit level above. Over the central rectangle the cross-sectional normals are in the plane of $e_y,N$ and unit offset stays at the same $s$. On the remaining boundary including the rounded corners the map is rigid. These normal descriptions exhaust the boundary of $E_t$ and its unit offsets.

Take fixed material coordinates on that rounded reference by renaming the longitudinal coordinate $u$. At each height $z$ set
$$
 u=s-z\alpha(s).
$$
This has derivative at least $1-hc>0$, is the identity near both ends and fixes the origin. It identifies the whole same reference surface with itself since every central cross section is identical. Define the actual movie by applying $\Phi$ at this inverse value $s$. The spatial $C^2$ topology is continuous in time by this regular change of variables, including the seams. Its differential is
$$
 dF=U(du+\alpha(s)\,dz)+e_y\,dy+N\,dz .
$$
Thus the two entire planar pieces have the same metric $du^2+dy^2$, including the time-varying physical bend. Both complete end regions move rigidly. On each lateral strip, writing its reference plane section as $(y(v),z(v))$, the metric is
$$
 (du+\alpha(s) z'(v)\,dv)^2+dv^2 .
$$
The longitudinal speed and full area density are exactly one on the same material domain. The remaining shear changes from a nonzero value on an open set to zero at mid-time. For example the same labeled closed section at $u=L/2$ has both lateral speeds $\sqrt{1+\alpha(s)^2 z'(v)^2}$ strictly above one in the interiors at time zero and exactly one at mid-time. Its two straight segments have fixed length. Thus these material sections genuinely change. The [rigid section restriction](R1554-closed-rigid-material-sections-force-one-ambient-rigid-motion.md) applies if an actual solution makes each complete material section rigid. [R1227](R1227-a-closed-fixed-bishop-plane-profile-cannot-carry-the-R1226-material-slide.md) concerns an intrinsic slide on a static torus. The thin [R1607](R1607-two-macroscopic-quarter-screw-torus-families.md) torus preserves two other transverse coefficients. Correcting the present side requires the complete metric and both true edge traces.

## Diameter, actual material labels and image

For the initial unsmoothed centre line put $A=c(L-2g)/2=1.0682$. Its end values are $X_*=2g+2\sin A/c<3.617$ and $2.115<H_*=2(1-\cos A)/c<2.116$. The uniform positional error on each half after smoothing is at most $Lc\delta<.011$. The entire unsmoothed central curve lies within radius $X_*$ of $(0,0,H_*)$. On $[0,L/2]$ this follows from $x\le2.2$ and $0\le z\le H_*$. On the descending-angle arc,
$$
 x=X_*-g-\sin\theta_*/c,\qquad z=H_*-(1-\cos\theta_*)/c.
$$
Squaring gives the bound since $\tan(A/2)<c(X_*-g)$. The terminal straight segment and the reflected half give the rest. The extension of $K$ in $s$ costs at most $.04$ and $|y|\le W$. The rounded core allows a further $.013$ since $d\le .01$, $|z|\le h_e$ there and any outward horizontal extension at curved ends is rigid. Consequently
$$
 D_0\le 2\left(\sqrt{(3.617+.011+.04)^2+W^2}+.013+1\right)<9.8 .
$$
At mid-time $\alpha=0$ and the full diameter is at least $2L+2=10.8$. Since Hausdorff distance dominates half the absolute diameter difference, $\delta_{\rm E}>.5$. The two terminal images are mirror images; the intermediate time supplies the genuine image witness.

Use the six fixed labels $(u,y,z)=(0,0,\pm h),(\pm L,0,\pm h)$. At both endpoints of the movie they are the three centre-line values plus the same offsets $\pm h e_z$. Their initial end height $H>2.104$ changes to $-H$. Give the centre pair total weight $1/2$ and each end pair weight $1/4$, equally divided within each pair. For a registration $x\mapsto Qx+b$ the average squared error contains, after averaging the two heights in each pair, $h^2|e_z-Qe_z|^2$. Averaging the two opposite ends and minimizing over translation leaves at least $H^2|e_z+Qe_z|^2/4$ more. Since the sum of the two squared vector lengths is four, the maximum error is at least $\min(2h,H)>2$ for every orthogonal $Q$, including reflections. This proves the full material bound without registering a moving frame to the plate.

## A short side and an actual wider replacement

In the first body consider the side arc at fixed physical $s=L/2$ at time zero. Its two material endpoints are $u_\pm=L/2\mp h\theta(L/2)$, $z=\pm h$. Its length is
$$
 \pi+\epsilon\int_0^\pi (\sin\beta)^{-1/2}\,d\beta\le\pi(1+2\epsilon)<3.174
$$
by $\sin\beta\ge 2\beta/\pi$ on the first half. At time one the upper point has $s=\sigma$ satisfying $\sigma+h\theta(\sigma)=u_+$ and the lower has $s=L-\sigma$ by symmetry. Since $1.0657<\theta(L/2)\le1.0682$ and $\theta(s)=c(s-g)$ on the linear portion, $.74<\sigma<.78$. Their absolute height difference is
$$
 \int_\sigma^{L-\sigma}\sin\theta(x)\,dx+2h\cos\theta(\sigma)>3.6.
$$
For the integral use the triangular value $2(\cos(c(\sigma-g))-\cos A)/c$ with error at most $.011$. Thus **no** common metric can retain those two registered faces and the initial side metric, even allowing a part per million in the spectral inequalities and changing the whole terminal side.

A different hard assembly has $W=.035$ and uses the convex sum of the same $E$ (at this new $W$) with a centered ellipsoid of semiaxes $(.01,1.40,.005)$ in $(s,y,z)$, before applying $\Phi$. The core height bound becomes $h_e<.013$, $h=1+h_e$. Its central section is still constant for $|s|\le L$, as horizontal ellipsoid support in any direction normal to the $s$ axis has zero $s$ coordinate. Every pair in the projection occurs there by convexity and symmetry. Outside that interval the solid is rigidly moved. The same signed tube argument applies, with $1/c-.013>2$. The additional ellipsoid contributes its smooth support point in each outward normal direction, so the upper and lower plate footprints and the zero limiting meridian curvature at the edges are unchanged for that choice of $K$. Equivalently, offsetting the original convex auxiliary body by the ellipsoid sends a boundary point $p$ with normal $n$ to $p+Dn/|D^{1/2}n|$, for $D$ its squared-axes matrix. This is regular: its tangential derivative is the identity plus the product of two positive semidefinite operators, with the ellipsoid support derivative positive definite. The normal stays the same, giving a $C^2$ boundary. This description applies also when adding the ellipsoid after the unit ball in the auxiliary coordinates.

The true initial diameter is bounded using the $xz$ projection of the core midline and then allowing its full $.013$ normal shift. The horizontal support beyond $L$ lies in a rigid end. Thus
$$
 D_0\le 2+2\left(\sqrt{(3.617+.011+.04+.01+.01)^2+(W+.01+1.40)^2}+.013\right)<9.95 .
$$
This gives the same six-label lower bound $>2>.2D_0$ and mid-time image witness $>.425$.

Every initial path crossing the entire central side strip, from its upper to its lower edge without leaving the strip, has length at least $\pi+2(1.40)>5.94$. Indeed the metric dominates $dv^2$ and the extra meridional length of the elliptic arc exceeds twice its horizontal radius. At every time **all pairs** on the two edges of that side whose longitudinal labels have the same weak sign have chord less than $5.90$. To see this, their $x$ positions belong to the same half of $[-X,X]$ by monotonicity for fixed $z$. Their height difference is at most $|H|+2h$. For $|1-2t|\le .8$ use $X\le4.4$ and $|H|\le .8c(2.18)^2$. For larger absolute factors use $X\le .04+2\sin(.8A)/(.8c)+.011<3.91$ and $|H|<2.127$. The Euclidean bounds in both cases are below $5.90$. In particular the preceding short-side obstruction is removed on the widened physical input. Paths leaving that strip and the full isometry equations remain separate conditions. The explicit shear formula still gives a nonzero defect on this second input.

## What must change on the wide assembly

A curvature sign gives an independent restriction even after increasing the side length. Fix the upper edge label $u=3.8$. Initially and finally its respective physical longitudinal coordinates satisfy $s-h\theta(s)=3.8$ and $s+h\theta(s)=3.8$. Both are in $(3.2,4.1)$ by the linear descending formula $\theta(s)=c(L-g-s)$ and $1<h<1.013$. Along the initial side immediately next to that label the principal curvatures with the outward normal are
$$
 \frac{-c\cos\beta}{1+cz},\qquad -1/\rho(\beta),
$$
where $\rho$ is the strictly positive curvature radius of the full meridian, including the ellipsoid. These follow in physical $(s,v)$ coordinates by differentiating $\Phi$ and the section normal $\sin\beta\, e_y+\cos\beta\,N$ at the positive side. Thus $K>0$ on an open collar at this material edge. In any strong spatial-$C^2$ continuous exact isometric path starting here, the second form there must stay negative definite with the continuous normal, hence nonpositive at the limiting edge. But the prescribed terminal face has positive longitudinal curvature $c/(1-hc)$ at that same label. This excludes the exact attachment with these fixed face registrations and this full initial metric. The positive-length gain therefore has to be used with a change to the initial side curvature or to the physical plate motion. A pointwise metric error bound alone does not fix the sign of $K$.

There is a separate finite-distance restriction on the same motion. If the actual end circles keep their prescribed positions at mid-time and the side metric keeps $g_{uu}=1$, then for each fixed side label $v$ the arc $-L\le u\le L$ has length $2L$, exactly the chord of its endpoints. Thus it must be the straight segment with its given unit-speed marking. The entire central side at that time has metric $du^2+dv^2$. In particular a changed initial side that keeps these longitudinal speeds and retains a nonflat patch cannot use this fully straight intermediate state. A curved intermediate route or a change to the initial longitudinal metric is needed as well.

## A moving broad side with a saddle at the true plate edge

Here is a third physical input that retains the exact plates and end caps, the macroscopic six-label motion and the quantitative tube, and changes both incompatible features just described. Use the wider body, let $\lambda=1-2t$, and replace its angle by
$$
 \alpha(s)=\lambda\theta(s)+(1-\lambda^2)\chi(s)/2,\qquad
 \chi(s)=.01\,\theta(s)\cos(\pi s/L).
$$
This is odd and never identically zero. Since $|\chi'|<.013$ and $|\chi|\le .01\theta$ on the positive half, we retain $|\alpha'|\le c$, $|\alpha|\le|\theta|$ everywhere. The strip is straight near the two ends. The normal-tube proof applies unchanged to this new clock before modifying the side. It gives $X<L$ at every time. At the midpoint $X>4.3999$ by $|\alpha|<.00535$. Thus the full initial diameter, tube and material witness have strict margins, with mid-time image discrepancy $>.424$. All same-half pairs on one edge and the opposite edge still have chord $<5.91$. Indeed for $|\lambda|\le.8$ use $|H|\le .805c(2.18)^2$, while for larger factors the previous $3.91$ bound on $X$ can be increased by at most $.005\int_0^L\theta(s)\,ds<.012$ and $|H|<2.127$ still holds.

Near either edge of either side put $v_0=|y|-W\ge0$ and express the original auxiliary height as $Z_\pm(v_0)$, with $Z_\pm(0)=\pm h$ and both first two derivatives zero at zero. Write $\kappa(s)=\alpha'(s)$. Choose a smooth cutoff $\psi(s)$ supported in $(-L,L)$ and equal to one on the support of $\theta$, and a smooth cutoff $b(x)$ equal to one for $x\le1/2$ and zero for $x\ge1$. Put $f(v)=e^{-.01/v}$ for $v>0$ and $f(0)=0$ so that the nonflat term vanishes to every order at the edge. In these four collars use
$$
 Z(s,v_0)=Z_\pm(v_0)+\psi(s)b(v_0/\eta)
   [\,\pm h-\kappa(s) f(v_0)-Z_\pm(v_0)\,].
$$
Keep $u=s-Z\alpha$ and the actual position $\gamma(s)+y e_y+ZN(s)$. Outside these collars keep the same broad body. On the plates and the rigid ends the motion is unchanged. The displacement in the auxiliary $C^2$ charts tends uniformly to zero with $\eta\downarrow0$ since $Z_\pm(v_0)-Z_\pm(0)=o(v_0^2)$ with first and second derivatives $o(v_0),o(1)$. The smooth longitudinal coefficients have bounded derivatives uniformly in time. Inverting $u$ is still regular since its original derivative exceeds $1-.49(1.013)$. Hence the resulting material movie is uniformly spatially $C^2$ close.

For each sufficiently small fixed $\eta$ the full signed normal map through radius $.999$ stays injective and regular. Otherwise a sequence of singularities or coincidences would have limits at one common time in the original compact normal tube. The original map there has a nonsingular differential, and distinct limits cannot coincide. Coincident limits are excluded by integrating the uniformly close differentials in one small convex coordinate chart where their deviation from a fixed invertible matrix is less than its least singular value. This also proves the reach bound by taking nearest points. By the strict margins the initial diameter remains below $9.95$ and the image discrepancy above $.42$. The initial strip still has transverse crossing length above $5.92$ by uniform comparison of the positive definite metrics on the compact strip. The six hard marks keep their positions. In particular the angle and the side change have not required smaller material motion.

At any fixed $s$ where $\kappa(s)\ne0$, the new side has strictly negative Gaussian curvature all the way up to the edge from inside a sufficiently small open interval in $v_0>0$. Indeed in the normal agreeing with $N$ at the edge the second form in $(s,v_0)$ has entries
$$
 (1\mp h\kappa)\kappa+o(1),\qquad O(f'(v_0)),\qquad -\kappa f''(v_0)(1+o(1)).
$$
These follow by differentiation using $N_s=-\kappa U$ and $Z=\pm h-\kappa f(v_0)$. Their determinant is negative since $f''>0$ near zero and $(f')^2/f''\to0$. This makes the elliptic boundary argument inapplicable on each actually bending seam; the two ends are also no longer fully separated by $2L$ at any intermediate time. This last body has its actual metric on both plates and the rigid ends. The two intervening wide strips have yet to preserve a single full metric, including their new saddle collars. The change made to the collars need not preserve the earlier pointwise area identity there.
