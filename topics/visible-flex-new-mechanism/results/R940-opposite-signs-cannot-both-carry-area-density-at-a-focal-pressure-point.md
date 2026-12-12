# Opposite signs cannot both carry area density at a focal pressure point

**Proved.** Use the equilibrium with $K_1=256$, $K_{l+1}=2^{K_l^{20}}$ of the [quadratic defect estimate](./R940-a-necessary-quadratic-scale-budget-for-focal-defects-using-a-moving-graph-average.md). The two spatial projections $\mu_+,\mu_-$ of the restricted focal measures have **mutually singular absolutely continuous parts**. Thus on the actual area part of the pressure the signed tensor has one sign pointwise a.e., even on the doubly saturated saddle set. This is complementary to the [exclusion of two independent directions of one sign on singular pressure](./R940-singular-focal-pressure-cannot-carry-two-independent-directions-of-the-same-sign.md). We do not deduce the assertion for arbitrary critical limits or for arbitrary measures supported on extremal directions.

## A hypothetical area set and its good scales

In a compact conformal chart off the mirrors and net write $B=GS$, $S=dX^{-1}dN$, and $k=1/R$. Suppose there is a positive-area set where both densities are positive. By [directional calibration](./R940-the-three-pressure-blowups-and-the-normal-jet-on-their-entire-support-plane.md) and area differentiation, a.e. there the two signs must be carried on two orthogonal eigenlines of $S$ with eigenvalues $-k,+k$ respectively. Shrink to a positive-measure subset $E$ where both densities exceed a common $c>0$, inside the interior of a fixed square of the chart. Take this square small enough that $G$ varies as little as desired. Take $S(p)$ on $E$ as close as desired to one fixed matrix $S_*$ with eigenvalues $k,-k$ by restricting the subset. Work with a slightly larger chart for convolution. A constant scaling of the coordinates lets us use a unit square.

Let $a_\epsilon(p)$ be either unit vector of the corresponding line, and put
$$
 d_h(p)=\sum_{\epsilon=\pm1}
       \dashint_{B(p,4h)}(kG_y+\epsilon B_y)(a_\epsilon(p),a_\epsilon(p))\,dy .
$$
For $K_{l+1}^{-1/4}\le h\le K_l^{-1}$ put $L=K_l^{3/4}$. The graph estimate and the lower bounds on the two densities give
$$
                         \int_E d_h\le C L h^2.                    \tag{1}
$$
Constants here and below are independent of $l$. The enlargement by four costs only a constant by the same estimate.

Choose $A=2^m$ with $K_l^2\le A<2K_l^2$. For every large $l$ we can take a dyadic $h$ in this block such that a union $\Omega$ of disjoint squares of side $H=Ah$ has area at least $|E|/2$, with **every one** of their dyadic subsquares of side $h$ having $E$ fraction at least $1/2$. Here we may impose $h\le K_l^{-6}$ as well.

Indeed take the conditional means of $1_E$ on the square grids. Use disjoint blocks of $m$ consecutive refinements within the allowed levels, with the parent grid of side $H$ and final grid of side $h$. Even if we use only levels between $6\log_2 K_l+m$ and $(\log_2 K_{l+1})/4$, there are $\gg K_l^{20}/m$ such blocks. The sum over these blocks of the squared $L^2$ changes is at most one by orthogonality of successive increments. For one block the squared change is therefore $O(m/K_l^{20})$. The parent squares of density at least $3/4$ together have area at least $3|E|/4$ for large $l$ by differentiation. Each such parent with a bad child at the final level contributes at least $h^2/16$ to the squared change. Their total area is $O(A^2m/K_l^{20})=o(1)$. Delete them to obtain the assertion.

## Covariant derivative on entire squares

Use smooth positive convolution supported in the $h$ disk, $B_h=\varphi_h*B$, $S_h=G^{-1}B_h$. For each retained small square $Q$ choose $p\in E\cap Q$ with $d_h(p)\le 4h^{-2}\int_{E\cap Q}d_h$, allowing equality zero. Set $D_Q=d_h(p)$. In particular
$$
                 \sum_Q |Q|D_Q\le C Lh^2 .
$$
For all $x\in Q$,
$$
                 |S_h(x)-S(p)|\le C(\sqrt{D_Q}+h).               \tag{2}
$$
Indeed the two matrices $kG\pm B$ are positive semidefinite and uniformly bounded. Applied to their respective tagged vectors the squared norm is bounded by a constant times the corresponding deficit. Both convolution disks and $Q$ are inside $B(p,4h)$, and $G$ is Lipschitz. The same proof gives the mean square version on $Q$ for the unsmoothed $S$, with right side $C(D_Q+h^2)$ after squaring. In particular
$$
        \int_\Omega |K+k^2|\le C(\sqrt L+1)h                       \tag{3}
$$
by the Gauss equation $K=\det S$.

We claim
$$
                        \int_\Omega|\nabla S_h|\le C L h .          \tag{4}
$$
The connection coefficients $\Gamma$ are bounded and locally $W^{1,2}$ by the bounded right side of the conformal log equation. In commuting convolution with the connection all products involving a bounded tensor have error dominated by
$$
             C U_h(x)=C\dashint_{B(x,h)}|\Gamma(x)-\Gamma(y)|\,dy ,
             \qquad \int_\Omega U_h\le C h .
$$
The integral bound follows by translating the Sobolev coefficients on the larger chart. In particular $\nabla B_h$ is fully symmetric up to this error by weak Codazzi, and $|\nabla(\varphi_h*G)|\le C U_h$. For either of the two vectors $a_\epsilon(p)$ extended constantly, differentiation of the scalar convolution of the positive deficit in any coordinate direction costs $C D_Q/h$. The connection corrections use the convolution of $(kG+\epsilon B)(a_\epsilon,\cdot)$ and thus cost $C\sqrt{D_Q}$. This bounds both diagonal contractions of $\nabla B_h$ by
$$
                      C(D_Q/h+\sqrt{D_Q}+U_h(x)).
$$
In dimension two every component of a symmetric three-tensor has two equal indices in this basis. Approximate slot symmetry therefore bounds the full tensor by the same expression. Raising an index and summing over the squares proves (4). This is where both signs on the same area set are used.

## Curvature commutator

In the oriented conformal coordinates write $J$ for the standard quarter turn, so the endomorphism curvature $\mathcal R_{12}$ is $\pm \sqrt{\det G}\,KJ$ with one fixed convention. Let $D_*=[J,S_*]\ne0$. The commutator identity gives
$$
             (\nabla_1\nabla_2-\nabla_2\nabla_1)S_h
                     =[\mathcal R_{12},S_h].
$$
It holds distributionally by expanding the two derivatives with the $W^{1,2}$ connection, or by smooth metric approximation. For each retained parent use a fixed smooth nonnegative bump scaled to that square, of height one and mean $b_0>0$, supported strictly inside. Sum them to obtain $\psi$, with $|d\psi|\le C/H$. Pair the equation with $\psi D_*$ by ordinary coordinate integration. By (4) and integration by parts, the left side has absolute value at most
$$
                 C(1+H^{-1})Lh=O(L/A+Lh)=o(1).
$$
On the right (3) replaces $K$ by $-k^2$ at cost $o(1)$. By (2), the integral error replacing $S_h$ by $S_*$ is at most $C(\sqrt L+1)h+C|\Omega|\sup_E|S-S_*|$. The main term has absolute value at least
$$
                k^2 \min\sqrt{\det G}\,|D_*|^2 b_0 |\Omega|.
$$
The tolerance defining $E$ can be chosen in advance to absorb the last error, since the commutator norm for these conformal saddle matrices is fixed and nonzero. The remaining positive lower bound contradicts the left side. This proves the assertion.