# Two exact frame equations for the current meridian gauge

In the [two physical lids](./R940-a-literal-positive-width-surface-of-revolution-on-the-new-signed-ring-has-its-full-swept-metric-and-an-image-witness.md) write $x$ for angle in units of $\pi/4$ and $y$ for meridian fraction. Let the target metric be $J(y)^2 dx^2+D(y)^2dy^2$, positive away from the pole. A regular position gives
$$
 e=|X_x|,\quad T=X_x/e,\quad b=T\cdot X_y,\quad
 v=|X_y-bT|,\qquad V=(X_y-bT)/v,\qquad N=T\times V .
$$
Define
$$
 A=-V\cdot X_{xx}/e,\qquad B=-V\cdot X_{xy}/e .
$$
Assume first that the set where $J'\ne0$ is dense. On a full chart away from the pole the three equations $v=D$, $B=0$, $A=J'/D$ and entrance values $e(0,x)=J(0), b(0,x)=0$ imply the exact target metric, and the converse holds. This gives a formulation with one length condition, one geodesic transport equation and one angular equation.

Indeed $T_x\cdot V=-A$, $T_y\cdot V=-B$. Equating the two tangential parts in $\partial_y(eT)=\partial_x(bT+vV)$ yields
$$
 e_y=b_x+Av,\qquad -e B=v_x-Ab.
$$
Under $v=D$, $B=0$ these give $A b=0$. Where $J'\ne0$, this implies $b=0$ and $e_y=J'$. If the set where $J'\ne0$ is dense, continuity finishes the argument. If $J'=0$ on a whole interval, the second equality need not determine $b$. Thus for the preceding implication we require $J'\ne0$ on a dense set, or impose $b=0$ additionally on the interiors of the constant-$J$ intervals. The converse follows by direct substitution. For example when $J,D$ are constant, planar positions $(Jx+f(y),Dy)$ show the need for the qualification.

The [numerical formulation](../scripts/r940_impose_meridian_parallel_transport_and_angular_rotation_of_the_darboux_frame_on_the_lid_with_an_open_swept_sector.py) keeps the full Gram equations, so it need not divide by $A$. For $H=X_{xx}$ or $X_{xy}$ and $c=-V\cdot H/e$, the coefficient vectors of the differential in $X_x,X_y,H$ respectively are
$$
 \frac{T\cdot H}{e^2}V+\frac{b(N\cdot H)}{ve^2}N-\frac ce T,
 \qquad -\frac{N\cdot H}{ve}N,\qquad -V/e .
$$
They follow by differentiating the orthonormalization, since
$$
 dV=-T(V\cdot dX_x)/e+N(N\cdot(dX_y-(b/e)dX_x))/v .
$$
For the angular residual also subtract $dJ'/D-(J'/D^2)dD$. In particular the angular switch used for the actual position cannot be copied onto the target. The latter uses the radial switch only, whose derivative must enter $dJ'$. This is an exact equivalence for the stated gauges. Relative $C^0$ Gram tolerance alone does not control these connection errors.
