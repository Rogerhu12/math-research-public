# A normal-ball center that certifies coverage of a closed physical triangulation

The [swept-mesh transfer theorem](R938-conditional-transfer-of-swept-mesh-bounds-to-a-closed-surface-with-reach.md) gives a one-sided estimate for every point of a physical PL triangle from its three true surface vertices. We use its original estimate and replace the hypothesis on the entire material interpolation by a winding calculation at a single point of the interior.

Let $\Sigma\subset\mathbb R^3$ be a compact connected closed embedded $C^2$ surface of reach at least $r>0$. Let $P$ be the affine realization of a finite closed triangulated surface, with each vertex on $\Sigma$. More generally its faces may form a finite mod-two cycle. Take a bound $a<r$ on the square root of every barycentric vertex variance. For instance $a=h/\sqrt3$ works if each physical edge has length at most $h$. Put
$$
 \epsilon=r-\sqrt{r^2-a^2}.
$$
The cited result gives $\operatorname{dist}(y,\Sigma)\le\epsilon$ on the entire realized complex; its closest-point map $\pi$ is consequently defined there.

Suppose $o$ has known distance $r'>\epsilon$ from $\Sigma$ and the mod-two winding number of $P$ about $o$ is one. The straight homotopy from $y$ to $\pi(y)$ stays within distance $\epsilon$ of $\Sigma$, since its endpoint $\pi(y)$ is on $\Sigma$ and its length is at most $\epsilon$. It avoids $o$. If $\pi P$ omitted any point of $\Sigma$, the induced two-cycle would factor through a punctured connected closed surface, whose second homology vanishes. Its mod-two class in $\mathbb R^3\setminus\{o\}$ would then vanish, contradicting that winding number. Thus $\pi P$ covers $\Sigma$. We obtain
$$
 d_H(\Sigma,P)\le\epsilon,\qquad
 \max_{i,j}|v_i-v_j|\le D(\Sigma)\le\max_{i,j}|v_i-v_j|+2\epsilon .
$$
The diameter of the whole affine complex equals its vertex diameter: each difference of two barycentric averages is a convex combination of differences of vertices. This test does not require nonoverlapping PL triangles, a positive aspect ratio, or knowledge of every point of each parametrized material face.

One choice of $o$ is the center $x-r'n(x)$ of an inward tangent ball at a genuine surface point, with $0<r'<r$. Its distance to the surface is exactly $r'$ by the two-sided normal reach; $x$ itself realizes this distance. One can also take the radius limit if both the distance identity and the strict cutoff $r'>\epsilon$ are known. A ball center obtained only from a point cloud requires an error bound on its position and its normal.

For finite computation let $\hat v_i,\hat o$ be explicit rational data, $|v_i-\hat v_i|\le\delta$, $|o-\hat o|\le\delta_o$. If $\hat h$ bounds all computed edge lengths, use $h=\hat h+2\delta$ above. If
$$
 \epsilon+\delta+\delta_o<r',
$$
the straight simultaneous homotopy of the realized mesh and the center never has an incidence: its relative distance initially is at least $r'-\epsilon$ and its relative movement is at most $\delta+\delta_o$. Therefore the winding number of the true mesh at $o$ equals the one computed on the rational data. A generic ray from $\hat o$ gives the latter parity by exact oriented-side tests. Coplanar or edge-hit ray choices can be replaced. Dyadically rounded vertices contribute their rounding error only once to $\delta$. The resulting diameter bound is
$$
 D(\Sigma)\le \widehat D_{\rm vertices}+2\delta+2\epsilon .
$$
Actual enclosures on the finitely many original material values and the center suffice. Exact arithmetic on rounded values alone gives a conclusion conditional on these enclosures.

In a rolling problem with required radius $0.1D(\Sigma_0)$ one can first prove an independent lower reach $r$ for the initial image, apply the preceding two-sided diameter enclosure once to that same image, then establish the required rolling bound at the upper diameter. When $r$ comes only from the desired rolling assumption, this supplies a necessary implication and a conditional normalization for a labelled-amplitude lower bound. It cannot supply the original reach premise. A directed displacement lower bound $L$ on true aligned labels certifies the required amplitude once $L\ge0.3(\widehat D_{\rm vertices}+2\delta+2\epsilon)$. A displayed finite-sample Procrustes or squared-chord observation retains its own numerical error until that last lower bound is certified.
