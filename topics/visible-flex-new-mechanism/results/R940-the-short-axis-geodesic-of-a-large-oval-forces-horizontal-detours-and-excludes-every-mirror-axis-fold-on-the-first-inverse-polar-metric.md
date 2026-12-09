# A large oval requires horizontal detours in the polar geodesics

Consider an isometrically embedded cap with intrinsic metric $d\ell^2+c(\ell)^2d\theta^2$, measured outward from a regular pole to a genuine vertical cylinder. Meridians are unit-speed geodesics with the same length $L$. Suppose an ambient vertical half-turn realizes the material half-turn. The pole lies on the axis and its tangent plane is horizontal, since the derivative of the half-turn on that tangent plane is minus the identity. At the upper waist end the outgoing meridional tangent is vertically downward. Write $H$ for the pole height above that rim. In the two-cap setting below take the lower of the two pole heights with respect to their respective rims, reversing the height orientation for the lower cap. If the poles are coaxial and the rim planes are separated by the cylinder height, this choice gives $H\le D/2$.

### Full space curves and a graph obstruction independent of the metric

Let $a,b$ be the horizontal distances of two rim material marks from the pole axis. Assume $a\ge b$, and let $\rho$ be a lower bound on the reach. Along a meridian the Euclidean acceleration has magnitude at most $1/\rho$. For any $0\le u\le\pi/2$, project the long meridian on the unit vector directed toward the long mark and downward by angle $u$. Its angles to the initial and final tangents are at least $u$ and $\pi/2-u$. The end subintervals of lengths $\rho u,\rho(\pi/2-u)$ are disjoint because the whole curve turns through at least $\pi/2$. Integrating the angular speed bound at the two ends gives
$$
 L-H\ge (a-\rho)\cos u+(H-\rho)\sin u+\pi\rho/2-H.                 \tag{1}
$$
The estimate remains valid if the initial horizontal tangent makes any azimuthal angle with the radius to the mark.

On the short meridian let $B=\int |T_{\rm horiz}|\,d\ell$ be its complete horizontal projected length. With $v=T_z$ and horizontal projected arclength $x$, the unit-length tangent gives $|dv|\le \rho^{-1}\sqrt{1-v^2}\,d\ell=dx/\rho$. Hence $v$ is Lipschitz in $x$, starts at zero and ends at $-1$. Consequently $B\ge\rho$ and
$$
 v(x)\le\min(x/\rho,(B-x)/\rho-1).
$$
For $B<3\rho$ this upper bound stays below one. Downward vertical segments contribute zero to $L-H$. Elsewhere $d\ell+dz=\sqrt{(1+v)/(1-v)}\,dx$. The integrand is increasing and its primitive in $v$ is $\arcsin v-\sqrt{1-v^2}$. With $S=(B/\rho-1)/2$ one obtains
$$
 L-H\le U_\rho(B):=\rho\left[1+\pi/2+
 2\{\arcsin S-\sqrt{1-S^2}\}\right].                           \tag{2}
$$
Equation (2) concerns the actual projected path length, so transverse winding is fully counted.

For a planar meridian projecting monotonically toward the short mark one has $B=b$. If the material motion is to be witnessed by the difference of the two waist half-chords, $a-b\ge.3D$, and $\rho=D/10$, such single-chart mirror meridians cannot close both caps. Indeed $a\le D/2$, $b\le .2D$. If $b<\rho$ the required tangent change already fails. Otherwise maximize (1) at $H=D/2$; its right side for each fixed $u$ decreases with $H$. This gives
$$
 L-H\ge\pi\rho/2+\sqrt{(a-\rho)^2+(D/2-\rho)^2}-D/2 .
$$
The derivative of this lower bound in $a$ is less than one, whereas $U_\rho'(b)=\sqrt{(1+S)/(1-S)}\ge1$. The smallest gap under $b\le a-.3D$ is therefore bounded below by its value at $a=.5D,b=.2D$. There (1) exceeds $.22276D$ and (2) is below $.18860D$. The result applies to a static carrier with the indicated axial width witness and its own diameter. It does not bound other material witnesses or a general change between different endpoint shapes.

### A specified oval and its complete angular Codazzi screen

Use the [new inverse polar metric and exact waist mode](R940-an-inverse-designed-polar-height-mode-and-both-horizontal-components-close-on-a-free-cylindrical-waist-with-a-directed-whole-tube.md). Specify the prospective terminal unit-speed waist on $0\le u\le\pi/2$ by curvature $K_h=14/5$, then $K_l=1/4$, with a smoothstep transition of width $d=1/25$ centred at $u_*=(1-K_l)\pi/[2(K_h-K_l)]$. More precisely the transition is $K_h-(K_h-K_l)(10v^3-15v^4+6v^5)$, $v=(u-u_*+d/2)/d$. The transition has mean $(K_h+K_l)/2$, hence total quadrant turning $\pi/2$. Extend by the two axis reflections. Integrating the unit tangent gives a centrally symmetric strictly convex oval. The two centred half-chords satisfy $1.35393<a<1.35407$, $.49623<b<.49637$. The constant weak-curvature arc has length $>2.17759>\pi/2$ and physical radius four. If an entire carrier of diameter at most $2.8$ were built, this waist would provide $a-b>.8575>.3D$ and leave room for a rigidly moved small panel under quarter-phase displacement. The full cap and the actual panel still need construction.

At $r=.28$ every [angular entrance-arc flux](R940-an-angular-interval-of-the-actual-waist-controls-every-later-positive-latitude-through-the-two-sided-codazzi-flux.md) passes, with the stronger periodic bound for the full circle as well. In fact from the waist $c$ decreases from one. Write $T=r^2 cK+c-1$ and $S_0(\ell)=\int_0^\ell(1-r^2K)\,d\ell$. The charged arc expression is $\Theta T-r\int_I\kappa-S_0$. A length-$\pi$ period contributes $\pi(T-r)<0$. Within one period the weak and transition arcs together have length $W=\pi-2u_*+d$. Where $T>rK_l$ only these arcs can contribute positively since $T<rK_h$. Thus $W(T-rK_l)-S_0$ suffices there; for $T\le rK_l$, the nonnegative integrand defining $S_0$ suffices. All $65536$ radial leaves satisfy $T<.169403<r$. The largest upper bound on the $24031$ leaves requiring the former comparison is below $-.0311570$; zero leaves remain. The full-period statement follows directly from $T<r$.

### Even folded mirror meridians fail for this metric and oval

The same integral enclosure yields $1.56260<L<1.565$. Use $\rho=.269<a/5\le D/10$. For $H\ge\rho$ apply (1) at its maximizing $u$; for $H<\rho$ the following upper bound is automatic. Thus $H\le\rho+\sqrt{(L-\pi\rho/2)^2-(a-\rho)^2}<.625322$. In particular (2) forces $B>.72$ on the short meridian, even without either mirror symmetry. Its horizontal chord is below $.49637$.

For the stronger assertion assume the actual long and short material meridians lie in their respective fixed vertical mirror planes. Parametrize the short meridian outward from the pole by tangent $(\cos\alpha,\sin\alpha)$ in the horizontal and upward directions. It must initially point to the positive side of the axis; a crossing of the axis away from the pole would coincide with its distinct half-turned material point. Write $A,B_1,C$ for its intrinsic lengths at the fixed reference latitudes $y=3922/4096,3560/4096,3536/4096$. Directed enclosures give $A<.49$, $B_1>.80$, $.81<C<.83$. The Gaussian curvature is strictly negative on $[A,B_1]$ and positive on $[C,L)$; it vanishes at the cylinder. These signs use $2896$ and $28288$ whole coordinate cells. Factoring out $y^2$ at the endpoint leaves the finite positive-sign test $y^4[1+2s(G'+J'-6/(1+3s/4))]+3s/2>0$.

Along a fixed mirror the meridian is principal. Its signed curvature $\alpha'$ has constant sign on the negative band, and is negative on the last positive band: the other principal curvature points inward at the convex cylinder. Since $|\alpha'|\le1/\rho$, its terminal lift can only be $-\pi/2$ or $3\pi/2$; the latter is impossible because $\alpha(C)\le C/\rho<3\pi/2$ and the last band is decreasing. Thus there is no backward projection on the last band: $-\pi/2\le\alpha\le-\pi/2+(L-C)/\rho<\pi/2$. On $[0,A]$, $|\alpha|\le .49/\rho$. On the unclassified $[B_1,C]$ extend both bounds from $C$ with cost $(C-B_1)/\rho$. The resulting bounds are still contained in $[-.49/\rho,.49/\rho]$. Monotonicity bounds the entire intermediate negative band by its two endpoints.

Backward projection may therefore occur only on $[\pi\rho/2,C]$. Its total magnitude is at most $(C-\pi\rho/2)(-\cos(.49/\rho))<.099203$. The full horizontal projected length on this planar curve would be below $.497+2(.099203)<.695406$, contradicting $B>.72$. Direct substitution in (2) gives $L<1.481768$ against the required $L>1.56260$. This excludes the specified finite mirror-symmetric oval on this particular radial metric with the stated thickness, even if its projected meridians fold. It preserves the small infinitesimal branch problem, and leaves open a genuinely three-dimensional meridional detour or a different target metric.

The [all-arc and path source](../scripts/r940_enclose_the_whole_oval_waist_flux_and_both_axial_polar_paths_of_the_free_cylinder_reference.py) at `7413c34415268014828a3b49fec5e285b9f52ec3` used run `48396832256`, job `148635422828`, artifact `16332820482`, 679 bytes, SHA-256 `4ac6d3761e15aa1f30182af5102687e52e2f0f48e75c0c8a359b3bc9be9231f4`. The [independent sign and fold source](../scripts/r940_enclose_the_two_sign_regions_and_backward_projection_budget_of_the_actual_mirrored_polar_path.py) at `28102444200f6bb4d0bdcccece6b0e19e6019c5f` used run `48398082550`, job `148639934238`, artifact `16332995469`, 495 bytes, SHA-256 `30b5fed8e0574ad382663291dc5243b3a215d7eef18f1dde0dc54da935873168`.
