# A complete finite Hermite disk with a true flexible pole and a uniformly bounded-curvature reference

There are smooth radial metrics on a material disk which contain the entire real Hermite $2/5$ middle through $X=3/4$, extend to its genuine smooth pole and admit a smooth two-parameter family of actual, embedded isometries of the whole disk. The two first height fields on the middle are the unscaled $e^{aX-X^2}\cos 2q$ and $Xe^{aX-5X^2/2}\sin 5q$, where $a=\sqrt{10/21}$. A small nonzero displacement along the first parameter produces a disk image noncongruent to the original. For any finite prescribed signed normal distance $\tau$ and any prescribed positive tolerance for the reference diameter above $2$, one can select the reference and then a positive parameter neighborhood such that all these disk maps have pairwise disjoint signed normal coordinates for $|t|\le\tau$ and reference diameter below that tolerance above $2$. The projected reference radius is one.

This is a finite-amplitude existence assertion on the entire compact **disk** at one fixed metric per family. Its allowed amplitude is not specified at the macroscopic scale. The rim's physical shape, tangent directions and all other boundary data are outputs. A closed extension with the required material amplitude is still missing.

## Change the physical initial slope and remove the large jump

Take $A=13/21$, $X_b=-4/5$, $T=3/4$, and set
$$
 A_2=a-2X_b,\quad A_5=a-5X_b+1/X_b,\quad
 s_*=A_5/A_2,\quad
 \rho_0=\frac{10(s_*-1)}{8s_*-5},\quad Q_0=A_2(2-\rho_0)/2.
$$
Keep the two heights above. The actual radius is chosen by a different physical IVP from R1567 and R1573:
$$
 r_{XX}=2a r_X+(X^2-A)r,\qquad r(X_b)=1,\quad r_X(X_b)=Q .
$$
Divide by $r(T)$ to give the physical radius at the cut, $b=1/r(T)$, and normalize the physical slope $w\propto e^{-2aX}r_X$ to equal $w_b$ at $X_b$. In particular, the previously certified curvature price for the *old* end slopes does not apply. The Hermite equations for the two real height fields use only the displayed physical ODE and $w$; the new $Q$ need not preserve either old physical radius or old slopes.

The limiting true pole $w=cr$ up to radius $\rho b$ is followed by a constant-$w$ segment to $b$. There is **no impulse** in $w$. The regular $j$ field has $k_j=r f_{j,r}/f_j=j$ at $\rho b$ and its subsequent affine-in-radius propagation gives
$$
 k_2(b)=\frac2{2-\rho},\qquad k_5(b)=\frac5{5-4\rho}.
$$
On the middle the corresponding slopes are $A_2/Q$, $A_5/Q$. Their ratio equation has the unique solution $\rho_0$ above since $5(2-\rho)/[2(5-4\rho)]$ increases strictly from $1$ to $5/2$. Then $Q=Q_0$. The estimates $.69<a<.70$ give $1<s_*<5/2$, $.70<\rho_0<.74$, $Q_0>1.44$. In particular $Q_0$ is strictly larger than the original $r_X/r$ at $X_b$, which lies in $(1.0585,1.0587)$ by R1573. The old physical radius and velocity were positive all along $[X_b,T]$. Riccati comparison for $Q_X=2aQ+X^2-A-Q^2$ keeps the new initial logarithmic slope above the old one; the negative quadratic term bounds it above on this finite interval. The new physical radius is therefore strictly increasing and positive throughout this compact middle. The same statements remain true for all sufficiently small perturbations of $Q_0$.

In $y=\log(r/b)$ smooth $\kappa=(\log w)_y$ from $1$ to $\gamma>0$ near $\log\rho$ over width $\delta$, then to the exact $\kappa_{\rm core}=(X^2-A)/(r_X/r)^2$ in the last $2\delta$ on the left side of the cut. Retain the actual germ on its final collar. This is positive there, since $X_b^2>A$. Use smooth convex blends and take both $\delta,\gamma$ small. There is a uniform bound for $\kappa$ on the whole cap as $\delta,\gamma$ decrease, since its *values*, not its derivatives, are interpolated. The two end-slope equations are $C^1$-close in $(\rho,Q)$ to their limiting equations by the piecewise-rescaled Riccati ODE. Their two-by-two derivative is invertible: the slope ratio varies strictly with $\rho$, while at a fixed ratio $A_2/Q$ has nonzero derivative in $Q$. Thus a true smooth pair $(\rho,Q)$ solves both equations. Rescale $w$ and vertically translate its primitive to match the true physical core on the collar. Independently multiply the two regular polar solutions by their unique (signed) constants to recover both original middle heights and derivatives there. Positivity of $f_{j,r}/f_j$ on the cap and uniqueness of the radial ODE give full equality on the common collar.

This time the polar curvature stays bounded even in the small-width construction. For instance prescribe $w_b=\lambda b\rho$ with $\lambda>0$. The true physical pole slope coefficient $c$ is $\lambda(1+o(1))$, because the portion interpolating the logarithmic slope has bounded $\kappa$ and the plateau has vanishing $\int\kappa dy$. On the remaining piece $r\ge b\rho e^{-O(\delta)}$, so both $w/r$ and $w_r=\kappa w/r$ are $O(\lambda)$ uniformly. The same holds on the finite physical middle since $r,r_X>0$ and all of its coefficients vary in a fixed compact regular set. The two reference principal curvatures are $w/(r\sqrt{1+w^2})$ and $w_r/(1+w^2)^{3/2}$. Select a single sufficiently small positive $\delta,\gamma$ and their exact root, then one positive $\lambda$, and hold this actual $g$ fixed throughout the motion.

## Exact polar data, with any prescribed finite angular analyticity width

On the cap use the Dirichlet problem for zero Gaussian curvature density of $h=g-dz^2$ from R1573. Its uniformly elliptic Dirichlet inverse at the radial reference $z_0$ has no kernel. On the boundary circle prescribe
$$
 z=z_0+\alpha f_2(b)\cos2q+\beta f_5(b)\sin5q .
$$
The implicit solution is real for real parameters. It is holomorphic for small complex Dirichlet data: in fixed Hölder spaces the Darboux expression and the positive square-root branch defining the density are analytic functions of the first two derivatives as long as $h$ is invertible. The bounded linear inverse at the real reference complexifies. One can use $C^{k+2,\eta}$ with $k\ge2$ and $0<\eta<1$ for this initial step; elliptic regularity yields smooth real solutions for smooth data. The exact first variations solve the Dirichlet equations for the two regular modes. They coincide with the selected middle heights on the collar.

Fix an arbitrarily large **finite** $\Sigma$. Replace $q$ in the boundary perturbations by $q+\zeta$, $|\Im\zeta|\le\Sigma+2$. By taking $|\alpha|e^{2(\Sigma+2)}+|\beta|e^{5(\Sigma+2)}$ sufficiently small, every one of these boundary data lies in the same complex implicit-function neighborhood, uniformly in the real part of $\zeta$. Rotation equivariance and uniqueness on the real disk give $z_{\zeta+\theta}(r,q)=z_\zeta(r,q+\theta)$ for real $\theta$. Thus the needed angular boundary values and radial derivatives have holomorphic angular extensions bounded uniformly as close to the reference as desired, with Fourier $\ell^1_\Sigma$ bounds by contour shifting. Only the **angular** variable needs this large strip. The radial smooth cutoffs need no analytic extension.

The actual $h$ is then flat and positive on the simply connected cap. Developing it from the pole with a fixed positive frame gives $Y$, and $X=(Y,z)$ has first fundamental form $g$. Its second fundamental form in the given orientation is
$$
           II_{ij}=\frac{(\operatorname{Hess}_g z)_{ij}}
                        {\sqrt{1-|dz|_g^2}} .
$$
The base square root on the cap is positive. This formula supplies the two actual boundary shape entries with the same wide angular strip, without analytically continuing the projected plane frame around the developed surface.

## An exact periodic continuation across the whole finite middle

Work in material meridian arclength $s$, so $g=ds^2+r^2dq^2$, $p=r_s$ and $K=-r_{ss}/r$. Write $\ell,m,n$ for $II$ on the orthonormal material frame $(\partial_s,r^{-1}\partial_q)$. At the radial reference choose orientation so that $n_0=w/(r\sqrt{1+w^2})>0$. It has a positive minimum on this fixed compact middle, including both endpoints. Recover $\ell=(K+m^2)/n$ and solve the full periodic Codazzi equations
$$
 n_s=r^{-1}[m_q+p(\ell-n)],\qquad
 m_s=r^{-1}[\ell_q-2pm].
$$
These are a quasilinear first-order system for $V=(n,m)$ with smooth coefficients in $s$ and rational coefficients in $V$, with denominators bounded away from zero near the reference. Gaussian curvature may change sign or vanish. No division by $K$ or $r_s$ has been made.

Here are details ensuring that one solution covers the whole interval. In the Fourier algebra $\|v\|_\sigma=\sum_j |\widehat v_j|e^{\sigma|j|}$ the nonlinear coefficient of $\partial_q V$ has uniformly bounded norm $M$ in a small ball about the radial $V_0$ on the entire fixed interval. This follows from the algebra inequality, compact coefficient bounds and the convergent geometric-series inverse of $n$. Use a product-compatible matrix norm and allow $M$ to bound the corresponding operator norm. The zero-order term for $v=V-V_0$ is bounded by $C\|v\|_\sigma$ by the same argument. In the exact truncated Fourier equations project every right-hand side onto $|j|\le N$ and start from the projected actual cap trace. The projection has norm one and commutes with angular differentiation. With $\sigma(s)=\Sigma-(M+1)(s-s_b)$,
$$
 D^+\|v_N\|_{\sigma(s)}
 \le C\|v_N\|_{\sigma(s)}-\||\partial_q|v_N\|_{\sigma(s)} .
$$
Indeed the derivative of the exponential weight contributes $\sigma'\||\partial_q|v_N\|_\sigma$ and the nonlinear product costs at most $M$ times the same quantity. This estimate is valid at vanishing Fourier coefficients by upper derivatives. Take $\Sigma>(M+1)(s_T-s_b)+2$ and use the preceding cap result with still smaller $\alpha,\beta$. Grönwall's inequality then keeps every finite system within its chosen ball and away from the denominator zero to $s_T$. Derivatives of every fixed angular order are uniformly bounded on a slightly smaller strip; the differential equations bound the $s$ derivatives there. Compactness yields a periodic solution, and convergence of the products in smaller Fourier norms passes the complete equations to the limit. For uniqueness apply the same difference estimate on a smaller strip: the additional term $(A(V_1)-A(V_2))\partial_q V_2$ is bounded by the difference times a bounded narrower-strip derivative. The argument is uniform for complex parameters in a small polydisk; the finite-system solutions are holomorphic there. Normal-family compactness and uniqueness then give parameter holomorphy and in particular real smooth dependence. This proves actual convergence for small fixed amplitudes on the compact middle.

Together with the cap data these periodic forms satisfy Gauss and Codazzi on the simply connected material disk. They agree at the interface with the exact cap, including the derivatives recursively fixed by the same evolution. The fundamental theorem of surface theory supplies the actual embedding locally and its single-valued global immersion with the fixed polar frame. Equivalently one can integrate the Gauss-Weingarten frame and $X_s$ from the closed cap circle; their compatibility preserves all angular derivatives and periods. Smooth dependence and compactness give $C^2$ closeness of the entire disk to the reference. The two first height fields agree on the middle by differentiating the equations and uniqueness of the analytic-angular continuation; the fields provided by the two Hermite solutions satisfy the linearized equations. A common choice of infinitesimal rigid frame aligns the Cartesian developments on the cap; a vertical height is already fixed there.

In the standard Euclidean disk coordinates $(r\cos q,r\sin q)$ the radial reference is $(x,z_0(x))$ with $\|Dz_0\|+\|D^2z_0\|=O(\lambda)$ on the closed unit disk. Choose $\lambda$ small first, allow the positive parameter neighborhood to depend on it, and fix the orientation $N$ close to the vertical. The derivative of the full map $(x,t)\mapsto X(x)+tN(x)$ is uniformly within $1/2$ in operator norm of the identity in **one fixed Cartesian frame** for $|t|\le\tau$. Integration along line segments of the convex cylinder proves global co-Lipschitz injectivity, including the rim. This proves the stated signed normal coordinates and the actual disk embedding. The reference diameters tend to $2$ with $\lambda$, and the nonzero solutions are uniformly $C^2$-close to that same reference. No convexity of the mixed-curvature middle is used here.

Finally the pole is intrinsically identifiable as the unique point at largest distance from the sole boundary circle, since that distance at a point of meridian coordinate $s$ is precisely $s_T-s$. At the reference pole the surface is umbilic. The initial derivative of its second form under $\alpha$ has nonzero traceless part, the Euclidean Hessian of $C_2(x^2-y^2)$ with $C_2\ne0$; the initial vertical normal there has unit vertical component. Thus it is nonumbilic for sufficiently small $\alpha\ne0$, $\beta=0$. Congruence of disk images would induce an intrinsic isometry fixing that pole, contrary to its principal curvatures even allowing orientation reversal. The argument concerns the disk images themselves; a future complete closed installation must supply its own distinction of images and a macroscopic full-Euclidean material witness.

The matching argument starts from the physical Hermite core studied in [R1567](../results.md) and the true positive-polar shooting equation of [R1573](R1573-a-positive-polar-cap-matches-both-physical-lines-of-the-Hermite-core.md). The twelve finite regularizations and their two physical scales are recorded in the [native audit](../notes/2026-12-10-r1577-no-jump-polar-core-words.md).
