# Radial jets of the two particular corrections at the physical turning circles

In [R536](../results/R536-two-nonlinear-physically-locked-trials-with-complete-projected-weak-error-bounds.md), the particular corrections $q_3,q_7$ are globally $C^2$ and piecewise quintic in material time. The finitely many cosine coefficients and their first and second radial derivatives coincide on each side of every mesh node. The [Hermite construction](2026-12-06-e68bc6c3-R487-low-schur-ritz-polynomial.py) selects one derivative pair at each ordinary node. The [actual particular validator](2026-12-07-e68bc6c3-R487-specific-material-newton-validation.py) replaces both incident first derivatives at the amplitude anchor by the same dyadic average, and does the same for the two second derivatives. Thus ordinary pointwise Hessians exist on the full annulus. Higher radial derivatives below are taken on the indicated pieces.

Let $R_S,R_N$ denote the original two metric turns of R497. The selected head has anchor $5.244888502563817$ and terminal time $11.969690529955187$ on the signed physical cache. The [grid constructor](2026-12-06-e68bc6c3-R487-low-schur-select-directions.mjs) and the [true metric root intervals](2026-12-06-e68bc6c3-R487-final-negative-action-receipt.json) give the following two open pieces. The margins are directed lower bounds from the true root to the neighboring material nodes.

|Turn|Zero-based piece|Left node|Right node|Left margin|Right margin|
|---|---:|---:|---:|---:|---:|
|$R_S$|6798|4.671153846153847|4.671538461538462|.00026436869|.00012024669|
|$R_N$|10854|6.230769230769231|6.231153846153846|.00015110030|.00023351507|

On either full piece, for either correction and all real angles,
$$
 |\partial_\tau^3q_m|<.000140,\qquad
 |\partial_\tau^4q_m|<1.937,\qquad
 |\partial_\tau^5q_m|<10070.
$$
One additional physical angular derivative costs at most $3m$. In fact, the starting certificate bounds $w^{-2}\sum_j(|q_j''|+|u|\,|q_j'|)$ by $1.006\,10^{-9}$ and $w^2<2.966$. At a fixed angular argument $q_m''$ is a cubic bounded by their product on each piece. On the rescaled interval $[-1,1]$ interpolate this cubic at $-1,-1/2,1/2,1$. The quadratic first derivative has Bernstein coefficient row sums $9,4,3$ on the left half and $3,4,9$ on the right; the linear second derivative has both endpoint row sums $24$; the constant third derivative has row sum $24$. Integration-free evaluation of this four-node formula proves the stated bounds, including the same estimates after angular differentiation by the finite trigonometric Bernstein inequality. On all 19601 original pieces the three constants may be taken to be $.000140$, $1.939$ and $10087$.

For the normalized kernel in the R536 metric use precisely the R533 bump $p(y)=\exp(4-1/[(y-1)(2-y)])$ on $(1,2)$, zero elsewhere, and $g_\epsilon(s)=p(1+s/\epsilon)/(\epsilon\int_1^2p)$, $\epsilon=1/1024$. All original prices allow this choice. At the northern turn the shell first enters its negative side at distance $2^{-16}$, so on that smaller negative neighborhood and on the entire adjacent positive germ the scalar correction is exactly $q_m$. The three jet bounds here apply to the correction; the original balanced $C^4$ scalar has its own radial partition.

If a smooth correction is needed, set $\delta=2^{-50}$ and only alter $q_m$ on disjoint $(t_i-\delta,t_i+\delta)$ for inner mesh nodes. On this interval let $L,R$ be the two original quintic extensions, and replace the correction by $L+\Phi((t-t_i+\delta)/(2\delta))(R-L)$, where $\Phi$ is the cumulative distribution of $p(1+\cdot)$. Flatness at $0,1$ gives a smooth replacement of this correction. Since $D=R-L$ and its first two derivatives vanish at $t_i$, all three anchor values, the cut traces and both root germs are preserved. On the short extensions $|D'''|\le .000282$ by the three global derivative bounds and the exact polynomial extension. Thus $|D''|\le .000282\delta$, $|D'|\le .000141\delta^2$, $|D|\le .000047\delta^3$. The mass of the unit bump exceeds $1/6$ by restricting to $[1/3,2/3]$; its unnormalized derivative has modulus at most $16$ from $y^2 e^{4-y}\le16$ for $y\ge4$. Hence $|\Phi'|\le6,|\Phi''|\le96$. Comparison on either side with the original gives correction changes bounded by $.000047\delta^3$, $.000283\delta^2$, and $.00227\delta$ in radial orders zero, one, two. The support length is below $39200\delta$. These are prices for the optional change to the particular polynomial only. The R536 phase and residual statements above use the original $C^2$ field.

[Exact dyadic mesh and rational jet calculation](2026-12-07-e68bc6c3-R536-quintic-turn-germs.py) · [Short receipt](2026-12-07-e68bc6c3-R536-quintic-turn-germs-receipt.json)
