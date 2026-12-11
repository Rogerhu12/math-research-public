# R2177. A controlled position-dependent change of radius on the original material movie

**Geometric theorem and numerical test.** Change only the radii of the R2118 positions, preserving their ambient directions and the true initial material metric. The three paths below retain closed embedded spatial-$C^2$ movies, reach exceeding $.3307$, material displacement exceeding $.66489$ and unlabelled image displacement exceeding $.06659$. On one independent grid throughout 513 times the largest relative Gram error at the common three-quarter fraction falls through $.789579$, $.784233$ and $.774687$ ppm (each rounded up), from $.803292$ ppm on the original film. Each level changes the spatial frequency cutoff, radial/angular training mesh or temporal resolution while holding the physical inputs fixed.

## Radius fields and the full-time geometry

Let $F_t$ denote the original position, take $R=2.5$, and let $\nu=(k,\ell,m)$ range over triples of nonnegative integers with $|\nu|_1\le d$. Use
$$
 \psi_\nu(p)=\frac{\cos(kp_1)\cos(\ell p_2)\cos(mp_3)}{1+R|\nu|_2},
 \qquad
 G_t(p)=\left[1+10^{-6}\gamma\sum_\nu c_\nu(t)\psi_\nu(F_t(p))\right]F_t(p).
$$
Here $0\le\gamma\le1$, coefficients interpolate linearly on the uniform temporal grid and $c(0)=0$. The measured coefficient sum at the knots is bounded by $3.00001$ in binary64. With at most 35 nonnegative summands the exact dyadic sum is below $3.001$, and convex interpolation extends the budget to all times.

The ordinary joint hulls of R2165 check every floating position control with squared norm below $6.24$ and allow $5\cdot10^{-8}$ per coordinate. Their positive convex combinations give $|F_t|<R$ everywhere. For $e_\nu(p)=p\psi_\nu(p)$ on this convex ball, cosine product expansion into waves of length $|\nu|_2$ gives
$$
 \|e_\nu\|\le R,\qquad \|De_\nu\|\le1,\qquad
 \|D^2e_\nu\|\le\frac{2|\nu|_2+R|\nu|_2^2}{1+R|\nu|_2}
 \le 2|\nu|_2\le8 .
$$
Write $\Phi_t=I+v_t$ for the ambient radius map. It follows that $\|v_t\|<.00000751$, $L=\|Dv_t\|<.00000301$ and $M=\|D^2v_t\|<.0000241$ on the ball. Every pair of original positions and its joining segment is in the same ball. The two-point proof of R2157 therefore gives
$$
 {\rm reach}(\Phi_t F_t)\ge(1-L)^2\,\big[(1+L)/.3308+M\big]^{-1}>.3307 .
$$
The lower Lipschitz constant $1-L$ and the derivative bound give embedded immersions. The initial map stays fixed. Uniform perturbation by $.00000751$ lowers each of the two full-Euclidean-group displacement bounds of R2118 by at most this amount. The radius factor is positive, so each label keeps its original ray. At every time the radial projection remains the same diffeomorphism as in R2165.

## Independent metric test

Whiten both tangent vectors using the unchanged initial form $g$. For one spatial feature the displacement derivative in the tangent direction $X$ is $\psi_\nu(F)\,dF(X)+d\psi_\nu(dF(X))\,F$. The fitter computes the linearized two-by-two Gram errors and adds supporting-plane cuts for their signed spectral norm. It starts with a common scale and retains improving steps between the best fit and the LP proposal. Audits include the exact quadratic contribution of the normalized derivatives.

| Maximum frequency sum | Temporal intervals | Training interior radial samples per original cell | Training interior angles per quadrant | Independent fitted peaks in ppm |
|---:|---:|---:|---:|---|
| 2 | 32 | 1 | 36 | .803292, .798542, .793887, .789579, .794214 |
| 3 | 64 | 1 | 48 | .803292, .796936, .790583, .784232, .785516 |
| 4 | 128 | 2 | 60 | .803292, .793499, .783928, .774687, .776198 |

All three levels use the same independent grid with three shifted interior radii per original cell, 107 shifted interior angles per quadrant, spatial boundaries, and the 513 phases $\{j/256\}_{j=0}^{256}\cup\{(j+.3643)/256\}_{j=0}^{255}$. Columns within each result report fractions $\gamma=0,.25,.5,.75,1$ of the fitted field. The time interval, amplitudes and initial metric remain fixed. Continuous metric enclosure and a sequence converging to solver tolerance remain open.

## Reproduction

Restore [radius.py](../notes/r2177-173.json) and [its two earlier basis modules](../notes/r2157-169.json) with the R1839 loader. Use the R2118 coupled-state.npz of run 48822680241, artifact 16543322183. Python 3.11, NumPy 2.2.6 and SciPy 1.15.3, with one BLAS thread. Run radius.py separately on level numbers 0, 1 and 2. Run 48858210770, job 150241664301, artifact 16560698408. The SHA-256 values for radius0.json, radius1.json and radius2.json are 5b2900da7b848f7730888e7f77fb87c56e984883272183a7df12aa6ef15568f2, 5e8714d3cb54275ef782df105f1caf519a9acb57dcf4de2f323ee133ade1803a and e4a0485c18bf1ba46698ad91cb2679970230f3910f443d02b81e4cb26f4b605a.
