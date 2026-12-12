# R2748 — Exponential joint length of the normalization quotient of global points and their Hecke differentials on components

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-exponential-joint-length-of-the-normalization-quotient-of-global-points-and-their-hecke-differentials-on-components.md)。以下保留全部证明正文。

# Exponential joint length of the normalization quotient of global points and their Hecke differentials on components

Keep $p,h,q,F,r,H_n,J_q,B$ as in [the twice-depth CM support theorem](../notes/2026-12-12-twice-the-single-steinberg-congruence-depth-is-supported-on-actual-high-conductor-cm-point-constituents.md). In particular $p$ is sufficiently large, $h\ge1$, $q$ satisfies its norm-one prescription, and $m=p^{2h}$. We use the spherical Hecke operators at good primes other than $p,q$ and the old residual system $\mathfrak m$ of $B$. Fix a place $w$ above $q$ in the ring class tower. It has completion $\mathbf Q_{q^2}$ throughout. For $n>t$ put
$$
 A=\ker\left(\operatorname{Tr}_{H_n/H_t}:
 e_{\mathfrak m}(J_q(H_n)\otimes\mathbf Z_p)\longrightarrow
 e_{\mathfrak m}(J_q(H_t)\otimes\mathbf Z_p)\right).
$$
This is the full relative global point lattice. By the [high relative conductor theorem](../notes/2026-12-12-high-relative-conductor-nontorsion-cm-differences-on-classical-factors-congruent-to-the-old-companion.md) its ambient localized group is torsion-free. Write $G=\operatorname{Gal}(H_n/F)$. In $A_{\mathbf Q_p}$ let $i$ range over the distinct local characteristic-zero systems of the good Hecke algebra on this space, with fields $E_i$, projections $e_i$ and rings of integers $\mathcal O_i$. Define its normalization enlargement and its finite quotient by
$$
                 A^\nu=\sum_i\mathcal O_i e_i A,\qquad C=A^\nu/A .
$$
This is intrinsic to the actual rational plus integral Mordell–Weil representation; no choice of integral lattice on the individual branches is involved.

Let $\lambda_w$ be the $da$ logarithmic reading in $\mathbf Z/m$ on the connected-local subgroup of this lattice at $w$. For each good $\ell$ put $D_\ell=T_\ell-a_\ell(B)$. These operators kill the entire old localized component group. Indeed the component presentation is the cokernel of the graph Laplacian on degree-zero vertex divisors. At the fixed vertex level the good Hecke algebra localized at the old system acts on vertices through the integer $B$ eigenvalues, by separation from the finitely many other systems for sufficiently large $p$. This remains exact on all old vector copies, and hence on the component quotient; the two-copy localized Laplacian has scalar blocks $q+1\pm a_q(B)$. The fixed separation argument and the cap on the component exponent are in the high relative conductor theorem. The character on the connected-local subgroup is a $B$ eigencharacter modulo $m$ under the good Hecke correspondences. Thus on the *full* lattice we have homomorphisms
$$
                \delta_{\ell,w}(Z)=\lambda_w(D_\ell Z),\qquad Z\in A.
$$
Each factors through the actual component image at $w$. It vanishes on the full connected-local subgroup. Transport these maps by all $\sigma\in G$, using $\delta_{\ell,w}(\sigma^{-1}Z)$, and write $\Delta(A)$ for the joint image for every $\ell,\sigma$. Equivalently this is $A$ modulo the intersection of all the indicated kernels. It is a finite abelian $p$-group since it has exponent dividing $m$ and $A$ is finitely generated. It is $G$-stable. This construction measures components detected *after* acting by an old Hecke difference. In particular any components invisible to all such differences can be discarded.

Suppose there is $Y\in A$ connected at $w$ with $v_p(\lambda_w(Y))=b<2h$. With $\log_p\exp(0)=0$, one has
$$
             \log_p\exp C+\log_p\exp\Delta(A)\ \ge\ h-b .                \tag{1}
$$
More precisely the right hand side can be replaced by
$2h-b-\lceil\max_i d_i\rceil$ with $d_i=\min_\ell v_p(a_\ell(i)-a_\ell(B))$ on the support of $Y$. If $b=0$, the two finite global groups satisfy
$$
         \operatorname{length}_{\mathbf Z_p} C+
          \operatorname{length}_{\mathbf Z_p}\Delta(A)
                        \ \gg_{p,r,H_\infty}\ h r^t.                    \tag{2}
$$
The implied constant is independent of $h,q,t,n$. For general $b$ replace $h$ by $(h-b)_+$ in (2).

## Integral divisibility on the separate rational constituents

Set $s=\log_p\exp C$, $v=\log_p\exp\Delta(A)$. On each system in the support of $Y$ choose a good prime $\ell_i$ attaining $d_i$. These are finite numbers by strong multiplicity one, and the bound $d_i\le h$ is the primitive local Steinberg quotient argument in the twice-depth theorem. In the branch field put
$$
        z_i=\frac{p^h}{a_{\ell_i}(i)-a_{\ell_i}(B)}\in\mathcal O_i .
$$
By definition of $s$ all the points $Z_i=p^s z_i e_iY$ belong to $A$, even when their individual projections are not connected at $w$. In that lattice one has the exact identity
$$
                             p^{s+h}Y=\sum_i D_{\ell_i} Z_i .
$$
Every term on the right is connected at $w$, as is the left. Applying its connected-local logarithm gives
$$
                p^{s+h}\lambda_w(Y)=\sum_i\delta_{\ell_i,w}(Z_i).
$$
The right hand side is killed by $p^v$. The reading on $Y$ has exact order $p^{2h-b}$, proving (1). The same calculation with the least integer majorizing every $d_i$ in the support gives the sharper version. There is no assumption that the Hecke algebra on a branch already contains the full ring of integers or that a separate ordinary eigencomponent of a globally connected point stays connected.

## Amplification by the outer conductor

For sufficiently large $p$ the group $G$ has order prime to $p$ for every $n$: the fixed part of the ring class tower is bounded and its varying degrees are powers of $r\ne p$. Write $e_t$ for the integral averaging idempotent for $\operatorname{Gal}(H_n/H_t)$. It kills $A$, also $A^\nu$ since the Hecke field actions commute with $G$, and therefore $C$ and $\Delta(A)$. Every residual simple constituent of any nonzero $p$-power layer of either finite group is an $\mathbf F_p$-representation of the abelian $G$ with a character nontrivial on $\operatorname{Gal}(H_n/H_t)$. Such a character has $r$-part of its order at least $r^{t-O(1)}$. Indeed beyond fixed depth the local ring class unit group modulo rational units is cyclic in the $r$-direction and its conductor filtration has successive index $r$. A character of $r$-power order $r^j$ is then trivial beyond level $j+O(1)$, allowing the bounded old quotient.

The dimension of this simple constituent over $\mathbf F_p$ is the Frobenius orbit size, at least the multiplicative order of $p$ modulo its $r$-power order. For fixed distinct $p,r$ with $r$ odd this quantity is $\gg_{p,r}r^t$ by the lifting-the-exponent formula. Each finite module of exponent $p^a$ has $a$ nonzero successive $p$-power layers. Applying the same dimension bound to each of these layers gives (2) from (1). When the old local reading is taken at a single place its component image may have small rank; retaining all conjugate places is necessary for this character argument.

For every admissible $h$ and the positive-density marked $q$ in the twice-depth theorem, the trace-zero CM differences there give $b=0$ for all large even $n$ and $t\le n-6\log_r q-2\log_r\log(2q)-O(1)$. Hence (2) applies unconditionally to these full relative lattices. When the original primary has finite order $p^{t_p}$, its first angular CM moment instead gives $b=t_p/2$ at the indicated optimal marks if $2h>t_p/2$. In both cases the estimate holds for each chosen high relative block. It is possible for a finite-index Hecke normalization change in global points, detected components of global points, or both to contribute. Bounding these actual groups from above in a way that controls the original primary remains open.
