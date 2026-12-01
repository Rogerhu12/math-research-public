# R231. The true curvature root lies strictly inside the first-cell parameter segment and the bilateral waist error falls below the centre gap

**Proved on the R200 trial at the selected member.** The full 65 root panels, the true terminal discrepancy and the R179 selected-height return have joint raw primitive operator upper $.00001515826$ on the original 128 inputs, below the R200 least singular bound $.000016724476$. On the two original input groups the bounds are $.000014379746$ and $.000004795364$. The physical radial trial, signed endpoint corrections, true stable ports and high outputs are those of R200/R210/R225. No new propagation or root solve is used.

## Shared true position in the existing R225 convex interpolation

Let $r_-,r_+$ be the R133 rational endpoints $.2383968742994,.2383968743003$ and $a=r_*$ the one true root. In the R225 first ordinary cell let $h$ be its full width, $z=(r_+-a)/h$, $Z=(r_+-r_-)/h$. On the declared affine metric interval the published left endpoint estimate is $K(r_-)<-1.929330\,10^{-11}$ and on the root complex rectangle $|K'|<60.465470$. The latter rectangle contains the complete bracket. These two estimates are intrinsic, and the compact $\nu$ bump vanishes on this bracket. The mean-value theorem gives
$$
 0\le u=\frac zZ=1-\frac{a-r_-}{r_+-r_-}
 <1-\frac{1.929330\,10^{-11}}{60.465470\,(9\,10^{-13})}
 <u_0=.64547 .                                                   \tag{1}
$$
This is a genuine restriction on the one R225 interpolation parameter. The selected displacement $\lambda=\delta_*/d$ remains anywhere in $[-1,1]$.

For a first-cell vector of residuals indexed by all original input columns in one group, take the R210 group charge $\Phi$ given by the Euclidean norm across these columns of the nonnegative single-column fee $k_0(3.877496J_i+D_i)$, $k_0=7.83/.73524916$. Here the collar dual is the appropriately weighted Euclidean norm of the low, high and mean $L^2$ source norms and $D_i$ is the norm of its direct weighted tent source times the full width. These operations are monotone in nonnegative component norms and subadditive. The enlarged endpoint boxes in R225 contain the chord representation of the same signed $P^*$, including its slope; the derivative and the generator act linearly on that trial. Thus one may apply the convex interpolation with the **same** $u$ to the whole group. For each $z$-corner apply the signed $\lambda$ interpolation to the two complete endpoint generators, with $|\lambda^2-1|\le1$ on the separate quadratic piece. Taking a larger of the two **complete group** bounds in each $z$-corner is valid because $\lambda$ too is common to all bands and columns. This uses the six R225 corner charges themselves; maxima of per-column upper bounds are unnecessary here.

Consequently the first regular positive-cell fees are bounded by $(1-u_0)A+u_0 B+10^{-15}$ in each group, where

| Original columns | $A$ at $z=0$ | $B$ at $z=Z$ | Resulting first fee upper |
|---|---:|---:|---:|
| $1{:}96$ | .000000059864391 | .000013116545709 | .000008487561 |
| $97{:}128$ | .000000021866041 | .000004357705706 | .000002820521 |

Both $B$ exceed $A$ and R225 bounds the separate quadratic fee at each corner by $10^{-15}$. The convex upper remains valid for the one actual $u,\lambda$. Each corner charge includes its independently evolving even mean, the full ordered primitive and the differential through quarter-index 384.

## Adding disjoint radial dual sources before taking square roots

For the other 31 ordinary positive cells and the short positive bridge use the R218 group bounds for $J=(\sum_i J_i^2)^{1/2}$. R218 also gives the full 33-panel positive direct group bound $D=(\sum_i D_i^2)^{1/2}$ for that very same $P^*$. Add a last-place unit to the relevant printed R218 numbers. With the unchanged R225 negative-group bound $N$, rounded up here, the inputs are

| Original columns | $J_{\rm other}$ | $J_{\rm bridge}$ | $D_{\rm all}$ | $N$ |
|---|---:|---:|---:|---:|
| $1{:}96$ | .00000025733669 | .00000001304010 | .00000000027735 | .000000766282373 |
| $97{:}128$ | .00000008602772 | .00000000433810 | .00000000008794 | .000000254967970 |

For each column the three $J_i^2$ add exactly across the three disjoint radial subsets, including R218's full bulk low-mean cross term in the other 31 cells. Summing first over each original group gives the same square identity for the exact dual norms; an upper remains valid for the respective certificates. Inside the single first-cell fee $F=(1-u_0)A+u_0 B+10^{-15}$, the associated charge $k_1 J_{\rm first}$, with $k_1=3.877496k_0$, is bounded by $F$ by positivity. Minkowski's inequality, the complete direct charge and the negative correction give the following rigorous group upper for the bilateral raw waist response, including the R200 endpoint and R179 selected height:
$$
 g_{\rm group}
 \le \sqrt{F^2+(k_1J_{\rm other})^2+(k_1J_{\rm bridge})^2}
       +k_0D_{\rm all}+N+2\,10^{-16}.                          \tag{2}
$$
The final term bounds both the original terminal discrepancy and the selected homogeneous height response once, in these physical input units. In particular the two true terminal rows enter. The original stable input is zero for $j>128$, while higher outgoing state is free. Formula (2) adds a full direct charge even though $F$ already contains a local direct contribution. It does not claim cancellation or orthogonality of propagated errors.

For the two groups respectively (2) is below $g=.000014379746$ and $h_1=.000004795364$. Squaring gives $\sqrt{g^2+h_1^2}<.00001515826$. All numerical checks are rational comparisons: e.g. subtract the three unsquared addends on the right of (2) from the stated upper, check positivity and compare its square to the radicand. The original trials, signs and angular measure are unchanged.

## Inverse in the original input units

On the original 128 projected physical output rows, put $E$ equal to precisely (2)'s actual correction. Write $W$ for the R200 centre, $w=.000016724476$ and $S=A_0-B_0D_0^{-1}C_0$ for its low Schur complement. For a unit output $f$ the vector $(X,Y)=wW^{-1}f$ obeys $\|X\|^2+\|Y\|^2\le1$. The first component is bounded by
$$
 \|X\|\le w\|S^{-1}(I,-B_0D_0^{-1})\|
 <w\sqrt{1+1.588038^2}/.00013580074699<k=.23112.
$$
The maximum of $g v+h_1\sqrt{1-v^2}$ on $[0,k]$ is at $k$, since $g^2(1-k^2)>h_1^2 k^2$. With $\sqrt{1-k^2}<.97293$, we get
$$
 \|EW^{-1}\|<(gk+h_1(.97293))/w<.477684 .
$$
It follows by the Neumann series that $\sigma_{\min}(W+E)>w(1-.477684)>.00000873546$. The lower right block $D_E$ has least singular value $>.000018044897-h_1>.00001324953$. The inverse of the true low Schur of this partial operator is the upper left block of $W^{-1}(I+EW^{-1})^{-1}$; its least singular value therefore exceeds $w(1-.477684)/k>.0000377962$. Any further whole operator of norm at most $.00000873545$ still preserves invertibility of these two partial squares, provided it is expressed in the same effective finite coordinates. This is available margin, not an estimate of the unmeasured error.

The two independent characteristic density means, the original positive high incoming normalization, remaining radial cells on both sides, true high observations and their two ordered feedback legs beyond 128, all other physical, metric and geometric ports and the final nonlinear global matching remain. This absorption concerns the actual supported contributions to the finite raw square only.

Sources: [R133 true root signs](../results/R133-supplement-actual-tight-root-and-common-analytic-germ.md), [R133 intrinsic derivative on the whole root rectangle](../results/R133-supplement-actual-physical-fold-and-full-Airy-collar.md), [R218 separate dual and direct fees](../results/R218-positive-root-source-localized-to-the-first-ordinary-cell.md), [R225 signed corners](../results/R225-actual-common-parameter-first-positive-source-and-root-unions.md), [R200 original finite centre and true endpoint](../results/R200-complete-192-mode-mixed-trial-and-physical-Schur-centre.md), [R179 original height response](../results/R179-actual-selected-height-of-the-entire-homogeneous-mixed-root-space.md).
