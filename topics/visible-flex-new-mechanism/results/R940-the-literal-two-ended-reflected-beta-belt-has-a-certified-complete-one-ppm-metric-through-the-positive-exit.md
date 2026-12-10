# The actual two-ended reflected Beta belt satisfies the complete one-ppm metric inequality on every angular and radial cell

For the exact tensor position defined below, on the entire waist through the terminal ring whose target curvature is approximately +.025, the two generalized eigenvalues of its first fundamental form relative to the prescribed metric lie in $[1-6.213501\,10^{-7},1+6.213501\,10^{-7}]$. Reflection gives the same estimate on the second belt. The physical position has two continuous derivatives across its spline knots and its reflecting waist.

## The literal position

Use the stored waist and parameter dyadics from the input ending in fd081436, with its full digest in the certificate configuration. Write $h=eL$, $s=\ell/h$, and use angular normal angle $\theta$. The fixed target is $d\ell^2+J(\ell)^2\rho(\theta)^2d\theta^2$, where $J''=\mu[1-(\ell/e)^p]J$, $J(0)=1,J'(0)=0$. The waist radius is $\rho=c+dI_{\sin^2\theta}(55,5)$ and its planar primitive has derivative $\rho(-\sin\theta,\cos\theta)$. Its two intercepts fix $d$ by $A-B=1769/2000$. The source evaluates each primitive by integrating its rational polynomial in sine or cosine. The end data $F,V,A$ are the three degree-seven periodic cardinal splines through the symmetrized stored position, meridional velocity and meridional acceleration. The acceleration is reconstructed at the nodes by the exact Gauss algebra in the source. All binary inputs are interpreted as dyadic rationals. The interpolating circulant is solved over the reals.

Put $q=1-s$, $S=10s^3-15s^4+6s^5$, $P=-(q-6q^3+8q^4-3q^5)$ and $a=h^2[(s^{p+2}-S)/((p+1)(p+2))-P/(p+1)]$. With $W=e_z$, $A_0=\mu\rho(\cos\theta,\sin\theta,0)$ the six base summands have fields $(\Gamma,W,A_0,F,V,A)$ and weights
\[
  1-S,\quad h(s-S-P),\quad h^2(s^2/2-S/2-P)-a,\quad S,\quad hP,\quad a.
\]
Add the stored 14 by 384 vector control array on the degree-five periodic cardinal basis and degree-13 Bernstein basis, multiplied by $[4s(1-s)]^3$. This defines one position and retains the two prescribed boundary jets. The coefficient member is `80b0efbcd1836ca43131ddb554d9a796d0ce8204a76861bd22309eaa21e94af8`, from 48508590126/J149020717636/art16384449298 (ZIP eb7aecf22965eb3b4f6e0d0edd3f853621ff96af872d0a21e8d2951f411cea5e).

## Continuous spectral enclosure

In the frame with tangents $X_\ell$ and $X_\theta/\rho$, subtract $\mathrm{diag}(1,J^2)$. For every real unit vector $v$ the residual quadratic form can be treated as a scalar function, uniformly in $v$. A degree-28 rational Jacobi polynomial obtained by exact coefficient recursion has its ODE residual bounded by its absolute coefficient sum. Integrating twice and using $h^2\sup|K|<1$ bounds the true Jacobi error by $5.331\,10^{-13}$ and gives $J>.98141746$. After the replacement, the residual has depth degree at most 56.

The common refinement of the two independent angular partitions has 12,288 cells. On each cell its own polynomial pieces extend holomorphically to the Bernstein ellipse of parameter 28. This ellipse lies within radius .004 of the cell center. Differences of the actual spline controls bound all derivatives there. For the analytic waist use $|\sin z|^2+|\cos z|^2=\cosh(2\Im z)$ and weighted AM–GM on $|\sin z|^{109}|\cos z|^9$ to bound $|\rho'|$ and bound $|\rho|$ away from zero. The resulting scalar analytic bound 217373 gives a degree-11 angular Chebyshev truncation error below $3.883\,10^{-12}$. This step uses each side's own polynomial at its knot.

At the 45 by 241 Lobatto nodes per cell use 288-bit Arb for the input weights, waist, divisors and certified conversion radii. An FFT solve followed by exact rational residual correction bounds the absolute error of every end control by $1.110\,10^{-16}$, using the circulant's spectral lower bound $272/5040$. Center derivative contractions by subtracting the first local control since the derivative weights sum to zero. The resulting error budget includes all floating matrix products, the final spectral evaluation and the Jacobi replacement. It is below $6.876\,10^{-9}$ on every shard.

For degree $d$ on a Lobatto grid with $N$ intervals, the cosine substitution and the trigonometric Bernstein derivative inequality give a norming factor $(1-d\pi/(2N))^{-1}$. Apply these factors in each variable to each scalar quadratic form. The factors are below 1.64664 and 1.57859. Add the angular truncation remainder before and after angular norming, then divide by the lower bound for $\min(1,J^2)$. Taking the supremum over $v$ gives the asserted generalized spectral bound. The eight residue classes modulo eight each certify all 1,536 assigned angular cells times the full closed depth interval.

| Angular class | Native job | Artifact | Relative error upper bound (ppm) |
|---|---|---|---|
| 0 | 149050033845 | 16391430943 | 0.621351 |
| 1 | 149050033833 | 16388732430 | 0.620882 |
| 2 | 149050033966 | 16389931663 | 0.611516 |
| 3 | 149050033764 | 16390776725 | 0.590128 |
| 4 | 149050033769 | 16391226119 | 0.576955 |
| 5 | 149050033624 | 16390546896 | 0.600774 |
| 6 | 149050034002 | 16391601137 | 0.612690 |
| 7 | 149050033990 | 16390916835 | 0.618222 |

Source and configuration are at 5f32dae40eef8a04a64712fb4078ffa546eeb1fb in `scripts/r940_enclose_the_full_analytic_beta_belt_metric_by_local_chebyshev_norming_of_the_literal_tensor_position.py` and `computations/20261210-certify-every-cell-of-the-reflected-beta-position-by-complex-angular-and-exact-depth-polynomial-norming.json`. All eight jobs of 48517133926 passed with zero unresolved cells. The focal price near .921 was sampled. Continuous tube control, a complete cap with this same target, and refinement on one frozen metric still require separate proofs.
