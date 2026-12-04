# A normalized vertical slope gives a rank-one curvature formula and a scalar endpoint equation for an entire supported annulus

**Proved.** Suppose each horizontal section of a $C^2$ physical annulus has positive support $h(z,\theta)$ and positive radius of curvature $\rho=h+h_{\theta\theta}$. Its complete two-sided curvature can be controlled using the normalized vertical slope $q=h_z/\sqrt{1+h_z^2}$, its two first derivatives, and $\rho$. Both normal signs and the angular coupling matter at a noncircular section.

Write $a=(1-q^2)^{-1/2}$. With the outward normal used in [the horizontal-support calculation](R938-a-linear-matrix-bound-on-horizontal-support-controls-both-physical-principal-curvatures-through-a-nonconvex-annulus.md), use the two unit tangent vectors $e_1=t_\theta$ and $e_2=(e_z+h_z n_\theta)/a$. In the convention $II=N\cdot d^2X$, the whole symmetric matrix is
$$
 S=\begin{pmatrix}0&0\\0&q_z\end{pmatrix}-
 \frac1{a\rho}\binom{1}{-a^2q_\theta}\begin{pmatrix}1&-a^2q_\theta\end{pmatrix}.
$$
Indeed the earlier three entries are $-1/(a\rho)$, $h_{z\theta}/(a^2\rho)$ and $h_{zz}/a^3-h_{z\theta}^2/(a^3\rho)$. The identities $h_{zz}=a^3q_z$ and $h_{z\theta}=a^3q_\theta$ give the display. In particular $q_z\le B$ suffices for $S\le BI$. The opposite side $S\ge-BI$ is equivalent, if $B\rho>1/a$, to
$$
 \begin{pmatrix}B\rho-1/a&\sqrt{Ba^3}\,q_\theta\\
                 \sqrt{Ba^3}\,q_\theta&B+q_z\end{pmatrix}\succeq0.
$$
The equivalence continues at $B\rho=1/a$ by the principal-minor criterion, which requires $q_\theta=0$. On a cell with verified $\underline a\le a\le\overline a$, replacing $1/a$ by $1/\underline a$ and $a^3$ by $\overline a^3$ gives a sufficient affine matrix inequality in $(\rho,q_\theta,q_z)$. A computed $\rho$ must arise from this very support. An independent positive number substituted for $\rho$ requires a proven pointwise lower bound.

Along an integral curve $\theta'(z)=-h_{z\theta}/\rho$, the spatial velocity is $e_z+h_z n_\theta$. These curves have physical speed $a$ and
$$
 \frac{d}{dz}q(z,\theta(z))=q_z-\frac{a^3 q_\theta^2}{\rho}=S_{22}.
$$
Consequently the signed vertical normal component has rate at most $B$ along these actual trajectories whenever the whole surface satisfies the curvature budget. A trajectory ending on each fixed horizontal rim supplies an actual path between them.

## Close both horizontal boundary traces

Let $b(z,\theta)$ be smooth, let $m(z)\ge0$ be smooth and positive on a fixed interior interval, and set $q=b+mc(\theta)$. Assume $m=m'=0$ at the endpoints. Give $b,b_z$ there the actual values $h_z/\sqrt{1+h_z^2}$ and $h_{zz}/(1+h_z^2)^{3/2}$. Write $f(x)=x/\sqrt{1-x^2}$. Suppose there are continuous periodic barriers $c_-\le c_+$ for which $|b+mc_\pm|\le1-\delta$ and the integrals $\int f(b+mc_\pm)\,dz$ bracket $h_R-h_L$ at each angle. Then
$$
 \int f(b+mc)\,dz=h_R-h_L
$$
has a unique periodic $C^2$ solution. The derivative of the left side in $c$ is $J=\int m f'(q)\,dz>0$, bounded below uniformly. Differentiating twice gives
$$
 c_\theta=\frac{(h_R-h_L)_\theta-\int f'(q)b_\theta}{J},\qquad
 c_{\theta\theta}=\frac{(h_R-h_L)_{\theta\theta}
 -\int [f''(q)(b_\theta+mc_\theta)^2+f'(q)b_{\theta\theta}]}{J}.
$$
The primitive $h=h_L+\int_{z_L}^z f(q)\,dz$ has both prescribed radial two-jets and their compatible angular traces. The actual $\rho$, curvature matrix, and spatial normal pairs can all be evaluated on that same surface. Positivity of $\rho$ and compatibility with any subsequently inserted true material collars are additional requirements. The scalar endpoint equation only closes the prescribed support gap. It does not establish equality to a rotational material metric.
