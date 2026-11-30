# Moving positive spatial frames on a non-affine material motion

Let $Z_s:M\longrightarrow\mathbb R^3$ be a material path with $Z_0=X$. Choose a continuous path of positive definite symmetric matrices $P_s$ with $P_0=I$ and put

$$
 F_s=P_s^{1/2}Z_s,\qquad D=\operatorname{diam}X(M).
$$

Translations and an additional left orthogonal factor at any time leave that time's reach and its optimally aligned distances from $X$ unchanged. The positive square root is smooth on the positive cone. Thus an underlying path continuous in the material $C^2$ topology retains this regularity. If a pose of $Z_s$ is an embedding, the corresponding pose of $F_s$ is an embedding. In the formulas below the body, its changing spatial tangent and normal, and each labelled pair all belong to the same time before application of $P_s^{1/2}$.

## 1. The metric and the rolling balls in the same matrix

Use rows for the material tangents $T$ and choose a unit normal $n$ on $Z_s$. Write $II_{ij}=n\cdot\partial_{ij}Z_s$ and define

$$
 h(P)=TPT^\top,\qquad \rho_n(P)=(n^\top P^{-1}n)^{-1/2}.
$$

The new unit normal is $\rho_n(P)P^{-1/2}n$. Its new second form is $\rho_n(P)II$ because the spatial matrix is independent of the material label. Thus at a given point the bound $|\kappa_j|\le1/\tau$ for both principal curvatures is equivalent to

$$
 h(P)\pm\tau\,\rho_n(P)II\succeq0.
$$

For any ordered pair with source normal $n$ and untransformed difference $d=Z_s(q)-Z_s(p)$, both open normal balls of radius $\tau$ avoid the target exactly when

$$
 d^\top P d\ \ge\ 2\tau |n\cdot d|\,\rho_n(P).
$$

This follows by squaring the distance to the centers. Exchanging the labels takes the target normal and gives the other ordering. The whole initial $D$ and hence the required $\tau=D/10$ stay fixed because $P_0=I$ and $Z_0=X$. A lower bound on $D$ used in a finite search yields only the tests at the chosen trial radius.

Fix a positive $P_*$, let $\rho_*=\rho_n(P_*)$ and $\ell=P_*^{-1}n/(n^\top P_*^{-1}n)$. Then at every positive $P$,

$$
 \rho_n(P)\ \le\ L_n(P)=\frac12\bigl(\rho_*+\ell^\top P\ell/\rho_*\bigr).
$$

Indeed $\rho_n(P)^2=\min_{n\cdot v=1}v^\top Pv$ by Cauchy–Schwarz, with minimizer $\ell$ at $P_*$. Evaluate this minimum at the fixed $\ell$ and use the tangent bound for the scalar square root. Equality and the first derivative agree at $P_*$. The two curvature inequalities with $L_n$ replacing $\rho_n$ are sufficient: for every material vector $c$, they say $c^\top h(P)c\ge\tau L_n(P)|c^\top IIc|$. The corresponding replacement in the ordered-pair inequality is also sufficient. All resulting constraints are affine scalar inequalities or $2\times2$ affine matrix inequalities in the same six independent entries of $P$. At $P_*=I$ the upper support is $(1+n^\top Pn)/2$.

## 2. Full segment time for the three Gram components

On a given segment assume $T(u)=(1-u)T_0+uT_1$ and $P(u)=(1-u)P_0+uP_1$, $0\le u\le1$. Here each $T_i$ may already be left multiplied by the inverse Cholesky factor of the same fixed material metric at the evaluation label. Whichever continuous clock traverses the segment, the normalized Gram matrix is a cubic Bernstein polynomial. Its four controls are

$$
 G_k=\binom3k^{-1}\sum_{\substack{i,j,l\in\{0,1\}\\i+j+l=k}}
       T_i P_j T_l^\top,\qquad 0\le k\le3 .
$$

Expand the three linear factors in the Bernstein basis to get this identity. Each control is symmetric, including the mixed controls because the transposed terms occur in pairs. Convexity of the Loewner interval shows that $(1-\eta)I\preceq G_k\preceq(1+\eta)I$ for every $k$ suffices for the full segment at this spatial label. The same proof applies separately after restriction to any subinterval; the restriction uses the actual endpoint values of both $T$ and $P$. With spatial tangents fixed these controls are affine in the endpoint frames. The operator norms of their differences from $I$ give a full segment upper bound in exact arithmetic. A finite spatial sample and floating arithmetic retain their respective limitations.

A time-dependent square root in the physical position does not add any term to the spatial Gram formula. Conversely, even when this cubic metric has been bounded for a full time segment, the transformed curvatures, balls and material amplitudes still require their own evaluations. The location of a time extremum of one quantity does not locate the others.

## 3. Labelled displacement with fixed initial pose

For a finite set of matched labels with weights of zero sum and total absolute mass at most one write $x=\sum w_i X_i$ and $y=\sum w_i Z_{s,i}$. If $a\ge0$, then

$$
 y^\top P_s y\ \ge\ (a+|x|)^2
 \quad\Longrightarrow\quad
 \inf_{Q\in O(3),b}\|F_s-QX-b\|_\infty\ge a .
$$

This follows by summing labelled residuals. Both determinant signs are included. The condition is linear in $P_s$ because $x$ is fixed while a frame is chosen for a given non-affine proposal $Z$. The sparse witnesses of the five-label theorem are one way to select weights. They may be reselected when the underlying proposed path changes. The small necessary threshold in that theorem and a sufficient displacement of $0.3D$ are different numerical tests. [Five-label theorem](R940-five-material-labels-forced-by-thick-macroscopic-motion.md).

For a probability vector $w$ on matched labels, use centered coordinates and write $C=\sum w_i(Z_i-\bar Z)(X_i-\bar X)^\top$ and $V_Z,V_X$ for their covariances. Optimizing the weighted mean squared displacement over both components of $O(3)$ and translations gives

$$
 m(P)=\operatorname{tr}(P V_Z)+\operatorname{tr}V_X
          -2\operatorname{tr}\sqrt{C^\top P C}.
$$

Indeed the maximizing cross term after centering is the nuclear norm of $P^{1/2}C$, by singular value decomposition. For any positive $H$, the squared Frobenius norm of the difference of $P^{1/2}C H^{-1/2}$ and $QH^{1/2}$ is nonnegative for every orthogonal $Q$. Maximizing the cross term gives a global affine lower bound

$$
 m(P)\ \ge\ \operatorname{tr}\{P(V_Z-CH^{-1}C^\top)\}
        +\operatorname{tr} V_X-\operatorname{tr}H .
$$

At a working frame choose $H=\sqrt{C^\top P_* C}$ when this is positive. For a singular covariance, adding a positive eigenvalue floor still gives a valid bound. This bound applies to all orthogonal alignments for these weights. The final finite material evaluation can optimize weights separately in the two determinant components and take the smaller component lower bound. Related finite material constraints and shared Cartesian Gram matrices have been recorded in [R935 on both rigid components](R935-finite-material-displacement-constraints-for-both-rigid-motion-components.md) and [R935 on a shared coefficient Gram matrix](R935-a-shared-coefficient-Gram-matrix-and-finite-three-dimensional-shell-updates.md).

## 4. The actual B11 proposals

The phase-zero map and its induced material metric are frozen. The two incoming B11 paths retain different shape coefficients. Each proposal may amplify its incoming non-affine displacement and may add a finite material field selected by signed physical anchors. Concretely, if $H$ is a positive definite discrete quadratic energy for changes of the three Gram components, the covariance Hessian and the displacement, and the signed evaluation row is $l$, then $H^{-1}l^\top/(lH^{-1}l^\top)$ is the minimum-energy unit response when the denominator is positive. This follows by subtracting that response from any other vector with unit evaluation; the cross term vanishes. The field is assembled into the complete periodized Cartesian shape basis and is zero at the first pose. This physical proposal changes $T$, $II$, $n$, $d$ and the endpoint observations together before freezing them for the frame fit.

The moving spatial frames are then chosen for the entire proposed body. Their six independent entries share each segment's clock with the physical Cartesian keyframes. The executable bounds each coefficient perturbation to have absolute value at most $0.22$ in the three diagonal and three off-diagonal coordinate entries; Gershgorin gives a uniform strictly positive eigenvalue lower bound on the full segment. A cutting-plane LP uses genuine metric and principal directions, measured ordered sphere partners, and the two endpoint-amplitude bounds above. Its finite proposal is replayed by applying the actual positive square roots to positions and all spatial derivatives. Additional dense spatial and temporal samples test new curvature and rolling partners, and the cubic control matrices bound the whole segment time at the observed material labels. The reach, the full continuous material displacement and the original convergence criteria require separate full-domain justification.

## 5. A continuous upper bound for this labelled family

The B11 position basis contains a constant, the three coordinates of $(X-o)/d_*$, two compact material spline blocks, and the scalar functions $\exp(-|X-c_i|^2/(2w_i^2))$. Here $X$ denotes the **actual fixed first pose**, and $o,d_*,c_i,w_i$ are the fixed spatial inputs. For either returned branch the first coefficient array vanishes and $P_0=I$. Write its proposed body in column-vector convention as

$$
 Z_t=L_t X+b_t+U_t(p)+V_t(X(p)).
$$

Specifically, if the three spatial-coordinate rows of the stored coefficient array form $A_t$, then $L_t=I+A_t^\top/d_*$. The translation includes the constant row and $-A_t^\top o/d_*$. These quantities are read separately for each actual branch. Each is affine in the shared segment parameter. Let $o_X$ be a center of the smallest enclosing ball of $X(M)$ and choose any centers $u_t,v_t$ for the material and Gaussian contributions. A nearest orthogonal matrix $Q_t$ to $P_t^{1/2}L_t$ aligns the linear parts. Using the translation

$$
 P_t^{1/2}(b_t+u_t+v_t)+(P_t^{1/2}L_t-Q_t)o_X
$$

gives the following bound. Write $\lambda^-,\lambda^+$ for lower and upper eigenvalue bounds valid for $L_t^\top P_tL_t$ on a complete segment and $p^+$ for an upper eigenvalue bound for $P_t$. Let $R_U,R_V$ bound the supremum norms of $U_t-u_t$ and $V_t-v_t$ there. Given a positive lower bound $D_{\rm low}\le D$, the material displacement on this segment, divided by $D$, is at most

$$
 \sqrt{\frac38}\max\left\{\sqrt{\lambda^+}-1,\,
                       1-\sqrt{\max(0,\lambda^-)}\right\}
   +\frac{\sqrt{p^+}}{D_{\rm low}}(R_U+R_V).
$$

The radius factor follows from the initial enclosing ball estimate in the five-label theorem. Use §2 with the rectangular tangents replaced by $L_t^\top$ to bound the first term over the segment. The norm estimate for $P_t$ needs just the two endpoint matrices by convexity. The centers can be linearly interpolated from their values at those endpoints. Each centered nonlinear field is then affine in the segment parameter, so its norm is bounded by the larger of its two endpoint bounds. In particular the same translation accounts for both centers.

### The material fields on all open pieces and at both poles

For one real radial control and Fourier order $m=1,\ldots,M$ let $C_0,C_m,S_m$ be its three-vector coefficients. The actual angular expression at material radius $u$ is

$$
 C_0+\sum_{m=1}^M r^m(C_m\cos m\theta+S_m\sin m\theta),\qquad
 r=\frac{u}{\sqrt{u^2+0.12^2}} .
$$

It is the harmonic extension to the disk of the vector trigonometric polynomial obtained by putting $r=1$. Negative $r$ can be absorbed by shifting the angle by $\pi$. Poisson averaging puts each value in the closed convex hull of this boundary curve. The nonnegative cubic B-spline coefficients form a subpartition of unity after omitting the clamped rows, so the complete material field lies in the convex hull of zero and all boundary curves of all radial controls in both blocks. This includes the limiting value at a polar coordinate singularity. A single enclosing ball for these finitely many curves supplies $R_U$. For dyadic stored coefficients and a rational center one may check a rational trial radius by clearing $(1+\xi^2)^{2M}$ in the squared-norm inequality under $\xi=\tan((\theta-\theta_*)/2)$, $-1\le\xi\le1$, at $\theta_*=0,\pi$. This requires only two ordinary real polynomial inequalities per control. Tangent-vector estimates or a bound on the derivative of $X$ are unnecessary for this value bound.

### The Gaussian terms on the whole of physical space

In dimension $d$ let $g_i(x)=\exp(-|x-c_i|^2/(2w_i^2))$, and let $A$ have rows $a_i^\top$, where $V(x)=\sum_i a_i g_i(x)$. For $0<\sigma^2<2\min_i w_i^2$ put $\Delta_{ij}=w_i^2+w_j^2-\sigma^2$ and

$$
 H_{ij}=
 \left(\frac{w_iw_j}{\sigma\sqrt{\Delta_{ij}}}\right)^d
 \exp\left(-\frac{|c_i-c_j|^2}{2\Delta_{ij}}\right).
$$

Then $\sup_{x\in\mathbb R^d}|V(x)|\le\sqrt{\lambda_{\max}(A^\top H A)}$, so zero is an available $v_t$. To verify the bound directly, take the Fourier convention $\widehat f(\xi)=\int e^{-ix\cdot\xi}f(x)\,dx$. The positive spectral density of $k_\sigma(x)=\exp(-|x|^2/(2\sigma^2))$ is $\widehat k_\sigma=(2\pi)^{d/2}\sigma^d e^{-\sigma^2|\xi|^2/2}$. For $f=\sum_i(a_i\cdot v)g_i$ use Cauchy–Schwarz in its Fourier inversion integral with weight $\widehat k_\sigma$. The factor $(2\pi)^{-d}\int\widehat k_\sigma$ equals one. In the other factor, the $(i,j)$ overlap is $(2\pi)^{-d}\int\overline{\widehat g_i}\widehat g_j/\widehat k_\sigma=H_{ij}$ by the Gaussian Fourier integral with variance $\Delta_{ij}^{-1}$. Thus $|v\cdot V(x)|^2\le v^\top A^\top H A v$ for every unit $v$. For B11 use $d=3$. The estimate keeps the signed correlations between different widths and centers.

The upper bound applies to the entire represented family whose coefficients, centers and widths enter it. To turn an evaluated bound into a numerical certificate, one must enclose its input constants, matrix and polynomial operations and a genuine lower diameter. The use of a finite layout for the physical optimization does not in itself certify any of these inequalities. For a finite cubic family on general fields where the initial coefficients do not vanish, the actual initial map also requires a decomposition; deleting its nonlinear terms would invalidate the comparison.
