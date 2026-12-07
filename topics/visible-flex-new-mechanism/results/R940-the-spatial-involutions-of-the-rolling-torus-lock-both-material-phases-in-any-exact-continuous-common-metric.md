# Two spatial symmetries fix the material phase of a continuous common metric on the rolling torus

On the doubly inserted rolling torus, the material translation in symmetry-normalized harmonic coordinates must stay zero during any exact common-metric motion that preserves the two specified spatial symmetries. This excludes the meridional translation of approximately 0.1973 used to obtain a large material chord in the existing numerical registration. The image-diameter and tubular-radius results on those same physical surfaces are independent of this obstruction. A moving physical shape can still produce actual material displacement in the zero-phase registration.

## Discreteness of the intrinsic isometry group at the initial state

The initial unwarped torus has exactly two maximal open flat circular cylinders. A connected family of intrinsic isometries starting at the identity preserves each cylinder and each of its two boundary components. On each boundary circle its induced action belongs to the circle of arclength translations. The connected component of the isometry group is compact. Its continuous image on that circle is therefore either trivial or transitive.

At the rim of an insert consider the adjoining bend and the two meridian angles $u=0$ and $u=\pi$. On the initial surface the metric is

$$
g=(\sigma+jx)^2\,dv^2+\rho^2\,du^2,\qquad
K=\frac{j\cos u}{\rho(\sigma+jx)} .
$$

Here $j$ is zero on the insert and strictly positive immediately inside the real turning ramp, $\rho>0$, $x_u=-\rho\sin u$ and $\sigma+jx>0$. At the first rim point all sufficiently close points on the nonflat side have positive curvature. At the second all sufficiently close points on that side have negative curvature. Thus an intrinsic isometry preserving the cylinder and its boundary cannot send the first point to the second. Equivalently, $u=0$ and $u=\pi$ are geodesics normal to the boundary because $\partial_u g_{vv}=0$ along them. Advance each by the same small intrinsic distance on the bend. Their curvatures have opposite signs. The circle action is consequently trivial.

An orientation-preserving isometry of this torus lifts to a conformal affine map in flat uniformizing coordinates. An element of the connected component has identity linear part. Fixing one point therefore makes it the identity on the entire torus. This argument requires no uniqueness theorem for geodesic Cauchy data of an arbitrary $C^1$ metric. Equivalently, in local isothermal coordinates a holomorphic self-isometry which fixes the full boundary arc agrees with the identity everywhere. The compact intrinsic isometry group is a closed subgroup of the group of flat conformal automorphisms. Since it has trivial identity component it is finite.

## The two actions in material coordinates

Let the closed embeddings depend continuously on time in the $C^2$ topology. If they carry one fixed metric $g$, then the material action of each continuously specified spatial isometry is a continuous path in $\mathrm{Isom}(M,g)$. This map is continuous even in the uniform topology. In fact, if $t_j\to t$ and $p_j\to p$, any limit of the images of $p_j$ under the recovered material maps must map under $F_t$ to the specified spatial image of $F_t(p)$, whose preimage is unique. Finiteness now makes each material action constant.

Choose period-one marked harmonic coordinates $h=(h_1,h_2)$ in the initial homotopy class. Fix their origins continuously at the same physical reflection section and central involution. The two actions become

$$
A(h)=(-h_1,h_2),\qquad C(h)=(h_1+1/2,-h_2)\pmod {\mathbb Z^2}.
$$

A material isometry evolving from the identity between the resulting marked flat tori is a translation $h\mapsto h+d(t)$. Conjugating both constant material actions gives $2d_1=2d_2=0$ modulo one. Continuity and $d(0)=0$ give $d(t)=0$ at every time. The claim uses both symmetries of these physical tori. A shape on which only $A$ survives has only the first phase constrained by this argument.

There is also a finite-precision necessary test on the same normalized charts. Reflection makes $Z_{0,2}(t)$ real. Under a candidate translation $d$, the distance between this real number and $e^{4\pi i d_2} Z_{0,2}(0)$ is at least $|Z_{0,2}(0)\sin(4\pi d_2)|$. The [finite-tolerance Fourier estimate](R940-a-common-metric-at-finite-tolerance-constrains-the-area-fourier-coefficients-of-a-marked-torus-under-every-isotopic-registration.md) bounds this distance for any approximate common metric, with its physical area errors and energy allowances. Numerical evaluation gives an initial coefficient of approximately 0.3323. A rigorous numerical one-ppm threshold using this coefficient requires a directed integral on the initial harmonic chart. The exact phase-locking theorem above uses curvature signs and does not depend on that numerical value.

## Physical tests and sources

The nine-state physical sleeve family and its fitted translation are recorded in [the registered metric measurements](R940-two-independent-physical-layouts-price-the-registered-metric-and-area-moments-of-the-complete-period-controlled-torus.md). The [larger physical parameter window and its global reach](R940-all-spine-radii-in-the-marked-period-search-have-a-global-reach-margin-and-the-independent-Dirichlet-fields-narrow-the-period-brackets.md) retains the two symmetries throughout. These results show why future material displacement must be measured on the symmetry-compatible map, or the actual spatial symmetry must be released while solving the density equation.
