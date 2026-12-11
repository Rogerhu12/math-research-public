# One slack jet in just one tangent graph suffices

**Proved.** Change the moment tests in the [single-pole minimum theorem](./R940-one-strict-differentiability-point-at-the-pole-forces-an-exact-harmonic-disk-at-a-bounded-Hessian-minimum.md). Under the same physical hypotheses as in its [tangent-graph version](./R940-all-tangent-graphs-at-the-pole-must-saturate-the-same-open-sector-if-the-physical-disk-defect-is-positive.md), a local minimum has zero disk defect if *any one tangent graph* has *one* point other than its center where its gradient is differentiable with strictly subcritical derivative. Equivalently a positive minimum forces saturation of every tangent graph at every point of gradient differentiability off zero. This time there is no need for a dense set of accessible directions. The new objective has the same exact solutions. Its minimizers can differ from those for the previous objective.

## Tests

Use the even physical graph with $\nabla f(0)=0$, $\operatorname{Lip}(\nabla f)\le B$, half-turn, harmonic pair $U$, $C^{1,\alpha}$ regularity with $A=dU(0)$ invertible, and admissible paired local graph replacements in the cited results. As there, $U$ is a diffeomorphism to the disk and its boundary values prescribe the marking. Use the same $Q_j,\omega_j$, $j\ge1$, with every off-diagonal even monomial component repeated infinitely often. Now take
$$
 \ell(r)=1-\log r,\quad \beta_j=1-\frac1{j+1},\qquad
 P_j(z)=Q_j(z)+2^{-j}\ell(|z|)^{-\beta_j} F(z),
 \qquad F(z)=\cos(2\arg z).
$$
Set $P_j(0)=0$. Define
$$
 R_j=E-2\pi+A_*^{-1}\int P_j(U)\,dA_h,\qquad
 \mathcal F=\tfrac12\sum_j\omega_j R_j^2 .
$$
Here $h$ is the actual induced metric, $E$ the harmonic pair energy and $A_*>0$ fixed. The new added terms have zero mean on each circle, and suprema at most $2^{-j}$. The repeated-test and dominated convergence argument of the single-pole theorem therefore gives exactly the same zero set, a radial conformal metric in the prescribed harmonic coordinates. The first and second derivatives of the added terms are bounded by absolute constants times $2^{-j}|z|^{-1}$ and $2^{-j}|z|^{-2}$, respectively, since $0<\beta_j<1$.

In particular the odd Hardy estimate and local variation calculation there apply verbatim. With
$$
 \Phi=A_*^{-1}\sum\omega_j R_j P_j,\qquad c=\sum\omega_j R_j,
 \qquad -\Delta_h Z=\nabla\Phi(U),\quad Z|_{\partial}=0 ,
$$
the first-order stress in covariant components is
$$
 S=\Phi(U)h-2c(dU^TdU)^\circ+2\operatorname{sym}(dU^TdZ)^\circ .
$$
The variation for a metric change $\gamma$ of size $O(r^2)$ supported in a fixed multiple of the radius $r$ ball from one of the paired replacements is $\tfrac12\int S:\gamma\,dA_h+o(r^4)$. This includes the equivariant interior coordinate adjustment in the tangent-graph argument. We show that for a nonzero objective this stress has a divergent leading term which is constant, traceless and nonzero after normalization.

## Accumulation of the first harmonic of the adjoint source

Suppose $j_0$ is the first nonzero residual. Put
$$
 d_j=A_*^{-1}2^{-j}\omega_j R_j,\quad
 b(L)=\sum d_j L^{-\beta_j},\quad
 T(r)=\ell(r)^{1-\beta_{j_0}}.
$$
Then $b'(L)=O(L^{-1-\beta_1})$ and for any fixed sufficiently small $a>0$
$$
 \lim_{r\downarrow0}\frac{1}{T(r)}
 \int_{2r}^a b(\ell(s))\frac{ds}{s}
   =\frac{d_{j_0}}{1-\beta_{j_0}} .
$$
Indeed the entire tail after the first nonzero term is $O(L^{-\beta_{j_0+1}})$. Write $\theta$ for the unit direction of $y=s\theta$ and $g(\theta)=\nabla F(A\theta)$, with gradient in the target. In local Lebesgue measure the adjoint equation reads
$$
 -\Delta Z=s^{-1} b(\ell(s))g(\theta)+e(y)+\operatorname{div} V,
$$
$$
 |e|\le C\left(s^{\alpha-1}+s^{-1}\ell(s)^{-1-\beta_1}\right),
 \qquad |V|\le Cs^2 |dZ|.
$$
In fact $U(y)=Ay+O(s^{1+\alpha})$, $\ell(|U|)-\ell(s)$ is bounded and the derivative on the radial factor has the second bound in $e$. The error in the angular derivative uses the Hessian bound and the comparability $|U|\asymp s$. The graph metric differs from Euclidean by $O(s^2)$.

Use the potential $-(2\pi)^{-1}\log|x|$ with the data cut off in a small ball. The remaining local harmonic function has bounded gradient near the center. On $|x|\le r$, the contribution to the gradient from the first two source terms on $|y|\le2r$ is bounded in rescaled $L^2$ uniformly in $r$. Indeed after scaling it is dominated by
$$
 C\int_{|v|<2}\frac{dv}{|x/r-v|\,|v|}
 \le C'(1+|\log|x/r||).
$$
For the inequality split at $2|x/r|$ and scale the inner disk once more. On the outer region the error $e$ contributes a bounded gradient since the bound for $|e(s\theta)|$ is integrable in $ds$. Replacing the gradient kernel there by its value at $x=0$ costs $O(r\int_{2r}^a ds/s^2)=O(1)$ for the main term. That value is $\theta/(2\pi s)$. For $\operatorname{div} V$ the global gradient operator has $L^2$ norm at most one by its Fourier multiplier, so the rescaled inner contribution is bounded by $Cr\|dZ\|_2$. The outer part is bounded by $C\int |dZ|$ on the cutoff ball. Terms from the cutoff away from zero have bounded gradient near zero.

Consequently, in $L^2(B_1)$,
$$
 \frac{dZ(r\,\cdot)}{T(r)}\longrightarrow
 \frac{d_{j_0}}{1-\beta_{j_0}}D,\qquad
 D=\frac1{2\pi}\int_0^{2\pi} g(\theta)\otimes\theta\,d\vartheta,\qquad
 \theta=(\cos\vartheta,\sin\vartheta).
$$
The same assertion holds on each fixed ball by changing $r$ by a constant factor.

## No invertible polar differential can remove this coefficient

Homogeneity gives $A^Tg(\theta)=\theta^\perp\partial_\vartheta F(A\theta)$. Integrate by parts to find
$$
 A^TD=\frac1{2\pi}\int_0^{2\pi}F(A\theta)
 (\theta\otimes\theta-\theta^\perp\otimes\theta^\perp)\,d\vartheta.
$$
This matrix is symmetric and traceless. To see it is nonzero, first assume $\det A>0$. In complex notation $A z=u z+v\bar z$ with $|v|<|u|$. For $w=e^{2i\vartheta}$ and $q=v/u$ one has
$$
 e^{2i\arg(A\theta)}=\frac{u}{\bar u}\frac{w+q}{1+\bar q w}.
$$
The coefficient of $w$ is $(u/\bar u)(1-|q|^2)$, and there are no negative powers. Its real part as a function on the circle therefore has a nonzero second harmonic in $\vartheta$. These two real Fourier components are precisely the diagonal and off-diagonal tests above. If $\det A<0$ precompose with conjugation, which only reflects the angle in the integral and conjugates the resulting real matrix by a reflection.

It follows, also after raising indices and including the area density, that
$$
 \frac{S(r\,\cdot)}{T(r)}\longrightarrow
 S_*=\frac{2d_{j_0}}{1-\beta_{j_0}}A^TD
 \quad\text{in }L^2_{\rm loc}.
$$
All bounded terms disappear and the coefficients multiplying the adjoint converge locally uniformly. Thus $S_*$ has a negative eigenvalue.

## A single test location

Take any tangent graph along radii $r_i$ with a strict differentiability point $p\ne0$ as in the statement. Use the inner scale $\delta$ at $p$ and the opposite reflected ball in the [two-scale replacement](./R940-all-tangent-graphs-at-the-pole-must-saturate-the-same-open-sector-if-the-physical-disk-defect-is-positive.md#perturbations-at-two-scales). For fixed test $\psi$ and sufficiently small $\delta$, the two added metric changes in the first ball, at physical argument $r_i y$, have the form
$$
 r_i^2\left(2a_\psi^2\delta^2\, d\psi((y-p)/\delta)^{\otimes2}
             +o(\delta^2)+o_i(1)\right)
$$
with $a_\psi>0$ independent of the scales, and the reflected change on the other ball. Here the differential is taken in the test variable. This is exactly where strictness is needed. The replacements can be taken in any allowed fixed small convex fraction as before. Divide the added minimum inequalities by $r_i^4 T(r_i)$ and first let $i\to\infty$, using the strong stress limit, bounded rescaled changes and the fixed support. Dividing by $\delta^4$ and letting $\delta\to0$ gives
$$
 \int S_*(d\psi,d\psi)\ge0
$$
for every smooth test compactly supported in the half unit ball. A cutoff times $\sin(k\xi\cdot y)/k$ and passage to the limit give $S_*(\xi,\xi)\ge0$ for every $\xi$. This contradicts the negative eigenvalue.

In particular, if the minimum is positive then every tangent graph has Hessian operator norm $B$ almost everywhere on the whole plane. For each fixed bounded ball of positive radius the mean squared operator norm of the original rescaled Hessians must then tend to $B^2$. Otherwise take a tangent subsequence on which it stays smaller by a fixed amount, and apply weak lower semicontinuity of the convex squared norm to its distributional Hessian limit. This is a necessary condition for the positive minimum, not a proof that it cannot occur. Quadratics with saturated Hessian are themselves possible tangent graphs of admissible graphs under the local budget alone. A physical class excluding this alternative at a minimizer, regularity of a zero and the closed-surface requirements remain to be proved.
