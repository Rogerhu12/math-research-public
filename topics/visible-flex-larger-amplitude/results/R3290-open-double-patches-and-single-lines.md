# R3290. Uniform descent allowing open double patches on the same fixed spheres

Here is a second criterion on the very same initial spheres as R3274. The double set $K$ may now contain open patches. Retain compactness, strict geometric margins and the orthogonality of the two marks over $K$ as in R3274. For each nonempty limiting marked set use these conditions.

1. For each sign, over its entire closed projection there is just one unoriented line per point. Its modulus in world space is $o(\sqrt h)$ for material distances at most $h$. The modulus need not be common to different limits.
2. Use the reflection hypotheses and strict chamber support on $K$ of R3190, allowing also the single chamber with no reflections.

Then the uniform relative descent conclusion of R3242 holds. R3258 supplies the supporting points for symmetric limits in its neighborhood. For example take uniformly precompact normalized errors in the $C^0$ topology with every limiting tensor locally Hölder of some exponent above $1/2$, and with **no isotropic contact at either extreme**. These imply the mark conditions, by the simple eigenvalue gap near each extremal projection and $C^2$ regularity of the limit map. One can also check the lines on the limiting marks alone. R3274 remains available independently when $K$ has empty interior, including in the presence of repeated contacts elsewhere.

## A local mass bound

Assume a nonzero equilibrium on a limiting set, as in R3262, and average over reflections as in R3190. Use the unit world direction convention of R3262. Let $m,n$ be the two projected masses and $\mu=m+n$. For every sufficiently small material ball,
$$
 \mu(B_h(p))\le C h .
$$
Indeed use the last height projection estimate of R3274. At a double point choose $a,b$ separating both signed products there. At a single point use $b=\pm a$ with $a$ not perpendicular to its line. Both constructions persist on a neighborhood, so the height pushforward of the mass restricted to a smaller neighborhood has bounded density. The height range on a ball has length at most $C'h$. Use a finite cover of the support.

## The two masses have vanishing mixed product

Write $\mu_h=C h^{-2}\mu(B_h(\cdot))$ as in R2962. Now $\|\mu_h\|_\infty=O(1/h)$ and $\int\mu_h=O(1)$. Smooth the closed stress form on the round parameter sphere as in R2962, using the symmetric kernel of R3190. The integrated chamber identity of R3190 still has right side $o(1)$, since $h^2\int\mu_h^2=O(h)$.

At an evaluation point in a chamber the like-sign contributions have absolute value at most
$$
 C(\omega(2h)+h)^2\mu_h^2,
$$
where $\omega$ is the maximum of the two moduli of the unoriented unit directions. In the product formula of R2962 the world cross product is bounded by $C\omega(2h)$ after choosing compatible signs. The transported material determinant is bounded by $C(\omega(2h)+h)$ by the $C^1$ left inverse of the immersion differential and the near-identity rotations. Orientations do not affect the product. Thus the integral of the like-sign terms is $o(1)$ by condition 1 and the improved mass bound.

Mixed pairs enter with the opposite sign, with coefficient bounded away from zero in absolute value by chamber support, compactness and orthogonality. As in R3190 the relevant chamber is that of the evaluation point, even if one or both nearby marks lie outside it. Consequently on each compact coordinate patch
$$
 \int (m*\rho_h)(n*\rho_h)\longrightarrow 0 \tag{1}
$$
for nonnegative smooth kernels of mass one supported in a sufficiently small constant times $h$ with height $O(h^{-2})$. The round averaging kernels dominate these by R2962. The conclusion survives any $C^1$ change of coordinates with nonsingular differential and multiplication of the masses by bounded nonnegative factors.

## Localizing the force even when the double set has interior

Let $D$ denote the common divergence, $S$ its support. Near a double point with both normal curvatures nonzero the normal equation forces both masses to vanish or to be comparable, as in R3262. The second possibility with nonzero mass contradicts (1) by Cauchy–Schwarz on a smaller box. Thus neither mass charges such points. The rest of the normal-equation argument of R3262 now places $S$ inside the set where both normal curvatures vanish, and the two stresses are supported on their own asymptotic lines near $S$.

Apply R3270 and the coordinates of R3266 at a negative-curvature point of $S$ inside an analytic chart. Denote the two speed-weighted measures by $M,N$. The equations there read
$$
 \partial_s M=-(U_r\cdot V)N|_S,\qquad
 \partial_r N=-(V_s\cdot U)M|_S .
$$
If the second right side is nonzero, orient and shrink the box so $\partial_r N\ge c M|_S$ with $c>0$ and $M|_S$ nonzero. Convolve in a smaller rectangle retaining some of this mass. With $A=(M|_S)*\rho_h$ and $B=N*\rho_h$,
$$
 \iint A B\ge \frac c2\int\left(\int A(s,r)\,dr\right)^2 ds .
$$
Indeed integrate the lower derivative bound upward using the nonnegative bottom value of $B$. The right side has positive lower limit by Cauchy–Schwarz. This contradicts (1), and exchanging the fields excludes the other source. This replaces the open-strip argument of R3266 entirely. The last constant-on-gaps argument there applies unchanged and contradicts nonzero common divergence on this box.

The zero-curvature arcs and seams now follow from R3274. Its arc argument needs the absence of mass on double points where both curvatures are nonzero, already established by (1), and simplicity near $S$. The finite exceptional vertices are excluded there as well. This contradicts equilibrium since testing each sign with the immersion gives positive mass. The finite-list argument of R3242 completes the proof. As with R3274 the result supplies neither a numerical starting threshold nor preservation of the assumptions by successive steps.
