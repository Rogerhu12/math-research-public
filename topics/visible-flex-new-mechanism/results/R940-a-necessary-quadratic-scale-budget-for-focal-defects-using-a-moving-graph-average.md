# A necessary quadratic scale budget for focal defects using a moving graph average

**Proved.** On compact material subcharts away from the net and mirrors, for the same focal pressure and $B=G S$, $S=dX^{-1}dN$, we have
$$
 \int\dashint_{B(p,h)}(kG_y+\epsilon B_y)(a,a)\,dy\,d\rho(p,a,\epsilon)
 \le C\left[h^2\left(1+\sum_{K_i\le 1/h}K_i^{3/4}\right)
                   +h\sum_{K_i>1/h}K_i^{-1/4}\right].               \tag{1}
$$
Use constant coordinate extensions of the tagged material vectors. This removes the $h^{3/2}$ term from the [earlier estimate](./R940-more-than-half-a-derivative-of-mean-square-directional-control-at-charged-focal-points.md). In particular a single bound $C K_l^{3/4}h^2$ holds on the **entire** range $K_{l+1}^{-1/4}\le h\le K_l^{-1}$.

The [superlacunary objective and selection](./R940-one-saturated-equilibrium-testing-superlacunary-directions-in-the-physical-octant.md) may also use $K_1=256$, $K_{l+1}=2^{K_l^{20}}$, with all other choices unchanged. Indeed the finite truncations, summable first derivative bounds and tail passages there are unchanged. The two errors at frequency $K_l$ only use $\sum_{i<l}K_i^{3/4}=o(K_l^{3/4})$ and $\sum_{i>l}K_i^{-1/4}=o(K_l^{-1/4})$. The two stationary phase errors use $\sum_{i<l}K_i^{3/4}=o(K_l^{1/4})$ and $K_l\sum_{i>l}K_i^{-1/4}=o(K_l^{1/4})$. All four hold for the displayed choice. This permits arbitrarily long blocks with the same quadratic coefficient in (1).

## Graph variation including the first derivative terms

Take a local graph $(x,u(x))$ with vertical unit $e$ and $n=N\cdot e$ positive and bounded below. The two horizontal components are denoted by subscript $H$. At a tag put $v=dX_p(a)$, $b=v_H$, $d=Du(x)$, $v_e=d\cdot b$, so $|b|^2+v_e^2=1$, $N_H=-nd$. For smooth $U$ on the horizontal plane take the velocity $V=e(U(X_H)-X\cdot e)$ locally. On the graph it has focal variation
$$
 T[V]=\epsilon nD^2U[b,b]-k-k n^2 d\cdot(DU-d)
                                   -2k v_e b\cdot(DU-d).            \tag{2}
$$
This uses the exact same tags even when their base distribution is singular. For justification mollify the immersion in a smooth material chart in the composition, pass first with fixed smooth $U$, and use [strong calibration](./R940-actual-principal-curvature-saturation-almost-everywhere-with-no-exception-for-other-contacts.md). In fact $\nabla^2_G X_\ell(a,a)\to\epsilon kN$ in $L^1(\rho)$, since the normal component converges by calibration and the tangential one tends to zero uniformly by the a.e. Gauss formula with continuous connection and a bounded second form. Thus the chain rule uses the extra term $k n(DU\cdot N_H-n)$. The first derivative term is $-2k v_e(DU\cdot b-v_e)$. These give (2). A fixed smooth spatial cutoff can be included by the product rule.

Take a nonnegative smooth cutoff $\chi$ on the graph base equal to one on a neighborhood of our compact patch. For $0<\delta<1$ and small $h$ put
$$
    r(x)=h(\chi(x)+\delta),\qquad
    U(x)=\int u(x+r(x)z)\varphi(z)\,dz
$$
with smooth even probability kernel supported in the unit disk and positive in its interior. Multiply the velocity by a fixed nonnegative cutoff equal to one near the support of $\chi$ and zero near the edge of the chart. Reflect as usual. $U$ is smooth by changing variables in the kernel. The value of the velocity is $O(h^2)$, its derivative $O(h)$, and in the outer cutoff transition these are $O((h\delta)^2),O(h\delta)$ by symmetry and $C^{1,1}$ regularity.

## Cancellation in the differentiated average

Write brackets for the kernel average, $y=x+r(x)z$, $d_y=Du(y)$, $n_y=(1+|d_y|^2)^{-1/2}$, and $g_y=I+d_y\otimes d_y$. The matrix
$$
        P_y=k g_y-\epsilon n_y D^2u(y)
$$
is bounded positive semidefinite a.e. Put $D=\langle P_y[b,b]\rangle$. Then
$$
 \begin{split}
 DU &= \langle d_y\rangle+O(h^2),\\
 D^2U[b,b]&=\langle D^2u(y)[b,b]\rangle+
              2r_b\langle D^2u(y)[b,z]\rangle+O(h^2).
 \end{split}
$$
Indeed the terms with $Dr,D^2r$ against $\langle d_y\cdot z\rangle$ gain an extra $O(h)$ by evenness. The terms quadratic in $Dr$ are bounded by the Hessian bound. The mixed average is $O(h+\sqrt D)$ since $k g_y[b,z]/n_y$ has mean $O(h)$ and $|P_y[b,z]|\le C\sqrt{P_y[b,b]}$.

Expand the smooth function of slope
$$
     \frac{n}{n_y}g_y[b,b]
       =1+n^2d\cdot(d_y-d)+2v_e b\cdot(d_y-d)+O(h^2).
$$
Both linear terms cancel in (2). The negative term $-\langle(n/n_y)P_y[b,b]\rangle$ is at most $-(1-Ch)D$. Absorb $C h\sqrt D$ into it. Consequently on the inner chart $T[V]\le-D/2+C'h^2$ for small $h$. Multiplication by the outer cutoff preserves this upper estimate with cutoff on the deficit and extra error $C h\delta$.

Insert the velocity in the balance, using the $O(h^2)$ value bound at every order-zero term including diameter contacts, and the two derivative estimates of the superlacunary objective at frequencies below and above $1/h$. This proves (1) for the graph deficit after letting $\delta\downarrow0$. On the compact patch the averaging radius is $h(1+\delta)$, so a fixed enlargement controls the unweighted disk average. A constant change in scale only costs a constant in (1), since each summand on the right is $\min(h^2K_i^{3/4},hK_i^{-1/4})$.

Finally, in changing back to material coordinates the transported horizontal vector differs from $b$ by $O(h)$ by the Lipschitz first jet. Positive semidefiniteness bounds the deficit on the new vector by twice the old plus $O(h^2)$. The area densities are uniformly comparable. A finite cover proves (1).