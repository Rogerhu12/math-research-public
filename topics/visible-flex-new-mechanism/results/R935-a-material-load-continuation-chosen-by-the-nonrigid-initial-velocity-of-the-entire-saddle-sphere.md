# A material-load continuation chosen by the nonrigid initial velocity of the entire saddle sphere

Keep the complete [fixed initial stadium with a saddle across both shoulders](R935-a-negative-curvature-band-through-both-stadium-shoulders-and-finite-ruled-bendings.md), with its original material coordinates, marks and initial diameter. The spatial path starts at this exact position. Its eight witness velocities are chosen together with all the intervening material. There is no prescribed opposition of the two faces, fixed relative cap pose or target final shape. The previous spin branch identifies material sites on which to keep testing the new family.

For centroid-subtracted positions $x_i$ with affine span $\mathbb R^3$, centroid-subtracted velocities $v_i$, and normalized positive weights $w_i$, let
$$
 d(t)^2=\min_{Q\in O(3)}\sum_i w_i\,|x_i+t v_i-Qx_i|^2.
$$
Then
$$
 \lim_{t\to0}\frac{d(t)^2}{t^2}
 =\min_{\Omega^T=-\Omega}\sum_i w_i\,|v_i-\Omega x_i|^2.
$$
To see this, the identity rotation gives $d(t)=O(|t|)$. For a minimizing $Q_t$ the weighted residual bound gives $\sum w_i|(I-Q_t)x_i|^2=O(t^2)$. The covariance $\sum w_i x_ix_i^T$ is positive definite, so $Q_t-I=O(|t|)$ in matrix norm. In particular the negative determinant component stays away for all sufficiently small $t$. Every limit of $(Q_t-I)/t$ is skew symmetric by orthogonality. This gives the lower bound on the limit. Testing $Q_t=\exp(t\Omega)$ gives the reverse bound. Translating both frames to their centroids removes all constant velocities. An arbitrary differentiable family with these initial velocities gives the same limit, since its remainder is $o(t)$.

For the actual eight points label the four cardinal positions on the upper face first and those on the lower face second, in the order east, north, west, south. Their horizontal radius is $r=13/10$, their heights are $\pm401/500$ and their initial shear contribution vanishes. A further exact lower bound during any finite spatial displacement is
$$ d(t)\ge\frac{\|N Y(t)\|_F}{\sqrt{32}},\qquad
N=\begin{pmatrix}
1&-1&1&-1&0&0&0&0\\
0&0&0&0&1&-1&1&-1\\
1&0&-1&0&-1&0&1&0\\
0&1&0&-1&0&-1&0&1
\end{pmatrix}.
$$
Indeed $N$ annihilates every affine function of the actual initial positions and $NN^T=4I$. Orthogonal projection of the eight vector residuals onto its four row directions gives the inequality. The unrestricted rigid fit retains all components, including velocity components discarded by this affine test. For the earlier opposite quarter turns this extra lower bound is $r$ and their true eight-point registered RMS is $\sqrt{2}\,r$.

The initial finite search forms a matrix $A$ from all three first-form differentials and from the [round-sphere trace and force rows](R940C-a-scalar-normal-force-for-the-full-physical-position-on-the-fixed-material-sphere.md). On the material annulus with spherical coordinates $\sigma=\pi u/5$, $p$, let $b=d\sigma^2+\sin^2\sigma\,dp^2$. Both shapes are compared with the same $b$. In particular their tangential Laplacian forces are subtracted as $\langle\Delta_bY,dY\rangle-\langle\Delta_bX_0,dX_0\rangle$. The actual metric and curvatures at both transverse material poles are tested in separate regular charts. The two auxiliary force components are evaluated away from the coordinate poles. The training uses the values and derivatives of one common spatial polynomial and compactly supported spatial fields.

Let $B$ be the true eight-point velocity map with its six rigid velocities projected out. The search considers the singular values of $B(A^TA+\epsilon^2I)^{-1/2}$ in a coefficient space orthogonal to the six rigid motions at those eight points. It reports the near-null strain and force on a second mesh and the residual of the six known rigid generators separately. Enlarging the dictionary adds physical fields on both sides of the negative-curvature collar and the mixed second-order saddle corrections from the [two-function saddle inverse](R935-two-independent-saddle-bendings-and-a-spatial-correction-for-all-three-metric-errors.md). Redundant columns, the regularizing scale and sampling may affect the small singular values. Only a genuine integrable global velocity could continue to an exact family.

For the actual load we choose both signs of several near-null directions and solve for a finite increment using the full weighted eight-point $O(3)$ registration at the candidate. At every subsequent load the shape is corrected against the initial metric, the whole signed sphere geometry, cross-time chords and the registered amplitude. The preceding points of a retained trajectory are fixed. Between successive states all actual positions follow a common convex combination with the physical clock $10s^3-15s^4+6s^5$, so the closed family is $C^2$ in time. At every material test point the complete interpolation obeys the [finite time Gram identity](R940B-a-quadratic-spatial-departure-from-the-stationary-B11-metric.md). A stationary predecessor does not contribute an extra accepted change. The greatest load tested, the actual endpoint discrepancies and the feasibility of its whole trajectory are reported independently.
