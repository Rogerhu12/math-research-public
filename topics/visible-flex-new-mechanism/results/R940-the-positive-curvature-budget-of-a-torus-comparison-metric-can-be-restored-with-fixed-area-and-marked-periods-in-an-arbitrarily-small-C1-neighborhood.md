# Restoring the positive-curvature budget of a fixed conformal torus metric

Let $g$ be a periodic material metric on $\mathbb T^2$ of area $A$. Assume it is $C^2$ and let $\|K_g\|_\infty<\kappa$. The same argument works for a $C^1$ metric whose distributional curvature density is continuous. If $T<\kappa A/2$, there is in every $C^1$ neighborhood of $g$ a single conformal metric $\widehat g$ with the same area and marked harmonic period matrix, $\|K_{\widehat g}\|_\infty<\kappa$, and
$$
\int (K_{\widehat g})_+\,dA_{\widehat g}>T .
$$
The constant $\kappa A/2$ is sharp as a supremum. Gauss–Bonnet gives $\int K_+ =\tfrac12\int |K|$ on the torus.

Choose $k$ strictly between $\max(\|K_g\|_\infty,2T/A)$ and $\kappa$. First suppose the base coefficients are smooth. In period-one coordinates $x=(x_1,x_2)$ put $m(x)=K_g(x)$ and $\theta(x)=(1+m(x)/k)/2$. On a second unit circle with coordinate $y$, smooth the indicator of $[0,\theta(x)]$ by a positive periodic mollifier supported in $[-h,h]$. Let $P(x,y)$ be $k$ times twice this smoothed indicator minus $k$. Its fast mean is $m$, its range is $[-k,k]$, and it equals a sign times $k$ except on arcs of total length at most $4h$. In particular its mean absolute value is at least $k(1-4h)$. Choose $h$ sufficiently small compared with the strict margins.

Take the unique zero-mean periodic twice primitive $F(x,\cdot)$ determined by
$$
g^{11}(x)F_{yy}(x,y)=m(x)-P(x,y).
$$
The right side has zero fast mean, and taking the zero-mean first primitive removes its constant before the second integration. For one positive integer $N$, set $u_N(x)=N^{-2}F(x,Nx_1)$. Then $\|u_N\|_{C^1}=O(N^{-1})$ and $\Delta_gu_N=g^{11}F_{yy}(x,Nx_1)+O(N^{-1})$ uniformly. For a merely $C^1$ coefficient $g$ and continuous $K_g$, use smooth periodic uniform approximations to $g^{11}$ and $m$ in the fast construction, maintaining $g^{11}>0$ and $|m|<k$. First choose their error strictly smaller than the margins, then choose $N$. The fast mean of the resulting curvature samples differs from $K_g$ by at most the approximation error.

Let $s_N=A/\int e^{2u_N}dA_g$ and $g_N=s_Ne^{2u_N}g$. Area is exact and $s_N=1+O(N^{-2})$. Conformal invariance of the two-dimensional Dirichlet form preserves every marked harmonic period. The conformal curvature formula gives $K_{g_N}dA_{g_N}=(K_g-\Delta_gu_N)dA_g$. Consequently its pointwise curvature is bounded by $k+o(1)$ in the smooth case and with the additional chosen approximation margin in the continuous case. Integrals of a continuous periodic function $B(x,Nx_1)$ converge to the integral of its fast mean against $dA_g$, by uniform trigonometric approximation (every nonconstant fast mode vanishes in the limit). Thus $\int |K_{g_N}|dA_{g_N}\ge k(1-4h)A-o(1)$, with an arbitrarily small additional error for the smooth coefficient approximation. Gauss–Bonnet now gives the claim for some fixed finite $N$.

For a thickness scale $r$, the bound $|K|\le r^{-2}$ and the necessary embedded positive-curvature budget $4\pi$ are therefore compatible in this restricted conformal target class whenever the starting curvature bound is strict and $A>8\pi r^2$. The correction can preserve any strict full-Gram tolerance by continuity. This is a target construction. Realizing that same fixed metric by all physical embeddings, while maintaining the rolling-ball and motion inequalities, is an additional problem. Once $N$ is chosen it stays fixed throughout any subsequent physical refinement.
