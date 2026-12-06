# R490. A uniform optical chart on the entire 848-node R487 scalar annulus

Fix the exact rotational metric of R487 at $\eta=0$ and the scalar defined by the [848-node coefficient series](../notes/2026-12-06-e68bc6c3-R487-46-scalar-nodes.mjs) and its [material time grid](../notes/2026-12-06-e68bc6c3-R487-46-scalar-material-time.json). On each interval the scalar is the quintic Hermite interpolant of the three given nodal jets in physical time, with angular basis $\cos(3j\theta)$ for $0\le j\le128$. Write $g=w^2(d\tau^2+d\theta^2)$ and $u=(\log w)_\tau$. Consider the complete real parameter interval $|\lambda|\le0.000103$ and put
$$
w_\lambda=w e^{\lambda h},\qquad u_\lambda=u+\lambda h',\qquad
k_\lambda=k-\lambda h'',\qquad
h=e^{1-1/(1-x^2)},\quad x=(\tau-5.482363676240343)/0.717374442700289
$$
on $|x|<1$, extending $h$ by zero elsewhere. For every physical angle, every continuous time on each of the 847 closed intervals, and all these parameters,
$$
W_\lambda=2v-\frac{v_\tau^2+v_\theta^2}{w_\lambda^2}>0.62989,\qquad
\frac{v_{\theta\theta}+u_\lambda v_\tau-w_\lambda^2}{w_\lambda^2}<-0.43918 .
$$
The same bounds hold if each material knot moves by at most $5\cdot10^{-13}$ in conformal time and if each one of its tabulated scalar jet coefficients changes independently by at most $2^{-49}$ from the decoded floating value. Derivatives are those of the new Hermite interpolant. These allowances cover the decimal coefficient quantization interpreted as an exact rational and its binary64 reader output. They do not include the removal of angular modes beyond the chosen 128 or the error of a new nonlinear solution.

Use the [directed certificate](../notes/2026-12-06-e68bc6c3-R487-46-scalar-uniform-optical-chart.mjs), [complete execution receipt](../notes/2026-12-06-e68bc6c3-R487-46-scalar-uniform-optical-chart-receipt.json), and [R487 metric enclosure](../notes/2026-12-06-e68bc6c3-amplitude-scalar-witness-global-metric-enclosures.mjs). Put $T=\tau-\tau_S$, where $w=1$ at the southern join and
$$
 e^{\tau_S}\bigl(1+\sqrt{1-.998^2}\bigr)=e^4+\sqrt{e^8-.998^2}.
$$
Directed square roots and exponentials enclose $\tau_S$ between the binary64 numbers printed as $4.63176731631272$ and $4.63176731631274$. Each metric interval is enlarged in both directions by $10^{-12}$ and each Hermite interval length by $2\cdot10^{-12}$. The metric ladder brackets $w$ by monotone integration using the two R487 sign changes and brackets $u$ over each full interval. On the support of $h$, $0.132<T<1.569$. The base bounds there are multiplied by $[e^{-0.000103},e^{0.000103}]$ for $w$ and enlarged by $0.000515$ for $u$. Indeed, writing $y=1/(1-x^2)$ gives $|h'|\le 2y^2 e^{1-y}/0.717374442700289<5$. The support of the bump itself is contained in the smaller interval $[0.133,1.568]$ on which R487 proved $-k>0.01519$. The independent bound $|h''|<43$ follows by maximizing $|y^2(4y^2-12y+6)e^{1-y}|$ for $y\ge1$ and dividing by the squared support radius. The derivative of the signed numerator vanishes for $2y^3-14y^2+21y-6=0$. Its two roots above one lie in $[1.59,1.60]$ and $[5.03,5.032]$, by sign and cubic root counting. Direct interval evaluation on those two boxes and at $y=1$ gives a numerator below 22 in absolute value. Thus both simple roots and the signs on the three intervening pieces persist across this entire parameter interval.

For each angle harmonic, translate the scalar value at the left knot to zero, write the interval length as $d$, and let $a_i,p_i,q_i$ be the original endpoint jets. The six Bernstein control values of the translated scalar are
$$
0,\quad dp_0/5,\quad 2dp_0/5+d^2q_0/20,\quad
a_1-a_0-2dp_1/5+d^2q_1/20,\quad a_1-a_0-dp_1/5,\quad a_1-a_0 .
$$
Adding back $a_0$ bounds the harmonic on the whole radial interval. Five times the adjacent differences divided by $d$ are the control values of its radial derivative. The proof uses their hulls and enlarges each input scalar coefficient by $2^{-48}$. It forms interval Fourier coefficients of $(v_{\theta\theta}+u_\lambda v_\tau)/w_\lambda^2-1$, $v$, $v_\tau/w_\lambda$ and $v_\theta/w_\lambda$.

To certify every angle, let $\phi=3\theta$. On $0\le\phi\le\pi$ use 512 equal cells. Endpoint sine and cosine enclosures come from the exact quadrant symmetries and the positive half-angle square root. Each coefficient and each trigonometric value is rounded outward to a multiple of $2^{-23}$. The maximum of the four interval products is summed for an upper bound, and the minimum gives a lower bound. The certificate checks that every product and partial sum stays in the exact integer range of binary64. The largest angular Hessian accumulation budget is below $4.60\cdot10^{14}$. For a component with interval coefficients $c_j$, the error of linear angular interpolation is bounded by
$$
 \frac{10}{8\cdot512^2}\sum_j j^2\sup |c_j|,
$$
using $\pi^2<10$. Consequently each closed cell has an enclosure for $2v-(v_\tau/w_\lambda)^2-(v_\theta/w_\lambda)^2$. Reflection and rotation cover the full circle. All remaining comparisons are directed on the integer scale $2^{128}$. Each individual panel must pass the displayed strict bounds. The largest angular Hessian upper bound occurs on panel 517 and the smallest support lower bound on panel 226, indexing the southern interval by zero.

On the complete negative annulus the corrected principal rays of R476 therefore have positive discriminant and a nonvanishing angular denominator. Their limiting speeds at both simple roots are well-defined. This pays the global chart for the [ordered-ray test](../notes/2026-12-06-e68bc6c3-R487-46-scalar-ordered-rays.md). Certification of its endpoint signs, of the subprincipal phase, and of a true scalar zero still requires additional estimates.
