# The true wide polar disks extend to complete convex receivers with radius at least .32 and a shorter horizontal axis

**已证明。** Every material polar disk with $S=1.10$, intrinsic cut $q=.83$, $h\in[.69,1]$, and $H=1.39-.12(h-.69)/.31$ has a complete closed convex extension with both principal radii at least $.32$. The disk and the extension agree with the original spindle on a genuine open collar. The extensions depend continuously in $C^2$ on the parameters. At the initial time the new upper receiver is inside the origin ball of radius $1.50$, its entire horizontal axial half-length is less than $1.08$, and its part above $z=.820$ has weak half-width below $.740$. Thus a join may use a fully curved true receiving surface without imposing the unneeded long sections of the analytic continuation of the initial spindle. Pairing such a receiver with a lower shoulder and a common material metric requires the geometry of the joining annulus. [Original polar material and initial pose](R939-the-translated-initial-spindle-and-the-lower-terminal-pole-meet-the-hard-size-width-material-motion-and-signed-tube-budgets.md)

## The exact closing moment

The axis of revolution is horizontal at $z=O=H-Sh$. Write $v$ for the spindle latitude and $\psi$ for its angle about this axis. Its horizontal axial coordinate and circle radius are
$$
 x=S E(v;h^2),\qquad a=Sh\cos v,\qquad
 E(v;h^2)=\int_0^v\sqrt{1-h^2\sin^2t}\,dt.
$$
A material point of the original disk has $|v|\le q$. Retain the whole spindle portion $|v|\le v_g=.836$, which contains an open extension of every prescribed material point. It suffices to close $v\ge v_g$ and reflect in the axial midplane. Parameterize its generating meridian by the outward unit normal $(\sin\gamma,\cos\gamma)$ in the $(x,a)$ plane. On the spindle $\sin\gamma=h\sin v$. Put $c=\cos\gamma$, $s_g=h\sin v_g$, $c_g=\sqrt{1-s_g^2}$, $a_g=Sh\cos v_g$, $x_g=S E(v_g;h^2)$. The true meridian and circular principal radii are
$$
 R_0(c)=\frac{Sc}{\sqrt{h^2-1+c^2}},\qquad R_a=\frac{a}{c}.
$$

Set $b=.32$, $d=.0045$, $e=.022$, and $P(t)=10t^3-15t^4+6t^5$ for $0\le t\le1$, using the constant extensions 0 and 1. Let $T_2(c)$ be the quadratic Taylor polynomial of $R_0$ at $c_g$. On $0\le c\le c_g$ use
$$
 R_m(c)=b+
 [T_2(c)-b]P\!\left(\frac{c-c_g+d}{d}\right)
 +A\left[1-P\!\left(\frac{c-e/2}{e/2}\right)\right].
$$
The first added term is zero below $c_g-d$. Its sign is positive on its support since $R_0(c_g)>b$, $R'_0(c_g)\le0$ and $R''_0(c_g)\ge0$. Its integral $J$ is a polynomial moment. The second bracket has integral $3e/4$. Set $A=(a_g-bc_g-J)/(3e/4)$. This is positive throughout the interval of $h$. Indeed $a_g>.50$, $bc_g\le.32$ and $J<.012$. For the last bound, $h^2-1+c_g^2=h^2\cos^2v_g>.21$, $R_0(c_g)<2.41$, $|R'_0(c_g)|<6.1$ and $|R''_0(c_g)|<86$. These estimates also bound the Taylor polynomial throughout the cutoff.

Define
$$
 a(c)=\int_0^c R_m(u)\,du,\qquad
 x(\gamma)=x_g+\int_{\gamma_g}^{\gamma}R_m(\cos t)\cos t\,dt .
$$
Then $a(c_g)=a_g$, $a(0)=0$, $x'=R_m\cos\gamma$ and $a'=-R_m\sin\gamma$. The radius matches the true spindle with its first two $c$-derivatives. Near $c=0$ the meridian is a circle of constant radius $b+A$, so revolution closes at a regular pole. Strictly increasing outward normal angle gives an embedded convex surface. The meridian principal radius is $R_m\ge b$. The circular principal radius $a(c)/c$ is the average of $R_m$ on $[0,c]$ and is also at least $b$. On the retained part the same bounds follow directly from the two spindle formulas. The support tensor of this complete convex body is at least $bI$. Subtracting $b$ from its support gives a convex support, so the body is a Minkowski sum with the ball of radius $b$. A point at inward distance less than $b$ lies on a unique radial segment from its projection on that convex summand. Outward nearest projection is unique by convexity. This yields the full receiver reach bound.

## Initial dimensions and a wider gauge margin on the true material

Let $h=.69$ and $H=1.39$. For $v\le v_g$, the generating coordinates of the inner parallel at distance $b$ are $x-bh\sin v$ and $a-b\sqrt{1-h^2\sin^2v}$. The latter is nonnegative. From $E(v;h^2)\le v$, $\sin v\ge v\sin v_g/v_g$, and $1-\cos v\ge v^2(1-\cos v_g)/v_g^2$, the squared norm of any such center is bounded by
$$
 u^2v^2+(H-b-kv^2)^2,\quad
 u=S-bh\sin v_g/v_g,\quad
 k=Sh(1-\cos v_g)/v_g^2-bh^2/(1+c_g).
$$
The upper vertical term is positive. The expression is convex in $v^2$ and its maximum is attained at an endpoint. On the added part the center coordinates satisfy $x_c'=(R_m-b)\cos\gamma$ and $a_c'=-(R_m-b)\sin\gamma$. Hence $a_c$ decreases, and the total increase $\Delta x_c$ admits the bound
$$
 \Delta x_c\le
 (\max_{[c_g-d,c_g]}T_2-b)d\,c_g/s_g
 +a_g e/\sqrt{1-e^2}.
$$
The second term uses the exact positive closing moment and the ratio $\cos\gamma/\sin\gamma$ on the final cap. Also $x_g\le S[v_g-h^2(v_g/4-\sin(2v_g)/8)]$ by the tangent upper bound for the square root. Together these estimates give $x_g-bs_g+\Delta x_c+b<1.08$ and
$$
 b+\sqrt{(x_g-bs_g+\Delta x_c)^2+(O+a_g-bc_g)^2}<1.50.
$$
The unmodified part obeys the same ball budget by its preceding endpoint bound. The whole receiver has $a\le Sh=.759$, so $z\ge.820$ gives $|y|\le\sqrt{.759^2-(.820-.631)^2}<.740$.

On the required original material itself the origin radius is at most $\max(H,\sqrt{(Sq)^2+[H-Sh(1-\cos q)]^2})<1.465$, and $|y|\le Sh\sin(q/h)<.710$. The first estimate follows from the same convex bound in $v^2$ with $b=0$. For the second use $|\psi|\le q/h$. Thus both homogeneous polar gauge operations, with ball $1.50$, ellipse semiaxes $200$ and $.740$ and smoothing half-width $.009$, agree identically on open neighborhoods of the original hard disk. On $0\le\tau\le.0006$ the interpolation of the five genuine input poses changes $h$ by at most $198.4\tau^3$. Differentiating the three original coordinates at fixed material labels bounds their Euclidean speed with respect to $h$ by 6. These strict margins therefore also allow the time cutoff used on the new joining fields. [Homogeneous polar gauges](R939-smoothing-the-maximum-of-polar-section-gauges-keeps-the-two-actual-wide-polar-openings-and-enforces-the-global-initial-size-and-motion-budgets.md)

## Physical horizontal sections

For $O<z<H$, prescribe horizontal normal angle $\phi$. Let $m=N_z$, $n_h=\sqrt{1-m^2}$, $n_x=n_h\cos\phi$ and $c=\sqrt{1-n_x^2}$. The known height solves the single monotone equation $z-O=m a(c)/c$. In the tangent frame $t=e_\phi$, $v=n_h e_z-me_r$, let $E,F,G$ be the entries of the radius operator with principal values $R_m,a/c$. Then $\partial z/\partial m=G>0$, including the transverse mirrors. The endpoints of the height map correspond to $O$ and $H$. If $H_s$ denotes the horizontal support, direct differentiation at fixed $z$ gives
$$
 (H_s)_z=-m/n_h,\quad
 (H_s)_{zz}=-1/(n_h^3G),\quad
 (H_s)_{z\phi}=F/(n_hG),\quad
 H_s+(H_s)_{\phi\phi}=n_h(E-F^2/G)>0 .
$$
The true six-jet evaluation only uses the generating position and the two principal radii. The separate numerical experiments evaluate the axial primitive by split Gaussian quadrature and remeasure complete joins in physical and original material charts. [Receiver implementation](../scripts/r939_close_the_true_polar_material_disk_just_beyond_its_registered_latitude_by_a_positive_meridian_radius_and_recover_the_complete_horizontal_sections.py) · [Directed parameter bounds](../scripts/r939_enclose_the_whole_rounded_polar_receiver_and_measure_three_actual_joins_on_two_registered_layouts_without_reimposing_the_low_full_spindle_section.py)
