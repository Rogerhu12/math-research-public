# A small elliptical polar disk gives the required return for any fixed positive pole tensor

**Proved.** The terminal condition of the [arbitrary elliptic strip](./R940-the-positive-strip-can-have-arbitrary-elliptic-coefficients.md) can be obtained from a genuine regular disk with a fixed, possibly very anisotropic, positive polar tensor. We give the nonlinear boundary solve, and show directly that its differential at the unperturbed background is a smooth signed-frequency multiplier modulo a compact operator, in the sense of that result. A polar *value* can be imposed by two additional real rows. The disk is small in geodesic coordinates. This imposes no smallness on the portion of positive curvature between the turn and this disk.

## Coordinates

Use geodesic Cartesian coordinates $x$ near the pole, with a half-turn invariant metric $g$ and $\det A=K(0)>0$ for a positive definite Cartesian second form $A$ at zero. Assume the local regularity and expansions of the [interior polar problem](./R940-a-nonlinear-polar-equation-uniform-to-the-critical-complex-angle-with-the-value-at-the-pole-fixed.md) for the unchanged metric, in particular order two variation of the metric and curvature with bounded scaled derivatives on annuli of all needed orders. Choose $L$ with $L^{\mathsf T}L=A$ and positive determinant. Use
$$
                 Lx=\epsilon\,y,\quad y=\rho(\cos z,\sin z),\quad
                                0\le\rho\le1 .
$$
Write $G,B$ for the metric and second form evaluated on the fixed Cartesian basis $L^{-1}e_i$ in $x$. Thus the actual tensors in $y$ have an additional factor $\epsilon^2$. At zero $B=I$ on the chosen background and
$$
       \kappa=K\det G=1+O(\epsilon^2\rho^2),\qquad
       \Gamma(G)=O(\epsilon^2\rho)
$$
where the connection is computed with $y$ derivatives. Constants may depend on $A$. We use a background with $B-I=O(\epsilon^2\rho^2)$ with the same annular derivative convention. These hypotheses in particular allow the fractional term in the Airy construction. The circle of this chart need not be a parallel of the metric. On the joining collar choose $z$ as above, $\rho(T)=1$ and $\rho_t(T)=-\sqrt T$. It is only the terminal first jet of the assignment that matters for the trace below.

Use the orthonormal polar frame of the **Euclidean $y$ chart**, denoting its components by $r,\theta$. Put
$$
 \begin{split}
   U&=(B_{11}-B_{22})/2+iB_{12},\qquad
   1+h=(B_{11}+B_{22})/2,\\
   v&=1-B_{\theta\theta}+i B_{r\theta}=e^{-2iz}U-h,\qquad
   h=\frac{(\Re v)^2+(\Im v)^2+\kappa-1}{2(1-\Re v)} .                  \tag{1}
 \end{split}
$$
The last equality is exactly Gauss. The two Codazzi equations are
$$
     (\partial_1-i\partial_2)U=(\partial_1+i\partial_2)h+G_* .
$$
Indeed the real part of the difference is $\partial_2 B_{12}-\partial_1 B_{22}$ and the imaginary part is $\partial_1 B_{12}-\partial_2 B_{11}$. Thus $G_*$ consists only of connection times form and any prescribed curl sources. We permit additional small smooth sources supported on a fixed closed interior annulus. Expanding in even Fourier modes gives
$$
     (\rho\partial_\rho+k+2)v_k
                      =-(2k+2)h_k+\rho(G_*)_{k+1}.                       \tag{2}
$$
In fact $\partial_1\mp i\partial_2=e^{\mp iz}(\partial_\rho\mp i\rho^{-1}\partial_z)$, giving both the shift and the coefficient of $h$. No derivative of the unknown occurs on the right.

## Regular response at the center

Prescribe $d_k=v_k(1)$ for $k\le-2$ even. For all sufficiently small $\epsilon$, and small $d$ in the absolute Fourier norm, (2) has a unique nearby regular solution in the class constructed below. It returns $v_k(1)$ for $k\ge0$ and a complex Cartesian value $u=U(0)$. The new pole condition $B(0)=I$ is exactly $u=0$ by (1). The response is real analytic, including the two center entries. In the complexification all conjugate equations are retained as independent equations.

To see this, put
$$
 h^*=\sqrt{1+|u|^2}-1,\qquad v^*=u e^{-2iz}-h^*,\qquad v=v^*+w.
$$
At $\kappa=1,v=v^*$ the right side of the last formula of (1) is identically $h^*$. These constants solve (2) without the last term. Use the product norm
$$
              |u|+\sum_k\sup_{0<\rho\le1}|w_k(\rho)|/\rho .
$$
For a trial set $D_k=-(2k+2)(h-h^*)_k+\rho(G_*)_{k+1}$. Integrate the new $w$ in (2) by
$$
 \begin{aligned}
 w_k(\rho)&=\int_0^\rho(s/\rho)^{k+2}D_k(s)\,ds/s &&(k\ge-2),\\
 w_k(\rho)&=\rho^{-k-2}d_k-\int_\rho^1(s/\rho)^{k+2}D_k(s)\,ds/s
                                                        &&(k\le-4),\\
 u_{\rm new}&=d_{-2}-w_{-2}(1).
 \end{aligned}                                                          \tag{3}
$$
The coefficient for the integrations from a source bounded by $C_k\rho$ is at most $1/(k+3)$ for $k\ge-2$ and $1/(-k-3)$ otherwise. Thus the factor $2k+2$ is harmless. The absolute Fourier norm is a product algebra, and after subtracting the center the same is true for the norm of the constant part plus the remainder divided by $\rho$. Formula (1) has no linear term in $v$ at the origin for $\kappa=1$. Consequently $h-h^*$ in the divided norm is $O(\epsilon^2+\delta^2)$ and its Lipschitz constant is $O(\epsilon^2+\delta)$ on a ball of radius $\delta$. The connection contribution to $\rho G_*$ is $O(\epsilon^2)$ with the same size Lipschitz constant. The additional sources are additive. This proves the contraction and the analytic claim. The same argument shows that the norm of the differential from $d$ to the nonnegative boundary entries is $O(\epsilon^2+\delta)$, since no direct boundary term in (3) feeds those entries and $h^*$ has derivative $O(\delta)$.

For each fixed finite integer $r$ one can use weights $(1+|k|)^r$, with a small enough neighborhood at that order. The fixed background lies inside it for small $\epsilon$. The weighted result also holds for higher norms without smallness of the data in those norms by differentiating simultaneous rotations of all polar data and solving with the same low inverse. In this assertion translate functions of $z$ in (2), including the shifted field $e^{-iz}G_*$ and its coefficient functions when written in $v,\bar v$. The center entry and its conjugate acquire their corresponding factors $e^{\mp 2i\theta}$ for translation by $\theta$. Equations (1)–(3) then commute with translation. Differentiation to order $r$ and interpolation give an estimate by a constant times one plus the high data norm on a bounded low ball. Indeed each product of intermediate derivatives with sum of orders at most $r$ has this bound by the weighted arithmetic-geometric mean inequality, or by applying the same interpolation to the one-parameter data curve. With enough angular derivatives, (2) gives radial derivatives on annuli, and the divided bound gives a continuous Cartesian limit with bounded first derivatives off zero near the center. Hence there is no distributional point defect in the first-order equations, by integrating over a shrinking circle. For the embedded surface one only needs continuity of the second form and the compatible frame equations. Smoothness on fixed inner annuli also follows from ellipticity.

## The symbol of the true return

Work at a fixed smooth background as above, with no added source. Use signed Fourier indices and the paired fields $v,\bar v$ in the complexified differential. On positive indices the input is the coefficient of $\bar v$ and the output that of $v$. On negative indices interchange them. Ignore the finitely many mean and pole outputs for the moment. Denote this trace differential by $D$. Then, on every fixed polynomially weighted absolute sequence space, there are smooth signed multipliers $\nu_\sigma(z)$ of modulus less than one such that $D$ differs from their action by a compact operator. A multiplier here acts by ordinary multiplication on each input sign separately and projection off zero.

We give details of this compact remainder. First, the entries of $D$ satisfy
$$
                 |D_{jk}|\le C_N(1+|j-k|)^{-N}
$$
for any fixed $N$ for which the angular background bounds are taken. Indeed translating the coefficients of the linearized equations and the background conjugates the trace map by translation. The derivatives of the translated map exist in unweighted operator norm by (3), invertibility of the contraction differential and the ordinary product estimates. On an individual entry the translation multiplies by $\exp(i(j-k)\theta)$. This proves the bound. The constants need not be uniform in $N$.

Next, for each fixed even $h$, the limit of $D_{m+h,m}$ exists as $m\to+\infty$ through even indices. Here is an explicit way to take the limit without assuming a boundary pseudodifferential calculus. Expand the linearized (3) by its convergent Neumann series in the unweighted norm. The tail has arbitrarily small operator norm. In any fixed finite part truncate the coefficient functions in their angular differences, again with arbitrarily small operator norm error. For this step view the coefficients as multiplying the paired variables $w,\bar w$ inside $h-h^*$ and $\rho G_*$, with separate bounded columns for the center terms. The factors growing linearly in the output index are followed by the bounded radial integrations estimated in (3). The divided norm of a product with $w$ uses only the undivided coefficient norm. The center columns can be truncated in the divided remainder norm. These approximations are therefore justified in exactly the low norm used for the contraction.

With the finite number of steps and bounded angular shifts, all visited field frequencies are $j=m+O(1)$ and no center term is reached for large $m$. Write $\rho=e^{-y/m}$ for $y\ge0$. The free negative mode of $v$, conjugated to the positive mode of $\bar v$, has homogeneous factor $\rho^{m-2}\to e^{-y}$. Each integration for $v_j$ in (3) is over $y\le u<\infty$ with kernel $e^{-(j+2)(u-y)/m}\,du/m$. For $\bar v_j$ it is a signed integration over $0\le u\le y$ with kernel $e^{-(j-2)(y-u)/m}\,du/m$ in absolute value. Every angular coefficient is evaluated at $e^{-u/m}$ and hence tends to its boundary value at fixed $u$. The factors linear in the index divided by $m$ have limits. The connection factors without the index give zero in the limit. At each step the integrand, including the kernel, is bounded by a fixed multiple of $e^{-|y-u|/2}$ by the low bounds and fixed bandwidth. Dominated convergence inductively gives a limit at every fixed $y$, in particular at zero. The uniform operator approximations prove existence of the limit for $D$ itself. The other sign uses the conjugate argument.

Use the limits as the Fourier coefficients of $\nu_\sigma$. The difference-majorant above gives smooth functions, or as many derivatives as needed for a fixed finite order. By the small unweighted norm bound on the return in (3), the sum of absolute values of each set of limits is strictly below one after shrinking the disk. This follows by first taking any finite subset of a single column. Thus the asserted strict modulus bound holds. After subtracting the multipliers the remainder is compact. Indeed truncate the differences $j-k$ with the weighted majorant and then use convergence to zero along each of the remaining finitely many diagonals. The two excluded means and any center entries give only finite-dimensional rows or columns.

## Returning to the strip variables

The differential of the strip second form at fixed metric and assignment has $\delta I\!I_{zz}=s p,\ \delta I\!I_{tz}=s q$ in the notation of the [geometric inverse](./R940-an-approximate-differential-inverse-for-the-actual-Airy-sphere-with-a-scalar-residual.md). Thus at the terminal circle
$$
              \delta v=-C(z)(p+i q/\sqrt T),\qquad C=s/\epsilon^2>0 .
$$
The conjugate-variable formula uses the opposite sign. With $Q_j=i\,\mathrm{sgn}(j)q_j$, the nonzero disk inputs are therefore multiplication of $Q-\sqrt T p$ by $C/\sqrt T$ modulo compact terms. The outputs are multiplication of $Q+\sqrt T p$ by $-C/\sqrt T$ modulo compact terms. Indeed moving a smooth multiplier past projection to a frequency sign costs a compact operator by finite bandwidth approximation. Means have only finite-dimensional effect. One can make the output normalization invertible by multiplying the full sequence including a mean by $1/C$ before the final projection, or use on the mean-free space the exact inverse of $\Pi_{\ne0} C$. For the latter, to solve $\Pi_{\ne0} C u=d$ with zero mean take $u=(d+c)/C$, choosing the unique constant $c$ giving zero mean since $\langle1/C\rangle>0$. This differs from the naive multiplier by a finite rank term on the projected space.

Consequently the multiplier in the strip return is $\beta_\sigma=-\nu_\sigma$ with a compact remainder. It satisfies the strict bound required for the elliptic result. The angular mean equation can be kept separately, with nonzero coefficient of $p_0$ at the limiting constant disk and hence for the small disk. More explicitly $s=(T/K)^{1/4}$ has relative variation $O(\epsilon^2)$ there, and the angular mean of the real component of (1) returns with differential $O(\epsilon^2+\delta)$ in disk units. After division by the nonzero constant scale the coefficient is thus bounded away from zero. Keeping the mean on the right as a finite row also gives the same Fredholm conclusion. The mixed mean and the two pole constraints are separate scalar conditions. The result supplies the actual terminal operator for the geometric differential, without yet determining the kernel or the nonlinear global compatibility conditions.
