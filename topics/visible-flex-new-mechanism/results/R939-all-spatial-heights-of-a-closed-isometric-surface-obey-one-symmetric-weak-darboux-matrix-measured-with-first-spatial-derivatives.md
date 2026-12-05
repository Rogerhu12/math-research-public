# All spatial heights of a closed isometric surface obey one symmetric weak Darboux matrix

Let $(M,g)$ be a surface with a $C^2$ metric and Gaussian curvature $K$, and let $F:M\to\mathbb R^3$ be $C^2$. The test $\phi$ is $C^2$ and compactly supported in a chart or in the interior of $M$; on a compact boundaryless surface it can be any global $C^2$ function. Put $P=dF$ in a material chart, and set
\[
 W_\phi=\nabla_g^2\phi-(\Delta_g\phi)g+3K\phi g,\qquad
 J_\phi(F)=\int_M\left[P\,g^{-1}W_\phi g^{-1}P^T-2K\phi I_3\right]\,dA_g .
\]
For each unit vector $n$ in space and $z=n\cdot F$,
\[
 n^TJ_\phi(F)n=2\int_M\phi\left[\det\nolimits_g\nabla^2_g z-K(1-|dz|_g^2)\right]\,dA_g. \tag{1}
\]
Consequently exact isometry to $g$ gives $J_\phi(F)=0$. Vanishing of $J_\phi$ for every test is equivalent to the scalar Darboux equations for all fixed spatial height directions. The fixed-metric requirement still includes the equality $P^TP=g$.

To prove (1), form the contravariant tensor $U=\nabla z\otimes\nabla z-|\nabla z|^2g^{-1}$. Taking its divergence once gives $(\Delta z)\nabla z-(\nabla^2 z)^\sharp\nabla z$. Taking divergence again and using $\operatorname{Ric}=Kg$ gives
\[
 \operatorname{div}\operatorname{div}U
   =(\Delta z)^2-|\nabla^2z|^2-K|dz|^2
   =2\det\nolimits_g\nabla^2z-K|dz|^2 .
\]
Twice integrating by parts gives (1), since contracting $U$ with $\nabla^2\phi$ supplies the first two terms of $W_\phi$. The $C^2$ formula follows by local smoothing of the scalar function or distributional integration by parts. For an exact isometric immersion with normal $N$, $\nabla^2_g z=(n\cdot N)\mathrm{II}$ and $1-|dz|_g^2=(n\cdot N)^2$. Gauss's equation gives the asserted vanishing. An orientation change leaves both sides unchanged. When $\phi=1$ on a closed surface, the identity gives the global directional condition $\int K|dz|^2\,dA_g=\frac23\int K\,dA_g$ for an exact isometry.

## References induced by a $C^2$ immersion

For the spindle and, more generally, any compact smooth material surface carrying a $C^2$ reference immersion $F_0$, set $g=dF_0^TdF_0$. This $g$ is $C^1$. In this case take $K$ to be the continuous extrinsic Gaussian curvature of $F_0$, calculated from its first and second fundamental forms. Smooth immersions $F_{0,j}$ can approximate $F_0$ in $C^2$ by smoothing in charts and patching with a partition of unity. Compactness and the positive minimum singular value preserve immersion for sufficiently large $j$. For $g_j=dF_{0,j}^TdF_{0,j}$ we have $g_j\to g$ in $C^1$, the Christoffel symbols converge uniformly on compact charts and $K_j\to K$ uniformly by the extrinsic Gauss formula. Both sides of (1), applied first to $g_j$, converge to exactly the displayed expressions for $g$, for arbitrary fixed $C^2$ test functions and heights. The same argument works locally for compactly supported tests.

If a second $C^2$ immersion $F$ induces exactly $g$, its continuous extrinsic curvature also equals $K$. To see this without differentiating $g$ classically twice, form a local oriented orthonormal frame for $g$ by Gram–Schmidt in a fixed coordinate frame. Its continuous connection one-form depends continuously on the metric in $C^1$. For each smooth approximation just used, its distributional exterior derivative equals the signed curvature two-form, with the fixed frame convention. Passing to the limit identifies $K\,dA_g$ uniquely from $g$. Performing the same approximation for $F$ gives the same connection and distributional two-form. Since both extrinsic curvature densities are continuous, they agree pointwise. The proof of vanishing and the quadrature subtraction therefore apply to a $C^2$ induced reference without any extra third derivative of the physical surface.

## Actual finite Cartesian changes and quadrature

Write $\widehat W=g^{-1}W_\phi g^{-1}$ and $D=dV$ for a physical change $F_\lambda=F+\lambda V$. Its matrix changes by exactly
\[
 J_\phi(F_\lambda)-J_\phi(F)=
 \lambda\int\left(D\widehat W P^T+P\widehat W D^T\right)dA_g+
 \lambda^2\int D\widehat W D^T\,dA_g .
\]
These are full symmetric three-dimensional matrices. The mixed entries retain information about pairs of spatial axes. Only first derivatives of the unknown physical shape enter either coefficient. The test Hessian uses the fixed reference connection, and $K$ comes from that same reference. The actual metric, extreme principal curvatures and global opposite-ball constraints must still be tested on the resulting physical candidate.

If the reference is induced by a known initial immersion $F_0$, its continuum matrix vanishes. A finite material mesh generally has nonzero raw quadrature $J_\phi^h(F_0)$. Saving that raw error on each mesh exposes its numerical accuracy. Evaluating $J_\phi^h(F_t)-J_\phi^h(F_0)$ on exactly the same samples cancels the initial quadrature bias; its error at other times still depends on the changing integrand. Subtraction alone provides no interval enclosure. The [spindle kernel](../scripts/r939_integrate_the_full_three_dimensional_weak_darboux_matrix_and_move_the_spindle_with_its_actual_metric_and_curvature.py) integrates compact radial tests and angular sine/cosine modes on five periodic triangulations, and fits their matrix variations together with the measured fixed-reference metric, curvature and rolling-ball constraints.
