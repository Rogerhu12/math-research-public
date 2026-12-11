# R2273. Small ambient strains of the fourth-level sphere preserve the whole normal tube

**Proved.** Fix any continuous fourth-level convex motion $P_t$ of R2171, R2175 and R2257 with its original material sphere, full time interval and initial metric $g_*$. Let $Q_t$ be any continuous real symmetric matrix path satisfying
$$
 Q_0=I,\qquad (1-r)I\preceq Q_t\preceq(1+r)I,\qquad r=96\cdot10^{-9}.
$$
Then $Y_t=Q_t^{1/2}P_t$ has the same initial sphere and metric, and satisfies the whole-material whole-time relative Gram bound $0.966$ ppm, full-time reach $>.330795$, $\delta_{\rm mat}>.2 D_0$ and $\delta_E>0$. Its embeddings depend continuously on time in spatial $C^2$. The three principal-axis squared stretches can therefore be optimized as physical changes of all the material positions.

**Proof of the global bounds.** Write $A_t=Q_t^{1/2}$. R2171 bounds the bilinear form of $P_t$ between $(1-e)g_*$ and $(1+e)g_*$ for $e=.869\cdot10^{-6}$. The pulled-back form of $Y_t$ therefore lies between $(1-r)(1-e)g_*$ and $(1+r)(1+e)g_*$. Both relative errors are below $.966\cdot10^{-6}$. The positive square root is continuous in the matrix norm and all $A_t$ are invertible, yielding the asserted $C^2$ continuity and embeddedness.

For any invertible linear $A$ and closed $C^2$ surface $S$, Federer's tangent-space characterization of reach gives
$$
 \operatorname{reach}(AS)\ge
 \frac{\sigma_{\min}(A)^2}{\sigma_{\max}(A)}\operatorname{reach}(S).
$$
Indeed its infimum has numerator squared chord length and denominator twice the distance of the chord to the tangent plane. The former increases by a factor at least $\sigma_{\min}^2$ and the latter by a factor at most $\sigma_{\max}$. A chord in its tangent plane imposes no finite constraint. See Herbert Federer, *Curvature measures* (1959), Theorem 4.18. R2257 and the spectral bounds give reach at least $.3308(1-r)/\sqrt{1+r}>.330795>.1D_0$, using $D_0<3.30795$.

At each time, translation allows one to apply $A_t$ about any point of $P_t(M)$ without changing either rigid-motion quotient. When $\operatorname{diam} P_t(M)\le2D_0$, corresponding positions then differ by at most $2D_0\Vert A_t-I\Vert\le2D_0r$. The triangle inequality in both rigid-motion quotients transfers the two R2175 lower bounds $.6633345$ and $.0650345$ with loss at most $2D_0r$ if this diameter condition holds throughout. If some diameter exceeds $2D_0$, the new diameter at that time exceeds $2\sqrt{1-r}D_0$; the diameter difference divided by two alone gives both quotient lower bounds $>(2\sqrt{1-r}-1)D_0/2>.2 D_0$. This proves the displacement assertions.

**Optimization at fixed time.** For any unit material tangent $u$ in $g_*$, write $v=dP_t(u)$. Its new relative squared length error is exactly $v^TQv-1$. The full relative spectral error is the supremum of its absolute value over the unit material tangent bundle. It is convex and continuous in $Q$. The sphere and fixed metric have the coordinate mirror symmetries preserved by these fourth-level fields. For each ambient sign reflection $S$, the corresponding material isometry permutes the unit tangents, so the objective is invariant under $Q\mapsto S^TQS$. Averaging over all coordinate sign reflections annihilates the off-diagonal entries. The box constraint and the objective sublevel are convex, so the diagonal average is feasible with no larger error. This applies to the entire material bundle or to any reflection-invariant test set. An arbitrary invertible affine map with squared singular values in the box has the same error as the positive square root of its Gram matrix, by polar decomposition. Translation does not change differentials.

In the reduced variables $q_k=Q_{kk}-1$ the optimization uses the scalar bands
$$
 -\epsilon\le |v|^2-1+\sum_{k=1}^3v_k^2q_k\le\epsilon,\qquad |q_k|\le r .
$$
More explicitly, write $c=|v|^2-1$ and $b=(v_1^2,v_2^2,v_3^2)$. Any selected unit material tangents with ambient images $v_j$, signs $s_j=\pm1$ and weights $a_j\ge0$ summing to one give the lower bound
$$
 \min_{|q_k|\le r}\sup_u\left|c+b\cdot q\right|\ge \sum_j a_js_jc_j-r\left\|\sum_j a_js_jb_j\right\|_1.
$$
This follows by summing the signed scalar inequalities, then minimizing over the cube. It gives a test requiring only selected material points.

If the scalar bands are infeasible at fixed time, there is a certificate with at most four half-spaces in three real dimensions, including any necessary box half-spaces. Compactness of the box first gives a finite infeasible subsystem, then the finite Helly theorem gives four. Conversely, if at every time some feasible diagonal coefficients attain error strictly below $\epsilon$ and $q=0$ works at time zero, a continuous selection with the same strict target exists. For fixed coefficients the objective is continuous in time by compactness of the unit bundle and continuity of $dP_t$. Local time intervals on which one vector works cover $[0,1]$. Choose the zero vector near zero and restrict the other intervals away from zero; take a finite subordinate partition of unity. The convex combination stays in the box and each scalar band, and equals zero at zero.

The allowed strain changes the physical image, so R2179's three-contact lower bound for the original three-direction convex family does not price this enlarged family. The statements above do not assert feasibility at solver tolerance.