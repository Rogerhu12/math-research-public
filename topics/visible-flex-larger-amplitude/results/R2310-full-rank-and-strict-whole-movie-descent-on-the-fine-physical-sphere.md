# R2310. Full rank and strict whole-movie descent on the fine physical sphere

**Computer-assisted theorem on R2151.** For every $0<t\le1$ and every one of the 576 native radial intervals, the two second forms and the difference of the two material connections have the full rank in R2290 somewhere in the cell. No generalized metric eigenvalue is constant on any open portion of a cell. Consequently:

* With both sections movable, the linear difference of the two physical metric variations is uniformly dense in **all** continuous symmetric tensors for each such pair.
* Keeping the actual initial position and metric fixed, one may strictly reduce the **true maximum** relative spectral error over the entire material surface and the entire clock interval. This can be repeated any finite number of times, retaining the strict geometry and all mirror symmetries. There is no quantitative lower bound here on the sum of decreases.

### Two mirrors and three polynomial tests

Use the upper radius of each interval on the two material mirrors $q=0,\pi/2$, avoiding the singular pole. Write $p$ for the two profile coordinates, $e$ for the signed transverse component of $F_q$ and $f=e_x$, with $x$ the physical radial coordinate of the chart. Define
$$
 E=p_x\cdot p_x,\quad T=p_x\cdot p_{xx},\quad
 L=\det(p_x,p_{xx}),\quad N=\det(p_x,p_{qq}).
$$
Use three obstructions in this order:
$$
 A=L_tN_0-N_tL_0,\quad D=T_t E_0-E_t T_0,\quad C=f_t e_0-e_t f_0 .
$$
Multiplying all jets at a given time by a common nonvanishing scalar only rescales each obstruction.

Full rank follows if on at least one mirror both $A,C$ are nonzero, by the two diagonal normal rows and the mixed connection row in [R2290](R2290-the-two-connection-difference-and-uniform-linear-density-on-a-material-pair.md). To rule out a constant generalized eigenvalue, suppose the characteristic determinant for a fixed number vanished on an open patch. The physical maps are analytic in each open radial cell, so it vanishes identically there and on both mirrors. On either mirror the determinant factors into the product of two analytic functions in radius. Thus either $E_t/E_0$ or $e_t^2/e_0^2$ equals that number identically along the interval. Differentiation up to the upper radius gives $D=0$ or $C=0$ respectively, using regularity of the two jets. It suffices to rule out simultaneous zeros, on mirror zero and mirror one respectively, in the seven pairs
$$
 (A,A),(A,C),(C,A),(C,C),(D,D),(D,C),(C,D).
$$

### Full-degree modular proof

Use the original three affine local clocks $s\in[0,1]$ and the exact R2151 repaired bases, with dyadic data reduced as rationals. The original rational time functions have degree at most 25 before division. The two cardinal representations have 17 and 97 nodes. Their unnormalized numerator polynomials have degrees 16 and 96, but **each sum loses its leading term**, since the alternating endpoint-half weights sum to zero. Hence, on clearing all denominators as in R2314, the jet numerators have degree at most
$$
 \max(25+15+95,\ 25+16+95,\ 25+15+96)=136.
$$
The first slab uses the left-end cleared jets for the reference. The first two tests have degree at most 272, the last at most 136. Divide all three by $s$ on the first slab only, subtracting one from the corresponding bounds. The constant terms there vanish exactly by the initial identity.

Work modulo the prime 10000019. Reconstruct the six boundary repairs by inverting the degree-five endpoint jet matrix, using the physical radius Jacobi derivatives. The native shoulder rim uses the disk two-jet and both exact chain-rule coefficients. For fixed radial endpoints evaluate the Chebyshev recurrence with two derivatives and the radial disk binomial expansion of R2314. Contract these controls with the original time Bernstein and the cleared cardinal weights at $s=0,\ldots,272$. No time denominator is inverted at those interpolation arguments. The square monomial evaluation matrix is inverted and checked modulo the prime. The code checks distinctness of the reduced nodes within each cardinal grid, the inverses and the zero constant terms. The matrix products are taken after modular reductions. A dot product of 50000 terms with operands below the prime fits signed 64-bit arithmetic, and every accumulated matrix product has fewer terms. In the angular jet assembly each individual reduced radial coefficient is multiplied by at most $57^2$ before summation.

For **each** pair require constant gcd and at least one input attaining its stated degree bound after reduction. The leading-degree check matters. Over the local ring at the prime, primitive factors have nonzero reductions. If there were a nonconstant rational common factor, its degree would survive in the full-degree member, hence the other reduced polynomial would also be divisible by a positive-degree factor. This contradicts the modular gcd. Every genuine zero in a pair would imply such a common factor over the rationals. The 352 shoulder and 224 disk endpoints, seven pairs and three slabs give 12096 successful tests and no exceptions. Reflections transfer the result across quadrants and hemispheres.

### From the cells to the movie

[R2393](R2393-the-complete-physical-initial-sphere-has-no-flat-point.md) rules out a common flat point, including at seams and poles. The first conclusion now follows directly from R2290. For the second, on every positive-time slice the levels of the two signed active eigenvalues are contained in a finite graph by the nonidentity just proved and rationality in radius and the tangent half angle. Apply the signed active-measure argument of R2129 and its finite time partition on the compact maximizing set away from zero. The error is positive by the nonidentity. The perturbations can be ambient polynomials with time coefficients and may be averaged under the original orthogonal mirrors.

For repetition the seven pairs have a strictly positive minimum of the sum of absolute values of the pair members on every compact positive-time interval, uniformly over the finite list of endpoints. This uses the actual obstruction values on the mirrors, independently of polynomial degrees. Each step can be supported away from zero and be sufficiently small in spatial $C^2$ to retain all these strict tests there. Composition with ambient polynomials preserves spatial rationality in each cell. The R2151 geometry has strict slack at the required thresholds, so total $C^2$ cost may also be kept within that neighborhood. These strict improvements alone do not establish convergence to the requested tolerance.

[mirrors.py](../scripts/r2310/mirrors.py) prints the SECTION 0 calculation, R2162 environment with python-flint 0.8.0. [Run 48922981978](https://github.com/Rogerhu12/math-research-public/actions/runs/48922981978), ZIP identifier and SHA-256:

~~~text
Rank3 0 16595397323 4b0683a9b4896b993d1b397b83310cb2d3ba2cf6d52361344edf5f19f7375b4f
~~~
