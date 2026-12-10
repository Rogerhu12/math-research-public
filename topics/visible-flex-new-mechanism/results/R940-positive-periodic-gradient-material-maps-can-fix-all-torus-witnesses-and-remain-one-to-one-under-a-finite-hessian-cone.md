# Positive periodic gradient maps with fixed torus marks

On the unit material torus let $u$ be a periodic tensor-product quintic spline and let $Z(x)=x+\nabla u(x)$ on its plane cover. If $I+D^2u\succeq cI$, $c>0$, then
$$
 (Z(x)-Z(y))\cdot(x-y)\ge c|x-y|^2 .
$$
The lift is proper because its displacement is periodic and bounded. Its positive derivative and the last inequality give an onto diffeomorphism of the plane. Its period increments are the identity, hence it descends to a degree-one diffeomorphism of the torus. The homotopy $x+s\nabla u(x)$ is regular for every $0\le s\le1$. The smallest singular value has this global lower bound regardless of the size of the largest positive stretch.

Every component of $I+D^2u$ has a tensor Bernstein representation of common degree $(5,5)$ on each material cell. Positive weights sum to one. Requiring every coefficient matrix to exceed $I/16$ proves the same inequality on the whole torus. A convex interpolation of the spline controls in time preserves every one of these inequalities. A zero gradient at a marked point is linear in the spline controls. A rational nullspace imposes this condition simultaneously for the exact labels $(i/25,j/29)$ and their binary64 representatives. These points are fixed at every time, including between knots. Both marked displacements and the unmarked physical images therefore have their original values. The re-registration leaves the marked period matrix unchanged.

The implementation uses the cardinal quintic power coefficients followed by degree elevation to form the Bernstein matrices. For any fixed dyadic bank, each rational nullspace coefficient is rounded on denominator $2^{42}$ and the possible error is propagated using the sum of the absolute integer bank coefficients. Each Hessian entry is enclosed by an integer numerator interval with a common positive denominator. After subtracting $I/16$, positive diagonal lower bounds and a positive lower bound on their product minus the squared off-diagonal absolute bound certify both eigenvalues. The metric comparison uses the actual two tangents of $F_t\circ Z_t$, and the initial map is the identity.

The endpoint and time-dependent spline coefficients remain to be chosen by a physical full-metric solve. The finite cone supplies the global material-map guarantee for each accepted bank. It does not certify the physical curvature of a separately changed world or its tensor error over unsampled times.
