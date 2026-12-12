# R2373. Intrinsic smooth two-wave loads across material-chart seams

**Proposition.** Let a family of surface metrics, symmetric residuals $R$ and real second forms $B$ be continuous on a compact material space-time. Use one positive definite reference metric $g$ to measure symmetric tensors. On the open saddle set of $B$, let $C_\pm$ be the unit-trace positive rank-one forms whose kernels are its two null lines. For every $\epsilon,\eta>0$ there are explicit nonnegative squared amplitudes attached to this unordered pair. Their tensor $P$ is continuous across every material chart and vanishes where $-\det_g B\le\eta$. Where $-\det_g B\ge2\eta$ it obeys
$$
 \|R+P\|_g\le \min_{p,q\ge0}\|R+pC_++qC_-\|_g+\epsilon.
$$
In the transition region it has error at most the larger of the bare error and the same relaxed bound. The amplitudes are smooth wherever the input data are smooth if a smooth scalar cutoff is used. A positive lower bound for both squared amplitudes can be imposed on the interior by translating $R$ as specified below. All constants are independent of the spacing of the two null lines. No global choice of their order is required.

**Construction.** In a local $g$-orthonormal principal coframe of $B$ ordered by its negative and positive eigenvalues $\ell<0<u$, put $\alpha=-\ell/(u-\ell)$, $k=\sqrt{\alpha(1-\alpha)}$. The two forms are
$$
 C_\pm=\begin{pmatrix}\alpha&\pm k\\ \pm k&1-\alpha\end{pmatrix}.
$$
Their kernels satisfy $B(v,v)=0$ by substitution. For $s=p+q$ and $d=p-q$ the feasibility condition is $s\ge0,\, |d|\le s$. At a fixed $s$, minimizing the off-diagonal entry gives $d_*=\operatorname{clip}(-R_{12}/k,-s,s)$. The optimal trace is $s_*=\max(0,-\operatorname{tr}_g R)$. Indeed take any $s_1<s_2$ and a feasible load of trace $s_1$. It can be enlarged to trace $s_2$ by adding a positive tensor of trace $s_2-s_1$. Conversely every feasible load at $s_2$ can be proportionally reduced to one at $s_1$, with the difference again positive of the indicated trace. The traceless part of a positive two-dimensional tensor has operator norm at most half its trace. Consequently the minimum achievable norm of the traceless part at fixed $s$ is $1/2$-Lipschitz in $s$. The total spectral norm is this minimum plus $|\operatorname{tr}R+s|/2$, proving the asserted minimizer, including the positive-trace case. This recovers the pointwise choice of [R2287](../results.md) in a principal coframe.

Set $x=-\operatorname{tr}R$ and $z=-R_{12}/k$. Define
$$
 s=\tfrac12(x+\sqrt{x^2+\epsilon^2}),\qquad
 d=\tfrac12\left(\sqrt{(z+s)^2+\epsilon^2}-\sqrt{(z-s)^2+\epsilon^2}\right),
 \qquad p=(s+d)/2,\quad q=(s-d)/2 .
$$
Because $v\mapsto\sqrt{v^2+\epsilon^2}$ is even with derivative strictly between $-1$ and $1$, $|d|<s$ and $p,q>0$. For numerical use $d=2zs/(\sqrt{(z+s)^2+\epsilon^2}+\sqrt{(z-s)^2+\epsilon^2})$. The scalar $s$ differs from $s_*$ by at most $\epsilon/2$. Replacing both square roots in $d$ by absolute values changes their half-difference by at most $\epsilon/2$, since each replacement error lies in $[0,\epsilon]$. Their new half-difference is $\operatorname{clip}(z,-s,s)$, whose change under $s\mapsto s_*$ is at most $\epsilon/2$. Thus $|d-d_*|\le\epsilon$ at the optimal trace. The tensor change has diagonal norm at most $\epsilon/2$ and off-diagonal norm at most $k\epsilon\le\epsilon/2$. This proves the error assertion.

Let $\gamma\in[0,1]$ be a smooth scalar function of $-\det_g B$ that is zero up to $\eta$ and one from $2\eta$ upwards. Use the amplitudes $\gamma\sqrt p,\gamma\sqrt q$ and zero outside the saddle set. The corrected residual equals the convex combination of $R$ and $R+pC_++qC_-$ with weights $1-\gamma^2,\gamma^2$. Compact support away from the parabolic set makes the extension continuous there. Changing either coframe sign interchanges the projectors exactly when it changes the sign of $R_{12}$. The smoothing is odd in $z$, so the associated amplitudes undergo exactly the same interchange. Reversing the chosen surface normal interchanges the principal eigenspaces, replaces $\alpha$ by $1-\alpha$, and leaves the unordered association unchanged. This proves the intrinsic gluing, including across chart or reflection boundaries. For an equal floor $m\ge0$, apply the construction on the saddle set to $R+m(C_++C_-)$ and use the amplitudes $\gamma\sqrt{p+m},\gamma\sqrt{q+m}$. The same convex-combination estimate now uses the optimal error under $p,q\ge m$. A prescribed floor on only one branch likewise works on any open set where that branch is labeled.

The result provides positive coefficient fields for the two true phases in [R2238](R2238-two-interacting-asymptotic-waves-with-a-pointwise-gram-identity.md). A finite-scale physical insertion still requires compatible phase charts, cutoffs and the curvature and derivative estimates of [R2242](R2242-a-finite-scale-metric-and-curvature-test-for-double-waves.md). The operator-norm estimate here applies to the resulting slow metric load.
