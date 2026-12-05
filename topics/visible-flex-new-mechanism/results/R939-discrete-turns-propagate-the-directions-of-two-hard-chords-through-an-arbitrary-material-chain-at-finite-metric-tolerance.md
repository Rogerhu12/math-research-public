# Discrete turning bounds propagate two fixed chord directions through arbitrary material points at finite metric tolerance

**已证明。** Let closed embedded surfaces $X_0(M),X_1(M)$ have reach at least $R_0,r>0$, respectively. Suppose their two induced metrics are each within relative tensor tolerance $0\le\epsilon<1$ of one common positive material metric. Write $k=\sqrt{(1+\epsilon)/(1-\epsilon)}$. The ratio of their intrinsic distances lies in $[1/k,k]$.

Choose any finite ordered material points $p_{-1},p_0,\ldots,p_m,p_{m+1}$. Write $Q_i=X_1(p_i)$ and $D_i=Q_{i+1}-Q_i$. Suppose terminal edge lengths have positive lower and upper bounds $l_i\le |D_i|\le u_i$, and the chords skipping a vertex have lower bounds $|Q_{i+1}-Q_{i-1}|\ge b_i$. Only $Q_{-1},Q_0,Q_m,Q_{m+1}$ have to be specified in the terminal world.

Such bounds can be computed from the initial world alone. Given $d^-_{ij}\le d_{I_0}(p_i,p_j)\le d^+_{ij}$, the reach comparison gives
\[
  2r\sin\min\!\left(\frac\pi2,\frac{d^-_{ij}}{2rk}\right)
   \le |Q_i-Q_j|\le k d^+_{ij}.
\]
Indeed if the terminal Euclidean chord is smaller than $2r$, its intrinsic distance is at most $2r\arcsin(|Q_i-Q_j|/(2r))$. A chord of at least $2r$ already obeys the lower inequality. An initial Euclidean chord gives $d^-_{ij}$. For $d^+_{ij}$ one can use an actual initial surface path, or $2R_0\arcsin(c/(2R_0))$ for an initial chord of length at most $c<2R_0$. Thus the points may be chosen from a measured initial surface without choosing a material curve between them. If $I_0$ itself is the fixed reference, the two comparison factors can be improved separately using $\sqrt{1-\epsilon}$ and $\sqrt{1+\epsilon}$.

Put $T_i=D_i/|D_i|$ and
\[
 c_i=\min_{a\in\{l_{i-1},u_{i-1}\},\ b\in\{l_i,u_i\}}
          \frac{b_i^2-a^2-b^2}{2ab}.
\]
The law of cosines for $D_{i-1}+D_i$ gives $T_{i-1}\cdot T_i\ge c_i$. For fixed $b$, the derivative of the expression in $a$ is $(b^2-b_i^2-a^2)/(2a^2 b)$. Any interior stationary point is a maximum. Applying this first in $a$ and then in $b$ proves the four-corner bound. A value $c_i>1$ contradicts feasibility. Otherwise set $\theta_i=\arccos\max(-1,c_i)$. If an edge lacks a positive lower bound, its adjoining turn bounds can instead be discarded and the chain split there.

For any unit spatial direction $w$, the true directions of the first and last edge determine $\alpha_- =\angle(w,T_{-1})$ and $\alpha_+ =\angle(w,T_m)$. Both edge directions run from smaller to larger index. For $0\le j<m$ put
\[
 a_j=\max\left(0,\ \alpha_--\sum_{i=0}^j\theta_i,\
                         \alpha_+-\sum_{i=j+1}^m\theta_i\right).
\]
The triangle inequality for spherical angles gives $\angle(w,T_j)\ge a_j$. It follows that
\[
 w\cdot(Q_m-Q_0)\le
 \sum_{j=0}^{m-1}
 \begin{cases}
 u_j\cos a_j,&\cos a_j\ge0,\\
 l_j\cos a_j,&\cos a_j<0 .
 \end{cases}
\]
Either known endpoint direction can be omitted by removing its term in the maximum. The right-hand side bounds every permissible placement of all the intermediate material points. A strictly positive excess excludes that terminal hardware at the stated finite tolerance, for any common metric obeying the hypotheses. It is enough to retain one direction and one chain with outward bounds.

More generally, make vertices of a directed graph the oriented chords $(i,j)$. A transition $(i,j)\to(j,h)$ with three known distance intervals has weight $\theta_{ijh}$. Along any directed transition path the angle between its first and last true spatial directions is bounded by the sum of weights. Shortest such angular sums therefore propagate the constraints from every known hard chord to each reachable oriented edge. For a fixed $w$ one can take the largest resulting directional lower angle for that edge and sum its projected cost along any positional path with the required endpoints. This refinement uses only nonnegative angular weights even if an individual projected positional cost is negative.

The hypotheses apply independently to each time of a moving family. The proof uses material distances, the two reach bounds and Euclidean chord algebra. In particular it requires neither geodesic registration of the chosen points nor a bound on the derivatives of the metric error.

The intrinsic distance estimate used above is Theorem 1 and Lemma 3 of Jean-Daniel Boissonnat, André Lieutier and Mathijs Wintraecken, “The reach, metric distortion, geodesic convexity and the variation of tangent spaces”, *Journal of Applied and Computational Topology* **3** (2019), pp. 29–58. [Primary source](https://doi.org/10.1007/s41468-019-00029-8)
