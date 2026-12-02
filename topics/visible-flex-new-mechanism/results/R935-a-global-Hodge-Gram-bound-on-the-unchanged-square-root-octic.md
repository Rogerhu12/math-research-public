# Global Gram error of a rational rotation field on the unchanged square-root octic

Let the unit round material sphere carry its standard orientation and area $d\Omega$. For a smooth immersion $X:S^2\to\mathbb R^3$ write $g=dX^TdX$ and $m_X=\inf_p\sigma_{\min}(dX_p)>0$, using round unit tangent vectors. A smooth rotation $R:S^2\to SO(3)$ always yields a smooth globally defined material position $F$ whose Gram error satisfies
$$
 \sup_{p,\ v\ne0}\left|\frac{|dF_pv|^2}{g_p(v,v)}-1\right|
 \le 2\frac{e}{m_X}+\left(\frac{e}{m_X}\right)^2,
 \qquad e=\frac\pi2\left\|\star d(R\,dX)\right\|_\infty.
$$
Here $\star$ turns a vector-valued two-form into its coefficient relative to $d\Omega$. The position is the round Hodge projection of $R\,dX$, with an arbitrary constant translation. This bound applies uniformly in load whenever the curl bound does. Below a finite material net and the actual rotation coefficients bound that supremum on the *original* square-root octic; no substitution of a different material metric occurs. Unlike a zero-curl criterion, the estimate constructs positions with quantitative error also for nonzero curl.

## The global position and constant

Put $\omega=R\,dX$. Solve $\Delta F=d^*\omega$ componentwise with zero mean for the nonnegative round Laplacian $\Delta=d^*d$. Its right side integrates to zero. The residual $\omega-dF$ is co-closed. Since $H^1(S^2)=0$, it is $\pm\star d\Delta^{-1}(\star d\omega)$ componentwise, with the sign depending on the Hodge convention. The source $\star d\omega$ has zero mean in each physical component by Stokes. The inverse here acts on mean-zero functions. Adding a constant to $F$ or to a scalar Green primitive has no effect on a differential.

The mean-zero Green kernel differs from $-(4\pi)^{-1}\log(1-\cos\theta)$ by a constant, where $\theta$ is geodesic distance. For instance the small-circle outward flux gives the unit point mass and its radial Laplacian off the pole is the compensating constant. Its gradient has length $(4\pi)^{-1}\cot(\theta/2)$, and
$$
 \int_{S^2}|\nabla G|\,d\Omega
 =\tfrac12\int_0^\pi\cot(\theta/2)\sin\theta\,d\theta
 =\pi/2 .
$$
For a round unit tangent and a Euclidean unit covector in the target, contract the vector-valued integral with both. The absolute value is at most $(\pi/2)\|\star d\omega\|_\infty$. Taking suprema gives the stated *operator* norm bound without a factor $\sqrt3$. Since $|\omega(v)|=|dX(v)|$ and $|dX(v)|\ge m_X|v|$, expanding $|\omega(v)+(dF-\omega)(v)|^2$ proves the Gram inequality. Polarization, or the operator norm of $g^{-1/2}(dF^TdF-g)g^{-1/2}$, bounds the mixed as well as the two diagonal components in a $g$-orthonormal material frame. When $e<m_X$ the projection is an immersion. Smooth data give smooth positions. A smooth polynomial or nonsingular rational load dependence gives continuous $C^2$ positions on a compact load interval by its fixed linear elliptic solution operator. Embeddedness, reach, material displacement, image displacement and convergence to an exact isometry require their own estimates.

## A complete time numerator

Let $r\in[-1,1]$ and set $Q=(D,N)$ with scalar $D$ and vector $N$, polynomial in $r$ of degree at most $d$, $D(0)=1$, $N(0)=0$. Define the rotation of $v\in\mathbb R^3$ by
$$
 Rv=v+2\frac{D\,N\times v+N\times(N\times v)}{D^2+|N|^2}.
$$
Assume a global lower bound $D^2+|N|^2\ge b>0$ for the whole material and load interval. For example, with an orthonormal real harmonic basis for normalized round area, $|Y_{\ell m}|\le\sqrt{2\ell+1}$ by the addition theorem. Thus
$$
 1-\sum_{j\ge1,\ell,m}|D_{j,\ell m}|\sqrt{2\ell+1}>0
$$
gives a global lower bound on $D$ and its square gives $b$. A separately proved lower bound on the quaternion norm also works when $D$ crosses zero. For the usual Cayley coordinate $D=1$, one may always take $b=1$.

Set $M=D\,dN-N\,dD-N\times dN$ and
$$
 C_X(r)=\star (M\times\wedge dX)=\sum_{k=1}^{2d}r^k C_{X,k}.
$$
The body angular differential of $Q/|Q|$ is $2M/(D^2+|N|^2)$, obtained by quaternion multiplication and differentiation. Hence
$$
 \|\star d(R\,dX)\|_\infty
 \le (2/b)\sup_{p,r}|C_X(r,p)|
 \le (2/b)\sum_{k=1}^{2d}\|C_{X,k}\|_\infty .
$$
For one specified load, evaluate the *combined* numerator there before estimating its norm to retain cancellation. The same applies to an arbitrary set of subintervals, by converting the finite time polynomial in each to a Bernstein basis: by the convex hull property its norm is at most the maximum norm of the vector Bernstein coefficients on that subinterval. Coefficients of the numerator vanish identically if it vanishes at $2d$ distinct nonzero loads at every material point, since it also vanishes at zero. Exact vanishing gives a genuine exact isometric family on the one material wherever the denominator stays nonzero. A small finite upper bound gives the preceding quantitative Gram conclusion.

## A material net on a polynomial sphere

Suppose temporarily that every Cartesian component of $\widetilde X$ is a polynomial on the unit sphere of degree at most $J$, and those of $D,N$ have spatial degree at most $L$. In ambient material coordinates $n=(n_1,n_2,n_3)$,
$$
 \star(df\wedge dh)=n\cdot(\nabla_{\mathbb R^3}f\times\nabla_{\mathbb R^3}h).
$$
The right side does not depend on the polynomial extensions away from the sphere. It has degree at most $\deg f+\deg h-1$. Consequently each Cartesian component of $C_{\widetilde X,k}$ has spatial degree at most $B=2L+J-1$, including the terms with $D_0=1$. The same degree bound holds for the combined numerator at a fixed load and for any Bernstein time coefficient.

Let $\mathcal N$ be a geodesic $h$-net of $S^2$, $Bh<1$. If $P$ is a vector polynomial of spherical degree at most $B$, Bernstein's inequality on every great circle gives $\|dP\|_{\infty,\mathrm{op}}\le B\|P\|_\infty$. To see the vector assertion, contract the great-circle derivative with any fixed Euclidean unit vector and apply the scalar trigonometric inequality to that contraction. Moving from a maximizing material point to its nearest net point yields
$$
 \|P\|_\infty\le \frac{\max_{q\in\mathcal N}|P(q)|}{1-Bh}.
$$
A net with rational spherical coordinates is convenient for directed arithmetic. In a quadrant set $\theta=2\arctan u$ and $\phi=2\arctan v$ with $u,v\in[0,1]$, and take midpoints of $M_\theta,M_\phi$ equal parameter intervals. Reflect the hemispheres and all angular quadrants. Both sines and cosines are rational at each node. Since both angle maps have derivative at most two, each angular-coordinate error to a nearest point is at most $1/M_\theta$ or $1/M_\phi$. The spherical metric $d\theta^2+\sin^2\theta\,d\phi^2$ gives
$$
 h\le\sqrt{M_\theta^{-2}+M_\phi^{-2}}.
$$
For the archived principal sector the evaluation needs just the northern hemisphere and $0\le\phi\le\pi$. Under either material reflection $S:(n_1,n_2,n_3)\mapsto(n_1,-n_2,n_3)$ or $S:(n_1,n_2,n_3)\mapsto(n_1,n_2,-n_3)$, the constant corresponding physical matrix is $Q=S$. The actual reference obeys $X\circ S=QX$, the denominator is scalar-even and the axial harmonic parities give $N\circ S=\det(Q)QN$. Thus $S^*M=\det(Q)QM$ and $S^*(M\times\wedge dX)=Q(M\times\wedge dX)$ by the cross-product rule. Since $S$ reverses round orientation, $C_X\circ S=-Q C_X$ and its Euclidean norm is unchanged. The same transformation applies coefficientwise, and reflections furnish the missing quadrants and southern hemisphere. At a fixed load the axial field may lack half-turn symmetry, so both northern quadrants in $[0,\pi]$ are retained.

In the archived-state evaluator the trigonometric entries are rounded from exact rational powers, while latitude coefficients and derivatives are enclosed with directed dyadic arithmetic. The final vectorized contraction uses IEEE 754 binary64 round-to-nearest with unit roundoff $2^{-53}$, no overflow, and a standard BLAS dot accumulated by ordinary floating additions and multiplications (possibly fused multiply-add or a shorter pairwise reduction). The length-$n$ dot forward error is bounded by $\gamma_{2n}\sum|a_i b_i|$, where $\gamma_k=ku/(1-ku)$ and $u=2^{-53}$. The source uses the larger $\epsilon=2^{-52}$, accounts separately for rational-to-binary and enclosed basis errors, and propagates them by the vector 1-norm. A three-dimensional floating cross product uses two products and one subtraction per component; the subsequent two cross products and vector additions in $(w_\theta-w\times w_\theta)\times X_\perp-(w_\perp-w\times w_\perp)\times X_\theta$ give an arithmetic allowance below the explicit $300\epsilon(1+W)(T H+P E)$ envelope used by the program. Here the capital letters are 1-norm upper bounds for the corresponding fields. The source adds an absolute allowance for underflow and inflates the accumulated upper bound outward. These machine assumptions concern the final sampled contraction only; the polynomial degree, material covering, dyadic normalizations and Green constant are independent of BLAS.

## Retaining the original octic metric

In principal physical axes write
$$
 X(n)=\left(n_1[V(z)+c(z)]/\sqrt{\sigma+q},\;
              n_2[V(z)+c(z)]/\sqrt{\sigma-q},\; z\right),\qquad
 z=n_3,\quad V=\sqrt{P(z)},\quad P>0 .
$$
Here $P$ is the original even octic-profile radicand, $c$ any one fixed even polynomial design correction (including zero) and $\sigma>|q|$. Let $S(z)$ be a polynomial approximation to $V$ used solely for bounding the residual. Assume rigorously proved $\delta_0\ge\|V-S\|_\infty$ and $\delta_1\ge\|V'-S'\|_\infty$. Define $\widetilde X$ by replacing $V$ with $S$ in these *estimates*; $J\le 1+\max(\deg S,\deg c)$. In a circular round orthonormal tangent frame, the horizontal derivative columns of the difference before the fixed affine map are perpendicular, of respective sizes at most $|z(V-S)-(1-z^2)(V'-S')|$ and $|V-S|$. Thus
$$
 \|dX-d\widetilde X\|_{\infty,\mathrm{op}}
 \le (\delta_0+\delta_1)/\sqrt{\sigma-|q|}=\Delta .
$$
For a particular time coefficient $M_k$ of the vector one-form, put $I_k\ge\|M_k\|_{\infty,\mathrm{op}}$. The wedge contains two cross products in an orthonormal frame and hence $\|C_{X,k}-C_{\widetilde X,k}\|_\infty\le 2 I_k\Delta=:E_k$. Each $I_k$ follows from the coefficient triangle inequalities: use $\sqrt{2\ell+1}$ per basis value and $\ell\sqrt{2\ell+1}$ per basis differential by great-circle Bernstein, then convolve the temporal coefficient bounds in $D\,dN-N\,dD-N\times dN$. If $A_k$ is a certified upper bound for $\max_{q\in\mathcal N}|C_{X,k}(q)|$ on the **true** octic, the polynomial net estimate gives
$$
 \boxed{\quad \|C_{X,k}\|_\infty\le
                  E_k+\frac{A_k+E_k}{1-Bh}.\quad}
$$
The same formula for a combined time value uses its actual $M(r)$ bound. For a time Bernstein coefficient take the corresponding linear combinations or directly bound the one-form coefficient in that basis. The global Gram inequality uses the actual $X$, and $F$ is the Hodge position of $R\,dX$ on the same fixed material. Both the approximation and its error disappear from the construction of $F$.

There is a short rational check for $S$. Propose any rational even Chebyshev polynomial, for example by dyadically rounding an initial spectral approximation. Compute the Chebyshev coefficients of $H=S^2-P$ in exact arithmetic. If the variable is $w=2z^2-1$, their absolute sum bounds $e_0=\|H\|_\infty$ from above and $4\sum j^2|H_j|$ bounds $e_1=\|H'\|_\infty$ from above, since $|dw/dz|\le4$ and $\|T_j'\|_\infty\le j^2$. Let $P\ge p_0>0$, $e_0<p_0$, and check $S(0)>0$. Then $S\ge s_0=\sqrt{p_0-e_0}$ throughout. Differentiating $S^2-V^2=H$ gives admissible bounds
$$
 \delta_0=\frac{e_0}{s_0+\sqrt{p_0}},\qquad
 \delta_1=\frac{e_1+\delta_0\|P'\|_\infty/\sqrt{p_0}}{2s_0}.
$$
To bound $m_X$, put $a=(\sigma+|q|)^{-1/2}$ and $U=V+c$. Orthogonality of the circular horizontal radial and azimuthal columns gives the lower bound
$$
 m_X^2\ge\inf_{-1\le z\le1}\min\big\{1-z^2+
       a^2[zU-(1-z^2)U']^2,\ a^2U^2\big\}.
$$
It is a one-variable interval calculation on the original material. With $c=0$ and $t=z^2$, the first entry is $1-t+a^2t(P-(1-t)P_t)^2/P$, so only the known rational polynomial and affine constants are needed. All upper bounds can be rounded upward and all positive lower bounds downward. A stored floating collocation maximum without the material covering, approximation and arithmetic errors does not itself give the boxed bound.

This result concerns quantitative position reconstruction and global error on fixed material and load intervals. It does not turn a nonzero residual into an exact isometry or a finite collection of snapshots into an all-time reach estimate.
