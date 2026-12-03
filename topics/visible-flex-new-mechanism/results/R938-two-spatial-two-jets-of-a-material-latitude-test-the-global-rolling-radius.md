# Two spatial two-jets of a material latitude test the global rolling radius

Consider a closed embedded orientable $C^2$ sphere of reach at least $r>0$. Let $N$ be its outward normal. For any $x_i,x_j$ on this sphere, write $d=x_j-x_i$. Then
$$
 r^2|N_i-N_j|^2+2r\,|d\cdot(N_i+N_j)|\ \le\ |d|^2 .                 \tag{1}
$$
Indeed for $0<a<r$ the open ball of radius $a$ centered at $x_i-aN_i$ lies in the interior of the embedded sphere: its center is on the normal fiber with unique nearest point $x_i$ and the ball is disjoint from the surface. The ball touches the inward side near $x_i$. The ball of radius $a$ at $x_j+aN_j$ lies in the exterior for the same reason. Their centers are at least $2a$ apart. Interchanging the two choices of sides yields $|d\pm a(N_i+N_j)|^2\ge4a^2$. Expand, use $|N_i+N_j|^2=4-|N_i-N_j|^2$, and let $a$ increase to $r$. In particular $|N_j-N_i|\le |d|/r$. The mixed scalar term in (1) retains more information than this Lipschitz consequence.

Suppose that a particular regular closed spatial curve $x(s)$, parametrized by physical arclength, is a material latitude of a phase-invariant metric. On an annulus the metric has an orthogonal form $d\rho^2+p(\rho)^2\,d\theta^2$ after fixing the meridian clock and a radial phase. See [the whole-latitude criterion](R938-the-normal-velocity-and-curvature-of-all-latitudes-determine-a-common-rotational-metric.md). For the true unit tangent $e$ and spatial curvature vector $C=e_s$, let $k=|C|$. The geodesic curvature is a single signed scalar $c$ all around the circle (with one convention $c=-p_\rho/p$). Write $F=C/k$ and $B=e\times F$ wherever $k>0$. Up to an overall normal orientation, the only possible surface normals are
$$
 n_\sigma(c)=\frac ck B+\sigma\sqrt{1-c^2/k^2}\,F,\qquad \sigma\in\{-1,1\}.       \tag{2}
$$
To see this, the oriented unit conormal to $e$ in the tangent plane has projection $c/k$ onto $F$. Taking its cross product with $e$ gives (2). The sign may change continuously only through a point with $k=|c|$. If $k=0$ anywhere then $c=0$; such a point carries no Frenet frame and can be omitted from the finite normal test. A joint switch $c\mapsto-c,\sigma\mapsto-\sigma$ reverses all normals and leaves (1) unchanged. Thus $0\le c\le\min k$ suffices in an unanchored same-ring test. An anchored test against another patch with prescribed outward normals must keep both signs of $c$ and fix the orientation consistently. A smooth change of angular parameter or meridian clock leaves this candidate set unchanged.

For a finite set of actual curve two-jets at distinct points with $k_i>0$, consider all $c$ in this last closed interval and all signs $\sigma_i$. For each pair evaluate
$$
 K_{ij}(c,\sigma_i,\sigma_j)=
 \frac{b+\sqrt{b^2+|d|^2a^2}}{|d|^2},\qquad
 b=|d\cdot(n_i+n_j)|,\quad a=|n_i-n_j|.                       \tag{3}
$$
If both $a$ and $b$ vanish this value is zero. Equation (1) forces $K_{ij}\le1/r$. Consequently $\inf_{c,\boldsymbol\sigma}\max_{i,j}K_{ij}\le1/r$ is necessary at these observations. Sampling directions $e$ and $C$ needs only the first two actual angular derivatives, since $e=X_u/|X_u|$ and $C=(X_{uu}-e(e\cdot X_{uu}))/|X_u|^2$. No differentiation of these fields or integration along the curve enters (1)–(3). With fixed $c$ each forbidden sign pair is a Boolean clause: forbidding $(\sigma_i,\sigma_j)=(s,t)$ says $(\sigma_i\ne s)\lor(\sigma_j\ne t)$. The clauses have to admit a simultaneous assignment even if the geometric continuity constraints on signs are dropped. One pair that fails for all four sign choices already suffices at this $c$.

**Parameter intervals and data errors.** Here are explicit conservative bounds allowing the whole $c$ interval to be tested. For exact frames and fixed $k_i$, partition $[0,\min k_i]$ into closed intervals $[l,u]$. Set $v_i^-=\arcsin(l/k_i)$, $v_i^+=\arcsin(u/k_i)$, $\bar v_i=(v_i^-+v_i^+)/2$. The unit vector $n_\sigma(c)$ is within
$$
 \epsilon_i=2\sin((v_i^+-v_i^-)/4)
$$
of its midpoint vector $\hat n_i=\sin(\bar v_i)B_i+\sigma\cos(\bar v_i)F_i$. More generally suppose that $x_i$ is within $\delta_i$ of a stored position and that every possible $n_{\sigma_i}(c)$ is within $\epsilon_i$ of a stored $\hat n_i$. Such balls can come from interval first and second derivatives, including $k_i$ uncertainty and the entire $c$ cell. If $d_0$ is the difference of the stored positions, $D_0=|d_0|$, $\Delta=\delta_i+\delta_j$, $\epsilon=\epsilon_i+\epsilon_j$, every feasible pair satisfies
$$
 r^2 (|\hat n_i-\hat n_j|-\epsilon)_+^2+
 2r\,\big(|d_0\cdot(\hat n_i+\hat n_j)|-D_0\epsilon-2\Delta\big)_+
 \le (D_0+\Delta)^2 .                                               \tag{4}
$$
The error $2\Delta$ uses the unit length of each *true* normal. A strict violation eliminates this sign pair for the whole cell. If the resulting Boolean clauses contradict at every cell, the fixed curve cannot be a latitude on any such thick phase-invariant sphere. One can use a certified lower bound for its required radius, for instance $r=D_{\rm lower}/10$ when the full sphere must obey the diameter-relative tube. Dropping points, pairs, sign-continuity constraints or constraints from other latitudes relaxes the test. Passing it only leaves the curve eligible.

For other fixed spatial patches one may insert their authenticated normal vectors directly in (1) without (2). Conversely, the unrestricted angular curvature-spread bound and the differentiated Frenet condition in the [fixed-latitude theorem](R938-the-space-curve-of-one-material-latitude-forces-a-whole-ring-curvature-budget.md) test the local shape operator. Numerical two-jets with unspecified error give finite diagnostics. A rigorous exclusion needs two-jet enclosures, certified normal balls or inequalities for the exact prescribed curve, and strict margins in (4).
