# Closed space tangents and short marked paths on a sphere with a fixed rotational metric

The initial body in this computation is the actual H39 terminal annulus. Its history contains ten original spatial changes, one positive angular registration and twenty-six subsequent spatial changes. The independent H38 branch has distinct controls. The rotation metric used on the annulus here is the existing descriptor with SHA-256 `f2ee9b72cff68b4abdc81d1d14c60533897102b656416689d239a4ed55a194a1`. Write it as $g=m(y)^2dy^2+D(y)^2(dp+c(y)dy)^2$. In H39 a purely angular change could redistribute the speed of a physical latitude. The actual terminal length reading still gave $(L/(2\pi D))^2-1=-0.80295$ at one material latitude, to the displayed precision.

## An integrated spatial field on each latitude

Let $V(y,p)$ be a periodic vector field in a fixed Cartesian frame. At one latitude choose a geometric median $\lambda$ of its values with respect to uniform $dp$. If $V$ avoids $\lambda$ on the full circle, the equation of stationarity is
$$
 \int_0^{2\pi}T\,dp=0,\qquad T=(V-\lambda)/|V-\lambda|.
$$
This follows by differentiating the convex integral of distances with respect to the three components of $\lambda$. In the finite rule use the sum over its actual nodes. The Hessian is the integral of $(I-TT^t)/|V-\lambda|$, positive definite when the measured directions do not all lie on one line. For a smooth family away from coincidences that positive definite Hessian also gives local smooth dependence on $y$. Prescribe any smooth center $C(y)$ and integrate $D(y)T$ around the circle, choosing the position with average $C(y)$. This single spatial curve closes and has $|X_p|^2=D(y)^2$. Its radial derivative, mixed derivative and radial square all follow by differentiating the same space field. Varying $C(y)$ changes its radial and mixed metric entries. Neither entry follows from the prescribed angular speed alone.

The public construction filters the actual registered tangent of the terminal physical circle, changes its three Cartesian components together, and optionally adds a periodic vertical component before solving the median equation. It subtracts the residual zero Fourier coefficient before taking the positive-mode primitive. Failed or nonregular finite medians are exposed in the row records. The nonconstant Fourier coefficients of the difference from the parent circle define a shared cubic spline in $y$. Multiplication by a twice-flat window leaves the entire two open ports and their position, first, and second derivatives intact. Evaluation of that one polynomial/Fourier function supplies all six derivatives, including the mixed one. At an intermediate shape the actual angular speed has a quadrature error, a finite Fourier error, a radial interpolation error, and the effect of mixing with the original field. All three metric entries and the two numerical whole-circle length rules are evaluated on the resulting shape.

## Upper paths from actual chords and lower radial distances

Define $s$ to be the meridional distance from the moving pole on the filled rotational material sphere. On the inner flat disk it is the radius. Across the bridge its derivative is $m$, and across the fixed side it increases by the side's full meridional arclength. On the bottom flat disk it increases by the inward change in radius. Restoring the four vertical graph marks only increases lengths over that disk. In particular $|s(P)-s(Q)|\le d_g(P,Q)$ on the actual full surface. The assertion holds on curves entering either cap or crossing a seam, by integrating the elementary contraction bound on each patch, or by the Lipschitz bound for the continuous glued scalar. If $(1-\eta)g\preceq h_\beta$, then $\sqrt{1-\eta}|s(P)-s(Q)|\le d_{h_\beta}(P,Q)$.

Suppose the phase surface is embedded and its reach is at least $\tau$. For any ordered chain of actual material points at that phase with consecutive chord lengths $c_i<2\tau$, the metric distortion lemma for sets of positive reach gives
$$
 \sqrt{1-\eta}\,|s(P)-s(Q)|
 \le \sum_i 2\tau\arcsin(c_i/(2\tau)).
$$
The assertion applies to every chain. Selecting a shortest weighted path in a finite chord graph gives the strongest upper estimate among its chains. The right side decreases as $\tau$ increases, so it remains necessary using a sampled initial diameter times $0.1$ as a lower bound for the required reach. Each edge is separately tested for its length. Graph connectivity is not required.

For a retained path and active diameter pair, put $z_i=c_i/(2\tau)$. Its upper length has differential
$$
 \sum_i \frac{\delta c_i}{\sqrt{1-z_i^2}}
 +2\sum_i\left(\arcsin z_i-\frac{z_i}{\sqrt{1-z_i^2}}\right)\delta\tau .
$$
Here both ends of each chord vary with the actual Cartesian field, and $\delta\tau$ comes from the phase-zero diameter pair. A different phase, diameter extremizer, shortest path or reachable component can intervene in a finite trial. The implementation consequently rebuilds the physical arrays and the path graph for each proposed specimen. It records endpoint labels, intermediate labels, all chords and both path lengths. The definite integrals of $m$ in this experiment use nested numerical quadrature. Their finite comparison is a model row. A strict continuous exclusion for a particular body would require directed enclosures and the true physical hypotheses.

The two work grids use these path rows together with the true Cartesian shape columns, the full fixed metric, the two-sided normal balls, principal curvatures, two-time material chord tests and the two-handed registered material observations. A separate finer grid rereads the retained body and its complete port traces. The general chord theorem used above is Lemma 3 of Section 2 of J.-D. Boissonnat, A. Lieutier and M. Wintraecken, [The reach, metric distortion, geodesic convexity and the variation of tangent spaces](https://doi.org/10.1007/s41468-019-00029-8).
