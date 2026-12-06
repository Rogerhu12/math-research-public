# Convex two-sided Gauss steps and the solid angle of the hard boundary constrain the squared radial distance

Let $f=|Y|^2/2$, $r=\sqrt{2f}$, $p=\nabla f$, and $w=\sqrt{2f-|p|_g^2}$. In a $g$-orthonormal frame write $A=\nabla^2 f-I$, $j=\operatorname{tr}A$ and $d=(A_{11}-A_{22},2A_{12})$. The virtual second form is $A/w$ and the squared radial-distance equation is $\det A=K w^2$. The target support and absolute-curvature limits below are $\rho=.955$ and $B=1/\rho$. Actual curvatures must still be measured on the final physical map.

## The whole virtual curvature window is convex in the scalar unknown

The inequalities $w\ge\rho$ and $\|A\|_{\rm op}\le Bw$ are equivalent to the existence of $t$ with

$$
t\ge\rho,\qquad t^2+|p|^2\le2f,\qquad |j|+|d|\le2Bt.
$$

These are second-order cone constraints on the zero-, first- and second-order scalar data and $t$. If $\det(A/w)=K$, the two principal curvatures also give $|j|\le(B+K/B)t$ and $|d|\le(B-K/B)t$ for the choice $t=w$. At a positive-curvature point let $\sigma$ be the sign of the sum of the two initial signed principal curvatures. A continuous exact isometry preserves that sign. Its data satisfy $\sigma j\ge\sqrt{|d|^2+4Kt^2}$. These three additional inequalities are necessary relaxations when $t$ is allowed to vary. The shape constraints apply to an exact isometry of this fixed $g$, or to its convergent fixed-metric limit with the needed connection control. A tolerance on the three Gram entries alone does not bound their derivatives. A constrained solve that finds only such a $t$ has not established the scalar Gauss equality at the true $w$.

## Two-sided true Gauss error from a cone step

At an actual positive base $(f_*,p_*)$ take its support $w_*>0$. Concavity of the square root and the quadratic term gives $t\le w\le W$, where

$$
W=w_*+\frac{f-f_*-p_*\cdot(p-p_*)}{w_*}.
$$

For $K\ge0$ put $L=\sigma j$ and $R=|(d,2\sqrt K\,w)|$. At $K=0$ choose the sign of the current trace. For any unit vector $a=(a_h,a_v)$ with $a_v\ge0$, the pair of convex conditions

$$
|(d,2\sqrt K\,W)|\le\sigma j+e,
\qquad \sigma j\le a_h\cdot d+2a_v\sqrt K\,t+e
$$

gives $|L-R|\le e$. One can use the direction of the current vector $(d_*,2\sqrt K\,w_*)$ for $a$. For $K<0$ put $L=|d|$ and $R=|(j,2\sqrt{|K|}\,w)|$. With a unit two-dimensional direction $b$ and a unit vector $(a_h,a_v)$ having $a_v\ge0$, require

$$
|(j,2\sqrt{|K|}\,W)|\le b\cdot d+e,
\qquad |d|\le a_hj+2a_v\sqrt{|K|}\,t+e.
$$

Again $|L-R|\le e$. In both cases the resulting true determinant residual obeys $|\det A-Kw^2|\le e(|L|+R)/4$. The choices of direction can change at the next step. These inequalities are sufficient for each evaluated material point. Certification between samples requires bounds on those same continuous derivatives.

## A necessary global area budget can be read before recovering the sphere map

Put $\lambda=1-|\nabla r|_g^2$ and $U=Y/r$. For a positive-support upper disk with the fixed hard radial boundary, its oriented spherical area $\Omega$ is determined by the boundary and its degree. On the branch avoiding the negative vertical pole this is the absolute value of

$$
\oint_{\partial D} \frac{U_x\,dU_z-U_z\,dU_x}{1+U_y}.
$$

For an exact realization $\Omega=\int_D r^{-2}\sqrt\lambda\,dA_g$. More generally suppose $(1-\epsilon)g\preccurlyeq dY^T dY\preccurlyeq(1+\epsilon)g$. Subtract $dr\otimes dr$ and use $r^2 dU^TdU=dY^TdY-dr\otimes dr$. Comparing determinants in an orthonormal frame gives

$$
\int_D \frac{\sqrt{(1-\epsilon)_+(\lambda-\epsilon)_+}}{r^2}\,dA_g
\le\Omega\le
\int_D \frac{\sqrt{(1+\epsilon)(\lambda+\epsilon)}}{r^2}\,dA_g .
$$

Where the lower comparison matrix is indefinite its stated lower bound is zero. The positive-support and degree assumptions fix the unsigned spherical area; a different branch of boundary solid angle must be accounted for if a boundary loop encloses the omitted pole.

The central area functional $\mathcal A(r)=\int r^{-2}\sqrt\lambda\,dA_g$ has a convenient derivative for a compactly supported change $\eta$ of $r$. Write $v=\nabla r$. Differentiation followed by integration by parts gives

$$
\mathcal A'(r)[\eta]=\int_D \frac{\eta}{r^2}\left[\operatorname{tr}_g b+\frac{b(v,v)}\lambda\right]dA_g,
\quad b=\frac{r\nabla^2r+dr\otimes dr-g}{r\sqrt\lambda}.
$$

For an outward-oriented convex region where $b$ is negative semidefinite, a positive compact perturbation decreases this area strictly if its support intersects a region of strict negative trace. This sensitivity uses the current scalar and its two-jet and preserves an unchanged hard neighborhood.

The same derivative yields a finite stability estimate. Suppose two squared radial fields have the same boundary values and both satisfy the support and virtual-curvature window. Their linear interpolation in $f$ satisfies the same window by convexity. The corresponding $r=\sqrt{2f}$ is monotone in the interpolation parameter at every material point. Along the segment the absolute coefficient of $\eta$ in the integrated area derivative is at most $B(r^{-2}+w^{-2})\le2B/\rho^2$. Integrating and using the identical boundary values gives

$$
|\mathcal A(r_1)-\mathcal A(r_0)|\le \frac{2B}{\rho^2}\int_D|r_1-r_0|\,dA_g .
$$

This bound puts an integrated lower price on a change of radii needed to repair a known area discrepancy while remaining within the support and curvature window.

[Physical scalar field, cone systems and solid-angle comparison](../scripts/r940_constrain_the_complete_hessian_and_support_of_the_actual_radial_scalar_before_reconstructing_the_tenth_and_terminal_stadium_worlds.py)
