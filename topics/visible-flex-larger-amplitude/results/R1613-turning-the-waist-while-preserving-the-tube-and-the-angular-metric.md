# R1613. Turning the waist while preserving the tube and the angular metric

On the [R1600](R1600-a-thick-dihedral-sphere-with-a-macroscopic-material-relabelling.md) input there is a whole two-parameter family of thick closed spheres, not restricted to axial mirrors. Use $0\le\alpha\le e=.332$, $0\le\phi\le\pi/4$. The original is $(e,0)$. Every continuous path from this corner to the opposite **edge** $\phi=\pi/4$, with the reflected reverse appended, has all of the following properties:

* strong spatial $C^2$ continuity, reach $\ge.329>D_0/10$, material distance $\ge.664>.20243D_0$ modulo $E(3)$, and a noncongruent image;
* one fixed open waist belt and two fixed open polar disks with the entire identical initial metric;
* exactly the initial angular entry $G=g_{qq}$ everywhere, the initial arclength mean of transverse squared speed $E-F^2/G$ on every ring, and the initial circulation $\int_0^{2\pi}F\,dq=0$ there. Here $E,F$ are the current $xx,xq$ entries.

In particular the path may keep $\alpha=e$ **the whole way**. The waist then retains its original planar shape, with all principal directions at the poles turning through the same angle as the waist. The adjacent mirror at the far edge requires no circular waist and no umbilic pole. Two pointwise errors on compact annuli remain. The [two-field trials](../notes/2026-12-10-r1613-moving-four-physical-waist-chords.md) do not achieve the required accuracy.

## A genuine phase variable

Use the matched, unpatched surface $B_\alpha$ in [R1609](R1609-exact-angular-metric-and-transverse-energy-on-every-ring-of-a-thick-closed-motion.md). Write $A=\sqrt G$, $\ell=\int A\,dq$ and let
$$
 l(x,q)=\frac{2\pi}{\ell(x)}\int_0^q A(x,p)\,dp .
$$
Denote by $Q$ the inverse in $q$ and by $R_\phi$ the spatial rotation about the vertical axis. Take
$$
 C_{\alpha,\phi}(x,q)=R_\phi B_\alpha(x,Q(x,l(x,q)-\phi)).
$$
As an image this is just the rotated free sphere. It has the strict signed tube inequalities of R1609. The angular speed and the mean transverse square are already correct. Also at fixed $x$, writing the position as $Y(x,l)$, we have
$$
 \int F\,dq=\int_0^{2\pi}\left[Y_x\cdot Y_l+
        (\ell/2\pi)^2\, l_x(x,Q(x,l))\right]dl.
$$
In the first term the derivative is at fixed $l$, in the second at fixed material $q$. The second integral vanishes by oddness. The first integral is invariant under constant phase shifts and rotations and is zero by reflection for $B_\alpha$. This choice of mean for the shear differs from the arclength mean of $F$ in R1609. The projected signed area of each free ring is positive: in the notation of that proof the polar parametrization before relabelling gives
$$
 \tfrac12\int (U_1\,dU_2-U_2\,dU_1)=
 \pi(R^2-3A_{\rm ring}^2/8)>0.
$$
This follows directly by averaging the horizontal position crossed with its derivative, using $|A_{\rm ring}|/R=\alpha h\le e$.

## Exact open pieces with rotated principal axes

The Cauchy construction of the [R1600 supplement](R1600-supplement-a-whole-thick-motion-with-an-exact-finite-dihedral-waist-belt.md) uses the actual scaled waist, now shifted in normalized arclength and rotated by $\phi$. All Cauchy bounds are unchanged; the convex waist retains speed $A(0,q)$, and $C_x=L e_z,\ C_{xx}=C_{xq}=0$ there since $l(x,q)=l(0,q)+O(x^4)$. The analytic belts therefore have the same waist two-jet as $C_{\alpha,\phi}$ and a common positive width. At $\phi=\pi/4$, the material mirror $q\mapsto-q-\pi/2$ sends $l-\phi$ to $-(l-\phi)-\pi$ modulo $2\pi$. Thus it is realized by the spatial reflection in the vertical plane at azimuth $3\pi/4$. This holds for the whole free sphere and the Cauchy solution by uniqueness.

At the north pole $l=q+O(r^2)$, with scaled derivatives, so the horizontal differential is the identity and the vertical Hessian is
$$
 S=R_\phi S_\alpha R_\phi^\mathsf T
$$
using planar rotations here and the R1609 matrix $S_\alpha$. We can impose this Hessian **exactly** on the small isometric disk of material radius $\delta$. In the scaled Darboux problem of the supplement use the boundary quadratic $\xi^\mathsf{T}S\xi/2$ and the original corrected initial remainder multiplied by $(\alpha/e)\cos 2\phi$ instead of $\alpha/e$. Add to the boundary quadratic a traceless symmetric quadratic $\xi^\mathsf{T}P\xi/2$. Include $P$ as two unknowns and impose
$$
 \operatorname{tf}D^2w(0)=\operatorname{tf} S
$$
as two additional equations, where $\operatorname{tf}$ is Euclidean trace-free part.

At $\delta=0$ the zero-correction solution is the known quadratic. The Dirichlet derivative in $w$ is the definite constant operator from the supplement. After eliminating it, a change $P'$ solves the interior linearization with the given boundary change by
$$
 \frac12 \xi^\mathsf{T} P'\xi-
 \frac{\operatorname{cof}S:P'}{2\operatorname{tr}(\operatorname{cof} S)}(|\xi|^2-1).
$$
Its central Hessian has trace-free part $P'$. The remaining derivative is the identity, proving invertibility and the uniform implicit function assertion on the compact parameter rectangle. Half-turn invariance gives zero gradient at the pole. Its Hessian has determinant $K_p$ by the equation; trace-free part and negative definiteness thus determine it uniquely. At $(e,0)$ the original disk solves with $P=0$. At $\phi=\pi/4$ uniqueness gives the required mirror also for the added matrix since the problem is equivariant under that reflection. The normalized horizontal development inherits it. Reflect across the equator for the lower pole.

## Decoupling shear from the center velocity

Interpolate in the fixed material labels on the two transition regions as in R1609. Normalize the perimeter by multiplying the horizontal position and the height oscillation about its plain mean by a common factor. Match angular arclength increasingly to $g$ **before** the following operation. Use the basepoint $q_*=-\pi/4$ throughout. This match is the identity wherever the speed is already correct and commutes with the half-turn. At the terminal parameter it commutes with the material reflection fixing $q_*$: both speeds are even about this point. It would not suffice to match from an arbitrary nonfixed point on the terminal arc.

Call the resulting map $(U,Z_{\rm old}+\zeta)$, recentering so $\langle\zeta\rangle=0$ in these matched labels. Let $J$ rotate horizontal vectors through a right angle. Use
$$
 (R_{\omega(x)}U,\ Z(x)+\zeta),\qquad
 \omega(0)=Z(0)=0,\qquad
 \omega'=-\frac{\int(U_x\cdot U_q+\zeta_x\zeta_q)\,dq}
                  {\int JU\cdot U_q\,dq}. \tag{1}
$$
The denominator is twice horizontal signed area. The center velocity drops out exactly by periodicity. This kills circulation without changing angular speed. Next solve the R1609 scalar mean equation after substituting $U_x+\omega' JU$ for the horizontal derivative in the moving frame. This is again a quadratic in $Z'$. On every unmodified piece and every inserted isometric piece, (1) prescribes zero and the correct center velocity solves the quadratic. Thus only a constant spatial rotation and translation can be accumulated there on the chosen branch. On the terminal edge the integrand of the numerator is odd about $q_*$, so $\omega=0$ throughout. Equatorial and half-turn symmetries are preserved.

Here are details that the construction stays regular with uniform margin. On the waist transition of width $O(\epsilon)$ the matched map differs from the free one by $o(1)$ in $C^2$, by equality of the two-jets, with the needed additional angular derivative before matching as in R1609. The denominator in (1) is uniformly positive there and $\omega'=o(1)$ in $C^1$. The positive simple center root near $L$ therefore gives the required branch, with the same $C^1$ estimate for the velocity difference.

On the polar transition write $U=r e_r+H$, $H=O(\delta^3)$, with two scaled derivatives. Heights have the same leading quadratic up to $o(\delta^2)$ with this control, modulo center constants. These are the R1609 estimates with the rotated quadratic. In particular matching changes the labels by $O(\delta^2)$ with scaled derivatives. In radial coordinates the numerator of (1) is $O(\delta^3)$, since $e_r\cdot e_q=0$, the vertical derivatives are $O(\delta)$ and $O(\delta^2)$ respectively, and $H_r=O(\delta^2)$. The denominator is $2\pi r^2+O(\delta^4)$. Both estimates hold with one scaled derivative. Thus $\omega_r=O(\delta)$ in scaled $C^1$; the change in angle across the transition is $O(\delta^2)$. The new term $\omega_r JU$ has size $O(\delta^2)$ and its product with $e_r$ is $O(\delta^4)$. It changes the squared transverse speed by only $O(\delta^4)$ for a center derivative of size $O(\delta)$: both before and after the change the squared projection subtracted is $O(\delta^4)$.

For specificity, the perimeter expansion of R1609 implies that the difference of $\langle e_r\cdot H\rangle$ from the free value is $o(\delta^3)$ with two scaled radial derivatives since both leading vertical quadratics agree. Use this expansion before the final angle matching, where the extra angular derivative is available. The transverse mean is invariant under the match. Recentering after matching changes the mean height by $O(\delta^4)$ with two scaled derivatives, by the product of its oscillation and the size of the label change. Hence exactly as there, after division by $\delta^2$ the equation for $Z_r=\delta v$ is
$$
 v^2-c_\alpha^2(r/\delta)^2+o(1)=0
$$
in scaled $C^1$ for bounded $v$. Use the negative root, equivalent to the higher $x$ root.

On the true disk (1) vanishes and the same branch retains the original center derivative by the argument of R1609. The small accumulated rotations converge to the identity, also in the spatial $C^2$ map norm: on the transition the terms with $\omega_{rr}$ multiply $U=O(\delta)$, those with $\omega_r$ multiply bounded first derivatives, and the corresponding angular terms have the same estimates in the rescaled annular chart. Thus the final maps are uniformly $C^2$ close to $C_{\alpha,\phi}$ for sufficiently small fixed widths. In particular both strict R1609 tube inequalities survive; the signed normal offsets are embedded and nested by R1600. All operations are continuous in the two parameters. At the original corner every operation preserves the original map. The terminal mirror permits the reflected reverse path, preserving the circulation by odd orientation change and the other constraints by the original metric symmetries. The two opposite waist labels in R1600 give the asserted displacement.

## A congruence obstruction even for constant shape

Suppose all images on the forward path were congruent. They could then be aligned continuously to the original image starting at the identity. Indeed its ambient stabilizer acts faithfully on this nonplanar surface and is finite by R1600. The orbit map from rigid motions modulo this finite subgroup to compact images with Hausdorff distance is a homeomorphism: along any convergent sequence in the orbit the translations are bounded, and every convergent subsequence of motions has the required coset. The finite quotient is a covering, giving path lifting.

The aligned waist stays on the original waist. For each fixed label its trajectory lies in the zero set of intrinsic curvature of the initial surface. That waist is an isolated connected component by R1600, and the trajectory starts there. Each aligned waist is an embedded circle, so covers the original circle. In particular the minimum curvature as a plane curve must agree. With $s_\alpha=\ell_e(0)/\ell_\alpha(0)$ the scale of the supplement and $U_*=1+(9/4)\alpha^2(1-c^2)$, its curvature is
$$
 \frac{U_*+3\alpha c}{s_\alpha U_*^{3/2}},\qquad c=\cos(2p)
$$
where $p$ is the original pre-arclength angle of the moving waist. For $\alpha>0$ it increases strictly with $c$: putting $a_*=9\alpha^2/4$, the sign is that of $(3\alpha+a_*c)U_*+9\alpha a_*c^2>0$. The minimum $(1-3\alpha)/s_\alpha$ decreases strictly on $[0,e]$, since the logarithmic length derivative is at most $9\alpha/4<1$ and $3/(1-3\alpha)\ge3$. Thus the path must have $\alpha=e$ throughout.

At $\alpha=e$, a minimum occurs when $p=\pi/2$, so the label on the terminal waist has $l(0,q)=3\pi/4$ and hence $q=3\pi/4$ by the speed symmetries. It must be aligned to an original minimum, at $q=\pi/2$ or $3\pi/2$. Yet the intrinsic limit of minus Gaussian curvature divided by squared normal distance to the waist is
$$
 \frac{3B p_0}{2L^4}
 \left(1-\frac{9e^2\cos^2(2q)}
 {(1+(9/4)e^2\sin^2(2q))^2}\right)
$$
by R1600 and the full fixed metric on the positive-width belt. The factor in parentheses is $1$ for the terminal label and $1-9e^2$ at either original minimum. A rigid congruence preserving the waist must preserve that limit. This contradiction proves genuine image change even when the planar waist itself never changes shape.
