# The nontrivial tame terms are genuine first moments on the conductor-$p^2$ torus

**会话核验：2026-11-30。** 接续 [原完整 signed 积分](R1082-signed-integral-of-the-complete-two-edge-reader.md)。所有角下标都指整个 PGL₂ 惯性 torus 的 r=ū/u 参数；若另用 connected 的 norm-one deck u，则 r=u⁻²，j 与 j+(p+1)/2 的限制相同，不能据此删除后者。

Use the conventions and the finite reference law of (S1)–(S7). Work in the unramified quadratic coefficient extension where the norm-one tame group $\mu_m$, $m=p+1$, splits. For each individual starting marked pair $(z,x)$ and each permitted reference $x_0$, take the same parameter
$$
             r=\bar u/u=\zeta\exp(p\theta k),\qquad
             \zeta\in\mu_m,\quad k\in\mathbf F_p
$$
at depth two. This parameter gives the actual multiplicative group law on the unit torus modulo level two. Let $h_{\zeta,k}$ be the transported value of $h$ on the corresponding cyclic degree-$p^2$ endpoint. Fixing $\zeta$ fixes the first edge. The $p$ values labelled by $k$ are the full set of its forward neighbors, whence, over the original integral lattice,
$$
                     \sum_{k\in\mathbf F_p}h_{\zeta,k}=-h(z)
                     \quad\text{for every }\zeta.                  \tag{S8}
$$
If $A(\zeta)=\log_p R(\zeta)/p\bmod p$ and $D(\zeta)=\sum_{j=2}^{p-1}D_j(c)\zeta^j$ as in (S7), then $\log_p R(\zeta\exp(p\theta k))/p=A(\zeta)+kD(\zeta)\bmod p$. By (S8) every nontrivial tame component of the constant $A(\zeta)$ integrates to zero in the *complete* depth-two sum. Consequently the actual integral in (S2) equals
$$
 (p+1)h(z)
 \left(\frac{\log_p\Lambda}{p}+\pounds_1((1-Nc)^{-1})\right)
 -
 \sum_{j=2}^{p-1}D_j(c)\,M_j(z,x;u,\theta)\pmod p,
 \qquad
 M_j=\sum_{\zeta,k}\zeta^j k h_{\zeta,k}.                          \tag{S9}
$$
The weights of (S2), its leading minus sign, and the common external average of $x_0$ are applied to (S9) afterwards. In particular both entire $j=1,-1$ components of this integrated pairing vanish modulo $p$. The other $j$ remain. The term $\pounds_1$ is essential even though the original old Pic period of the constant $\log_p\Lambda/p$ is zero.

On a cyclic group $C=\langle\sigma\rangle$ of order $p$, corresponding to the actual local subgroup $r\equiv1\bmod p$, put
$$
 B_j=\sum_{\zeta,k}\zeta^j h_{\zeta,k}\sigma^k,\qquad
 1\le j\le p .
$$
Equation (S8) proves $\mathrm{aug}(B_j)=0$ integrally. For a primitive $p$th root $\xi$ and the specialization $\sigma\mapsto\xi$ this gives
$$
 B_j(\xi)/(\xi-1)\equiv M_j\pmod{\xi-1}
 \tag{S10}
$$
by the binomial formula. Coefficient evaluation uses the same physical unramified place throughout. A different primitive root rescales this expression in precisely the corresponding generator convention. These are local group elements for each labeled parent. Gluing them to the global ring class group requires transporting every parent character, auxiliary test and coordinate; (S10) does not assert a separate global interpolation at each parent.

For example changing the eigen-coordinate $u$ to $s u$ multiplies $r$ by $\bar s/s$, inseparably changing its tame label and its wild origin. A translation of the wild origin adds a multiple of the augmentation to each nontrivial $M_j$, which is zero by (S8). A tame change multiplies its $j$th moment and the dual $D_j$ by reciprocal factors after also transforming the logarithmic test. Conjugating the embedding switches the two eigen-coordinates and interchanges the labels $j,-j$, with the appropriate sign in $k$; the original global local-system action on the fixed markings is retained. Thus (S9) is independent of the temporary choices without imposing extraneous reflection identities on the complete tame and Pic pairing.