# A certified saddle at each horizontal axis of a fixed three-position comparison

**Proved locally on the real position.** Start with the physical middle $Y$ from [the three-position calculation](../notes/R940-even-and-odd-physical-corrections-at-the-two-swapped-macroscopic-positions.md#the-initial-exchanged-and-middle-positions-under-paired-physical-updates), row 4 of archive 16823841878. This is a fixed position field and does not depend on an evaluation grid. A $C^2$ change supported on four squares makes the Gauss curvature at all four horizontal axis tips exactly $-.04$. It keeps the position and first derivatives there. On the entire changed region both principal curvatures have magnitude strictly less than $1/.29866$. The position change has norm less than $5.3\cdot10^{-22}$. This specifies a new fixed comparison as the induced form of the changed middle. The proof does not presume that the original three-pose sample bounds hold globally.

[Source](https://github.com/Rogerhu12/math-research-public/blob/cca4ea8f5c4e5e40fff7238011614c9de3a3398e/topics/visible-flex-new-mechanism/scripts/r940_the_centered_radial_expansion_at_the_two_saddle_corrections_of_the_frozen_metric.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/cca4ea8f5c4e5e40fff7238011614c9de3a3398e/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49424181498](https://github.com/Rogerhu12/math-research-public/actions/runs/49424181498), job 152132090592, archive 16825686059 SHA-256 6cd95b79816ee627085b8d5e62d577173f4766009addb3ff0fd5708a31ac04ef. The script's two calls labeled **middle** give the frozen field. Both calls labeled **anchor** start on this same middle, testing a different curvature choice. They do not read the first position as the base of the change.

## Coordinates and actual jets

On each of the first radial spans in the two extreme angular cells use the unit interval parameters starting at the tip, inward in the respective quadrant. Divide the derivatives by their true positive speeds in $Y$ at the corner. Equivalently the coordinates $u,z$ are the interval parameters times those speeds. In the two cells the speeds are enclosed by
$$
  .00212915069188499\pm10^{-17},\qquad
  .00639228760544861\pm10^{-17}.
$$
Extend the coordinates by signs across the mirrors. The tangent frame at zero is orthonormal. With $n$ the positive horizontal axis direction at the respective positive tip, the two original signed normal curvatures are
$$
    n\cdot Y_{uu}=2.733395049186873\pm10^{-14},\qquad
    n\cdot Y_{zz}=.126328510451964\pm10^{-14}.
$$
Both intercepts lie in $.875970472490804\pm10^{-14}$. The mixed derivative vanishes, and the pure second derivatives lie along $n$, by the two separate mirror symmetries.

These are readings of the original fields. The evaluator takes angular cells $j=0,239$, radial cell zero, and the final endpoint of the last of the 71 degree-four pieces. Its base uses the pinned 285 controls. The eleven compact additions do not affect either cell. To this add the literal 120-span middle correction of the cited archive. The three extra pole functions vanish here. The angular basis uses coordinate $(2j+1+x)/480$ on the unit quadrant, with $x$ increasing from $-1$ in the first cell and decreasing from $1$ in the last. The angular Taylor remainder is included by the original directed panel reader. Radial differentiation uses the Bernstein forward differences. After each differentiation the implementation evaluates by the identity
$$
   \sum_{i=0}^n b_i B_i^n(t)=\sum_{i=0}^n {n\choose i}\Delta^i b_0\,t^i .
$$
This centers the interval expansion at the true tip. The factor converting back to physical space is applied once.

## A compact height with prescribed pure curvatures

Set $w=10^{-7}$, $d=(w/(2\cdot10^8),w/2,w)$, $\chi(x)=(1-(x/w)^2)_+^3$. Let $f$ be the even double primitive with $f(0)=f'(0)=0$ of
$$
 f''(x)=\sum_i a_i(1-(x/d_i)^2)_+^3,\qquad
 a_i=\prod_{j\ne i}\frac{d_j}{d_j-d_i}.
$$
Quadratic interpolation at zero gives $\sum a_i=1$ and $\sum a_id_i=\sum a_id_i^2=0$. The latter two equalities kill the total integral and first moment on the positive half-line. Thus $f,f',f''$ vanish at and outside the ends of the support. Write
$$
 k=-.12,\quad l=-.04/k,\quad
 c_u=l-n\cdot Y_{uu}(0),\quad c_z=k-n\cdot Y_{zz}(0).
$$
Add to $Y$ the vector
$$
        n \big[c_u f(u)\chi(z)+c_z f(z)\chi(u)\big].             \tag{1}
$$
The result is $C^{2,1}$, has the old one-jet at the tip and has the stated Gauss curvature by $f''(0)=1$. The opposite tips are obtained by spatial and material reflection. The new field is still invariant under the exchange operation. Keeping this position fixed defines a literal comparison $H$.

The second test uses $k=-3.27$ at the positive and negative $x$ tips, leaving $k=-.12$ on the other axis. Its position change is below $1.224\cdot10^{-21}$. Both this field and its exchanged version have the same Gauss curvature and tangent Gram as the new comparison at all four feet. Each satisfies both strict principal curvature bounds in the changes, and the first fundamental forms of the test field and its exchange there lie within $10^{-6}$ of $H$ in relative operator norm. Outside the changes these test fields equal the middle. They do not supply a large displacement.

## Check on the entire squares

Put $A=\sum_i |a_i|d_i/w$, $T=|c_u|+|c_z|$. Then $|f'|\le Aw$ and $|f|\le Aw^2$. The height is at most $TAw^2$. Every first derivative of the correction is bounded by $6TAw$ using $|\chi'|\le6/w$. In the second derivatives keep the pure terms $c_i f''\chi$ separately, enclosing the factor in $[a_2,a_1+a_3]$ with the coefficients in increasing order of scale. Everything else has absolute value at most $30TA$, by $|\chi''|\le30/w^2$ and the first derivative bounds. The code also allows a linear tangential correction $(d_1u+d_2z)\chi(u)\chi(z)$ with component magnitudes of $d_i$ at most $d$. This adds at most $2dw,13d,84d/w$ to the component bounds of orders zero, one and two. Here $d_i$ in the tangential term are zero because both trial maps start from $Y$ itself. The extra allowances enclose the corresponding interval subtractions.

Evaluate the unmodified jets on the whole positive square, add the above intervals and form the first and second matrices $G,B$ with a unit normal from the normalized cross product. The positive determinant tests use two strictly positive diagonal lower endpoints whose product exceeds the absolute product bound for the off-diagonal entries. For all four cases the $G\pm.29866 B$ checks and both signs comparing the two trial Grams at tolerance $10^{-6}$ pass. By symmetry they cover all four signed squares. This includes arbitrarily close approaches to the axis.

The [mirror saddle lemma](./R940-retaining-all-axis-two-jets-and-a-realized-reference-on-exact-saddle-disks.md) applies to these local fields. On an inner square before the first cutoff scale the new middle is piecewise analytic with Lipschitz one-sided radial derivative of $K_H\det H$ across the angular mirror. Indeed the first angular panel is smooth from inside, and the angular two-jets match for every radial parameter. They therefore still match after radial differentiation there. The actual middle can be kept unchanged while imposing $H$ on open disks for other matched trial poses without disturbing the individual axis jets.
