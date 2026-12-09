# A boundary curvature invariant forces nonharmonic physical data at the chiral seat

**Theorem (proved).** Let $u$ be arclength of a unit-clock planar waist $\Gamma$ of period $2\pi$. Write $N$ for its planar outward normal and $\Gamma''=-\kappa N$. Suppose the inside of a cap, with inward coordinate $y\ge0$, has
$$
 F_h=\Gamma+y^4 A(u)+O(y^8),\qquad F_z=z_0+a y+O(y^4),
 \qquad a>0 .
$$
Here the expansions can be differentiated up to twice with the corresponding power bounds, also after up to two angular derivatives as used below. Assume $\Gamma$ is regular and the cap is immersed up to the waist. Let $\delta$ be intrinsic surface distance to the waist. Then on each angular subarc
$$
 \lim_{y\downarrow0}\frac{K_F(y,u)}{\delta(F(y,u),\Gamma)^2}
       = -\frac{12\kappa(u)\,N(u)\cdot A(u)}{a^4}.
$$
Any exact isometric circle action extending waist translation and preserving this side makes that boundary function constant. Arbitrary changes of interior coordinates preserve the obstruction.

**Proof.** Vertical height difference bounds $\delta$ below; the length of the constant-$u$ meridian bounds it above. These are both $ay+O(y^4)$ uniformly. The unit normal tends to $(N,0)$. Its vertical component is $O(y^3)$ because it is perpendicular to $F_y=a e_z+O(y^3)$. The determinant of the Gram matrix tends to $a^2$. In the second form, $\mathrm{II}_{uu}\to-\kappa$, $\mathrm{II}_{yu}=O(y^3)$ and $\mathrm{II}_{yy}=12 y^2 N\cdot A+o(y^2)$. The Gauss equation gives the formula. Distance, Gaussian curvature, and the closed waist are intrinsic. The expansion holds uniformly in a neighborhood of every point, so the boundary limit is independent of how a point approaches on the cap side. Applying any isometry in the specified circle action to that limit establishes its constancy. This argument also applies to an isometry between smooth intrinsic coordinates and a $C^2$ physical realization, for which Gauss curvature is the intrinsic curvature measure density.

## Full obstruction on the computed family

In the [actual world source](../scripts/r940_solve_the_complete_chiral_terminal_waist_cap_in_cartesian_space_with_free_polar_paths.py), take $y=\cos t$, $s=1-y^4$, $r=\sqrt s$. The undeformed horizontal position before its rotation is $r[(1-s^3)e(u)+s^3\Gamma(u)]$ with $e=(\cos u,\sin u)$. The rotation angle is $O(y^8)$. Each added Cartesian basis field has horizontal factor $(1-s)r^j$ times a spline polynomial near $s=1$. Its leading coefficient is a finite integer-frequency trigonometric polynomial. Thus
$$
 A=3e-\tfrac72\Gamma+P,\qquad a=2m(1)>0 ,
$$
for any values of all the physical coefficients and any finite integer angular band. The vertical terms have the required remainder order. These are statements about the mathematical position and its derivatives, independent of the solver tolerance.

On the weak arc, $\Gamma=C+4N$ and the argument of $N$ increases with slope $1/4$. Constancy of the boundary invariant forces $N\cdot(3e+P-\tfrac72 C)$ constant on an open interval. For the complex planar polynomial $V=3e+P-\tfrac72 C$, its projection equals the real part of $e^{-i(u/4+\phi)}V$. Its possible frequencies form $\mathbb Z-1/4$ and $\mathbb Z+1/4$, disjoint and excluding zero. Linear independence of finitely many distinct exponential functions on an interval forces the constant and all coefficients of $V$ to vanish. But $3e+P$ in the actual half-turn-equivariant cap has only odd modes. It cannot equal $\tfrac72 C$: the waist is centrally symmetric, hence $|\Gamma(u)|\le\pi/2$ by the half-perimeter chord bound, whereas $C=0$ on a radius-4 arc would give $|\Gamma(u)|=4$. Even if the half-turn constraint on $P$ is dropped, the opposite unmodified weak arc has center $-C$, forcing two inconsistent constants for the same polynomial.

Consequently every fixed finite member, including positions 147 and 159 and their interior registrations, fails exact global rotational symmetry of the induced metric. The conclusion concerns this particular boundary expansion. It allows $C^2$ limits of an angularly refined sequence with different higher jets, so it neither gives a ppm lower bound nor excludes every possible limiting cap. It covers both signs of the candidate Gaussian curvature and uses no elliptic uniqueness theorem on a parabolic curve.

## Changing the physical input

For any $c>0$ replace the physical leading coefficient on the whole waist by $cN/\kappa$. Locally a position correction with a smooth cutoff equal to one at the waist is $y^4[cN/\kappa -A]$. The new invariant is the constant $-12c/a^4$ and the waist position and both first and second jets remain unchanged. For this waist the positive $\kappa$ and its first two derivatives are continuous, so this is a genuine $C^2$ physical correction. The choice only matches the leading curvature. A whole negative-curvature Cauchy collar or a full cap construction must still establish the higher metric conditions and the tube. The [mass-coordinate proof of negative Cauchy development](R940-a-circular-arc-on-a-flat-waist-forces-the-actual-negative-curvature-development-even-for-a-C2-embedding.md) gives the actual circular subdevelopment on a sufficiently narrow interval.
