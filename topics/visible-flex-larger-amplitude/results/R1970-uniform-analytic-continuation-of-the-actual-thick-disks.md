# R1970. Extending the actual thick disks across their rims with a free analytic trace

**Proved.** There are $\eta>0,\rho>0$ and $\delta>0$ with the following property for the balanced R1808 metric. Prescribe the R1878 negative height trace at $b=16/5$ or add to it any real periodic function holomorphic in $|\operatorname{Im}q|<\rho$, of supremum norm less than $\delta$ there. The **same** developed graph disk with that trace continues isometrically onto
$$
                   b-\eta\le x\le b
$$
with full spatial matching, uniformly in time. The enlarged north disk, and its centrally inverted copy, have shape norm below $3.014$ and individual closed-set reach greater than $1/3.014$. This construction does not move the prescribed boundary problem from $b$ to a new boundary. It continues the solved disk with its actual conormal. In particular one can use the new meridian in the R1882 closed angular-metric construction for the unperturbed path, with the three-piece bound of [R1958](R1958-the-complete-thick-caps-and-the-waist-in-one-closed-motion.md).

Here the absolute vertical gauge before R1882 correction is used, and time continuity in the analytic trace norm is understood for a path of perturbations. The statement gives no numerical lower bound for $\eta$. Extending only a finite number of Fourier modes without controlling their analytic norm would not prove it.

## Angular analyticity despite the finite regularity of the pole

Use the downward height $y$, the true metric $g$ and the curvature $K$ of R1878. In a fixed ordinary collar of $b$, $g$ and $K$ are jointly analytic. Indeed all profile coefficients solve analytic ordinary differential equations there, and the remaining angular dependence before taking inverse matrices is trigonometric polynomial. The metric determinant is strictly positive. At the pole the finite Hölder regularity of R1878 suffices.

For completeness take a smooth real cutoff $\chi(x)$ which is one in a neighborhood of $b$ and zero outside a slightly larger regular collar. For a real parameter $a$ use the diffeomorphism
$$
             \Phi_a(x,q)=(x,q+a\chi(x)).
$$
The transformed coefficients $g_a=\Phi_a^*g$, $K_a=K\circ\Phi_a$ depend real analytically on $a$ in the required Hölder norms. On the varying collar this follows by a uniform complex neighborhood in the angular variable and the explicit triangular Jacobian of $\Phi_a$. Differentiating a fixed number of times in space only introduces fixed derivatives of $\chi$ and powers of $a$. Near the pole the coefficients do not vary at all. We do not assume that translations act analytically on arbitrary Hölder functions.

Use the Dirichlet operator consisting of
$$
       \det_{g_a}\nabla^2_{g_a}u-K_a(1-|du|_{g_a}^2)
       \quad\text{and}\quad u|_{x=b}-\varphi(q+a).
$$
For $0<\beta$ sufficiently small it maps $C^{3,\beta}$ to $C^{1,\beta}$ times the $C^{3,\beta}$ boundary space. The shifted trace is analytic jointly in $a$ and the perturbation in the bounded holomorphic strip space, by Cauchy estimates on a narrower strip. The R1878 traces themselves depend analytically on time on a neighborhood of each real time, including the endpoints. The operator is analytic near the real solutions. Its derivative in $u$ at $a=0$ is the invertible Dirichlet operator of R1886. In particular strict ellipticity, the absence of a zero-order term and the Dirichlet estimate apply also in the interior pole chart.

The analytic implicit function theorem gives a solution analytic in $a$ into $C^{3,\beta}$. One can equivalently complexify the spaces near each base solution, compose the equation with the inverse of its derivative there, and iterate the resulting contraction on a small ball. Continuity of the derivative gives a common contraction factor below one on that ball and on a sufficiently small parameter neighborhood. Uniform convergence of these holomorphic iterates gives the analytic dependence. Finitely many such neighborhoods along the compact time interval give uniform parameter radii and bounds for sufficiently small trace perturbations. For real $a$ the solution is $y\circ\Phi_a$ by uniqueness and covariance. Evaluation of its traces at any fixed real angle now continues both $y(b,q)$ and $y_x(b,q)$ to a common strip in $q$ with uniform bounds. On overlaps they agree by the identity theorem. This proves the requisite analyticity of the **unknown** normal data without an analytic regularity assumption on the entire disk.

## A noncharacteristic continuation and a single development

Write $H_{ij}=y_{ij}-\Gamma^k_{ij}y_k$ in the collar. At the boundary $H_{qq}$ is uniformly positive for the original compact path, and remains so on a smaller perturbation neighborhood by R1886. The actual Darboux equation there is
$$
 y_{xx}=\Gamma^k_{xx}y_k+
 \frac{H_{xq}^2+K\det(g_{ij})(1-g^{ij}y_i y_j)}{H_{qq}}.           \tag{1}
$$
There is no $y_{xx}$ on the right. Its coefficients and the Cauchy data are analytic. The Cauchy–Kowalevski theorem applies directly with initial variable $x$ and tangential variable $q$. For the uniformity assertion one may first write a first-order system for $(y,y_q,y_x)$ with respective right sides $(y_x,\partial_q y_x,\text{right side of (1)})$. The identity of the middle component with $\partial_q y$ is propagated. After subtracting the data, all right sides have a common analytic polydisk and bound by the strip bounds on those data and their angular derivatives on a smaller strip, and the uniform separation of the denominator from zero. The power-series majorant in the analytic Cauchy theorem therefore has a common positive convergence radius, also for bounded subsets of this small trace ball. The series and any fixed number of its derivatives converge uniformly on smaller disks and depend continuously on the parameters. For the analytic Cauchy theorem see S. Kowalevsky, [Zur Theorie der partiellen Differentialgleichungen](https://doi.org/10.1515/9783112342428-001), J. reine angew. Math. 80 (1875), 1–32.

Use only the solution on the new exterior side. Uniqueness of the analytic series patches the intervals around the circle and gives exact periodicity. Its Cauchy data and their angular derivatives agree with the original traces. Equation (1) gives the missing second derivative on the old side as well as on the new one. All higher matching derivatives follow recursively from (1) and smooth boundary regularity on this collar. No uniqueness theorem for nonanalytic solutions of an elliptic Cauchy problem is needed. At the two end times with zero perturbation the supplied endpoint heights themselves are analytic in the collar and satisfy the Cauchy data, hence are recovered there.

Take the new strip narrow enough that strict positivity of the Hessian and the slope margin persist. On the simply connected enlarged disk develop the flat metric $g-dy^2$ using the original pole normalization of R1878. Its restriction is exactly the original development, with no new rigid motion or angular period. The projected boundary still has positive turning curvature and winding one. Its intrinsic geodesic curvature towards the disk stays positive. The degree argument of R1878 gives the global graph, and strict concavity of its upward height follows from the definite Hessian. The uniform strict shape gap in R1958 persists by continuity on the old disk and the uniform collar estimates, and R1890 applies to the enlarged disk. These arguments use a smaller $\delta$ and $\eta$ if necessary.

The strict vertical gaps used for (1) of R1958 also persist, including the stated allowance of $.25$ inward translation of each disk and a possibly smaller waist width. For the baseline path, reflection and the sign of the meridian lift at $q=0$ persist. The projection of the new rim is star-shaped about the projected pole and the fixed-azimuth radial derivative is negative there. Apply R1882 with this rim, so the seam and its angular projection are now strictly farther towards the waist. This keeps the true marked endpoints, global angular metric, positive common reach and the R1958 protected inequalities in one movie.

The result supplies exact initial data on a positive strip for a continuation towards the waist. Uniform continuation across the entire remaining cylinder, matching at the waist, and the quantitative tube there are separate requirements.
