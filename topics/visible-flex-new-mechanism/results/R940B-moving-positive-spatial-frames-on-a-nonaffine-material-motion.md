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
