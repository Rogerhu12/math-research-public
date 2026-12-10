# Two independently affine endpoint surfaces and the two signs of a rigid alignment

At the same marked material points, let $X_i,Y_i$ be centered initial and terminal positions with nonnegative weights of sum one. Write $S_0=\sum w_iX_iX_i^T$, $S_1=\sum w_iY_iY_i^T$ and $C=\sum w_iY_iX_i^T$. Give the two physical endpoints independent positive matrices $P_0,P_1$ and apply their positive square roots to the positions. For a sign $s$ put $A=P_1$, $B=CP_0C^T$, and $D=P_1^{1/2} C P_0^{1/2}$. The squared least weighted displacement after translations and orthogonal alignments of sign $s$ is
$$
 m_s=\operatorname{tr}(P_0S_0+P_1S_1)-2\|D\|_*+
              4\,\mathbf 1_{s\det C<0}\,\sigma_{\min}(D).
$$
This follows by centering and the singular value decomposition. When $C$ is singular the last term is zero on both sheets. Different marked clouds and weights may be used for the two signs.

For any fixed $Q\succ0$, the factorization $D=(P_1^{1/2}Q^{1/2})(Q^{-1/2}CP_0^{1/2})$ and Frobenius square completion give $2\|D\|_*\le\operatorname{tr}(AQ+BQ^{-1})$. Define the affine lower term
$$
 L=\operatorname{tr}\{P_0(S_0-C^T Q^{-1} C)+P_1(S_1-Q)\}.
$$
On the sheet with $s\det C\ge0$, $L\ge d^2$ suffices. On the opposite sheet it suffices to have
$$
 L+4t\ge d^2,\qquad
 \begin{pmatrix}P_1&tI\\tI&CP_0C^T\end{pmatrix}\succeq0,\qquad t\ge0 .
$$
The Schur complement shows that the largest allowed $t$ is exactly $\sigma_{\min}(D)$. These are convex constraints in the **two** physical matrices and $t$. At any positive base pair with nonsingular $C$, choose $Q$ solving $QAQ=B$ and the maximal $t$. The lower value then equals the true signed error. At a singular $C$ a strictly positive regularization of $Q$ retains validity. This extends the [fixed-initial, unsigned trace bound](R940-global-world-affinities-give-convex-full-metric-constraints-and-a-continuous-relative-reach-certificate-on-the-marked-torus.md).

For a linear-inequality exchange one can test $t=\max(0,(d^2-L)/4)$. A negative block eigenvector $(u,v)$ necessarily has $u\cdot v<0$ if $t>0$. Substitution of $(d^2-L)/4$ in its supporting Rayleigh row gives a valid affine necessary cut for the two sufficient constraints even where this substituted value is negative. Indeed it is always a lower bound on the admissible $t$, and the coefficient of $t$ in that row is negative.

The torus implementation fits the two measured sign-specific covariance matrices. Final bounds use interval endpoint positions and the independently reconstructed quaternion quadratic on each sheet. The full diameter and unmarked image margins are checked separately. All scalar and matrix cuts used to choose the world are design constraints until the independent endpoints and geometric gates of that particular world return.
