# Weak signed mean-curvature moments detect material-scale motion near a fixed sphere metric

For exact isometries of a smooth sphere, [R940B11](R940B11-one-mean-curvature-field-on-the-fixed-material-sphere-and-recovery-of-the-full-position.md) already bounds the full labelled displacement by an explicit multiple of the $L^2$ distance of the signed mean curvatures, allowing both rigid parities. It also gives the distributional inversion of the trace-free Codazzi tensor on the sphere. We use that uniqueness here. The additional conclusion concerns **two moving sequences** with only $C^0$ control of their first forms and *weak* convergence of their scalar curvature difference. There is no given rate and no derivative assumption on either first-form error.

Fix a closed oriented material sphere with a positive $C^1$ metric $g$. Suppose $X_j,Y_j$ are $C^2$ immersions. Both their first forms converge uniformly relatively to $g$, and their principal curvatures have absolute value bounded by a common constant $B$. A uniform positive reach of embedded images suffices for this second hypothesis. Let the scalar $H$ denote one half the trace of the second form, with normal induced by a single material orientation. Suppose there is one sign $\epsilon_j\in\{-1,1\}$ per comparison such that, as distributions on the fixed material sphere,
$$
 (H_{Y_j}-\epsilon_j H_{X_j})\,dA_g\ \longrightarrow\ 0 .
$$
Then the labelled Euclidean displacement tends to zero,
$$
 \inf_{Q\in O(3),\,c\in\mathbb R^3}\sup_{p\in M}|Y_j(p)-QX_j(p)-c|\ \longrightarrow\ 0 .
$$
In particular a fixed positive labelled amplitude cannot be maintained by moving its signed-mean-curvature difference entirely into vanishing material scales while the two first forms converge and the curvature bounds hold.

## Compactness without differentiating any metric error

Consider a subsequence. After passing further, make its sign constant. If that sign is negative apply a fixed ambient reflection to every $X_j$ of this subsequence. Its induced oriented normal changes by the negative of the reflected normal, so its oriented $H$ changes sign. This preserves all distances modulo the full rigid group. Translate each immersion so the same material basepoint maps to the origin. The maps are uniformly Lipschitz in $g$. In addition
$$
 |dN_{X_j}(v)|\le B\,|dX_j(v)|,\qquad
 |dN_{Y_j}(v)|\le B\,|dY_j(v)| .
$$
Pass to subsequences converging uniformly for both positions and both normals. Their derivatives converge weak-star in $L^\infty$ and the limit normals are Lipschitz.

For one sequence write its position $Z_j$, limit $Z$, induced metric $h_j$ and oriented normal limit $N$. In a positive coordinate chart,
$$
 \partial_1Z_j\times\partial_2Z_j=\sqrt{\det h_j}\,N_{Z_j}
       \longrightarrow\sqrt{\det g}\,N \quad\hbox{uniformly}.
$$
On the other hand each component of the left side converges in distributions to the corresponding Jacobian of $Z$. Indeed $dZ_j^a\wedge dZ_j^b=d(Z_j^a dZ_j^b)$ and the product inside this distributional derivative passes to the limit by uniform convergence of positions and weak-star boundedness of the first derivatives. It follows that $Z$ has area scale exactly one relative to $g$ almost everywhere. The limiting $Z$ is $1$-Lipschitz in $g$ because the Lipschitz constants of $Z_j$ tend from above to at most one. Both of its tangent singular values relative to $g$ are at most one and their product is one, hence both are one. Thus $Z^*I=g$ almost everywhere, and convergence of the $L^2(g)$ norms of $dZ_j$ gives strong $L^2$ convergence of the derivatives. The argument applies to $X_j$ and $Y_j$ separately.

Both signed mean-curvature sequences are bounded in $L^\infty$. Pass to weak-star limits; the distributional hypothesis makes them one common $H$ after the reflection. Use the convention $B_{ij}=N\cdot\partial_{ij}Z$. Then the weak position equation is $\Delta_{h_j}Z_j=2H_{Z_j}N_{Z_j}$. Its divergence-form left side passes to $\Delta_g Z$ using convergence of the coefficient density $\sqrt{\det h_j}\,h_j^{-1}$ in $C^0$ and boundedness of $dZ_j$. In the right side both the area density and the normal converge uniformly, so only weak convergence of $H_{Z_j}$ is needed. Both limits solve $\Delta_gZ=2HN$ for their own limit normal.

For completeness, the fixed $C^1$ elliptic metric gives $Z\in W^{2,p}_{\rm loc}$ for each finite $p$ from this equation and its bounded right hand side. This follows either by the interior elliptic estimate for Lipschitz principal coefficients, or first by the $W^{2,2}$ difference-quotient estimate in divergence form and then the nondivergence $W^{2,p}$ estimate, since $dZ$ is already bounded. In particular $dZ$ is continuous, the exact metric equality holds everywhere and $N$ is its actual oriented normal. Each weak second form is bounded: $B_{ik}=-\partial_iZ\cdot\partial_kN$ and $N$ is Lipschitz. It has weak Codazzi for $g$. One may derive this in each coordinate chart by forming a $W^{1,p}$ adapted orthonormal frame from $dZ,N$, $p>2$, and taking the off-diagonal entries of the flat frame identity $d(E^\top dE)+(E^\top dE)\wedge(E^\top dE)=0$ in distributions. The products are locally integrable, and the identity follows by weak product rules, or by smooth approximation of the frame and its inverse.

## Uniqueness and finitely many scalar tests

The difference of the limiting second forms is symmetric, trace-free and Codazzi in distributions, since the limiting signed mean functions agree. Its Hopf coefficient is weakly holomorphic in isothermal coordinates and hence holomorphic. This weak assertion also holds for the fixed $C^1$ metric used here: locally one can take harmonic coordinates $u$ with $du\ne0$ and its conjugate $dv=*du$, which are $W^{2,p}$ for every finite $p$ on a smaller chart; the conformal factor has $W^{1,p}$ regularity. The trace-free Codazzi equations reduce by cancellation of the conformal connection terms to the distributional Cauchy–Riemann equations. The sphere has no holomorphic quadratic differential, so the two limiting second forms agree. The relative proper frame carrying one pair of tangent columns and normal to the other has weak derivative zero by the Gauss–Weingarten equations. It is one constant rotation on the connected sphere. The limiting positions therefore differ by that rotation and a translation. Uniform convergence gives the asserted labelled displacement along the chosen subsequence. Applying this reasoning to every subsequence proves the theorem.

Let $(\psi_k)_{k\ge1}$ have span dense in the continuous functions on the fixed material sphere, and fix a desired positive displacement $a$. There are some finite $m$, a tolerance $\eta_*>0$ and a gap $c>0$, depending on $g,B,a$ and this dictionary, with the following property. If both relative first-form errors are at most $\eta_*$ and the labelled displacement is at least $a$, then
$$
 \min_{\epsilon=\pm1}\ \max_{1\le k\le m}
 \left|\int_M (H_Y-\epsilon H_X)\psi_k\,dA_g\right|\ge c.
$$
Otherwise use successive error thresholds $1/j$, tests $1,\ldots,j$ and gaps $1/j$ to select a contradictory sequence. A constant-sign subsequence and the uniform scalar curvature bound pass from the dense dictionary to all continuous tests; the preceding compactness theorem then forces its displacement to vanish. For max-over-time amplitude, apply the same result to an attaining comparison phase. Moments in this test use the same material labels and the fixed $dA_g$ on both surfaces. It gives no numerical values of $m,c,\eta_*$, and in particular asserts no computed separation at $10^{-6}$ for a given helical state.
