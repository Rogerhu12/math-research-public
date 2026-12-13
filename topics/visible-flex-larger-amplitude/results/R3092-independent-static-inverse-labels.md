# R3092. Independent static linear tests for all-time inverse material transport

Use any of the original R2151 paths in R3088, **before** reparametrization. Write $X=Y_0$, $g=X^*e$. Keep the same $d,b,A,C$ as there. Set
$$
 m=2\cdot10^{-8},\qquad L=10^{-7},\qquad a=9.90\cdot10^{-12}.
$$
At each time independently, seek one $C^1$ ambient vector field $V$ along $X$ tangent to $X$, with $|V|\le m$, $\|dV\|_g\le L$. Index tests by $i=(p,\xi,\sigma)$ with $|\xi|_g=1$, $\sigma=\pm1$. For $e_i=dX\xi$, $w_i=dY_t\xi$ and $S=-dn$ on the moving surface put
$$
 r_i=\sigma\big(|w_i|^2-1-2e_i\cdot dV\xi\big),\qquad
 c_i=-2\sigma\langle Sw_i,w_i\rangle.
$$
Impose just the following affine directional constraints, allowing $p_i=p_j$:
$$
 \begin{aligned}
 r_i&\le a+d|c_i|,\\
 |c_j|r_i+c_i r_j&\le (c_i+|c_j|)a+c_i|c_j|C(|Y_t(p_i)-Y_t(p_j)|)
 \quad(c_i>0>c_j).
 \end{aligned}
$$

If the tests pass at every time, there is one motion continuous in spatial $C^2$ with the exact initial $X$, relative Gram error strictly below $.01$ ppb everywhere, reach $>.330655$ and both displacement bounds of R3088. In particular **no synchronization of the chosen static tangent fields is required**. The theorem supplies a sufficient system. Feasibility, the requested actual refinement sequence and its computation remain open.

**Selecting the two fields.** At each label the constraints on a scalar $z$ are $|z|\le d$ and $r_i+c_i z\le a$. Positive $c_i$ gives an upper endpoint, negative $c_j$ a lower endpoint. Comparing all such pairs including the constant bounds gives exactly the two displayed tests for the R3088 insertion, including nonemptiness at one label. Hence choose a smooth ambient height at this time, with $\|\eta\|_\infty,\|\nabla\eta\|_\infty,\|D^2\eta\|_\infty$ bounded by $d,b,A$ and directional loss below $10^{-15}$. The pair $(V,\eta)$ works with loss below $2\cdot10^{-15}$ on a neighbourhood by compactness. At zero use the zero pair. A finite time partition of unity with only the zero pair active at zero combines them by convexity, since the inequalities $r_i+c_i\eta(Y_t(p_i))\le a+2\cdot10^{-15}$ are affine in the pair. The resulting fields are continuous in the required norms.

Put $D=1+2e_i\cdot dV\xi$ for the direction under consideration. With $K=3.025$, the first directional test gives $|w_i|^2\le(1+2L+a)/(1-2Kd)<1.000002$. Thus R3088's metric proof applies unchanged to the implicit height construction, giving maps $Z_t$ with the same tube bound and
$$
 \big|\,|dZ_t\xi|^2-D\,\big|< a+5\cdot10^{-14}.
$$

**A true inverse label.** Let $U=X+V$, let $P$ be its nearest-point projection onto $X(M)$, and write $U=P+h n_X(P)$. Along every segment $X+\theta V$ the distance from the initial surface is at most $h_0=Km^2/2$. Indeed the two balls of any radius below $1/K$ tangent at $X$ give
$|\rho_X(X+\theta V)|\le\sqrt{K^{-2}+\theta^2|V|^2}-1/K$
by the signed-distance Lipschitz bound and tangency. Integrating the derivative of the distance gradient along that segment gives
$$
 |n_X(P)-n_X(X)|\le Km/(1-Kh_0).
$$
Set $v=dU\xi$. Its tangential projection at $P$ is $(I-h S_X)dP\xi$, so
$$
 \left|\,|dP\xi|^2-D\,\right|
 \le (1+L)^2((1-Kh_0)^{-2}-1)
 +\max\{L^2,(L+Km/(1-Kh_0))^2\}<3.1\cdot10^{-14}.
$$
Here the difference of the two remaining terms is $|dV\xi|^2-(v\cdot n_X(P))^2$. The same bound throughout $\theta V$ gives a homotopy of local diffeomorphisms from the identity, hence degree-one coverings on the connected sphere.

Approximate the finitely many $V$ by $C^2$ fields in $C^1$ using charts and a partition of unity, keeping the zero field exact. For these approximated $U$ solve $\rho_X(U+\lambda N_\epsilon(U))=0$ along R3087's normalized centred distance differences. On the compact tube they converge in $C^1$ to the distance gradient. The limiting root is $-h$ and its scalar derivative is one. The resulting maps $X\circ\psi_t$ are continuous into spatial $C^2$, uniformly close to $P$ in $C^1$, and keep the exact identity at zero. Thus they give diffeomorphisms with squared speed discrepancy from $D$ below $4\cdot10^{-14}$ and position change from $X$ below $3\cdot10^{-8}$.

Finally use $Z_t\circ\psi_t^{-1}$. Its true relative error is at most
$$
 (a+9\cdot10^{-14})/(1-2L-4\cdot10^{-14})<10^{-11}.
$$
The image and reach are unchanged. For material displacement substitute $\psi_t(p)$ as the label, losing at most $3\cdot10^{-8}$ from the initial map, uniformly over rigid motions. This leaves both strict R3088 displacement bounds.

