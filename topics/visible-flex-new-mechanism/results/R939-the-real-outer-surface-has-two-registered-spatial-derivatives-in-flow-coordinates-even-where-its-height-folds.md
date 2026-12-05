# Two registered spatial derivatives on a rolling outer surface through a fold of physical height

**已证明。** Take an annular portion of the rolling surface $X=C+rN$ with positive horizontal radius $R=|X_h|$, an immersed center, and $I+rS_C$ positive definite. Fix $\lambda>0$ and $A=\operatorname{diag}(1,1,\lambda)$ with $N\cdot AX>0$. On the orbit space of $X'=AX$ take the two real coordinates
$$
 w=X_z/R^\lambda,\qquad \beta=\arg X_h\pmod {2\pi}.
$$
They are constant along each flow line. Their differentials have common kernel $\mathbb R AX$, transverse to $X$. They are therefore regular coordinates locally. If the complete sphere has the signed-flow hypotheses of [the center-curvature theorem](R939-a-sharp-one-sided-center-curvature-window-and-a-convex-finite-step-control-both-normal-ball-signs-of-a-closed-rolling-surface.md), the entire physical annulus projects injectively. The two height poles use their original charts. The present calculation concerns the two-jet of the outer surface and its actual material boundary traces.

Write $g=\log R$ and $F(w,\beta,g)=(e^g e_\beta,w e^{\lambda g})$ with $e_\beta=(\cos\beta,\sin\beta)$. At fixed $g$ use subscripts $i,j$ for $w,\beta$. In particular $F_g=AX$, $F_{gg}=A^2X$ and $F_{gi}=A F_i$. Then
$$
 g_i=-\frac{N\cdot F_i}{N\cdot AX},\qquad X_i=F_i+AXg_i.
$$
With $B_{ij}=F_{ij}+F_{gi}g_j+F_{gj}g_i+F_{gg}g_i g_j$ one obtains
$$
 X_{ij}=B_{ij}-AX\,\frac{N_i\cdot X_j+N\cdot B_{ij}}{N\cdot AX}.       \tag{1}
$$
Indeed differentiating $N\cdot X_j=0$ gives (1). For a center described by $H(Z,\phi)$, $C=H n+H_\phi e+Ze_z$, $p=H_Z$, $a=\sqrt{1+p^2}$ and $N=(n-p e_z)/a$, set $V=pn+e_z$. Its available derivatives are
$$
 N_Z=-H_{ZZ}V/a^3,\quad N_\phi=e/a-H_{Z\phi}V/a^3,\quad
 C_Z=V+H_{Z\phi}e,\quad C_\phi=(H+H_{\phi\phi})e.
$$
The Jacobian of $(w,\beta)$ follows from $X_i=C_i+rN_i$ in these two center coordinates. Inverting it gives the two derivatives of $N$ in (1). Consequently a $C^2$ support and the stated rank conditions suffice. More explicitly the initial inverse chart and $N$ are $C^1$, so the displayed formula for $g_i$ makes $g$ twice continuously differentiable. The independent height derivative $1-rH_{ZZ}/a^3$ may vanish or change sign.

Suppose the two genuine hard collars have a common increasing material coordinate $s$ and angular labels $u$, with $\partial_u\beta_i(s,u)>0$ and with chosen degree-one lifts throughout each collar. Write their true orbit heights as $W_i(s,\beta)$ at fixed **orbit angle**, by inverting each of the two angular traces separately. Choose smooth radial stops $l,v$ and weight $t\in[0,1]$ such that $l(x)=x,t=0$ on the lower open collar and $v(x)=x,t=1$ on the upper open collar. Both stops stay inside the supplied donor domains. Put
$$
 \Phi=(1-t)\beta_0(l,u)+t\beta_1(v,u),\qquad
 w=(1-t)W_0(l,\Phi)+tW_1(v,\Phi).
$$
Then $\Phi_u>0$ and
$$
 \frac{\partial(w,\Phi)}{\partial(x,u)}
 =\Phi_u\left[(1-t)l'(W_0)_s+t v'(W_1)_s+t'(W_1-W_0)\right].          \tag{2}
$$
All the terms involving $\Phi_x$ cancel. One sufficient choice has nonnegative $l',v',t'$, both donor derivatives $(W_i)_s>0$, positive separation at the same angle, and at each radius at least one of $(1-t)l',tv',t'$ strictly positive. This proviso includes the ends of the stopping intervals. With (2) positive the map is one-to-one onto the orbit annulus between the two true boundary graphs. In fact along every fixed $\Phi$ solve uniquely for $u(x,\Phi)$ and then $w$ is strictly increasing in $x$, including through the two strips. Composition with (1) yields the true material six-jet and exactly the original two complete collars. This construction does not choose a common metric for distinct times. Its metric comparison requires both columns of the resulting actual spatial derivative, including their mixed Gram coefficient and their prescribed hard labels.

The pure [outer two-jet routine](../scripts/r939_develop_the_true_outer_two_jet_in_anisotropic_orbit_coordinates_from_a_center_support_without_inverting_outer_height.py) and [two-collar routine](../scripts/r939_match_two_true_material_openings_in_an_ordered_orbit_chart_and_pull_back_the_same_outer_surface_with_both_spatial_derivatives.py) express (1) and (2). Their finite inverse residuals and sampled ranks require independent validation for each concrete surface.

## Variation at fixed orbit coordinates

**已证明。** Hold $A$ and $r$ fixed and vary the center support by a smooth field $\dot H$ that vanishes on both true hard open collars. Their material maps in (2) then stay fixed. The following formula also permits independently varying interior material labels. Set $\eta=n-p e_z$, $D=\eta\cdot AX>0$. At fixed $(w,\beta)$ one has
$$
 \dot X=AX f,\qquad f=\frac{\dot H}{D}.                                   \tag{3}
$$
Indeed the velocity at fixed flow coordinates is parallel to $AX$. Changes in the center foot add tangent vectors. At that foot the normal component of the velocity is $N\cdot(\dot C+r\dot N)=\dot H/a$ since $\dot C=\dot H n+\dot H_\phi e$ and $\dot N\perp N$. Dividing by $N\cdot AX=D/a$ proves (3). No derivative of the unknown varied inverse map is required.

For either coordinate $i$ on the reference chart, differentiate the actual center foot $(Z,\phi)$ along the unperturbed material or orbit column. Then
$$
 \dot X_i=A X_i f+
 AX\frac{\dot H_Z Z_i+\dot H_\phi\phi_i-fD_i}{D},\qquad
 D_i=(e\phi_i-p_i e_z)\cdot AX+\eta\cdot A X_i,\quad
 p_i=H_{ZZ}Z_i+H_{Z\phi}\phi_i.                                             \tag{4}
$$
Here (4) uses the fixed-label variation. If $w,\beta$ also vary, add $X_w\dot w+X_\beta\dot\beta$ to (3) and the ordinary material derivative of this addition to (4). Those terms use (1). The true metric variation is $\dot I_{ij}=X_i\cdot\dot X_j+X_j\cdot\dot X_i$. This works without differentiating the center support a third time. The [shape and material derivative routine](../scripts/r939_vary_the_true_outer_position_and_both_material_metric_columns_at_fixed_orbit_coordinates_of_the_moving_center_support.py) returns both physical columns and $\dot I$, including independent material variations. The geometric exclusions and global injectivity hypotheses above still apply.

For a quantitative radial clock in (2), give the lower stop and the angular interpolation rate the same transition width $d$. With $P(t)=10t^3-15t^4+6t^5$, put $l'=1-P$ and $t'=P/(1-2l_0-d)$ on the lower transition, where $l_0$ is the length of the unchanged open collar. Use the reflected rates on the upper transition and a constant interpolation rate between them. The integral of $P$ over $[0,1]$ is $1/2$, so the interpolation closes exactly. Assume the two stopped collar intervals are disjoint. If $(W_i)_s\ge m>0$, $W_1-W_0\ge s_0>0$, and $\Phi_u\ge b_0>0$, the left transition has (2) bounded below by
$$
 b_0\min\!\left((1-t)m,\frac{s_0}{1-2l_0-d}\right).
$$
On the right replace $1-t$ by $t$. In the middle the bound is $b_0s_0/(1-2l_0-d)$, and inside either hard collar it is $b_0m$. This complementary choice avoids a narrow interval in which the donor has nearly stopped while the transport has barely started. Each donor angle may still differ by a full time-dependent phase.
