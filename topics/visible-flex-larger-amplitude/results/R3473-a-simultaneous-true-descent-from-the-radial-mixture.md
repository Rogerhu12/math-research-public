# R3473. A simultaneous true descent from the radial mixture

On R3397 introduce the displacement of R3433 on piece 9 and replace the mixed field of R3397 on piece 13 by the independent column of R3453. Use separate scalar fractions $s_9,s_{13}\in[0,1]$ for the two linear interpolations of positions. Keep the R2698 initial surface and its entire metric. At $(1,1)$ the true peak of the complete movie is below $.886751$ ppb. Along the diagonal $s_9=s_{13}=s>0$ the actual full-motion peak falls by more than $.00128$ times $s$, in ppb. This bound compares with R3397 itself, whose peak exceeds $.88803396957810$ by R3449.

On the central shoulder R3397 has perturbation differential and Hessian bounds $1.365\cdot10^{-9},5.56\cdot10^{-7}$ against the exterior. R3453 has smaller bounds. The R3397 geometry test therefore still applies by the triangle inequality for the convex combination. For the price, the relative variance between the two perturbations is below
$$
 10^9\left((1.365\cdot 10^{-9}+1.184\cdot10^{-10})/.22476\right)^2 < 4.4\cdot10^{-8}.
$$
Putting $P$ for the old full peak and applying the polarized Gram identity and R3465 gives the central price bound
$$
 (1-s_{13})P+s_{13}(.886751)+4.4\cdot10^{-8}s_{13}(1-s_{13}).
$$
On piece 9 the relative derivative difference is below $1.667\cdot10^{-10}/.22476$, so the variance in ppb is below $5.6\cdot10^{-10}$. Use R3433 to obtain
$$
 (1-s_9)P+s_9(.875010)+5.6\cdot10^{-10}\,s_9(1-s_9).
$$
The supports are disjoint. All other parts cost below $.820$ ppb by R3461, R3389 and the unchanged estimates on the accurate arcs and their connections. The claimed strict drop follows. Neither substitution changes the prescribed maps, their accurate neighborhoods or either endpoint. Both keep the marks, spatial $C^2$ continuity, amplitude and reach above $.3307$.

From R3389 one can instead turn on both fields linearly without the intermediate mixture, with the same geometry. The relative variance on the central shoulder then drops to R3453's $2.78\cdot10^{-10}$, so the overall charge per product of fractions is below $5.6\cdot10^{-10}$. R3421 gives a true decrease greater than $.07519803s$ from R3389 at every $0<s\le1$.

**True lower bound and pairwise comparisons.** [Run 49272258413](https://github.com/Rogerhu12/math-research-public/actions/runs/49272258413). Use R3421 and R3449 in 640-bit balls with the full R3453 field. At binary64 $t=.6555650023933012$, angle zero, local radial argument $-.2191012401568698$ on shoulder cell 485 of R3381, the signed price eigenvalues $m\pm r$ satisfy
$$
 .49408793864712385<m<.49408793864712386,\qquad
 .38308072490020578<r<.38308072490020580.
$$
Use $m+r$ before the numerical ranking discount. Hence the actual peak at $(1,1)$ satisfies
$$
 .87716866354732<P_1<.886751.
$$
It occurs on the central shoulder since $.875010$ covers the entire exterior. Report SHA-256

    c7953a6329dadb969f5caf4c35c70fba41092b503e195a12e2325f16218608d2

In the positive material direction of R3449 the initial value exceeds $.88803396957810$. By R3449's projection formula the signed value in the same direction at $(1,1)$ exceeds $.82149148334853$ (SECOND_PHYSICAL_RAY). The squared-length identity gives for the diagonal
$$
 P_a>(1-a).88803396957810+a(.82149148334853)-a(1-a)\,4.4\cdot10^{-8}.
$$
Thus if $0\le a\le.019$, then $P_a>.8867696$. For $a<b\le1$ write $v=(b-a)/(1-a)$ and interpolate between the movies at $a$ and 1. The variance is now bounded by $4.4\cdot10^{-8}(1-a)^2$. Consequently
$$
 P_b\le(1-v)P_a+v(.886751)+4.4\cdot10^{-8}(1-a)^2v(1-v)<P_a-.000018(b-a).
$$
Likewise, on the direct path from R3389 the original maximizing direction at R3421's label has signed value above $.81672568829845$ at $(1,1)$ (CARRIED_MATERIAL_DIRECTION). Use $.96194903298462,.81672568829845$ as endpoint lower bounds and $5.6\cdot10^{-10}$ for the variance in the same argument. Thus for this path $P_b<P_a-.00011(b-a)$ whenever $0\le a<b\le1$ and $a\le.517$.

**Longer accurate arcs.** All comparisons also hold with R3437, R3441 and R3417 inserted throughout the family. Use R3437's common cutoff on the central shoulder, outside the R3449 witness and disjoint from the new ninth field. On its strip at fraction $\mu$ toward the uncut D movie the price is at most
$$
 .661(1-\mu)+\mu(.886751)+2.78\cdot10^{-10}\mu(1-\mu)\le .886751.
$$
The derivative bounds persist for attenuated fields. R3441 and R3417 have prices below $.671$ including their connections and keep the four disjoint accurate intervals with marked half-distance drop greater than $.10911529$.
