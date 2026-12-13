# R3169. Three more accurate intervals on the same thick motion after the R2645 midpoint

Keep R3165 and replace the path inside the three disjoint neighborhoods described below. With the same R2698 initial map and its metric $g'$, there are now eighteen prescribed positive maps. At each new time $t_j$ the whole-sphere error is below $1/180$ ppb. On the whole closed interval $[t_j-2^{-34},t_j+2^{-34}]$ it is below $.01$ ppb. The final column gives strict bounds on the rate of decrease of the marked waist half-distance throughout the larger neighborhood of radius $2^{-18}$, on each of its two halves.

$j$ | $t_j$ | Forward speed
---|---:|---:
5 | $.723046875$ | $(.6566333,.6566342)$
6 | $.72703125$ | $(.6557868,.6557877)$
7 | $.731015625$ | $(.6549266,.6549276)$

These insertions leave the R3165 full accurate arc, the R3161 and R3153 neighborhoods and the R3126 terminal interval unchanged. The path on $[0,1]$ is continuous into spatial $C^2$ through embeddings with reach $>.3307>.1D'_0$ everywhere and maximum error below $21.80$ ppb. It retains $\delta_{\rm mat}>.66289$ and $\delta_{\rm E}>.06459$. A uniform solver-tolerance estimate between the accurate intervals is still needed.

## Physical positions

Use $a,b,c,r,P,D_a,D_b,D_c,T_k,A,z_m$ of R2645, including its frozen binary64 multipliers. For $u=j/8$, $s=u^4$, $h=(u-s)r$, take the stored binary64 result $t_j=b+u(c-b)$ from the table. Use the exact dyadic $u$ for the displacement weights and $t_j$ for the background. The new positions are
$$
 F_j=P(t_j)-hD_a+(1-s+h)D_b+sD_c
 +\sum_{k=1}^3((ur)^k-sr^k)T_k
 +A\big((4u(1-u))^4 z_m+z_j\big).
$$
Use the rows of the absolute correction array in archive 16649869043, in order $j=6,5,7$. Its ZIP, report and NPZ SHA-256 are

    9815a7bcc739c971c677aeddca3aa9d5cdf31729ae1505b878a0f371217516aa
    f39234a4ceb611dd4e8f280d88577a8e883fb52842b2f2958750ca4dbfa549b7
    207a241fd4c5330b92187caf94392978deed59d866a84ccb4d9f804468c844dd

For each $j$ take $f=t_j\pm2^{-18}$ separately. Use the entire B piece 16 position $Y_R(f)$ at the outside end and $F_j$ at the center. On each side use exactly the affine interpolation, physical clock and R3162 relabeling of R3161 with $t_j$ in place of $m$. The exterior times lie off the other marked supports. The change of labels fixes both opposite marks by R3161. Their half-distance is given by the signed horizontal cosine sums on the original world positions. Subtracting these values by balls and dividing by $2^{-18}$ gives the speed bounds above.

## Joint checks of the three positions and six interfaces

Apply the R2698 signed Gram tests at multiplier $180\cdot10^9$ for $g'$ and the R2710 two-jet tests at $3.02378$. The partition includes the knots of the B endpoint displacements. The bounds include both interpolation costs and the respective final reserves $2\cdot10^{-5}$ and $2\cdot10^{-6}$. In the following table the Gram, stretch and curvature columns give lower bounds. The last three are upper bounds on **both** differences $D=F_j-Y_R(f)$, obtained by R3161 subtraction before taking absolute powers and harmonics and counting the mixed Hessian entry twice.

Chart | $j$ | Gram margin | Stretch | Curvature margin | Position | Differential | Hessian
---|---:|---:|---:|---:|---:|---:|---:
Shoulder, 1278 cells | 5 | $.00008923$ | $.21736$ | $.0005428$ | $.000004210$ | $.00001491$ | $.000591$
Shoulder | 6 | $.000005867$ | $.21736$ | $.0001232$ | $.000004146$ | $.00001347$ | $.000455$
Shoulder | 7 | $.00002595$ | $.21735$ | $.0003395$ | $.000004098$ | $.00001248$ | $.000370$
Disk, 844 cells | 5 | $.006157$ | $.81765$ | $.28812$ | $.000001094$ | $.000006683$ | $.003746$
Disk | 6 | $.011035$ | $.81765$ | $.28240$ | $.000001094$ | $.000006679$ | $.003729$
Disk | 7 | $.0008102$ | $.81765$ | $.27669$ | $.000001095$ | $.000006750$ | $.003777$

The R2698 test on the same partition also gives $g-10^8(dD)^TdD>0$ on both sides in the initial B metric $g$. Thus $\|dD\|$ relative to every segment metric is below $.000101$ by the B error bound and the triangle inequality. Adding the position and differential bounds to R2798 at $f$ fits R3157. With Hessians below 400 as in R3161, the R3010 coefficient of loss at $k=3.02380$ is at most
$$
 k(.00001491)^2+.000101(.003777)+600(.000101)^2<.000007 .
$$
This is absorbed by the R2986 piece 16 margins $.0000654,.2204/(17/16)^2$ with weight equal to the B endpoint fraction. Both signs hold on all six chords. The change of labels preserves each image.

Write $v$ for the interpolation fraction toward the center and $\rho=\min(1,v/(1-2^{-16}))$. In R3161 the new squared-difference term is bounded by $10.01v(1-v)$ ppb, including the initial variance and denominator allowances. Thus when $1-v\le2^{-16}$ the labels are unchanged and the error relative to $g'$ is below $1/180+196\cdot2^{-16}<.01$ ppb. For the whole chord with R3166 at the B end the pretransport cost in ppb is below
$$
 \frac{12.19(1-v)+.006v+10.01v(1-v)+168v/(2^{16}-1)}
 {1-1/6000000-10^{-14}} <12.191.
$$
Including the R3162 transport price below $9.6025$ ppb and the product term yields the asserted full-time estimate.

[Verifier](https://github.com/Rogerhu12/math-research-public/commit/de4805db864467a80997b2cbff512ac593bf0726), [run 49064691315](https://github.com/Rogerhu12/math-research-public/actions/runs/49064691315), part 1 only. SHA-256 of the cumulative report after both charts of $j=6,5,7$

    920d5a84d3cd7cfe7d402969dd3044096f47ceb14e47aef324ff91e6d2ef60fa

## The same eighteen positions under joint refinement

On each of the three levels of R3178 replace the part starting at $b=.703125$ through the end of the R3165 right join as in R3165. Use the three new insertions of this result as well. All these joins are in piece 16 or at its left endpoint. The B parents agree on that piece since the coarse rule only changes pieces 8 and 13 of the degree-eight motion, and the two new window replacements with their strips stop before piece 16. At $b$ the three central maps have exactly the same endpoint. The remaining prescribed neighborhoods are untouched. The modified portions on all levels therefore have the geometry just proved and cost below $21.80$ ppb.

Consequently the first three rows of R3178 hold unchanged, including the two strict decreases of the whole-time peak to below $44$ ppb. For the last row enlarge the tested interval to
$$
 [.6968020049151551,\ .7084375+2^{-44}].
$$
The new right portion costs below $.01$ on each level. The two lower witnesses inside $[.697,.703125]$ of R3089 are retained. Thus the three actual peaks on the enlarged interval still lie above $182.4$, between $2$ and $26.2$, and below $.01$ ppb respectively. This uses the same three full motions as the other rows and preserves all eighteen positions.
