# A full time-dependent immersion with an exact finite test for its common nonradial tensor

Consider the [physical signed lids with the open waist sector](./R940-a-literal-positive-width-surface-of-revolution-on-the-new-signed-ring-has-its-full-swept-metric-and-an-image-witness.md). There is no requirement below that the image of a lid remain stationary. Let $\theta$ be the **material** angle in radians, $y$ the respective radial fraction, $W=\pi/4$ and take
$$
 \psi=\pi t,\qquad u=\theta+\psi/2,\qquad x=u/W,\qquad
 F_t(y,\theta)=P(y,x)+A(y,x)\cos\psi+B(y,x)\sin\psi .
$$
For the southern chart apply its fixed vertical reflection. The formulas concern each chart separately, with all three functions of position genuinely free in the interior. Use any fixed positive radial scales $J(y),D(y)$ off the poles. Compare all tensors in the frame $(W\partial_\theta/J,\partial_y/D)$. Use full spatial domains for the statements of equivalence.

## Necessity of a small angular space

If an exact time-independent material tensor exists, its matrix in this frame has, for each $y$, angular frequencies among $0,2,4$. To see this, **hold $x$ fixed**, so that $\theta=Wx-\psi/2$ changes. Both columns $(F_x/J,F_y/D)$ in the shifted representation are affine in $(\cos\psi,\sin\psi)$, hence their Gram matrix $G$ is a trigonometric polynomial of degree at most two in $\psi$. The common tensor on each material interval of length $\pi/2$ is consequently a polynomial in $\theta$ of the indicated frequencies. Two overlapping open intervals determine the same polynomial by uniqueness. Continuing around the full circle proves the assertion with a single set of coefficients. The argument works over any nonzero open time interval, without an assumption of periodic motion outside it.

Conversely, for any tensor $g$ in this angular space, $G(y,x,\psi)-g(y,Wx-\psi/2)$ vanishes for all times if it vanishes at five distinct phases modulo $2\pi$ for every $x,y$. Indeed each entry multiplied by $e^{2i\psi}$ is a polynomial of degree at most four in $e^{i\psi}$. In testing the equations this way the physical map and the tensor must be held fixed at all five phases.

For the symmetric version take $P,A$ with the usual two vertical mirror parities and $B$ with both parities reversed. More precisely, for either axis reflection $r$ of the moving angle, with spatial reflection $R$, take $P(r u)=R P(u)$ and $A(r u)=R A(u)$, $B(r u)=-R B(u)$, suppressing the conversion between $u$ and $x$. Thus reflection converts $\psi$ to $-\psi$, while a half-turn is a symmetry at every time. An exact common metric must have the first-time mirrors, so each diagonal entry uses a constant and two cosines, and the off-diagonal entry uses only the two sines. The eight radial functions need not be the same on the two lids. Checking all $\psi$ around the full circle on the first quadrant covers the original interval on the entire surface.

## Bound for the true relative spectral error, without an assumption of exact matching

Fix a set of shifted spatial sites. At the $m$ equidistant phases on the full circle write $\rho_m$ for the maximum of $\|g-I\|_{\rm op}$ in the fixed frame and $e_m$ for the maximum absolute generalized eigenvalue of $(G-g,g)$. Require the sampled $g$ to be positive definite. Set
$$
 h=2(\pi/m)^2,\quad \rho=\rho_m/(1-h),\quad
 \Gamma=(1+\rho)/(1-\rho).
$$
If $h<1$, $\rho<1$, $h\Gamma<1$, then $g$ is positive definite for all phases at these sites and
$$
 \sup_{\psi}\|g^{-1/2}(G-g)g^{-1/2}\|_{\rm op}
 \le e_m/(1-h\Gamma).
$$
The norms in the conclusion do not require the fixed frame to be orthonormal for $g$.

For a trigonometric polynomial $p$ of degree at most two, direct substitution of the five real basis functions gives
$$
 p''(s)=p(s+\pi/2)+p(s-\pi/2)-\tfrac32 p(s)-\tfrac12 p(s+\pi).
$$
Thus $\sup|p''|\le4\sup|p|$. At an absolute peak its derivative vanishes, so passage to a nearest grid phase loses at most $h\sup|p|$. Apply this to every unit quadratic form of $g-I$ to obtain the all-phase bound $\rho$. Now let $\lambda$ be the true maximal absolute relative eigenvalue. At a site, phase and unit vector $z$ realizing this maximum choose the sign $\sigma$ for which
$$
 p(s)=\lambda\,z^\top g(s)z-\sigma z^\top (G(s)-g(s))z
$$
vanishes at the maximizer. At that site $0\le p\le2\lambda(1+\rho)$. Centering this range before applying the derivative bound gives $\sup|p''|\le4\lambda(1+\rho)$. At a closest grid point the value is at most $h\lambda(1+\rho)$ and at least $(\lambda-e_m)(1-\rho)$. Rearrangement proves the bound. It can be applied using upper enclosures of the finite data. Plain floating-point values of the finite maxima give numerical evidence only.

## Actual changes at the poles and the ring

For the [physical solve](../scripts/r940_solve_a_nonradial_material_metric_and_the_true_moving_space_lids_in_the_rotating_angular_chart.py) take the complete spatial chart as the initial term in $P$. Add three independent vector spline fields to $P,A,B$. The moving spline fields vanish in a neighborhood of the ring. The added stationary field is free up to the rim off the seat, has a triple zero there, and vanishes identically on the seat itself. All three have zero position, first and second derivatives at the pole and respect the indicated mirror parities. At the pole this is sufficient: a smooth angular field times a triple radial zero has Cartesian second derivatives tending to zero. The eight metric coefficients modify the identity in the fixed frame with the same radial vanishing conditions. For $A$ include also a quintic polar height switch after the same protected radial band, multiplied by a prescribed travel constant. This mode is identically zero near the seam and is an axial translation through order two at the pole. Hence neither the parameter period nor the pole's first spatial derivative is changed. There is a literal $C^2$ map across both the ring and the poles provided the original seam and pole data are used. The axial travel changes the actual polar distances, and the same marked long diameter of the waist still travels to the short one at time one. Thus the lower bound $.8845$ for material displacement is preserved. A separate image invariant is needed for image displacement because a changed distance between two material points alone is insufficient.

The time enclosure controls a fixed set of spatial sites. It does not enclose the unsampled space between those sites, or the physical normal tube. A converged solution would also need those checks and refinement with the same parameters, tensor and time range.

## Adding the next harmonic

The [finite-order start obstruction](./R940-a-first-moving-time-harmonic-cannot-start-to-any-finite-order-in-the-thin-mirrored-waist-of-the-real-sphere.md) motivates the additional second time harmonic in the actual physical solve. More generally replace the two moving fields by $2H$ fields, taking the same parities for all cosines as for $A$ and all sines as for $B$. Keep the prescribed axial shift only on the first cosine. The three Gram coefficients now have time degree at most $2H$ at each shifted site. The exact same overlapping-interval proof forces angular frequencies $0,2,\ldots,4H$ and the exact test uses $4H+1$ phases. The number of independent radial coefficient functions with both mirrors is $2+6H$. The relative bound above uses $h=2(H\pi/m)^2$ by the degree-$2H$ second-derivative estimate proved [here](./R940-a-full-time-estimate-for-every-direction-of-the-shape-operator-and-both-chord-orders-on-the-moving-two-lid-sphere.md). In particular at $H=2$ we use five vector fields in all and fourteen scalar target functions. The lower-order fit injects into this space by retaining all its coordinates exactly and putting the new coefficients equal to zero before the physical correction. This is a search over candidate shapes and metrics, not a fixed-metric refinement.
