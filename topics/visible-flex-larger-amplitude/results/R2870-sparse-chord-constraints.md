# R2870. Linear-size chord systems recover the full thick component at the exact radius

For fixed $g,F_0,R$ as in R2811 there is a sequence of **linear-size systems of quadratic inequalities** with the same exact limiting initial component. The only lower chord bounds needed below $\pi R$ are in one shrinking range of lengths per system. Shorter pairs need no lower bound. In particular on the actual R2151 metric with $R=.33066$ a single whole-time motion from R2811 passes **every system below for $3\le k\le265$**, including the fine labels at distances far below $.00375$. Arbitrarily large $k$ remain necessary for the limiting assertion.

**The graphs.** Use nested maximal $k^{-2}$-separated coarse nets $D_k$ containing the anchor, extending the preceding set greedily. Enlarge each to a maximal $\eta=k^{-5}$-separated fine net $V_k$. Use world positions, fixing the anchor at zero.

* Impose the upper chord bound of R2811 on all coarse pairs and all fine pairs at material distance at most $3\eta$. On coarse pairs at distance at least $\pi R$ impose the lower bound too.
* For each coarse pair at distance $1/k\le s<\pi R$ choose a minimizing geodesic. Put $m=\lceil k^2s\rceil,\ h=s/m$. Snap its $m+1$ equally spaced points to nearest fine labels, leaving its ends fixed. Impose upper bounds on consecutive labels and lower bounds on labels $k$ steps apart, using the **actual distances of the snapped labels**. Reuse the same variables wherever labels coincide.

Small intrinsic ball areas are uniformly comparable to squared radii. Thus $|D_k|=O(k^4)$ and $N=|V_k|\asymp k^{10}$. The fine neighbor graph has bounded degree. Each of $O(k^8)$ coarse pairs costs at most $O(k^2)$ further constraints. Squaring gives $O(N)$ quadratic inequalities. The short lower tests have distances in
$$
 [1/(k+1)-2\eta,\ 1/k+2\eta].
$$
The lower end exceeds $.00375$ up to $k=265$ starting at 3, by monotonicity there. This proves the stated finite application, with the displacement margins of R2811.

**Sharp recovery of each missing chord.** Fix two labels in the coarse union at distance $0<s<\pi R$. At all sufficiently large levels the second rule applies. Write $z_i$ for the snapped positions along its chain, $a=h+2\eta$ and $u_i=(z_{i+1}-z_i)/a$. Then $|u_i|\le1$. In each consecutive block of $k$ such vectors, with mean $b$, we have
$$
 k^{-1}\sum|u_i-b|^2\le1-|b|^2\le \sigma^2
 =1-\left(\frac{L_R(kh-2\eta)}{ka}\right)^2
 =\frac{(kh)^2}{12R^2}+o((kh)^2).
$$
Here $\eta/h=O(k^{-3})$. The exact factor $1/12$ matters.

Average $k-1$ consecutive velocities starting at $j$ with the positive weights
$$
 v_j=\sum_{i=0}^{k-2}\lambda_i u_{j+i},\qquad
 \lambda_i=\frac{6(i+1)(k-1-i)}{k(k^2-1)} .
$$
They sum to one and are bounded by $2/k$. By averaging $1-|u_i|^2+|u_i-b|^2$ in a containing block we obtain $1-|v_j|^2\le2\sigma^2$. Subtraction and Cauchy give
$$
 v_{j+1}-v_j=\frac{12}{k(k^2-1)}
 \sum_{i=0}^{k-1}(i-(k-1)/2)(u_{j+i}-b),\qquad
 \frac{|v_{j+1}-v_j|}{a}\le\frac{\sqrt{12}\,\sigma}{a\sqrt{k^2-1}}\longrightarrow 1/R
$$
where the limit refers to the upper bound. Linearly interpolate these averages at spacing $a$ on $[0,(m-k+1)a]$. The integral differs from $z_m-z_0$ by at most $(k-1)a$, since the trapezoidal sum is a convex combination of consecutive partial sums omitting exactly $k-1$ terms. After linear rescaling of the domain to $[0,s]$, every sequence has a subsequence converging uniformly to a unit vector field $v$ of Lipschitz constant at most $1/R$. Its integral is the limiting chord vector. Spherical distance from $v(s/2)$ is at most $|t-s/2|/R$ by length. Projection on this middle direction proves the missing lower bound $2R\sin(s/(2R))$ without losing any reach.

**Components.** Project the initial connected component onto $D_k$ and extend cylindrically over the remaining countable coarse union using the same closed balls as R2811. The fine neighbor graph is connected by subdivision, so each original anchored component is compact. No nesting of these systems is required. Every Hausdorff subsequential limit in the compact product is connected, contains the initial array and obeys every pair inequality by the preceding proof and the direct coarse tests. By R2811 it lies in the exact initial component. Conversely each exact member of that component restricts to the finite initial component at every level by connectedness. Thus all the Hausdorff limits are exactly the desired component. The strict-margin smoothing conclusion of R2811 applies unchanged.
