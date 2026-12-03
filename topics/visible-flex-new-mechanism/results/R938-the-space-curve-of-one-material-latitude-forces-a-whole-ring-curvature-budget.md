# A single spatial latitude forces a curvature budget for the whole material circle

Suppose a regular $C^2$ immersion of an annulus has a circle of intrinsic symmetries acting by translations in $u$. Its metric can be written $E(t)dt^2+2F(t)dt\,du+p(t)^2du^2$. A radial change of arclength and a $t$-dependent shift of the origin of $u$ put it locally in the form $d\rho^2+p(\rho)^2du^2$, since $p>0$ and $E-F^2/p^2>0$. This changes the registration of a circle by a constant phase and retains each entire spatial latitude. Write $K_*>0$ for the proposed **absolute principal curvature bound**. The quantity denoted by $K_*$ below has the units of inverse length.

## A two-jet condition with no adjacent circles

Fix a regular material circle and consider only its curve in space, $\gamma$. Let $s$ be its own arclength, $e=\gamma_s$, and $k=|\gamma_{ss}|$. Let $T=X_\rho$ be the unit tangent orthogonal to this latitude, and choose $\nu=e\times T$. Put $c=p_\rho/p$, one real number for the entire circle. The radial Christoffel coefficient gives
$$
 e_s=-cT+\ell\nu,\qquad k^2=c^2+\ell^2,\qquad
 \ell=\nu\cdot e_s .
$$
This identity holds with continuous second derivatives, even at zero curvature. In particular a surface with the desired bound requires
$$
 \max_s k(s)^2-K_*^2\ \le\ c^2\ \le\ \min_s k(s)^2 .
 \tag{1}
$$
Thus $K_*^2\ge \max k^2-\min k^2$. If $k=0$ at any label, necessarily $c=0$ and $\max k\le K_*$. At any station with $\max k>K_*$, the sign of $p_\rho$ cannot switch in an open radial neighborhood on which that strict inequality persists. On an interval of such stations the bounds on $|(\log p)_\rho|$ in (1) can be integrated with the same sign. The inequality applies before choosing a common radial clock, any normal acceleration, or the neighboring circles of the surface.

For an arbitrary regular label $\alpha$, one evaluates $k=|\gamma_\alpha\times\gamma_{\alpha\alpha}|/|\gamma_\alpha|^3$. Any two sampled labels give the necessary lower bound $K_*^2\ge k_a^2-k_b^2$. An arbitrarily incomplete set of samples gives a valid lower bound when its two position derivatives are evaluated rigorously. To apply a radius condition for reach at least $D/10$, even a checked **lower** bound $D_-$ for the true diameter supplies the necessary test $\max k^2-\min k^2\le (10/D_-)^2$. A larger assumed diameter or a chosen tube radius gives a test for the corresponding stronger design.

Here is a quantitative cost of keeping a proposed ring. If $k_a>k_b$ and $k_a^2-k_b^2>K_*^2$, every feasible ring at the same two labels has curvature change at least
$$
 \delta_*=\frac{k_a^2-k_b^2-K_*^2}{2(k_a+k_b)} .
$$
Indeed replacing $k_a,k_b$ by $k_a-\delta,k_b+\delta$ in the difference of squares gives equality at $\delta=\delta_*<k_a$. If the original label speed is everywhere at least $v_0$, and uniform errors in the first two angular vectors are at most $d_1<v_0$ and $d_2$, put $m=v_0-d_1$. With $B=\sup|\gamma_{\alpha\alpha}|$, the curvature change is at most $d_2/m^2+4Bd_1/m^3$. To see this, write the curvature vector as $(I-ee^T)\gamma_{\alpha\alpha}/|\gamma_\alpha|^2$. The difference of the line projectors is at most $2d_1/m$, and the reciprocal squares differ by at most $2d_1/m^3$. Thus a strict gap in (1) forces an actual change in the ring's position derivatives. The bound on the curvature range itself is independent of angular reparametrization.

## Torsion and the missing first transverse column

Suppose now the spatial latitude is $C^3$ at the labels considered, $k>0$, and write $n_F,b_F,\tau$ for its Frenet normal, binormal and signed torsion, with $b_F=e\times n_F$. On each connected component of $k>|c|$ let $\sigma=\pm1$ be the sign defined by
$$
 a=c/k,\qquad h=\sqrt{1-a^2},\qquad T=-a n_F+\sigma h b_F,\qquad
 \nu=-\sigma h n_F-a b_F .
$$
The normal component of the derivative of $T$ is the mixed second form $m_{12}=\nu\cdot T_s$. Using $n_{F,s}=-k e+\tau b_F$, $b_{F,s}=-\tau n_F$, and $hh_s=-aa_s$, one obtains
$$
 \ell=-\sigma\sqrt{k^2-c^2},\qquad m_{12}=\tau+\sigma\frac{a_s}{h}
       =\tau-\sigma\frac{c k_s}{k\sqrt{k^2-c^2}} .
$$
Consequently any feasible spatial ring must admit the **same** $c$ and a single sign on each such connected component, with
$$
 k(s)^2-c^2+
 \left(\tau(s)-\sigma\frac{c k_s(s)}{k(s)\sqrt{k(s)^2-c^2}}\right)^2
 \ \le\ K_*^2 .                                             \tag{2}
$$
This is the squared norm of the column of the shape operator acting on $e$. Even if the remaining radial entry $n_{11}$ were completely free, the smallest possible spectral norm of a symmetric matrix with its two angular-column entries $\ell,m_{12}$ fixed is $\sqrt{\ell^2+m_{12}^2}$: choose $n_{11}=-\ell$ to attain it. This pointwise completion does not enforce Gauss, Codazzi, or a global extension. At $k=|c|$ retain (1) and continuity of the underlying frame. Signs may switch there; dividing by $\sqrt{k^2-c^2}$ at such a label would lose admissible rings. A test intended to exclude every sign choice must include the endpoints $c=\pm\min k$ and allow each component its own sign if the endpoint is attained.

On a curvature-budgeted family of exact circles these inequalities constrain every latitude. They do not give an error estimate from a metric $C^0$ residual alone, since that residual does not bound derivatives of the metric. A fixed regular $C^2$ limit of material positions whose pullbacks converge to an exact circle-invariant metric does satisfy (1): its curve and its first two angular derivatives are then defined at the limiting labels. This distinguishes a spatial obstruction from poor performance of one choice of radial parameter or a finite force field.

