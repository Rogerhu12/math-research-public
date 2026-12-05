# A single angular function decides whether a parabolic rolling-center bridge can join two true horizontal sections

**已证明。** Fix a physical height difference $L>0$, an outward offset radius $r>0$, and $B=1/(2r)$. At two sections of the actual center surface, let $h_i(\phi)$ be horizontal supports, $p_i(\phi)$ their true derivatives with respect to increasing world height, and $\rho_i=h_i+h_i''>0$. All angular derivatives here use the horizontal outward normal angle. The result applies to centrally symmetric sections with a common vertical axis. It supplies an explicit spatial joining class for [the true center ports of the widening disks](R939-the-lowest-point-of-every-contracted-widening-disk-is-on-a-material-mirror-but-the-first-two-center-bridges-fold-at-their-physical-joints.md).

Put $x=(z-z_0)/L$, $\Delta=h_1-h_0$. Consider the whole center support
$$
 c=(1-x)h_0+xh_1-x(1-x)b(\phi),\qquad b\ge0 .
$$
Write $b_{\rm lo}=\max(0,\Delta-Lp_0,Lp_1-\Delta)$. Define $b_{\rm hi}$ to be the unique positive root $y$ of
$$
 2y=B L^2\left(1+\left[\frac{(|\Delta|-y)_+}{L}\right]^2\right)^{3/2}.
$$
The left side strictly increases from zero to infinity and the right side is positive and nonincreasing. Define $C=(\sqrt{\rho_0}+\sqrt{\rho_1})^2$. The following three strict inequalities suffice:
$$
 b>b_{\rm lo},\qquad b<b_{\rm hi},\qquad b+b''<C. \tag{1}
$$
They give downward slope jumps on joining the two unchanged physical donors, positive horizontal radius for the entire open bridge, and $(c_z/\sqrt{1+c_z^2})_z<B$. Within the displayed parabolic class the conditions on the two slopes, the one-sided curvature and the horizontal radius are sharp pointwise, with nonnegativity of $b$ imposed separately. Where $b_{\rm lo}=0$ the construction may permit $b=0$ if both slope drops are strict. An arbitrarily small positive increase is available under uniform strict margins.

Indeed $c_z=[\Delta-(1-2x)b]/L$ and $c_{zz}=2b/L^2$. The smallest magnitude of $c_z$ is $(|\Delta|-b)_+/L$. The horizontal radius is $(1-x)\rho_0+x\rho_1-x(1-x)(b+b'')$, and the infimum of $\rho_0/x+\rho_1/(1-x)$ is $C$. These identities prove the three tests. Moreover $c\le(1-x)h_0+xh_1$ in every direction. The section belongs to the Minkowski interpolation of the two actual sections. Every three-dimensional convex enclosure containing the two center sections therefore contains this entire central surface.

**All angular functions.** For $\pi$-periodic data define
$$
 Gf(\phi)=\frac12\int_0^\pi f(\phi+s)\sin s\,ds .
$$
Integration by parts gives $(Gf)''+Gf=f$, and the homogeneous equation has no nonzero $\pi$-periodic solution. Given any lower and upper functions $l,u$ and curvature bound $C$, form $H=GC$ and the intersection of all closed halfplanes
$$
 K=\bigcap_\phi\{X\in\mathbb R^2:X\cdot n(\phi)\le H(\phi)-l(\phi)\}.
$$
The weak problem $l\le b\le u$, $b+b''\le C$ in distributions has a continuous $\pi$-periodic solution if and only if $K$ is nonempty and its support satisfies $h_K\ge H-u$ everywhere. To prove this, $a=H-b$ has nonnegative curvature measure $a+a''$, so it is the support of a centrally symmetric compact convex set. For completeness, convolving $a$ on the circle with positive smooth kernels gives smooth functions with nonnegative curvature measure; adding a small positive constant produces strictly convex curves $a n+a't$ with those supports. Uniform limits of these support functions retain convex one-homogeneous extensions and hence are supports. Conversely support functions satisfy this distributional inequality by the supporting-line inequality or smooth approximation. The permitted convex set lies in $K$, giving necessity; its largest choice $K$ gives $b=H-h_K$ and proves sufficiency. For the strict problem, apply the criterion to $l=b_{\rm lo}+\sigma$, $u=b_{\rm hi}-\sigma$, $C-\sigma$ for some $\sigma>0$. A narrow positive angular convolution then gives a smooth solution of (1). For a compact time family of smooth data, if the same $\sigma$ works and all ceilings $G(C-\sigma)-l$ have a common positive lower bound, the intersections vary continuously in Hausdorff distance: a uniform change of their ceilings by $\eta$ is absorbed by dilating the old set by $1\pm O(\eta)$. One common angular convolution then gives continuous dependence in $C^2$.

**Restoring both open physical collars.** Assume the true donors have strict margins for positive $\rho$ and $q_z<B$ on fixed neighborhoods of their respective cuts. Extend $c$ by the original donors across the two cuts. Values and angular derivatives agree along each cut; the increasing-height slope has a uniform negative jump $J\le-j<0$. Convolve in physical height with a symmetric unimodal smooth kernel $\psi_\epsilon$ supported in $[-\epsilon,\epsilon]$. The horizontal radius remains a convex average of the old radii. Distributional differentiation gives
$$
 (c*\psi_\epsilon)_{zz}=c_{zz}^{\rm pieces}*\psi_\epsilon
                      +\sum_i J_i(\phi)\psi_\epsilon(z-z_i).
$$
Set $f(p)=(1+p^2)^{3/2}$. On the bounded range of slopes the Jensen error $\int f(p)\psi_\epsilon-f(\int p\psi_\epsilon)$ is bounded by a fixed constant times the variance. Within a single smooth piece the variance is $O(\epsilon^2)$. Across a cut with mixing weights $\lambda,1-\lambda$, it is $O(\epsilon^2)+O(\min(\lambda,1-\lambda))$. The smaller tail of a symmetric unimodal kernel is bounded by $2\epsilon\,\psi_\epsilon(z-z_i)$. The negative jump term thus dominates the mixing error for sufficiently small $\epsilon$, while the uniform strict curvature margin absorbs $O(\epsilon^2)$. This proves the one-sided bound for the smoothed support. On fixed transition intervals at positive distance from the cuts, the convolution converges in $C^2$ to the original piece. Smooth cutoffs there restore both exact open donors and keep the strict margins. The operations are uniform on a compact time family under the stated uniform bounds. A strict compact spatial enclosure survives for sufficiently small smoothing.

For the corresponding regular full closed center surface with positive sections and regular poles, the established [horizontal-support tube criterion](whole-horizontal-support-shapes-with-a-convex-reach-constraint-and-their-true-spherical-area.md) applies to $X=C_{\rm world}+rN$ through the two-sided normal strip. A given hard shoulder, any remaining pieces, common material registration and isometry must still satisfy their own full-domain hypotheses. Equation (1) alone certifies neither those pieces nor their common metric.

## Exact compact enclosure of a contracted spindle above a fixed center height

For the widening spherical spindle put $S>r$, $0<h\le1$, $H>Sh$, $d(v)=\sqrt{1-h^2\sin^2v}$,
$$
 A(v)=S E(v,h^2)-rh\sin v,\qquad D(v)=Sh\cos v-rd(v).
$$
Here $E(v,h^2)=\int_0^v d(s)\,ds$. In world coordinates the center point is $(A(v),D(v)\sin w,H-Sh+D(v)\cos w)$. Fix a positive cutoff $k=Z_c-H+Sh<Sh-r$. The part with center height at least $Z_c$ has $|v|\le v_*$, where $D(v_*)=k$. The radius $D(v)$ strictly decreases on the positive meridian until the cut, and
$$
 \cos v_*=\frac{S k+r\sqrt{k^2+(S^2-r^2)(1-h^2)}}{h(S^2-r^2)} .
$$
The largest absolute weak-axis center coordinate is exactly $\sqrt{(Sh-r)^2-k^2}$, attained at $v=0$ on the cut. At each $v$ the largest squared center norm is $F(v)=A(v)^2+(H-Sh+D(v))^2$, attained at $w=0$. The derivative is
$$
 F'(v)/2=(S d(v)-rh\cos v)\,J(v),\quad
 J(v)=S E(v,h^2)-\frac{h\sin v}{d(v)}(H-Sh+Sh\cos v).
$$
The factor multiplying $J$ is strictly positive. Since
$$
 d(v)^3J'(v)=S(1-h^2)-h(H-Sh)\cos v,\qquad J(0)=0,
$$
$J$ can only change sign from negative to positive on $(0,v_*]$. Consequently the exact largest center norm is $\max(H-r,\sqrt{A(v_*)^2+Z_c^2})$. In particular, the radius of the union of its centered balls of radius $r$ about the world origin is this number plus $r$. For an initially centrally symmetric bridge the analogous estimate on the whole hard shoulder together with the convex enclosure of its two joined center circles supplies an initial diameter upper bound. A separate direction of angular thickness and a strict spatial enclosure give the corresponding small reserve for smoothing.
