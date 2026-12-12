# R2478. Scalar cell energy and total area suffice for fixed input recovery on the whole sphere

**Fixed-input reduction on the whole sphere.** Let $P$ be R2151 and $g=P_0^*e$, $A=\int dA_g$. One may also take $g=F^*e$ from a single fixed three-mirror $C^{2,1}$ initial immersion $F$ satisfying the tests at zero below. Use R2397's smooth round material coordinates. Take time grids including both endpoints and partitions of the material sphere, of vanishing maximum spacings and diameters respectively. Suppose that for each level $j$ and each grid time $t$ there is a three-mirror $C^2$ immersion $Z=Z_{jt}$ satisfying
$$
 Z_{j0}=F,\quad |Z-P_t|\le .00031\ \text{at the same labels},\quad
 |\kappa_i(Z)|\le K=3.0235 .
$$
Here $F=P_0$ in the first case. For a common modulus $\omega$ tending to zero at zero, require only
$$
 d_H(Z_{jt}(M),Z_{js}(M))\le \omega(|t-s|)+\epsilon_j,\qquad \epsilon_j\downarrow0 .
$$
The sets in this test use fixed world axes. For the entire metric test on these sections it suffices to impose
$$
 \sum_{C}\left[\int_C\left(\tfrac12\operatorname{tr}_g(Z^*e)-1\right)dA_g\right]_+
 \le\epsilon_j,\qquad
 \operatorname{Area}(Z)\ge A-\epsilon_j .
$$
Thus only scalar upper tests on cells and one lower area test are needed. There is no input bound on derivatives of the material maps other than the integrated test and geometric curvature. In particular no bound on their tangential second derivatives is assumed.

Then there is a spatially $C^{1,1}$ exact isometric movie continuous in $C^1$, with the given initial map. Moreover there are actual three-mirror movies continuous in $C^2$, keeping **exactly** $F$ and $g$, with full relative spectral errors $O(1/n)$, all satisfying the R2474 geometric conclusions for sufficiently large $n$. The corrections to $F$ can be spatial polynomials of degree $n$ with piecewise linear coefficients in time. This conclusion concerns the full interval. The exact limit need not be $C^2$.

### One section of any converging sequence of times

R2474 makes all the images embedded with reach at least $1/K$. Pass first to a subsequence of images converging uniformly in time in Hausdorff distance, assigning a nearest grid time to every time. This is the finite-net compactness argument on the dense times followed by the stated modulus, using compactness of closed subsets in a common closed ball.

Take any sequence of its grid times tending to $t$. The images are normal graphs over $P_s$ at their respective times $s$. Their limit $S$ is a $C^1$ normal graph over $P_t$ and their areas converge to its area. Here are details. Write $Y=P_s+u n_s$ in this parametrization. The normal angle bound of R2474 gives $m\cdot n_s>.99$ with consistent normals. The equation $m\cdot dY=0$ gives a uniform first derivative bound on $u$. Hence $Y$ has bounded first derivatives and $m$ has bounded derivatives by the curvature bound. Along a subsequence the heights and normals converge uniformly. The same equation then gives uniform convergence of $du$ because $P_s\to P_t$ in $C^2$. The limiting graph is regular since $|u|\max|\kappa(P_t)|<1$ and has image $S$. This proves area convergence. The tangent-ball inequality
$$
 |m(x)\cdot(y-x)|\le K|y-x|^2/2
$$
passes to all pairs on $S$.

In the **original material labels** the energy gives a weakly convergent subsequence in $W^{1,2}$, strongly convergent in $L^2$. Write $U$ for its limit. Against any nonnegative continuous weight the upper tests imply the limiting upper energy inequality, by using cell suprema of the weight and its modulus of continuity. Weak lower semicontinuity then gives $\tfrac12\operatorname{tr}_g(U^*e)\le1$ almost everywhere. In particular $U$ has a Lipschitz representative, lies on $S$, and remains within .00031 of $P_t$. Projection to $P_t$ has degree one under its material identification, by projecting the straight homotopy. Consequently $U$ covers $S$. Now
$$
 A\le |S|\le\int J_g U\,dA_g\le\int\tfrac12\operatorname{tr}_g(U^*e)\,dA_g\le A .
$$
The area formula and equality of the two singular values imply $U^*e=g$ almost everywhere and multiplicity one almost everywhere.

### No folds or time-dependent changes of marking

The map is distance nonincreasing in intrinsic distances. This follows from the a.e. differential bound by taking arbitrarily short coordinate charts with metric distortion tending to one, applying the Euclidean Lipschitz bound there by mollification, and subdividing paths. Every compact set has its area preserved by the area formula. Two distinct preimages of one point would send disjoint small closed balls of radius $r$ into one such ball, impossible since the areas are $\pi r^2(1+o(1))$. Thus $U$ is a homeomorphism. Its inverse is also distance nonincreasing. Otherwise, if arbitrarily close pairs were shortened by a fixed fractional amount, two material balls of half the original separation would have disjoint interiors but their image containers of the same radius would overlap by a fixed fraction of a ball, by the midpoint of a minimizing path. Uniform small-ball area asymptotics again contradict area preservation. Subdivide target paths to turn the resulting infinitesimal statement into the assertion.

This distance isometry has a uniform spatial $C^{1,1}$ bound. For small intrinsic distance $s$, the chord on $S$ lies between $2\sin(Ks/2)/K$ and $s$. Indeed intrinsic distances converge in the graph parametrizations by uniform metric convergence, so the R2194 geodesic estimate passes to the limit. Thus squared chords of $U$ and $F$ differ by $O(s^4)$. Apply
$$
 |a+b|^2=2|a|^2+2|b|^2-|a-b|^2
$$
to the two increments from a chart point to its translates by $\pm h$. The squared second difference of $U$ is that of $F$ plus $O(|h|^4)$. The resulting second-difference bound gives bounded distributional second derivatives by testing against smooth compactly supported functions and polarizing. The tangent-ball inequality gives $|\mathrm{II}_U(v,v)|\le K g(v,v)$ almost everywhere by second-order expansion.

Two possible markings of $S$ differ by a material isometry commuting with all three reflections. After possibly composing with the first reflection, it fixes the positive first-axis mark, since this pair is the joint fixed set of the other two. The derivative there commutes with both tangent reflections, so consists of independent signs on their two axes. Compose with these reflections to get identity first jet. Such an isometry is the identity by geodesic uniqueness and connectedness ($g$ is $C^{1,1}$). Thus the only ambiguity was a coordinate reflection product. A nontrivial one would put all of $S$ in a slab of width .00062, by closeness of both maps to the same $P_t$. This is impossible since the enclosed region contains a ball of radius .3 by the tangent-ball inequality and the inward normal. Hence the marking is unique. Compactness in $C^1$ now gives continuous dependence on time, including the prescribed initial map, and uniform $L^2$ convergence of the original nodal maps along the selected image subsequence.

### Recovery with unchanged initial metric

Take $V_n=F+T_n(U-F)$ with the positive polynomial kernel of R2397. The correction vanishes identically at zero. For any fixed unit rotation generator $X$ its first derivatives commute with $T_n$. The kernel has mean squared angular distance $O(1/n)$ by its explicit tail. For the uniformly Lipschitz vector field $a=XU_t$,
$$
 |T_n a|^2=T_n|a|^2-\operatorname{Var}_{T_n}(a)=|XF|^2+O(1/n) .
$$
Indeed the variance is $O(1/n)$ and the scalar $|XF|^2$ is $C^{1,1}$, so the linear Taylor term integrates to zero. The same Taylor argument gives $XF-T_nXF=O(1/n)$. The rotation fields supply all round unit directions with unit generators. Coercivity proves the claimed spectral rate.

First jets converge uniformly, and the second rotation derivatives of $T_n F$ converge uniformly to those of $F$. In the averaged bounded second derivatives of $U$ replace the output normal by the input normals at cost $o(1)$ using uniform continuity and kernel concentration. The normal part on $X,X$ is bounded by $K|XF|^2$ a.e., since the acceleration of $X$ contributes only tangential terms. Thus the curvature bound is $K+o(1)$. All the R2474 gates have slack.

At fixed $n$ one may instead apply the same formula at the original time nodes to $Z_{jt}$ and interpolate the corrections linearly. The smoothing operator is bounded from $L^2$ to $C^2$ for each fixed $n$, so these movies tend uniformly in $C^2$ to $V_n$ along the subsequence. Require error below $n^{-2}$ in that approximation. Finite quadrature with common weights on the differences and reflection averaging is allowed as in R2397. This establishes recovery. It remains to achieve the two scalar tests with vanishing tolerances under the geometric and temporal bounds. Local openness for a fixed finite list in R2226 alone does not supply this.
