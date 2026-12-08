# Orthogonal area circles of a fixed physical hemisphere

Let a positive physical material chart on the punctured disk have area form $dM\,du$ and tensor $(a,b;b,c)$ with $ac-b^2=1$. The genuine cylindrical collar has chart $F=\Gamma(Ru)+y e_y$ with $|\Gamma'|=1$. Write $A$ for area divided by $2\pi$, increasing toward the equator. The scale and angle origin of the prescribed collar are fixed. The chart coefficients can be reconstructed directly from the material tangents as in [the complete original-material registration](R940-the-actual-polar-Jacobi-area-and-the-literal-product-seat-have-a-complete-relative-area-registration.md).

In circumferential material angle $\alpha$ let $Y(A,\alpha)=(M,u)$, $p=M_\alpha$, $q=u_\alpha$ and $s=ap^2+2bpq+cq^2>0$. Orthogonality and area normalization specify the entire vector derivative:
$$
Y_A=((bp+cq),-(ap+bq))/s .
$$
Indeed $\langle Y_A,Y_\alpha\rangle=0$ and $\det(Y_A,Y_\alpha)=1$. On the prescribed open product strip $Y=(M_e+A-A_e,\alpha)$ in native longitude. The curvature profile and the radial metric beyond the strip are free in this equation.

On every regular solution the physical metric is $s^{-1}dA^2+s\,d\alpha^2$. Every genuine intrinsic circle action extending this collar has such normalized coordinates. Conversely, on an annulus covered once, independence of $s$ from $\alpha$ makes all angle translations intrinsic isometries. A complete hemisphere also requires coverage, collapse to one regular pole, and smooth extension there. The best radial scalar for that particular positive orbit, in the maximum absolute log eigenvalue, is $s_0=\sqrt{\max(s)\min(s)}$ and its residual is $\frac12\log(\max(s)/\min(s))$. This is a test in the canonical orthogonal area registration. Alternative near-isometries may have nonzero shear or area distortion.

### Uniqueness, with its regularity assumptions

Write $v=Y_\alpha$, and $I$ for oriented right-angle rotation in the physical tangent plane. The circle velocity is $H(Y,v)=\pm Iv/|v|^2$. At fixed $Y$, in any physical orthonormal frame,
$$
D_vH=\frac{\pm I}{|v|^2}(1-2\hat v\otimes\hat v).
$$
This self-adjoint operator has eigenvalues $\pm |v|^{-2}$. For two classical $C^2$ solutions initially equal, split the equation for their difference by first varying $v$ at fixed first base point, then varying the base point. The tangent segment stays away from zero locally by continuity. Its averaged $v$ derivative is self-adjoint for the first base metric. On a compact regular interval the coefficient and its first angular derivative are bounded, using the $C^1$ metric coefficients and the $C^2$ solution bounds. The base-point variation is bounded by a constant times the difference. Integration by parts in periodic $\alpha$ thus bounds the time derivative of the squared metric $L^2$ norm of the difference by a multiple of itself, in either time direction. Grönwall's inequality gives equality first locally, then by continuation over compact regular subannuli. This argument is a uniqueness statement where such solutions exist.

### Curvature and compactness checks

For a sufficiently smooth immersion and regular solution the orthogonal metric curvature formula gives
$$
-2K=s_{AA}+(s^{-1})_{\alpha\alpha},\qquad \overline{s}''(A)=-2\overline{K}(A).
$$
The averages sample the physical Gaussian curvature on the entire evolved material orbit. At an initial flat orbit $\overline{s}=R^2$ and $\overline{s}'=0$. Integrating the physical curvature twice therefore checks the orbit field without prescribing the radial metric. Agreement of only the averages leaves the angular part open.

For one *fixed* compact physical sphere a rigorous angle variation on any verified regular annulus also prevents the infimum of all seated radial distortions from being zero, under the following additional regularity. Assume distance isometries extending the collar are classically differentiable to the order needed to act on the above solutions on that regular annulus, as for smooth Riemannian metrics. Fix $\theta=\alpha_2-\alpha_1$ such that the two values of $s(A,\cdot)$ differ. If seated registrations had tensors within $1\pm\epsilon_j$ of any positive radial targets with $\epsilon_j\to0$, conjugate each radial translation by this same angle into a self-map of the one physical sphere. The maps and their inverses are $\sqrt{(1+\epsilon_j)/(1-\epsilon_j)}$-Lipschitz and have exactly the fixed prescribed action on the open waist. Uniform compactness of both maps and inverses gives a limiting onto distance isometry with that action. It must preserve the regular circle evolution by uniqueness, so it preserves $s$ after the same angular shift. This contradicts the specified variation. There is no numerical lower bound at one ppm in this argument.

The input is the tenth actual physical cap in artifact **16209827962**. Source **5507660416a5eabd49cdc456633d4cdcfc5de42e**, blob **15879eb279b45d40afae6839172b0020522f9045**, trigger **416f64dce1a3a2ad745a79a80fe47c4ff1b70198**, run **48150339984**. The source uses two independent angular and radial grids and compares whole circles at matching fractions of true area.

The original job 147775449136 completed on both meshes (artifact 16210388740, 2865281 bytes, SHA-256 3241e072d2fbadade06220faf07a813fbba87eb68609759b6d94193da7f12e32). The first 0.01 log crossing occurs near $A=11.068883$ on both. The first 0.10 crossing is near $A=10.042987$ on the finer mesh. Near the apparent polar endpoint the mean-curvature-flux identity has errors exceeding 400 on both meshes and the recovered native angular speed changes sign. Those late discrete orbits give no continuous lower bound or pole coverage. A separate exact collar calculation retires this fixed physical joining ring.
