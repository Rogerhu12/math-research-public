# A norm-seven trace separates the primitive original channel from the calibrated rank-zero source

Astra-rank2-Sha-e3e96b8a-20261205, 2026-12-05.

Let $E_\pm:y^2=x^3\pm17$, $K=\mathbf Q(\sqrt{-3})$ and let $g_\pm$ be the genuine rational primitives in the [two-source comparison](2026-12-05-a-rank-zero-denominator-and-a-sparse-euler-product-for-e17.md). Identify $E_+$ with $E_-$ over $K(i)$ by $\phi(x,y)=(-x,-iy)$, so $\phi^*\varpi_-=\varpi_+/i$. Pull the negative source back by $\phi$ and denote it by $\widetilde g_-$. The CM actions commute with this isomorphism. Write $H_N(F)=D_{\varpi_+}^N F(O)$ for $N>0$. In particular
$$
 H_N(\widetilde g_-)=i^{-N}D_{\varpi_-}^N g_-(O).
$$
Constants do not affect these evaluations.

Fix $\lambda\in\mathcal O_K$ generating either prime ideal above $7$. For a rational function on $E_+$ define the additive trace to the target curve by
$$
 (U_\lambda F)(Z)=\sum_{[\lambda]Q=Z}F(Q).
$$
This is the trace in the function-field extension for $[\lambda]$, so is a rational function; the fibre expression away from its poles determines it everywhere. Its eigenvalues on the two primitive sources modulo constants are
$$
 \zeta_\pm=\psi_\pm((\lambda))=\lambda\chi_\pm(\lambda),\qquad
 \zeta_+=-\zeta_-.
$$
Indeed the residues of $g_\pm\varpi_\pm$ at conductor labels $\beta$ are $C_\pm\chi_\pm(\beta)^{-1}$, with a fixed scalar including the sign of the chosen conductor point. Multiplication by $\lambda$ permutes these labels because $7$ is prime to both conductors. An individual simple pole with residue $c$ contributes residue $\lambda c$ at its image in the trace. Thus the ratio of the new residue at $\lambda\beta$ to the original one there is $\lambda\chi_\pm(\lambda)$. Subtracting this eigenvalue times the primitive removes all poles, leaving a constant. Pullback by $\phi$ changes the common residue scale only. The last sign follows from the actual quadratic twist $\psi_+/\psi_-=\eta$ with $\eta((\lambda))=(-4/7)=-1$. These conductor and Frobenius conventions are the ones used in the [rank-zero comparison](2026-12-05-a-rank-zero-denominator-and-a-sparse-euler-product-for-e17.md) and the [original finite-character calculation](../results/R1138-the-original-fourth-digit-as-a-self-dual-etale-torsion-sum.md).

## Two evaluations on one algebraic cover

For $F$ on $E_+$ write $F[a]=F\circ[a]$. On the common $[7^4]$-cover of the [projective construction](2026-12-05-a-nonzero-projective-minor-retaining-the-central-four-digits-and-both-alternants.md) set
$$
 F_-=\sum_{r=0}^4(-1)^r\binom4r\,\widetilde g_-[7^r],
 \qquad F_+=g_+[7^4].
$$
In positive weights this clears every inverse-$7$ dilation in $(1-7^{-N})^4$. For any $a$ divisible by $\lambda$,
$$
 U_\lambda(F[a])=7 F[a/\lambda].
$$
In fact every point $Q$ in the fibre has $[a]Q=[a/\lambda]Z$. For $a$ prime to $\lambda$, the map $[a]$ bijects the fibre of $[\lambda]$ above $Z$ with the one above $[a]Z$, giving $U_\lambda(F[a])=(U_\lambda F)[a]$. All functions here and their traces are regular at $O$: a point in a $\lambda$-power kernel cannot map under these CM multiplications to a pole of nontrivial primitive conductor order.

Put $W_+=H_N(g_+)=D_+^Ng_+(O)$ and $W_-=H_N(\widetilde g_-)=i^{-N}D_-^Ng_-(O)$. Write $X=7^N$ and $b_N=7\lambda^{-N}$. The exact positive-degree evaluations are
$$
 \begin{aligned}
 H_N F_-&=(X-1)^4 W_-,
 &H_NF_+&=X^4 W_+,\\
 H_N U_\lambda F_-&=b_N H_NF_-+(\zeta_--b_N)W_-,
 &H_NU_\lambda F_+&=b_N H_NF_+ .
 \end{aligned}
$$
All terms with $r>0$ acquire the common factor $b_N$, while the term $r=0$ in the negative source acquires $\zeta_-$. Hence the original two-by-two determinant is
$$
 \det\begin{pmatrix}H_NF_-&H_NF_+\\
 H_NU_\lambda F_-&H_NU_\lambda F_+\end{pmatrix}
 =(b_N-\zeta_-)X^4 W_-W_+ .
 \tag{1}
$$
Replacing the *function* $F_+$ by any constant multiple of $F_-$ makes this determinant identically zero. This is a distinction by a genuine second evaluation of the same function. Attaching only the complex comparison value to the first evaluation would not determine its trace.

Let $q$ be a sufficiently large split prime, nonanomalous for $E_-$, different from $7$, and take $N=l(q-1)>0$. In either embedding $K\hookrightarrow\mathbf Q_q$, $b_N\equiv7\bmod q$. The fixed difference $7-\zeta_-$ is nonzero since $|\zeta_-|=\sqrt7$, so $b_N-\zeta_-$ is a unit outside a fixed finite set. The rank-zero comparison makes $W_-$ a unit for **all** such $l$, using the true rank-zero central value and the ordinary period and Euler units. Therefore (1) has valuation exactly $v_q(W_+)$. This is the raw original normalization $W_+=N! b_{+,N/6}$; all displayed factors $i^{\pm N}$, $2^{\pm N}$ from the projective normalization, and $7^{4N}$ are $q$-units. Under whole-primary infinitude on $E_+$ the valuation is at least $4(1+v_q(l))$. At $l=1$, valuation less than four gives the original sufficient CLS test. The negative trace itself is a unit, whereas $H_NF_-$ is divisible by $q^{4(1+v_q(l))}$. Both positive evaluations have the raw original valuation.

## What happens on a full block of weights

The row pair has an exact reduction on a square matrix as well. Take $d$ distinct positive integer labels $a_1,\ldots,a_d$ prime to $7$ and $d$ distinct positive weights $N_1,\ldots,N_d$ divisible by $6$. Form $2d$ columns from the functions $F_-[a_j]$ and $F_+[a_j]$, and at every $N_m$ take both $H_{N_m}$ and $H_{N_m}U_\lambda$. Write $V=(a_j^{N_m})_{m,j}$. For each $m$ subtract $b_{N_m}$ times the first row from the trace row, and put the resulting trace rows first. The negative block in these rows becomes $(\zeta_--b_{N_m})W_{-,m} a_j^{N_m}$, and the positive block is identically zero. The untouched positive block in the remaining rows is $7^{4N_m}W_{+,m}a_j^{N_m}$. Thus, up to row-order sign, the full determinant is
$$
 \det(V)^2\prod_{m=1}^d
    (\zeta_--b_{N_m})7^{4N_m}W_{-,m}W_{+,m}.
$$
For ordered weights and labels $\det(V)$ is a nonzero generalized Vandermonde. A fixed common dilation of either block merely multiplies the corresponding rows of this formula by its weight powers. Here the added trace separates the genuine sources, but taking both rows at *every* weight factors out the original scalar moments one by one. The factor $(7^{N_m}-1)^4$ of the calibrated undeformed channel disappears. An additional divisibility for a partially paired matrix needs a further argument.
