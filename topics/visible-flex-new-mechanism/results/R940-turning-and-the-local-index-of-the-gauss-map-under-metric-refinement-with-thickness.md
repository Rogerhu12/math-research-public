# Turning and the local index of the Gauss map under metric refinement with thickness

**Proved.** Use the setting of [persistence on a positive patch](./R940-an-exact-two-chord-test-on-mirror-curves-at-one-fixed-induced-metric.md#persistence-on-a-positive-patch-under-uniform-metric-refinement). The prescribed reference induces $H$, has continuous Gaussian curvature $K$, and is $C^{2,1}$ locally on the patches used here. The embeddings under consideration have reach at least $R$ and converge in the relative quadratic-form test to $H$, uniformly in space and the entire time interval. Use the same material and world mirror throughout. Each family is continuous in position in time. On the mirror take arclength for $H$, oriented once and for all, and fix an orientation of its image plane.

Take any sequence of times and any uniform position limit $Y$ after translations. Locally it is a $C^{1,1}$ isometry. Write $N$ for a continuous unit normal and $k$ for the signed turning rate of the limiting unit-speed mirror curve. Then

* Almost everywhere on the mirror,
  $$
                 R|K|\ \le\ |k|\ \le\ 1/R.                           \tag{1}
  $$
* In the open set $K\ne0$ the Gauss map has locally discrete branching. At each point $p$ of that set its absolute local index satisfies
  $$
                 1\le i(p,N)\le \frac{1}{R^2|K(p)|}.                 \tag{2}
  $$
  The sign of $k$ is constant a.e. on each connected mirror interval in that open set avoiding the branch points. Consequently a change of sign inside a negative patch can occur only where $R^2|K|\le1/2$.
* On a connected mirror interval with $K>0$ or $K<-1/(2R^2)$ one obtains the same signed bounds as for exact $C^2$ motions, provided the sign is anchored. For example, require at some time of each approximating family convergence on that interval to the prescribed reference curve, with the given orientation. If its signed curvature is negative, the bounds are $-1/R\le k\le-R|K|$. For positive curvature they are $R|K|\le k\le1/R$.
* Suppose two perpendicular plane reflections are realized, with two transverse material mirrors crossing at $p$. If $K(p)<-1/(3R^2)$, some fixed neighborhood of $p$ is free of branches for **all** the position limits. Thus the anchored sign conclusion holds on both mirror arcs in a sufficiently small fixed neighborhood. This last assertion supplies no numerical width.

The signs refer to limits. No nonzero error tolerance is asserted to preserve the pointwise shape operator.

## Gauss map and index

The [short-chord and midpoint argument](./R940-an-exact-two-chord-test-on-mirror-curves-at-one-fixed-induced-metric.md#persistence-on-a-positive-patch-under-uniform-metric-refinement) gives local $C^{1,1}$ bounds independent of the sequence, $dY^TdY=H$, and the Gauss product equal to $K$ a.e. We also need the two principal curvature bounds a.e. One can pass the two-sided tangent ball inequality to the limit at each point. A converging subsequence of unit normals there has limit perpendicular to $dY$ by that inequality tested against all other points tending to the given point. The sign is irrelevant. At a point of second differentiability, take a second difference along any direction in the resulting inequality to obtain $|\mathrm{II}(v,v)|\le H(v,v)/R$.

Hence, in orthonormal frames, the two singular values $s_1\ge s_2$ of $dN$ obey
$$
          s_1\le1/R,\qquad s_1s_2=|K|,\qquad s_2\ge R|K|
$$
a.e. On a small disk with $|K|$ bounded below by a positive constant, use coordinates in domain and target orthonormal at the respective centers. Choose target orientation to make the Jacobian positive. In these plane coordinates $f=N$ is Lipschitz, has Jacobian bounded below a.e. by a positive constant and bounded distortion. Thus it is a mapping of bounded length distortion. The inner distortion in two dimensions is the essential supremum of the larger to smaller singular value ratio in the coordinates.

Use the following results in their plane case.

* [Ville Tengvall, *A self-contained proof to Martio's conjecture in the class of BLD-maps* (2022), (1.3) and Theorem 1.2](https://arxiv.org/pdf/2208.07072#page=3) gives the analytic criterion above and the index bound of [Aapo Kauranen, Rami Luisto and Ville Tengvall, *On BLD-mappings with small distortion* (2021), Theorem 2](https://arxiv.org/pdf/1909.08860#page=3). Such maps are open and discrete, and their local index is at most their inner distortion.
* [Rami Luisto and Pekka Pankka, *Stoïlow's theorem revisited* (2020), Theorems 1.2 and 1.3](https://arxiv.org/pdf/1701.05726#page=2) gives discreteness of the branch set and the local power model. In particular, index one implies a local homeomorphism.

Shrink the disk at $p$. The two coordinate distortions tend to one and $K$ is continuous, so the upper bound on the inner distortion tends from above to at most $1/(R^2|K(p)|)$. This proves (2).

## The trace on a curve

For clarity, the singular value inequalities were derived off a set of area zero and cannot simply be restricted to the mirror. Away from the discrete branches take a disk of injectivity. If $f$ in the plane charts has least singular value at least $m>0$ a.e. there, then its inverse on a smaller convex target disk is $1/m$-Lipschitz. Here is a direct verification. Put $C=\operatorname{cof}Df$ with rows indexed by target components. Its rows have zero divergence in distributions by the two-dimensional cofactor identity. For a smooth test $\phi$ supported in the smaller target disk the area formula gives
$$
 \int (f^{-1})_j(y)\partial_i\phi(y)\,dy
 =\int x_j C_{i\cdot}(x)\cdot\nabla(\phi\circ f)(x)\,dx
 =-\int C_{ij}(x)\phi(f(x))\,dx .
$$
The last step follows by approximating the compactly supported Lipschitz test in $W^{1,1}$. Changing variables back gives the a.e. inverse matrix as the weak derivative of the inverse. Its operator norm is bounded by $1/m$. Mollification on smaller disks gives the stated Lipschitz bound.

At any point of differentiability of the normal along the mirror away from branching, shrink these charts to orthonormal ones as before. The upper derivative bound for the normal follows by mollifying the forward map, and the lower by the inverse bound. The normal lies in the mirror plane and is a fixed choice of right-angle rotation of its unit tangent. This gives (1) there. The exceptional branch points on the open set $K\ne0$ are countable. At $K=0$ use the original short-chord upper bound. A locally injective continuous map from an interval into the unit circle in the mirror plane has a strictly monotone argument lift locally, with one choice of monotonicity on a connected interval. This proves the sign conclusion off branches.

For $K>0$ the local convexity argument from the cited persistence result already gives a fixed sign on each limiting interval. For $K<-1/(2R^2)$ use (2). Choose a strictly interior ordered triple of total arclength less than $\pi R$. On the short arc strict monotonicity and the turn bound give a nonzero determinant of consecutive chords of the same sign as $k$, by integrating the sines of pairwise angle differences. If that sign failed at another limiting time, continuity in time would give a sequence of intermediate times with determinant zero. Compactness gives a position limit there, contradicting the same argument. This transfers the anchored sign without a uniform time modulus.

## A transverse crossing

The product of the two reflections acts as a half turn on both tangent planes, in the source and at the normal on the target sphere. Indeed the reflection lines are distinct and the normal belongs to both image planes. In a tangent projection chart for $Y$ at the crossing and a tangent chart for the unit sphere, the normal map centered at its value is odd. A sufficiently small centered circle avoids zero in its image by discreteness. The winding of that image is odd, since opposite points have opposite images. Hence the local index at the crossing is odd. Under the last displayed threshold in the statement it is strictly less than three and must be one.

To prove the uniform neighborhood assertion, assume branch points tend to $p$ in a sequence of limiting surfaces. Normalize by translation. Their locally uniform $C^{1,1}$ bounds give a subsequence converging in $C^1$ to another limiting isometry. It can also be obtained by a diagonal choice of the original time slices converging in position. Choose consistent normal signs. Use a fixed small oriented disk about $p$ of injectivity of the limiting normal, with $K$ nonzero throughout its closure. The images of its boundary stay away from a small closed target disk about the limiting center normal. On this target disk the limiting degree has absolute value one. The same holds for the sequence by uniform convergence, and the nearby alleged branch values belong to that target disk. Every preimage has the same local orientation and a branch contributes absolute index at least two. This contradicts degree one.

## The entire physical middle has strictly positive signed waist curvature

**Proved by interval arithmetic.** In both [complete motions](./R940-a-physical-change-of-the-middle-turn-with-a-full-bridge-under-0-128-ppm.md#an-explicit-clock-width-for-both-full-motions), the actual fixed comparison is the repaired middle. In the positive quadrant of its waist, use angle $\phi$ increasing from the positive first axis to the positive second. The repair vanishes on a neighborhood of that whole circle. The signed turning rate $k_*$ and Gaussian curvature $K_*$ on the mirror of that fixed surface satisfy
$$
               k_*>.013644284,\qquad |K_*|<.62007344 .
$$
Thus the whole middle waist bounds a strictly convex disk. It cannot have an interval of negative signed turning of the kind tested in the [directional search](../notes/R940-the-actual-142-link-position-solves-on-the-fixed-repaired-middle.md#directional-waist-test-on-this-reference).

For each motion and on the first 71 links at least 179 of the 240 closed angular panels have strictly positive $k_t$ throughout. At least 138 panels pass the stronger condition
$$
                           k_t>.299\,|K_*|
$$
at the same material label throughout these links. The exchange symmetry supplies the reversed panel list on the other 71 links, so at least 36 panels pass this last test for the whole motion. The test only checks that a transverse curvature giving that product at this label would have modulus below $1/.299$. It does not alter any metric or realize that transverse curvature.

Strict positivity on the entire movie fails. For each input, somewhere on panel 11 at an integer clock in the first half the signed rate is below $-.68234698$. This does not contradict the strict positivity of the physical comparison.

### Computation

Use the [position and signed curvature program](https://github.com/Rogerhu12/math-research-public/blob/72bd05015a3f93c8a098df7106d894b26219bb16/topics/visible-flex-new-mechanism/scripts/r940_curvature_signs_and_the_exact_transverse_cost_at_the_waist_of_each_physical_clock.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/72bd05015a3f93c8a098df7106d894b26219bb16/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 72bd05015a3f93c8a098df7106d894b26219bb16, [run 49395539051, job 152030996190](https://github.com/Rogerhu12/math-research-public/actions/runs/49395539051/job/152030996190). Archive 16812625368 has SHA-256 e5c80bca2a9a269e67ba8b8bbfe6a7f752b36ee3abfea92e9b467281812cfc6b. The clock-envelope.json SHA-256 is dac975dedb4ae0e4bce70b50c15ce80ce3dbdaa912c301e4a29a3663c2ce1931.

The octant uses panels $j=0,\ldots,239$ of width $\pi/480$ with normalized angular coordinate $x\in[-1,1]$. For a position control let $X_i$ be its unscaled Cartesian quintic controls in the first radial span and put
$$
 U=(\partial_x X_0)_{xy},\quad B=(X_0-2X_1+X_2)_{xy},
 \quad Z=(X_1-X_0)_z,\quad M=U\cdot U,
 \quad P=\det(U,\partial_xU),\quad Q=\det(U,B).
$$
At the mirror the angular and radial directions are principal. The two signed curvatures against the left normal of the oriented planar curve are
$$
     \frac{P}{a M^{3/2}},\qquad
     \frac{4Q}{5a\sqrt M\,Z^2},
$$
where $a$ is the common physical position scale. Indeed the first and second derivatives in the radial span parameter have factors 5 and 20, and the first derivative lies on the vertical axis. Multiplication gives the Gaussian curvature used in the program. Use the final cubic endpoint of the first half for $k_*$ and $K_*$. The initial direction there points along the positive second axis. The other quadrants are reflections with reversed material order where necessary. The simple closed mirror of a sphere embedding with this positive curvature is strictly convex by the planar turning theorem.

For each affine or cubic link of degree $n$ form the Bernstein controls $P_i,M_i$ of degree $2n$ by convolution with weights $\binom{n}{h}\binom{n}{i-h}/\binom{2n}{i}$. For each angular argument, the inequalities $M_i>0$ and $P_i/(aM_i^{3/2})>b\ge0$ for all $i$ imply $P/(aM^{3/2})>b$ on the whole link by convexity of the $3/2$ power. No negative bound on the continuous quotient is deduced this way. For the negative witness use $i=0$ specifically, a true endpoint.

The computation uses eight closed angular subcells per panel. For both inputs the minimum of the lower bounds at the middle exceeds $.013644284001$ and the maximum of the moduli of the Gaussian curvature enclosures is below $.620073437$. Of the 240 panels, 61 do not pass the full temporal control test for $b=0$, and 102 do not pass it for $b=.299|K_*|$. The smallest upper endpoint over the actual initial controls of individual links is below $-.6823469838$ on panel 11. Classification of a failed control test alone would not suffice to assert a negative rate.

## The whole repaired waist has strictly negative Gaussian curvature

**Proved by interval arithmetic.** In the notation of the preceding computation let $l_*$ denote the transverse principal curvature against the same left normal. The following bounds hold over the whole closed waist of the repaired middle.
$$
\begin{aligned}
 .0136776469 &< k_* <3.28398742,\\
 -3.04666282 &< l_* <-.00081792295,\\
 -.61996472 &< K_* <-.00048594487.
\end{aligned}
$$
At each axis label the values are enclosed by
$$
 .03366104956< k_* <.03366104957,\qquad
 -.10255101855 < K_* <-.10255101854 .
$$
Continuity gives an open annular neighborhood with negative Gaussian curvature. This neighborhood concerns the **reference**.

For every $C^2$ exact isometry of this metric respecting the waist reflection, the signed waist rate never vanishes. The reflected eigendirections of the differential are principal at each fixed point, so their curvature product is $K_*$. The simple closed planar waist has a fixed turning number. With the orientation set by this reference and continued along the clock, that number is $+1$. Indeed a continuous family of embedded parametrized plane curves preserves its winding about an interior point locally in time. Thus the rate is positive at every label of every such exact motion. If the reach is at least $R$, then
$$
                  R|K_*|\le k_t\le 1/R .
$$
The argument only needs continuity in position along the clock, and no continuous choice of second derivatives in time. The negative witness above rules out leaving those physical positions unchanged in such an exact motion. The displayed numerical Gaussian-curvature interval does **not** give the strong negative-curvature threshold in (2) for a sequence of approximate motions at $R=.299$.

Use the [signed curvature code](https://github.com/Rogerhu12/math-research-public/blob/dd48ba7b43a76c2cac573e30c3cad99fe6242953/topics/visible-flex-new-mechanism/scripts/r940_the_signed_transverse_curvature_and_both_axis_angles_of_the_same_physical_middle.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/dd48ba7b43a76c2cac573e30c3cad99fe6242953/.github/workflows/angular-projection-at-seventeen-spheres.yml) at dd48ba7b43a76c2cac573e30c3cad99fe6242953, [run 49396599799, job 152034775413](https://github.com/Rogerhu12/math-research-public/actions/runs/49396599799/job/152034775413). The calculation divides each of the 240 panels into 256 closed equal subintervals and evaluates the two preceding formulas and their product separately on each. The resulting intervals avoid zero in all three tests. Archive 16812266716 has SHA-256 708d5a1517e6d47d33e83a86fbeefba94dc776265228bb77405964168227eb6e. The wear.json SHA-256 is 354a6d1f8a33085b087ca6a36312ce798fd44804496e76f134ba9b0f14702832.

## A full normal collar of the physical mirror

**Proved.** Let a closed embedded $C^2$ surface in three-space be invariant under reflection in $z=0$. Suppose its intersection with the plane is a regular mirror $\Gamma$, with $e_z$ tangent to the surface at every point of $\Gamma$. Multiple components are allowed. For a connected closed embedded surface meeting the mirror this regularity is automatic. If reflection had identity differential at a fixed point, uniqueness of geodesics would make it the identity on a whole neighborhood, and then on the whole surface by continuation. For $C^2$ one can use short minimizing geodesics for this argument, with uniqueness of the initial-value problem proved below. This would place the surface in a plane. The remaining invariant tangent planes at fixed points contain $e_z$. Suppose both principal curvatures have modulus at most $1/R$. Issue the unit-speed surface geodesics in direction $e_z$ at all points of $\Gamma$. This gives one injective $C^1$ chart on the disjoint union
$$
                \Gamma\times(-\pi R/2,\pi R/2),
$$
with the signed geodesic distance $r$ from the mirror as second coordinate. In mirror arclength $s$ the metric and height satisfy
$$
 \begin{split}
 g&=dr^2+a(s,r)^2\,ds^2,\\
 \cos(r/R)&\le a(s,r)\le\cosh(r/R),\\
 \partial_r z&\ge\cos(r/R).
 \end{split}
$$
The width is sharp by the round sphere. It requires no global lower bound on reach.

If the surface also has reach at least $R$, this chart contains **every** point of $|z|<R$. On that part $(s,z)$ are global coordinates with $|r|\le R\arcsin(|z|/R)$, and each horizontal section has planar reach at least $\sqrt{R^2-z^2}$.

### Proof in the smooth case

The mirror is a geodesic by reflection. The normal Jacobi equation along the issuing curves is $a''+Ka=0$ with $a(0)=1$, $a'(0)=0$. For $0\le r<\pi R/2$ compare with cosine and hyperbolic cosine using $|K|\le1/R^2$. Up to a first zero the derivatives of $a'\cos(r/R)+(a/R)\sin(r/R)$ and $a'\cosh(r/R)-(a/R)\sinh(r/R)$ have signs $\ge0$ and $\le0$, respectively. Division gives the two inequalities and excludes any such zero. The velocity in the ambient space starts at $e_z$ and turns at speed at most $1/R$, giving the height inequality. Reflection handles negative $r$.

Local invertibility holds on the entire strip, and compactness gives injectivity on some initial strip. If global injectivity fails before $\pi R/2$, let $r_0$ be the least possible maximum of the two absolute parameters at a double point. A minimizing sequence gives distinct preimages by local invertibility. The height inequality and reflection allow us to take both parameters positive. At the double point each branch has an inverse width coordinate whose intrinsic gradient is the corresponding terminal unit velocity. Both gradients have strictly positive vertical component. Moving the point a little along the negative surface gradient of the height decreases both width coordinates and retains two distinct preimages. This contradicts minimality. Finally, any shorter path to the mirror from an interior point would give a shorter minimizing geodesic perpendicular to the mirror at its foot, violating injectivity.

### Passage to $C^2$

For clarity, uniqueness of the geodesics does not require Lipschitz Christoffel symbols in the given material coordinates. If $x,y$ are two unit-speed geodesics with close initial data, write $P_x$ for orthogonal projection to the tangent plane at $x$, $v=x'-y'$ and $u=P_x v$. On a fixed coordinate neighborhood the projection depends Lipschitz continuously on position, and both accelerations are normal and bounded. Thus
$$
 |v|\le |u|+C|x-y|,\qquad
 u'=P'_x v-P_x y'',\qquad
 |u'|\le C(|v|+|x-y|).
$$
Integration and Gronwall give uniqueness and continuous dependence. Existence follows from the continuous geodesic equation and conservation of speed.

Approximate in $C^2$ by smooth reflection-symmetric surfaces with curvature bounds $1/R_j$, $R_j\to R$. For example take a reflection-invariant signed distance in a tube about each component meeting the mirror, convolve there with a smooth radial kernel and take its zero level. The distance is $C^2$ on a sufficiently small tube by the inverse function theorem and its unit normal formula. The original regular intersection persists, and the mirror parametrizations by arclength, normalized by each total length, converge in $C^2$. On compact parameter strips the issuing maps and their velocities converge uniformly by bounded acceleration, compactness and the uniqueness just proved. Their derivatives with respect to mirror arclength also converge. Indeed each derivative is the scalar Jacobi solution times the parallel translate of the initial tangent, and both linear equations have uniformly convergent continuous coefficients in local coordinates. One includes the converging arclength normalization factors. This proves the $C^1$ assertion, local invertibility and all inequalities in the limit.

If two different parameters gave the same point in the limit, the two nearby image points in the approximations would be joined by surface paths of lengths tending to zero, by the common local graph representation. Choose a strip of width $r_1<\pi R/2$ strictly larger than either absolute parameter. These paths cannot leave that strip for large $j$, since the width coordinate has unit gradient. The metric lower bound there gives a uniform inverse length estimate, contradicting distinct limiting parameters.

### The extra conclusions under a reach bound

Test the two tangent-ball inequalities at $p$ against its reflected point. For $z\ne0$ this gives $|n_z|\le |z|/R$, also valid on the mirror. Thus $|\nabla z|\ge\sqrt{1-z^2/R^2}$ in the stated band, where the gradient is intrinsic. Following the downhill direction of $|z|$ reaches the mirror in length at most $R\arcsin(|z|/R)$. A minimizing path starts normally there and is covered by the chart. Conversely each issuing curve attains all these heights by integration of $\partial_r z\ge\cos(r/R)$.

For points $p,q$ of the same section, the planar unit normal is $m=n_{xy}/|n_{xy}|$. Hence
$$
              |m\cdot(q-p)|\le
        \frac{|q-p|^2}{2R |n_{xy}|}
         \le\frac{|q-p|^2}{2\sqrt{R^2-z^2}} .
$$
Two nearest points to one planar point at smaller distance would contradict this inequality by expansion of their equal squared distances. This gives the section bound including separation of distinct components.
