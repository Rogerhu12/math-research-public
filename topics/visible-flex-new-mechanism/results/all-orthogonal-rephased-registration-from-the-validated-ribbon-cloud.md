# An all-orthogonal certificate for the rephased true helical band

Use the addressed cloud for the unique true closed Frenet solution, with period $L=4h$ and half-width $w$. At every angular node the integer representatives $\widehat c,\widehat n$, already divided by their common scale, have Euclidean errors at most $e_c,e_n$. For either signed edge $u=\pm w$ the true marked position is $P=c+rn$. On the entire edge,
$$
                    |P_{ss}|\le K\sqrt{1+w^2}+w\le C_{ss}.
$$
Here $C_{ss}$ is the upward-rounded positive bound archived with the cloud for $K\sqrt{1+w^2}+w+rN_{ss}$, so the last inequality concerns these explicit constants. For any exact physical longitudinal label $s$, linearly interpolate $\widehat c+r\widehat n$ between its two cyclic grid neighbors, using exact rational weights. Call the resulting rational vector $p(s,u)$. The ordinary linear interpolation remainder and the two directed node bounds give
$$
          |P(s,u)-p(s,u)|\le \epsilon
           =e_c+r e_n+C_{ss}(L/n_s)^2/8 .                         \tag{1}
$$
This also applies after any physical phase $H$, with arclength taken modulo the true $L$.

For a fixed determinant component $\sigma=\pm1$, choose any finite input labels $(s_i,u_i)$ on the two edges, and positive integer weights. Divide by their sum to get the exact probabilities $\lambda_i$. Let $x_i=p(s_i,u_i),y_i=p(s_i+H,u_i)$. Reflect the first coordinate of each $x_i$ if $\sigma=-1$. Minimizing over proper rotations after this reflection covers all orthogonal transformations with the originally chosen determinant. Translation is eliminated exactly by the weighted centroids, giving $a_i=x_i-\bar x,\ b_i=y_i-\bar y$,
$$
 S=\sum_i\lambda_i a_ib_i^T,\qquad E=\sum_i\lambda_i(|a_i|^2+|b_i|^2).
$$
Put $d=(S_{23}-S_{32},S_{31}-S_{13},S_{12}-S_{21})$ and
$$
 {\cal K}=\begin{pmatrix}\mathrm{tr}S&d^T\\d&S+S^T-(\mathrm{tr}S)I_3\end{pmatrix}.
$$
Expanding the unit-quaternion rotation identity gives the weighted optimum squared as $E-2\lambda_{\max}({\cal K})$. Changing the sign convention for a quaternion's imaginary part conjugates this matrix by $\mathrm{diag}(1,-1,-1,-1)$, preserving its largest eigenvalue. For any rational candidate $m$, positivity of every successive pivot of the exact symmetric Schur elimination for $(E-m^2)I_4/2-{\cal K}$ proves that every allowed weighted RMS discrepancy is strictly larger than $m$. Dyadic bisection retains only tested positive lower endpoints.

For every translation and every permitted orthogonal map, (1) changes the weighted RMS by at most $2\epsilon$, by the triangle inequality in the Hilbert space of marked residuals. Since a maximum over all true labels dominates their weighted RMS, $m-2\epsilon$ is a true lower bound for that entire determinant component at the selected phase. The two components may use different supports and weights. They must use the **same** true phase, and taking the smaller lower bound then covers all of $O(3)$. Optimizing a real-valued interpolation, marker positions and weights only proposes rational test data. No convergence of that optimization or interchange of minimization and maximization is required.

The search moves the physical phase, the seven improper-component edge labels and their simplex weights around the previously archived rank-four candidate. It verifies both components on rational arclengths and converts the selected weights to positive integers. The result records every rational label, every integer weight, both interpolant bounds, the common phase, the directed true-point error and the exact difference from $3D_{\rm up}/10$ using the full continuous-skin diameter bound. It does not regenerate the Frenet root.

If that difference is $m_*>0$, move every chosen mark inward by a common transverse distance $0<\eta\le\min(w/4,m_*/4)$, keeping its edge sign and arclength. Since $P(s,u)=\gamma(s)+uB(s)$ and $|B|=1$, both ends move by exactly $\eta$. The new all-orthogonal lower bound therefore loses at most $2\eta$ and remains strict. This makes it sufficient to preserve a real open subcollar containing the smaller marked band during any later relative smoothing. The helical marking construction also requires the independently checked reserve $(28/25)h-H>0$. The closed-carrier motion and the exact induced metric on its complement are additional constructions.


## Actual strict true-phase corollary, 2026-12-02

The public [run46925676845](https://github.com/Rogerhu12/math-research-public/actions/runs/46925676845), source d2017304e1df7c59a6d943724861c6fbe305e90f, used the already validated true cloud SHA2d41d7d918d4fde56076d3cf0e2777ba607b1da60c10bd403883f9b371706732 and directed support return e7b1aaf2105f0bcdb2a03880d95921366310849f3ef70af6a398471a2d41628f. Its exact phase is $H=2351055684150053/2251799813685248$ and its certificate gives
$$
 \delta_{\rm mat}\ge 15768335346387676255530438334389996766605496223382545/23945242826029513411849172299223580994042798784118784.
$$
The entire current continuous skin has $D\le2413285256921/1099511627776. The difference from $3D_{\rm upper}/10$ is the strictly positive rational
$$
 m=6628481012016014262659418864326473579774030163029/119726214130147567059245861496117904970213993920593920.
$$
Thus this actual phase has $\delta_{\rm mat}/D_{\rm upper}\ge0.3000252241147526$. The exact positive and negative determinant witnesses, all17 labels, integer weights and error deductions are preserved in [the compact receipt](../computations/true-material-topology-ring-returns-20261202.json). Any finite optimization tolerance only chooses these witnesses; the displayed result comes from the independent rational verification above.

Moving every marked material point inward by at most $m/4$ reduces the registration lower bound by at most $m/2$, leaving a strict margin. The true constant-curvature corridor after the translation has length at least 38587032883699549/56294995342131200>0. These facts supply positive room for relative smoothing and the protected four-mark construction **if** a closed embedded Killing-metric carrier with the same band and compatible full diameter/reach is realized. No such carrier or global time family is asserted by this corollary.
