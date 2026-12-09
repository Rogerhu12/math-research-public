# Optimizing the physical similarities together with the common metric scale

Let $X_t:M\to\mathbb R^3$ be a continuous family in $C^2$ of embeddings of a compact closed material surface, for $0\le t\le1$. Fix a continuous positive definite comparison tensor $h$ on $M$. Let $m_t,M_t$ be the minimum and maximum of the Rayleigh quotient of $G_t=X_t^*e$ relative to $h$ over all material points and nonzero tangent directions. Write $k_t=1/\operatorname{reach}(X_t(M))$. Fix the required physical radius $r>0$ and keep the initial world unchanged. If $rk_0>1$ no time-dependent similarity with $s_0=1$ can meet this chosen radius.

Suppose the terminal motion has been certified throughout a closed ray $s_1\ge b$. The certificate may come from separate Procrustes lower bounds in both orthogonal components and from a terminal chord strictly longer than the initial diameter. Write
$$
 B=\max\{M_0,\ \max_{0\le t\le1}M_t(rk_t)^2,\ M_1b^2\}.
$$
Among continuous choices $s(t)>0$, $s_0=1$, $s_1\ge b$ and common tensors of the form $\alpha h$, the smallest ordinary relative error subject to $\operatorname{reach}(s_t X_t(M))\ge r$ at every time is
$$
 \epsilon_*=\max\left\{\max_t\frac{M_t-m_t}{M_t+m_t},
                              \frac{B-m_0}{B+m_0}\right\}.
$$
This statement concerns the specified material registration, comparison shape and terminal ray. A motion witness valid on more than one interval of scales can give other admissible terminal choices.

Indeed $(1-\epsilon)\alpha h\le s_t^2G_t\le(1+\epsilon)\alpha h$ and the physical tube at time $t$ require exactly
$$
 L_t=\max\left\{rk_t,\sqrt{\alpha(1-\epsilon)/m_t}\right\}
 \ \le s_t \le\
 U_t=\sqrt{\alpha(1+\epsilon)/M_t}.
$$
The two spectral bounds form a nonempty interval precisely when $\epsilon\ge (M_t-m_t)/(M_t+m_t)$. Its intersection with the required reach ray is nonempty precisely when $\alpha\ge M_t(rk_t)^2/(1+\epsilon)$ as well. At the initial time one needs $rk_0\le1$ and $M_0/(1+\epsilon)\le\alpha\le m_0/(1-\epsilon)$. At the terminal time the additional bound is $\alpha\ge M_1b^2/(1+\epsilon)$. These statements give $B/(1+\epsilon)\le\alpha\le m_0/(1-\epsilon)$ and the formula. The choice $\alpha=(B+m_0)/2$ works even when the worst individual time determines a larger optimum. All quantities are finite, $m_t>0$, and $\epsilon_*<1$.

The bounds give one movie in the required topology. The unit tangent bundle is compact, so $m_t$ and $M_t$ are continuous. For $k_t$, use the two-point reach quotient
$$
 \frac{2\,\operatorname{dist}(X_t(q)-X_t(p),\,dX_t(T_pM))}
      {|X_t(q)-X_t(p)|^2}.
$$
Its supremum is reciprocal reach by Federer's characterization. In a material chart put $q=p+av$ with $|v|=1$. Taylor's formula and continuity into $C^2$ give its continuous limit
$|\mathrm{II}_t(v,v)|/G_t(v,v)$ at $a=0$, uniformly on compact subcharts and in time. Off the diagonal the chord remains nonzero by embeddedness. Compactifying the pairs by including these tangent directions gives a single compact domain for the maximum, hence continuity of $k_t$. Set $s_1=\max\{b,L_1\}$ and project $(1-t)+ts_1$ to $[L_t,U_t]$ pointwise. This positive continuous scale fixes both endpoints as required. Multiplication of the original embeddings by $s_t$ then gives a continuous family in $C^2$.

For a computational certificate the direction of the bounds matters. Upper enclosures of $k_t$ and $M_t$, together with a positive lower enclosure of $m_t$, give a sufficient interval of scales when the interval itself is certified on all times. A finite table of curvature and normal-chord ratios gives a lower bound for reciprocal reach at the sampled times. It can expose an obstruction or produce explicit trial scales for independent testing. If the sampled rows come from an area-normalized physical calculation, multiplying the geometric ratios by that calculation's area scale and dividing its generalized eigenvalues by the squared scale recovers the raw-world quantities. This permits a direct test of the new physical world without transferring an unproved continuum area approximation.
