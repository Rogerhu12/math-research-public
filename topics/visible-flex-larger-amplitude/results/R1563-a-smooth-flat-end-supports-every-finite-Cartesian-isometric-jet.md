# R1563. Smooth flat outer jets and finite-order Cartesian isometry on a two-plateau end

**Status.** One positive smooth rotational graph slope, extended by zero at its finite outer circle, is constructed below. For every fixed integer $j\ge2$, its physical height equation has exactly one real line of solutions extending flatly across that circle. The limiting cell matrix is explicit. The estimates hold throughout the cells and cover all spatial derivatives of each fixed-mode infinitesimal position field. Under the stronger inequality below, every finite combination of the natural fields starts a Cartesian isometric jet of any prescribed finite order on this entire end, with its outer planar collar fixed.

The [dyadic flat collar R734](../../visible-flex-new-mechanism/results/R734-dyadic-flat-collar-and-true-decaying-spinor-directions.md) already gives an indefinitely alternating radial profile, a limiting product of two shears, and an actual flat-ended $C^2$ bending direction for each fixed $j\ge2$. Its cells have geometrically shrinking widths and its estimates cover two physical derivatives. In the present profile the widths decrease polynomially and the slope scale decreases geometrically. This gives flatness of all physical derivatives and a closed quadratic estimate for recursively solving every finite Darboux order on the entire terminal annulus.

The [short-annulus transfer theorem](../../visible-flex-new-mechanism/results/R940-any-finite-list-of-angular-height-transfers-can-be-matched-exactly-on-a-logarithmically-short-annulus.md) supplies the canonical variables and separate finite-mode steering. The [512-layer installation](../../visible-flex-new-mechanism/results/R940-the-genuinely-longer-cap-has-certified-lines-and-complete-two-jets-through-its-reciprocal-impedance-layers.md) uses low and high slope plateaus over a finite prefix, then joins a [Morse continuation](../../visible-flex-new-mechanism/results/R940-the-actual-physical-morse-tail-has-unique-flat-low-mode-lines-with-a-uniform-cone-from-cell-seven.md) with quantitative two-mode enclosures. [R633](../../visible-flex-new-mechanism/results/R633-flat-ended-morse-double-kernel-global-reference.md) proves a common weighted inverse on its Morse-based input. Here the low and high plateaus and their wide smooth joins continue to the accumulation circle itself. All frequency-by-frequency conclusions below refer to this one new profile.

## The actual radial graph

Write $y=\log r$. Fix $r_0>0$, an integer $N\ge1$, and $H,\eta,c_0,a,b>0$ with $ab>1/4$. For $n=0,1,\dots$, set
$$
 h_n=H/(N+n)^2,\qquad d_n=(2+3\eta)h_n,\qquad
 y_n=\log r_0+\sum_{i<n}d_i,\qquad c_n=2^{-n}c_0.
$$
Then $r_*=\exp(\lim y_n)$ is finite. Choose one fixed smooth step $\chi:[0,1]\to[0,1]$ flat to all orders at its endpoints and strictly between zero and one in its interior. In cell $[y_n,y_{n+1}]$ let $w=c_n W$. In physical order use the following five pieces:

| Width in $y$ | $W$ |
|---|---|
| $\eta h_n$ | log-interpolate $1$ to $h_n/a$ |
| $h_n$ | $h_n/a$ |
| $\eta h_n$ | log-interpolate $h_n/a$ to $b/h_n$ |
| $h_n$ | $b/h_n$ |
| $\eta h_n$ | log-interpolate $b/h_n$ to $1/2$ |

A log-interpolation from $u$ to $v$ is $u^{1-\chi(t)}v^{\chi(t)}$ in normalized piece coordinate $t$. End values and all jets agree at each junction. On each cell,
$$
 \sup|\partial_y^k w|\le C_k c_n h_n^{-1-k}(1+|\log h_n|)^k .
$$
This follows by differentiating the exponential and using the bounded derivatives of the fixed step. A constant can absorb finitely many large first cells. The right side tends to zero for every $k$. Extending $w=0$ at and beyond $r_*$ is therefore smooth. One may extend $w=c_0$ directly to the left near $r_0$. The graph has height $z(r)=z(r_0)+\int_{r_0}^r w\,dr$. Its two absolute principal curvatures are $|\nu_r|$ and $\nu/r$, where $\nu=w/\sqrt{1+w^2}$. On this tail both go uniformly to zero with $c_0$ at fixed other parameters.

## The full-cell limit

For one fixed $j\ge2$, let $m=j^2,\ \Lambda=m(m-1)$. The physical height equation is
$$
 f_{yy}+(\kappa-1)f_y-m\kappa f=0,\qquad \kappa=(\log w)_y.
$$
Within cell $n$, put $s=y-y_n,\ V=e^{-ms} f,\ p=W e^{(2m-1)s},\ Z=pV_y$. Direct substitution gives $V_y=Z/p,\ Z_y=-\Lambda pV$. At the entrance the physical coordinates $x_n=(f,f_y-mf)^\top$ are $(V,Z)^\top$. Write $E=e_{12},F=e_{21}$.

In normalized time, on the two constant plateaus the generators converge uniformly to $aE$ and $-b\Lambda F$, respectively. On each log join the rescaled absolute entries are bounded by fixed multiples of $h_n/W$ and $h_nW$ for this $j$. They are uniformly bounded and tend to zero at every interior normalized time: the power of $h_n$ in $W$ lies strictly between $-1$ and $1$ there. Dominated convergence and the integral equation imply that every join matrix tends to identity. The same integral bounds control the canonical fundamental matrices up to **any interior point** by a constant independent of $n$ for fixed $j$.

At the exit one must convert back to physical coordinates: $x_{n+1}=\operatorname{diag}(e^{m d_n},2e^{(1-m)d_n})(V,Z)^\top$. Thus the genuine transfer $B_{n,j}$ tends to
$$
 B_j=\operatorname{diag}(1,2)(I-b\Lambda F)(I+aE)
   =\begin{pmatrix}1&a\\-2b\Lambda&2-2ab\Lambda\end{pmatrix}.
$$
It has determinant $2$ and trace $3-2ab\Lambda<-3$. Its characteristic polynomial is negative at $-1$ and positive at zero, giving one root $\lambda_s\in(-1,0)$ and another $\lambda_u<-1$.

## The unique flat physical field

In a fixed real eigenbasis of $B_j$, write the cell matrix with entries $A_n,P_n,C_n,D_n$ in row order. It converges to $\operatorname{diag}(\lambda_s,\lambda_u)$. For sufficiently late $n$ the backward action on slopes,
$$
 t\longmapsto\frac{A_n t-C_n}{D_n-P_n t},
$$
maps a fixed small closed interval about zero into itself and contracts there uniformly: its derivative converges uniformly to $\lambda_s/\lambda_u$. Backward iteration from deeper cells gives a unique invariant slope $t_n$ there. On this line, the first component at each step is multiplied by $A_n+P_n t_n$; for any $\theta\in(|\lambda_s|,1)$ its absolute value is at most $\theta$ eventually. Off it, the deviation of the second component from $t_n$ times the first is multiplied by $D_n-P_n t_{n+1}$, whose absolute value is eventually greater than one by a fixed amount. Since all finite transfers are invertible, a unique line extends to the first cell, and every vector outside it is unbounded along the cell endpoints in these two physical coordinates.

The stable data satisfy $|x_n|\le C\theta^n$. The interior transfer estimate above gives $|f|+h_n|f_y|\le C_j|x_n|$. The derivative bounds $\|\partial_y^k\kappa\|_\infty\le C_k h_n^{-1-k}(1+|\log h_n|)$, together with the physical equation, give for $k\ge1$
$$
 \sup_{\mathrm{cell}\ n}|\partial_y^k f|
 \le C_{j,k}\, h_n^{-k}(1+|\log h_n|)^k\,|x_n|.
$$
Polynomial factors in $n$ are dominated by $\theta^n$. All derivatives tend to zero, also in physical $r$ since $r_0\le r\le r_*$. Thus $f$ extends by zero smoothly. Outside this line even the pair $(f,f_y)$ cannot stay bounded. The two real phases are recovered by rotating the angular parameter. For the cosine phase the radial and azimuthal displacement coefficients are $A\cos(jq)$ and $-A\sin(jq)/j$, where $A=w(r f_r-j^2 f)/(j^2-1)$; the vertical component is $f\cos(jq)$. They and all their derivatives extend flatly. No logarithmic slope of $f$ was used at its zeros.

The stable line and the normalized heights are unchanged by scaling the whole $w$ by a positive constant. Small reference curvature consequently gives no smallness estimate for the inlet-normalized $f_{rr}$. The constants and the index at which the cone is invariant may depend on $j$. Uniform bounds in angular frequency, finite-amplitude isometry, a macroscopic material witness, compatibility with a particular upstream state, and a closed body's all-time tube need additional arguments.

## Formal nonlinear bending on this complete terminal annulus

Assume $ab>5/16$. Then $\det(-I/2-B_2)=15/4-12ab<0$, so $|\lambda_{s,2}|<1/2$. The absolute value of the stable eigenvalue decreases with $\Lambda$. Choose one number $|\lambda_{s,2}|<\theta<1/2$. Every fixed-mode natural field above and all its cellwise derivatives are $O(n^{C}\theta^n)$, with the power and constant allowed to depend on the derivative and mode. Any fixed finite linear combination is permissible for the initial height $u_1$.

For the actual graph $z_0'(r)=w$ on $r_0\le r\le r_*$, use its single fixed material metric $g=E_0 dr^2+r^2dq^2$, $E_0=1+w^2$. Extend the graph horizontally over an open annulus beyond $r_*$. For every $N$ there are real smooth functions $u_2,\dots,u_N$, all flat against zero at the outer circle, giving the height $z=z_0+\sum_{l=1}^N\beta^l u_l$ whose Darboux equation holds through order $N$. The choices can be made recursively in one formal series. There is also a global Cartesian position jet of order $N$ on the whole terminal annulus, with the outer horizontal collar fixed, realizing this one metric through order $N$.

To prove this write $\mathcal H u=\nabla_g^2 u$ in the coordinates $r,q$, and $D=K_g\det(g)=rww'/E_0$. The graph equation is $\det\mathcal H z-D(1-|dz|_g^2)=0$. Its exact linearization at $z_0$ is
$$
 \frac{r}{E_0}\left[(w u_r)_r+\frac{w'}r u_{qq}\right].
$$
Indeed $\mathcal H z_0=\operatorname{diag}(w'/E_0,rw/E_0)$. The other terms of the residual are exactly $\det\mathcal H u+D|du|_g^2$ for $u=z-z_0$. At each new order take the already known quadratic coefficients on the right with the minus sign. They have finite angular support. After multiplication by $rE_0/w$, the equation in mode $j$ is precisely
$$
 f_{yy}+(\kappa-1)f_y-j^2\kappa f=S.
$$
On cell $n$, $w^{-1}\le C\,2^n/h_n$; every derivative of $1/w$ has the same exponential factor with a further polynomial in $n$. The coefficients of the Hessian, of its determinant, and of $D|du|_g^2$ are smooth and bounded with all derivatives on this compact annulus. If every already chosen $u_l$ and its derivatives are $O(n^C\theta^n)$, then $S$ and each derivative are $O(n^C(2\theta^2)^n)$. This rate is strictly smaller than $\theta$.

In the cell system for $(V,Z)$, the extra forcing is $(0,p e^{-ms}S)$. The integral of $p$ over any cell is bounded for fixed $j$. The bounded within-cell transfers proved above and the bounded physical exit conversion therefore give the recurrence $x_{n+1}=B_{n,j}x_n+d_n$ with $|d_n|\le C n^C(2\theta^2)^n$. For $j\ge2$, the two eigenvalues of $B_j$ have magnitudes on opposite sides of $\theta$. For $j=0,1$, the same derivation gives $\Lambda=0$ and the eigenvalues $1,2$, both larger than $\theta$. On sequences bounded after division by $\theta^n$, the constant-matrix inhomogeneous equation has a bounded right inverse: sum the stable component forward from a zero value at a sufficiently late starting cell, and sum each unstable component backwards from infinity. Geometric series bound both sums. Since $B_{n,j}\to B_j$, the additional operator $x_n\mapsto(B_{n,j}-B_j)x_n$ on that tail has arbitrarily small norm after the fixed shift of one index. Neumann iteration gives a solution $x_n=O(\theta^n)$. Invert the finitely many earlier cell matrices to reach $r_0$. Integration within cells and repeated differentiation of the forced physical equation give the required $O(n^C\theta^n)$ bounds for all spatial derivatives. This proves the induction, including the mean and first harmonics. It prescribes no independent higher-order Cauchy data at the inner cut.

For the position jet, put $h_\beta=g-dz\otimes dz$. Near $\beta=0$ this is positive definite since $h_0=dr^2+r^2dq^2$. Its curvature vanishes through order $N$, by the graph curvature identity in [R1559](R1559-projecting-a-radial-metric-disk-by-its-circle-turning.md). Equivalently apply the Gauss equation to the graph of $z$ over $(r,q,h_\beta)$: the coefficient of $K_{h_\beta}$ is nowhere zero when $h_\beta$ is positive. Work modulo $\beta^{N+1}$. The oriented orthonormal frame connection of $h_\beta$ is flat in this truncated ring. Parallel transport the standard planar frame from the outer flat collar. The annulus's fundamental group is generated by one circle in that collar, where the holonomy is exactly identity. Thus the frame is single-valued throughout. Its dual coframe is closed by the torsion-free equation, and both periods vanish on that same outer circle because the coframe equals $dx,dy$ there. It integrates to a single-valued planar position jet $Y_\beta$ agreeing with the original planar chart on the open outer collar. Then $(Y_\beta,z)$ has all three material Gram coefficients equal to $g$ through order $N$, with smooth coefficients up to and across the outer rim. Each fixed truncation gives an actual polynomial-in-$\beta$ map with Gram error $O_N(|\beta|^{N+1})$ on the compact annulus. The construction supplies neither convergence of this formal series at a fixed nonzero amplitude nor the independent inner-port matching needed for a whole closed body.
