# A computed finite hard-shape change can precede an affine physical focal correction

This is a conditional extension of the existing [finite focal remainder theorem](R940-a-convex-quadratic-remainder-enforces-both-finite-step-focal-inequalities-for-an-actual-surface-displacement.md). It does not claim that a new physical candidate has been accepted.

Fix the current actual surface F and radius r. Let H(k) denote an actual nonlinear hard-cap or closed-waist field, evaluated in the original common material coordinates, including its full true two-jet. Choose a finite new parameter k1. Define the known jet offset
$$ b=H(k_1)-H(k_0). $$
Let Vz be the true soft physical basis, affine in z. Every candidate in this inner problem is
$$ F'=F+b+Vz,\qquad r'=r+\ell(z). \tag{1} $$
All transformations to tangent coordinates must act on b and V in the same fixed way.

The finite focal theorem applies to the complete actual increment
$$ \Delta F=b+Vz, $$
not to a parameter derivative of H. In particular its linear pencil L and its quadratic-coordinate operator C give the sufficient conditions
$$
P^\pm+L^\pm(b+Vz,\ell(z))-\eta I\succeq0,\qquad
\eta\ge\|C(b+Vz,\ell(z))\|^2. \tag{2}
$$
For fixed k1 these are convex constraints in z and eta. The tangent trust condition also stays a norm of an affine vector. In the original fixed tangent frame the subtraction is eta G.

Writing c=C(b,0) and A z=C(Vz,\ell(z)), the quadratic epigraph is the explicit Lorentz constraint
$$
(\eta+\sigma,\ \eta-\sigma,\ 2\sqrt{\sigma}(Az+c))\in\mathcal L,\quad \sigma>0.
$$
Known offsets enter the right sides of every other constraint as well: the physical point-diameter cone uses F+b+Vz, and the linear support and focal matrices include L(b,0). A whole-area pressure g gives the affine objective g[b]+g[Vz]. The known term cannot be dropped when comparing candidate hard shapes.

For the current two objective grids the normalized slope constraints become
$$
dJ_j[Vz]/J_j-\beta\le-dJ_j[b]/J_j.
$$
The actual global objective must still be recomputed on the new whole physical field. Current positive quadratic majorizers may be selected from a pilot, but physical acceptance uses the true finite displacement and the original complete checks.

## Parameter paths and hard metrics

The candidate k1 remains fixed within each convex inner problem. Linear interpolation of the offset, F+a(b+Vz), generally does **not** remain on the nonlinear isometric hard-shape family. It must not silently be used as the hard-shape line search.

A reduced outer trial instead evaluates the true field H(k0+a(k1-k0)) again, combines it with the chosen actual soft increment, and recomputes its complete actual two-jet difference from F. The finite focal theorem can then be checked directly for this actual difference; a new affine correction problem can also be solved at that chosen finite parameter. The original hard metric and jet checks still apply.

No uniform bound on the parameter Hessian of H is required for this conditional procedure. What is required is a reproducible actual evaluation of H(k), including its true derivatives in space, and full physical feasibility and objective checks. For this project the already retained cap and waist evaluators provide candidate fields; their existing Darboux, closure and geometric tolerances are unchanged. A new successful finite hard-shape/global-pressure step has not yet been produced by this extension.
