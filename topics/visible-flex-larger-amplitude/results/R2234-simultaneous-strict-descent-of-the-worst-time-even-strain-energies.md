# R2234. Simultaneous strict descent of the worst-time even strain energies

**Theorem.** On a closed orientable material surface let $P_t$ be a movie of immersions, continuous in spatial $C^2$ with fixed initial metric $g=G(P_0)$. Put $R_t=g^{-1}(G(P_t)-g)$, with $G(P)=dP^T dP$. Take finitely many positive integers $p$ and any finite list of nonnegative bounded material weights $w$, and write
$$
 E_{p,w}(t)=\int_M w\,\mathrm{tr}(R_t^{2p})\,dA_g,\qquad
 M_{p,w}=\max_t E_{p,w}(t).
$$
Assume each listed maximum is positive. There is a constant $C$ such that for all sufficiently small $s>0$ a single new movie $Y$ with the same initial map satisfies
$$
 \max_t E_{p,w}(Y_t)\le(1-p s) M_{p,w},\qquad
 \max_t\|Y_t-P_t\|_{C^2}\le C\sqrt s
$$
simultaneously for every listed pair. It can agree with the old movie in fixed neighborhoods of any prescribed finite set of labels. Thus the time supremum of any such finite strain energy has no nonzero local minimum inside the strict geometric constraints. This applies to R2151 with weight one by R2179. As in R2226, all the perturbations can be kept within $.39$ ppm globally, with reach $>.330799$ and the same strict displacement tests.

**Proof.** Use initial orthonormal frames in all contractions, so $g=I$ there. Suppress $t$ and use $L_t(H)=2p\int w\,\mathrm{tr}(R_t^{2p-1}H)\,dA_g$ for the derivative of each energy with respect to the metric. These bounded densities are continuous in time in $L^1$. Let $m$ be the number of energies. Fix an arbitrarily small accuracy $\eta>0$.

Write $J_P(V)=dP^T dV+dV^T dP$. Take $U=\chi P$ as in R2226, equal to zero near the marks. Choose the cutoff so each $|L_t(J_P(U)/2-G(P))|<\eta$ by the shrinking annulus estimate. We need $m+1$ fields $V_l$ supported away from the marks with the following simultaneous properties:
$$
 \|J_P(V_l)\|_\infty<\eta,\quad
 |L_t(G(V_l)-g)|<\eta,\quad
 |L_t(dV_l^T\odot dV_j)|<\eta\quad(l\ne j).
$$
The last notation means the symmetric part of $dV_l^T dV_j$.

Take a unit normal $n$ continuous in time in spatial $C^1$. Approximate it uniformly by a field $N$ continuous in spatial $C^2$ using chart smoothing. For $V_l=N f_l$ use the scalar waves of [R2226](R2226-full-time-local-openness-of-any-finite-gram-moment-map.md), this time all approximating the **initial** positive tensor $g$. Only the construction by local rank-one squares is needed, with no independence condition on the $L_t$. The finite amplitudes and phases bound $\|df_l\|_\infty$ independently of how large the frequencies are, while $\|f_l\|_\infty$ becomes arbitrarily small. Choose the normal approximation after fixing the amplitudes and before choosing those frequencies. Then
$$
 dV_l=N\,df_l+f_l\,dN .
$$
The first term has arbitrarily small projection onto the tangent plane of $P$; the second term is uniformly small as well. The squared and mixed derivatives differ arbitrarily little from $df_l^2$ and $df_l\odot df_j$, respectively, by the same choices. The uniform oscillatory estimates of R2226 apply to the finitely many time-compact families of densities. This proves all three inequalities, with a fixed finite $C^2$ bound that can depend on $\eta$.

Choose a continuous cutoff $0\le\theta(t)\le1$ which is zero near time zero and one whenever at least one $E_{p,w}(t)\ge M_{p,w}/2$. For each $s$ use the continuous near-kernel of R2226 on the $m$ by $m+1$ matrix with entries $L_t(J_P(V_l))$. Take tolerance $\eta\sqrt s$ and put $V=\sum_l c_l(t)V_l$ with these unit coefficients. In particular all time choices have a common spatial $C^2$ bound. Set
$$
 Y=P+\sqrt s\,\theta V-s\theta^2 U/2.
$$
Its metric increment is
$$
 \sqrt s\,\theta J_P(V)+s\theta^2(G(V)-J_P(U)/2)+O(s^{3/2}).
$$
The integrated linear term in the energy is $O(\eta s)$ from the first summand. For the second summand use $L_t(g-G(P))=-2p E_{p,w}(t)$. The quadratic Taylor contribution of the first summand is $O(\eta^2s)$ by its pointwise tangential bound. All higher terms and cross terms are $O_\eta(s^{3/2})$ uniformly, since the energy is polynomial in the metric coefficients. Consequently
$$
 E_{p,w}(Y_t)=E_{p,w}(t)-2p s\theta(t)^2 E_{p,w}(t)+O(\eta s)+O_\eta(s^{3/2}).
$$
The constant in the first error can be chosen independent of $\eta\le1$. First choose $\eta$, then $s$, so the total error is at most $p s M_{p,w}/2$ for each pair. Where $\theta=1$ use $1-2ps\ge0$ and $E\le M$. Elsewhere each energy is below half its maximum. This gives the assertion for small $s$.

Here the powers remove cancellation of opposite strain signs. The construction varies with the chosen powers. In particular, the conclusion gives no common positive step as $p\to\infty$ and does not establish the required uniform refinement to solver tolerance.

[Full-domain metric](R2150-uniform-gram-control-on-the-fine-physical-sphere.md) · [True positive-time error](R2179-three-certified-material-contacts-bound-every-convex-fourth-level-correction-from-below.md) · [Original tube](R2245-full-time-curvature-and-reach-of-the-fixed-fine-sphere.md).
