# A continuously realized mirror preserves the parity multiplicities in every isolated intrinsic spectral cluster

Consider a continuous family of compact connected embedded closed surfaces, each invariant under one ambient plane reflection. The plane may move continuously. There is no material constraint on the intersection with the plane. The following comparisons use the complete closed surfaces. A fixed curve can divide a closed surface into two halves, in which case its odd and even ground states can also be computed on a half using Dirichlet and Neumann boundary conditions, respectively.

## Exact metric

Suppose $F_t:M\to\Sigma_t$ is a continuous family of isometric embeddings of one fixed compact Riemannian surface $(M,g)$. Let $S_t$ be the ambient reflections. Then $R_t=F_t^{-1}S_tF_t$ is a continuous path of involutions in the compact-open topology of $G=\mathrm{Isom}(M,g)$. Continuity follows directly from compactness: the inverse of the continuous map $(t,p)\mapsto(t,F_t(p))$ on its image is continuous. Every $R_t$ is conjugate to $R_0$.

Indeed $G$ is a Lie group also for the $C^1$ induced metric of a $C^2$ embedding. The Riemannian Binet–Legendre metric equals the original metric and is locally Hölder. See Matveev and Troyanov, *The Myers–Steenrod theorem for Finsler manifolds of low regularity*, Proc. Amer. Math. Soc. 145 (2017), 2699–2712, Theorem 6.3, p. 2709. [Original paper](https://doi.org/10.1090/PROC/13407)

Fix nearby times $s,t$. The group element $D=R_tR_s$ belongs to an exponential chart about the identity. Shrink the chart so that the logarithms before and after conjugation by $R_s$ are unique. Since $R_s D R_s=D^{-1}$, $h=\exp(\tfrac12\log D)$ satisfies $R_s h R_s=h^{-1}$ and $hR_sh^{-1}=h^2R_s=R_t$. Thus the conjugacy class is locally constant along the path and connectedness of the time interval proves the assertion. Equivalently one may successively compose the local conjugators along a finite subdivision.

Consequently there is an equivariant intrinsic isometry between any two surfaces. It takes the whole fixed set to the whole fixed set and matches the complementary components as unordered sets. If the fixed set is a single waist separating the two reflected halves, its intrinsic length is constant, and the halves with boundary are mutually intrinsically isometric across time. This conclusion holds even if the chosen material registration fails to carry the waist to the waist.

## A finite near-isometry comparison

Let $I_t$ be the metrics of a closed two-dimensional family pulled back by arbitrary material registrations. Assume
$$(1-\epsilon)g\le I_t\le(1+\epsilon)g,\qquad C=(1+\epsilon)/(1-\epsilon),\quad 0\le\epsilon<1.$$
Min–max gives, for the full closed spectrum in nondecreasing order and counted with multiplicity,
$$ C^{-2}\lambda_j(I_0)\le\lambda_j(I_t)\le C^2\lambda_j(I_0). $$
Indeed the two metrics directly compare with relative eigenvalues in $[1/C,C]$. In dimension two their Dirichlet energy densities and their area densities each compare by $[1/C,C]$. Equivalently one can center each band on the spectrum of a known reference $g$. Use the tighter one-step energy and measure factors when $g=I_0$.

Take a spectral cut $b$ outside every one of these closed bands. The numbers of odd and even eigenfunctions of $I_t$ with eigenvalues below $b$ are independently constant. Two such cuts give the same conclusion for the cluster between them, including repeated eigenvalues. A simple eigenvalue in a one-dimensional isolated cluster keeps its reflection sign. Eigenvalues can meet inside a multi-dimensional cluster, where the assertion fixes the two dimensions.

The prescribed $C^2$ continuity of $F_t$ gives $C^1$ continuity of $I_t$. Transfer each $L^2(dA_{I_t})$ unitarily to one reference $L^2$ by the square root of its area density. The transferred forms are uniformly elliptic on the common $H^1$ domain and depend continuously in form norm, giving norm-resolvent continuity. The spectral projection $P_t$ below $b$ is norm-continuous and of finite rank. The true reflection acts on the transferred space by an involutory unitary $U_t$. It depends strongly continuously on $t$: check continuous functions first using uniform convergence of the induced maps and density multipliers, then approximate in $L^2$. It commutes with $P_t$. In a local continuous frame for the range of $P_t$, both $P_t(I\pm U_t)/2$ are continuous matrices of projections. Their ranks are locally constant and hence constant throughout the interval.

The finite-distortion statement compares parity **counts at separated full spectral cuts**. It supplies neither an endpoint isometry of the hemispheres nor a quantitative near-isometry of their fixed curves. Any application with approximate eigenvalues must certify the needed full gap and parity counts. The [two complete sampled meshes](../notes/2026-12-05-47562111678-unmarked-closed-eigenvalue-comparisons-on-both-polar-disks-and-every-free-bridge-of-the-resealed-spindle.md) give numerical candidates for such cuts.
