# R1120. Continuous minimax on every real multiple of an actual strong-bridge position increment, with separation on all original grids

## The two original objectives

At a material node \(i\) let \(A_i=[V_i\ U_i]\) be the \(3\times2\) world derivative in the given orthonormal frame of the fixed initial metric. The physical Gram error is \(E_i=A_i^\top A_i-I\). An increment of the true shared position coefficients gives \(B_i=[dV_i\ dU_i]\), linear in these same coefficients. The marked material chart and the fixed initial metric are shared by every candidate. The Jacobian of the chart and the angular derivative of the rotating cylindrical frame must therefore be present in \(B_i\).

Let \(p_c>0\) be the original maximum \(\|E_i\|_2\) on the common grid, and \(p_a>0\) the maximum on the union of all original grids. Set \(c_i=p_c\) on the common grid and \(c_i=p_a\) elsewhere. Then
\[
 \max_i\frac{\|E_i'\|_2}{c_i}
 =\max\!\left(\frac{\max_{\rm common}\|E_i'\|_2}{p_c},
              \frac{\max_{\rm all}\|E_i'\|_2}{p_a}\right).
\]
This includes the case \(p_c=p_a\). Strictly reducing the left side below one reduces both original peaks.

Run137's genuine initial common grid has \(699\cdot1447=1,011,453\) sites. The four additional blocks have 29,464, 44,928, 279,271 and 10 sites at 96 spans. The third block grows to 557,095 at 192 spans. The initial common and union peaks were respectively \(0.0003226233540506247\) and \(0.00032463560794555727\). The larger peak was at the material coordinates \((0.359375,0.631123717940594)\); the common-grid maximum was at \((0.10272972972972973,4.212213789390099)\). Testing a direction against just one peak changes the scientific question.

The recorded six Run137 least-squares directions, each tried at thirteen strictly positive step sizes, produced no direction and step with the required two decreases. The procedure below solves a different scalar minimax problem on those original complete finite grids. Its input \(B\) may be any genuine position increment. It also supplies a convex method to generate new \(B\). The fixed-geometry and whole-domain checks remain separate from this finite assertion.

## A lower model valid on the entire real line

For one fixed physical direction put \(J_i=A_i^\top B_i+B_i^\top A_i\) and \(H_i=B_i^\top B_i\succeq0\). For a sign \(\eta\in\{-1,1\}\) and a unit \(v\in\mathbb R^2\), define the real quadratic
\[
 Q_{i,\eta,v}(x)=\eta\,v^\top(E_i+xJ_i+x^2H_i)v/c_i.
\]
The normalized true objective on that line is exactly
\[
 f(x)=\max_{i,\eta,\,|v|=1}Q_{i,\eta,v}(x).
\]
Every such polynomial is a lower bound at **every** \(x\), including negative \(x\). Both the positive and negative signs are needed. In particular the true objective can be nonconvex. Finding a zero of a derivative or using a scalar solver that presumes one minimum on the bracket need not find its global minimum.

If \(H_i=0\) at every node, \(B_i=0\) there, so the whole finite objective is constant along this direction. Otherwise choose one point and eigenvector with \(h=v^\top H_i v/c_i>0\) and its positive sign. Write the corresponding polynomial \(a+bx+hx^2\). If \(f(x)\le f(0)\), then
\[
 |x|\le R_*=\frac{|b|+\sqrt{b^2+4h(|a|+f(0))}}{2h}.
\]
Thus the closed interval \([-R_*,R_*]\) contains every step achieving any improvement. Its radius is determined by the actual physical derivatives. Increasing a numerical search tolerance cannot exclude the negative sign or restrict a valid step to the unit interval.

For any nonempty finite set of supports \(S\), the number
\[
 L_S=\min_{|x|\le R_*}\max_{Q\in S}Q(x)
\]
is a lower bound on the true global minimum. It can be evaluated in exact real arithmetic using finitely many points. Include the interval endpoints, all real intersections \(Q=P\) of distinct nonidentical polynomials inside the interval, and all individual quadratic vertices inside the interval. Identical polynomials may be merged. Between consecutive intersection abscissae the same polynomial remains maximal, and the minimum of that polynomial there is attained at an endpoint or a vertex. Constant and affine pieces are covered by their endpoints. Adding zero as a candidate is harmless.

Evaluate the full five-block scalar objective at a minimizer \(x_S\) of the finite envelope. At each block's two actual signed spectral maxima, evaluate the corresponding signed eigenvector and add its quadratic to \(S\). In particular at least one added support equals \(f(x_S)\). Let \(U\) be the smallest **actual full-grid** value yet observed. At every iteration
\[
 L_S\ \le\ \inf_{x\in\mathbb R}f(x)\ \le\ U .
\]
The lower side increases under adding supports, and the measured upper side decreases on taking an incumbent. This encloses the actual line minimum without claiming that a particular isolated line contains the best physical update among all coefficient directions.

In exact arithmetic this exchange converges as the number of cuts tends to infinity. Every support on the compact interval has the same finite Lipschitz bound \(K=\max_i(\|J_i\|_2+2R_*\|H_i\|_2)/c_i\), where the maximum means the maximum of the displayed quotient over \(i\). If infinitely many envelope minimizers have a positive residual gap bounded below, take a convergent subsequence of their abscissae. The full objective and all supports are \(K\)-Lipschitz. The active support added at one earlier minimizer bounds the difference between the full objective and the enlarged envelope at a later minimizer by at most \(2K\) times their separation. This contradicts a persistent positive gap along the subsequence. The constant case \(K=0\) is immediate. The finite program reports its measured upper, model lower, number of supports and reason for stopping. The reported floating lower is not an interval-arithmetic certificate.

## Generating new physical directions

For a coefficient tensor \(z\) denote its actual differential at the node by \(B_i(z)\). Introduce the convex majorant
\[
 \Phi(z)=\max_{i,|v|=1}\frac1{c_i}\max\left\{
      \|(A_i+B_i(z))v\|^2-1,\
      -v^\top(E_i+J_i(z))v\right\}.
\]
The first expression is convex quadratic, the second affine. Because \(B_i(z)^\top B_i(z)\succeq0\), \(\Phi\) bounds the **true two-sign** objective from above and is equal to it at zero. Their difference is at most
\(\max_i\|B_i(z)\|_2^2/c_i\), again taking the maximum of the quotient. Their directional derivatives at the origin therefore agree even at a repeated eigenvalue or a tie across material nodes. If the true objective has a strict first-order descent direction, the majorant has one along the same ray for sufficiently small positive steps. Failure to find such a direction within a finite cutting budget does not exclude higher-order descent.

The upper affine support at a genuine candidate \(z_0\) has constant term
\[
 [v^\top E_i v-\|B_i(z_0)v\|^2]/c_i
\]
and linear coefficient \(2\langle(A_i+B_i(z_0))v, B_i(z)v\rangle/c_i\). Omitting the negative quadratic term would make it an incorrect supporting plane. The lower affine support is independent of \(z_0\) apart from the choice of the maximizing direction \(v\); its constant is \(-v^\top E_i v/c_i\), its linear coefficient \(-2\langle A_i v,B_i(z)v\rangle/c_i\).

For finitely many affine supports \(b+Gz\), a positive physical coefficient metric \(M\) and \(\tau>0\), the proximal model
\[
 \min_z \max_j(b_j+G_jz)+z^\top Mz/(2\tau)
\]
has the simplex dual
\[
 \max_{\lambda\ge0,\ \mathbf1^\top\lambda=1}
     b^\top\lambda-\tfrac{\tau}{2}\lambda^\top GM^{-1}G^\top\lambda,
 \qquad z=-\tau M^{-1}G^\top\lambda .
\]
This follows by minimizing the convex quadratic at fixed simplex weights and then using epigraph duality; the epigraph has a strict interior point in the auxiliary height at any fixed \(z\). At every resulting candidate the new upper norm and affine lower wall are evaluated at **all** actual sites of every original grid. A support at either exact block maximum is available for the next round. Removing older cuts to bound the size of this multidimensional proximal subproblem does not supply a monotone certificate for that overall shape problem. The lower-model certificate for a single signed real line above retains all its scalar supports independently.

The finite realization applies this dual to the clamped full-length Cartesian spline and harmonic position field, using the true original radial Sobolev bands. The saved child is rebuilt from its coefficient archive, its complete finite peaks are reread, and it must separately return its own complete two-axis spatial geometry. When passing to the fine space the actual selected parent undergoes the original exact radial insertion. The final continuous Gram consumer acts on the selected manifest. Neither the supporting planes nor a smaller measured line objective pay that continuous validation or the requested one-part-per-million bound.

## Actual input and scope

The observed Run137 source is main commit `08da3184f0dbbeab30044e039dd610e0d2f056dc`, original run `46348673087`, job `141616891703`. Its coarse full-group physical SHA-256 begins `7901ae16`, fixed background `97d2d135`, target `fda33efc`, chart `f8343af3`. The complete original observation is Git blob `679614857202eee3721ea127ff499627a668fbf3`, 32,932 bytes, SHA-256 `b11d7ed3a0de9bd40dc9e764811724be3bd02efceff4b99a71de96ce1d19e847`. The original terminal retained a true continuous point lower bound \(0.00032678321939306787\); the recorded whole upper was \(0.005896134247643334\). Neither number is a new candidate.

The new implementation is `scripts/run138_continuous_ray.py` (Git `60fb3b109394d7ca407a2bc4147660fa3807513a`), `scripts/run138_spectral_exchange.py` and `scripts/run138_full_grid_minimax.py`. The method makes no claim of a measured new decrease before an actual production evaluation of the restored same physical parent.
