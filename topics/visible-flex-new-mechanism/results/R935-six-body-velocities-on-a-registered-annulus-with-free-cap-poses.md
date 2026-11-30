# Six body velocities along a closed annulus with independently moving terminal caps

Fix the registered annular metric $g=m(y)^2dy^2+D(y)^2dp^2$ and the whole incoming two-wing surface $X_i$. Each wing includes the physical open collars and retains the common waist at $y=0$. The terminal circular disks carry the original shallow graph metrics. Material displacements and the unlabelled image changes on the entire shell have the definitions of the December 1 revision.

## A finite rotation field with a free end

On each wing prescribe two $C^1$ three-vector fields $\omega(y),v(y)$ that vanish on open neighborhoods of both ends. Solve
$$
U'=U[\omega]_\times,\qquad a'=Uv,\qquad U(0)=I,\quad a(0)=0.
$$
Linear ODE uniqueness and $(UU^T)'=0$ give a single $SO(3)$ path, including for rates about different axes on overlapping intervals. A possibly different rigid pose at $y=1$ is allowed on each cap. It stays constant in the terminal neighborhood. Thus the closed material family has no prescribed terminal rotation or translation that must be recovered by integrating the rates. Radial charts at opposite wings may have different rates.

Let $Z=X+V$ where the three-coordinate field $V(y,p)$ is periodic and has compact support away from both hard rims. In the common rotating spatial frame the wing is $F_\beta(y,p)=U(y)Z(y,p+\beta)+a(y)$. Its cap follows $U(1)Q_\beta C(c)+a(1)$. The open circular collar at the cap gives agreement of all six spatial traces in true material coordinates, and the two moving wings have the same waist neighborhood. No end change is made to the material angle or the fixed metric. In coordinates rotated back by $U(y)$, writing $\Omega=[\omega]_\times$ and evaluating at $p+\beta$, the derivatives are
$$
T_y=Z_y+\Omega Z+v,\quad T_p=Z_p,\qquad
H_{yy}=Z_{yy}+2\Omega Z_y+(\Omega'+\Omega^2)Z+\Omega v+v',
$$
$$
H_{yp}=Z_{yp}+\Omega Z_p,\qquad H_{pp}=Z_{pp}.
$$
For fixed $V$ the radial tangent is affine in the six rates at the same latitude, at every finite rate amplitude. The formula includes the effect of the rotated translation velocity. No commutativity at different radii is needed. A coupled change in the Cartesian field changes the angular Gram entry and the term $\Omega Z$. Its real finite shape is recomputed.

## The finite cone and the marked material rows

Put $u=T_y/m$, $B=T_p/D$, $\sigma=|B|$, $t=B/\sigma$, $\xi=u\cdot t$ and $u_\perp=u-\xi t$. For a requested spectral tolerance $\eta$ write $l=1-\eta$ and $h=1+\eta$. On a tested ring with $l<\sigma^2<h$, the upper Schur test is $|u_\perp|^2+h\xi^2/(h-\sigma^2)\le h$. Freezing the unit direction $n$ of the current transverse component gives the convex sufficient lower test $n\cdot u\ge\sqrt{l+l\xi^2/(\sigma^2-l)}$ when $l>0$. These are the registered latitude-cone tests applied to six freely integrated body rates. A collective linear model selects supporting cuts from both complete angular grids. It also retains the actual spatial contact and curvature rows. Unsatisfied cuts are recorded. The separate Cartesian step can change $\sigma^2$.

The finite cap-circle and waist-circle chord rows use the same material indices at $0$ and $\pi$. For every chosen pair, half the absolute change of its length lower-bounds the material amplitude under both components of $O(3)$. The chord derivative uses both true endpoints at both times. The original waist is noncircular. No identification of the second endpoint with the negative of the first is made. The fitted pose reports both actual axes, their centers and the source-grid bounds of the entire initial body. The exact two-parallel-circle expression is reported as a conditional pose guide when the axes tilt. The actual material controls and all three groups of chords are used for selection under arbitrary tilt.

The true cap radius in the incoming geometry is $r=0.305$, and the convex waist has perimeter $2\pi(0.825)$. Cauchy's mean-width identity gives its diameter at least $1.65$. Consequently the sufficient large-discrepancy rectangular box for the two parallel circles, whose diameter would be $r\sqrt{598}/5$, cannot contain this entire waist. The program uses the measured whole initial diameter, and tests both cap–waist pairs as well as the cap–cap pair. The two-circle minimax formula and its sufficient box are given in [the parallel circle result](R935-the-exact-material-half-turn-discrepancy-of-two-parallel-cap-circles.md).

For a cross-part normal-sphere witness returned by the complete phase calculation, the stationary annulus uses the fixed spatial source at its phase-zero raw angle. Its material angle at phase $\beta$ is $p_0-\beta$. The cap point at the same $\beta$ is rotated around its actual newly chosen axis. The source unit normal, both positions, and the reference radius $0.1D_0$ are differentiated at that witness. All ordered pairs of the three different parts and both signs are included. The same eigenvalue, curvature, registered amplitude and actual ball tests are subsequently re-evaluated on both fitting grids and a separate grid.

## The implemented finite map

A cubic spline specifies the rates. An explicit fourth-order Runge–Kutta integration provides quaternion and translation values at a fixed table of radial nodes. At the nodes it also evaluates their two ODE derivatives, then joins them by quintic Hermite polynomials. The actual finite rotation uses the normalized quaternion of this single piecewise polynomial. Its position and both derivatives come from that normalization and polynomial, including the stored translation, at each measured radius. Common two-jets give a $C^2$ map. Vanishing rates on whole cells give the two hard neighborhoods. For every cell the code bounds the scalar products of all its quaternion Bernstein control vectors with its initial control vector using exact rational arithmetic on their stored binary values. A positive minimum ensures that the polynomial quaternion never vanishes there. The difference between the stored finite body rates and the prescribed model rates is separately measured. The ideal ODE formulas used by the cone are not substituted for the true finite Gram checks.

This run begins with the measured 49-step shape and the six rejected independent-cap trials. It retains the latter as measured data and initializes its new velocity fields at zero. The active annulus has stationary image in the displayed spatial frame. Its material labels undergo their circumferential slides. The current cap relief still gives $\delta_E\le5/4096+3\,10^{-15}$. A rationally separated pair of identifiable cap-marker distances gives qualitative noncongruence for an actual regular embedded shell satisfying the marker regularity conditions of the two-axis result. The shell-wide metric and reach conditions require further checks.
