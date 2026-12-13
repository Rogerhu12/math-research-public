# A free closed material surface from sampled balls and local spanning

**Proved.** A reference embedding or even a material atlas need not be supplied at the start of the finite problem. Here is a compactness lemma for choosing the material surface itself.

Let $h\downarrow0$ and take nonempty finite sets $P_h$ in a fixed ball in three-space, connected by steps of length $\le 10h$. At each site $p$ there is a unit vector $n_p$ such that
$$
 \begin{aligned}
   2R |n_p\cdot(q-p)|&\le |q-p|^2+h^2 &&(q\in P_h),\\
   \max_{q\in P_h,\ |q-p|\le 10h} e\cdot(q-p)&\ge h
                       &&(|e|=1,\ e\perp n_p).
 \end{aligned}                                                        \tag{1}
$$
Here $R>0$ is fixed. The second test says the convex hull of the projected neighbor displacements contains the radius $h$ disk. Only the initial configuration needs the spanning test.

Every Hausdorff limit is a compact connected embedded $C^{1,1}$ surface without boundary and has reach at least $R$. In particular a collapsed set of sites or an intact patch missing a macroscopic disk cannot serve as the limiting material surface. Conversely an embedded closed connected $C^{1,1}$ surface with that reach has such nets for all sufficiently small $h$. No mesh incidence or prescribed genus is required.

## Short steps control the normal lines

If $|p-p'|\le10h$, the first tests at $p'$ and $p$ show for every neighbor $q$ in the second test at $p$ that
$$
 |n_{p'}\cdot(q-p)|\le C_R h^2,\qquad |n_p\cdot(q-p)|\le C_R h^2 .
$$
In the first inequality subtract the chords from $p'$ to $q$ and $p$. Thus the tangential projection of $n_{p'}$ at $p$ has norm at most $2C_R h$ by testing the direction of this projection in the second inequality of (1). After choosing the nearer sign the two normals differ by at most $C'_R h$. No orientation of the cloud is needed.

Pass to a Hausdorff limit $S$. At any $x\in S$, choose sites tending to $x$, and extract a subsequence on which their normals converge to some $n$. The limiting normal inequality holds against all $y\in S$. We show there is a whole graph around $x$ over $n^\perp$. Work first with the analogous planes of the approximating sites $p_0$.

## Filling a disk, including at a prospective edge

Fix a small $r>0$ depending only on $R$ and a target at distance at most $r$ in the plane through $p_0$. From $p_0$ take steps bringing the orthogonal projections onto that plane toward the target. If the current projected distance $d$ exceeds $200h$, let $e$ be the horizontal unit direction to the target. While the successively signed normal stays within $1/10$ of the starting one, the projection of $e$ onto the current tangent plane has norm at least $.99$. A direct choice in that plane alone could lose an error proportional to the step size on projection back. Here the loss from the normal component of the step is at most $C_R h^2$ by (1), so a step with $e$-component at least $.9h$ exists. The new squared distance is at most
$$
                   d^2-1.8hd+100h^2\le (d-h/2)^2.
$$
Thus at most $2r/h+1$ steps suffice. Their accumulated change of normal is below $1/10$ and their total length at most $21r$ for small $h$, by first fixing $r$ sufficiently small and using the preceding estimate inductively.

Pass to the limit for any target in the radius $r$ disk about $x$. For this target there is a point of $S$ within $21r$ of $x$ projecting to it and carrying a limiting normal within $1/10$ of $n$. The limit against all other points of $S$ in the first inequality of (1) holds for this normal. Two points inside $B_{22r}(x)$ with the same projection, one of them so obtained, cannot differ: their vertical chord would have absolute normal component at least $.9$ times its length, in contradiction with the upper bound by its squared length divided by $2R$. In particular this graph contains all of $S$ sufficiently close to $x$. With two lifted points the same estimate gives
$$
      |n\cdot(y-y')|\le(1/10+22r/R)|y-y'|.
$$
Thus the graph is Lipschitz. Its height difference after subtracting the affine increment prescribed by the chosen normal at one foot is $O_R(|\Delta|^2)$ for any projected increment $\Delta$, by the first inequality of (1) in the limit. This proves differentiability at every point and a uniform second-difference bound. Convolution on smaller disks gives the Lipschitz gradient as in the [static component criterion](./R940-exact-thick-components-from-finite-chord-and-ball-tests-with-no-distances-to-integrate.md).

This gives a closed surface, with no other sheet locally. The limiting normal tests imply the reach bound. Connectedness follows since two nonempty compact separated parts of a disconnected limit would disconnect all sufficiently fine step graphs.

Conversely take a finite $h$-net on the given surface and use exact normals. Net steps of length $3h$ suffice for connectivity by partitioning paths. To check spanning, use a graph point projected at $4h e$ from the given foot, which exists for small $h$ uniformly by compactness and the local charts. A sample within $h$ is a neighbor with projected component at least $3h$. The ball tests follow from reach, and the same argument allows $o(h^2)$ perturbations of the positions with the original normals since the sets are bounded.
