# A direct Cartesian torus with certified areas and motion

There is a continuous family of periodic $C^4$ parametrizations with 53 time knots and $79\times89$ tensor-product quintic controls per time. The Cartesian coefficients are integers divided by $2^{32}$ and time interpolation is affine before the physical total-area normalization. The same fixed material torus parametrizes every surface. The complete control array comes from [the eight-step registered world](R940-eight-physical-strain-steps-and-scale-uniform-landmark-tests-on-the-area-normalized-registered-torus.md). It defines a new family whose geometry can be tested directly.

Let $X_t$ be the raw spline, $A_t=\int |X_{t,x}\times X_{t,y}|$ its parametrized area and $Y_t=\sqrt{A_0/A_t}X_t$. For the diameter of the initial image and the two physical endpoints,
$$
 2.63240639435 < D_0 < 2.63264327257,\qquad
 14.75529257525 < A_0 < 14.77600380766,\qquad
 14.79202730920 < A_1 < 14.80982107890.
$$
The true endpoint similarity factor satisfies
$$
 0.99815734476 < \sqrt{A_0/A_1} < 0.99945822696.
$$
After this normalization the proper and improper rigid-motion branches satisfy $\delta_{\rm mat}^{+}>0.30306916D_0$ and $\delta_{\rm mat}^{-}>0.46737098D_0$. The Hausdorff motion of the unmarked image modulo all rigid motions is $>0.06979379$ in absolute world units. The motion, area and diameter estimates concern exactly this quantized family.

## True area factors

For each parameter rectangle let $m=X_x\times X_y$. Both first derivatives come from a tensor-product quintic spline. Thus $m$ is a vector bivariate polynomial of degree at most nine in each coordinate and $|m|^2$ has degree at most eighteen. The normalized averages over one rectangle satisfy
$$
|\langle m\rangle|\ \le\ \langle|m|\rangle\ \le\ \sqrt{\langle |m|^2\rangle}.
$$
The degree-19 tensor Gauss rule integrates both moments exactly. Ten disjoint rational sign-changing brackets isolate all ten zeros of the Legendre polynomial. The formula $(1-x_i^2)/(100 P_9(x_i)^2)$ encloses the weights on the unit interval. Every evaluation and the final sum are outward rounded. Subdivision tightens both inequalities with the identical underlying surface. At a fixed material point the normal along a linearly interpolated time segment has Bernstein controls $X_{0,x}\times X_{0,y}$, $(X_{0,x}\times X_{1,y}+X_{1,x}\times X_{0,y})/2$ and $X_{1,x}\times X_{1,y}$. A strictly positive projection of these three normals proves positive area on an open neighborhood for every time in that interval, so its exact area normalization is well-defined. This local test supports the area definition. Whole-surface immersion and embedding require their own proof.

The first quadrature on the original knot cells sufficed for both endpoint scale inequalities. From a grid of 667 new labels together with the original seventeen, independent finite signed optimizations chose positive measures. The actual proof evaluates those measures at exact material coordinates. Rational rotations enclose the covariance support in each component of $O(3)$, retaining the normalization as a scalar variable throughout. Before tightening the diameter, the two branches already exceeded $0.30204244718$ and $0.46578766103$ times $44318564/2^{24}$. A raw terminal chord has length $>2.77734855699$, and half of the difference between the scaled terminal chord and the initial diameter bounds the unmarked motion.

## Entire initial diameter

For the initial spline the pure derivative bounds on $|X_{xx}|$ and $|X_{yy}|$ are $184.064887915$ and $36.459083832$. They follow by taking the norm bounds for the periodic second control differences and the nonnegative cardinal basis. The bilinear interpolant of the true nodal positions on an $n$ by $m$ grid differs everywhere by at most $M_{xx}/(8n^2)+M_{yy}/(8m^2)$. The diameter of the bilinear image is bounded above by the diameter of the nodal convex hull and hence by that of all grid positions. Each evaluated node is directed, then rounded to a common integer lattice. A spatial box tree covers all unordered pairs. In each visited block integer coordinate extrema give an upper squared distance, and actual pairs give a lower squared distance. The final $474\times534$ grid includes 253,116 points. Its resulting diameter interval gives the practical rational upper bound $26326432727/10^{10}$; $r=0.26326432727$ therefore covers the required initial-diameter fraction.

## Intrinsic candidate and geometric gap

The common metric candidate in these material coordinates is $(A_0/A_h)e^{\phi(z)}B$, with the same marked flat tensor and log-density coefficients as in the [full curvature certificate](R940-the-true-initial-area-of-the-changed-torus-exceeds-14-56498-and-certifies-the-physical-scale-of-a-registered-common-curvature-budget.md). The old binary reference $A_{\rm ref}=14.771557688898266$ had $|K|<13.16237697$ and $\int K_+>37.58313082$. The new rigorous lower bound on $A_0$ gives $|K|<13.176887$ everywhere at the new physical scale. The positive-curvature integral is invariant under the constant scaling.

On 144 independent times and 6,059 sites per time the generalized metric eigenvalues ranged from $0.59806361$ to $1.58232416$. At the preliminary radius $(44318564/2^{24})/10$, the measured focal and ordinary tangent-ball ratios were $1.10545026$ and $1.10435453$. Replacing that radius with $0.26326432727$ scales both ratios by the ratio of radii and leaves them above one. Consequently these computations do not certify an embedded thick movie or a common metric at one ppm. The direct representation permits local geometric repair while the new hard endpoint and diameter quantities remain reproducible.

[Construction](../scripts/r940_construct_one_quantized_periodic_world_torus_from_the_registered_eight_step_area_family_and_compare_its_actual_full_tangents.py) · [run 48251227867](https://github.com/Rogerhu12/math-research-public/actions/runs/48251227867), job 148121828786, artifact 16259101512, 5,682,369 bytes, SHA-256 `c2e947c651317916856349b64d4be75949f00c6b86214053a71d8794b0aad156`.

[Directed area and motion](../scripts/r940_bound_both_true_endpoint_areas_and_the_two_similarity_normalized_motions_of_the_direct_cartesian_torus.py) · [run 48253426006](https://github.com/Rogerhu12/math-research-public/actions/runs/48253426006), job 148129173990, artifact 16259048135, 1,604 bytes, SHA-256 `b888fef0fb473465c6e35361be1770531c738d4b7b872a387114c2fd3ebeac60`.

[Integer diameter](../scripts/r940_bound_the_actual_initial_diameter_of_the_direct_registered_torus_by_complete_integer_spatial_point_pairs_and_parametric_interpolation.py) · [run 48253701606](https://github.com/Rogerhu12/math-research-public/actions/runs/48253701606), job 148130093679, artifact 16258754830, 886 bytes, SHA-256 `cd66fe97df4413db0adc54c06fca89350a58f4f72cfe224b6ec849eaf632c8b8`.
