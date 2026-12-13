# R3363. Fifteen common intervals with no local similarities

The R3359 conclusions on the B input hold with **no similarities anywhere in the insertions**. On the last level, before and after insertion the whole union of the fifteen supports costs below $.56156$ ppb. The last pair of levels agree throughout the inner part of the $5/8$ insertion. All fifteen live neighborhoods of agreement, thirteen accuracy neighborhoods and both endpoint comparisons from R3306 are kept. Now the drop at each constant positive step $s\le1$ of this last pair exceeds $s(1.697729+.057s)$ ppb.

## The extra position before the prescribed one

Keep R3306 on all ordinary supports. Write $Y_0=Y_R,Y_1=Y_*$ and $P$ for R2151. On the remaining support use $e=5/8$ and first take the **second** position $L$ in R3359, then the prescribed $Z$ of R3246. Let $m(t)$ be the maximum of the R3306 position and jet differences from $e$ for $P,Y_0,Y_1$. Set
$$
 h=\max(2\cdot10^4|t-e|,2\cdot10^{16}m(t)),\qquad
 a=\min(1,(2-h)_+),\qquad b=\min(1,(2-2h)_+).
$$
For $i=0,1$ replace $Y_i(t)$ by the Cartesian map
$$
 (1-a)Y_i(t)+a\,[P(t)-P(e)+(1-b)L+bZ].
$$
Whenever $b>0$ one has $a=1$. On $h\le1/2$ the motion is exactly $Z+P(t)-P(e)$. On this support the two resulting parents differ by $(1-a)(Y_1(t)-Y_0(t))$.

## Two signed estimates

For $D_R=Z-Y_R(e)$ use the R3246 comparison with the actual initial Gram, retaining every shoulder cell whose successful integer multiplier was at least $10^9$. The remaining 73 of the 1234 cells are retested by R3090. Begin with multiplier $10^9$. On a failure bisect above $3\cdot10^8$ down to bracket width at most $500000$, using the successful lower integer thereafter. In the first cell this gives $933691406$, which passes on every other retested cell. Thus
$$
 10^9\|dD_R\|_{g_B}^2<1.072
$$
on the shoulder. The disk has $.007$ by R3246. By the second differential-change column of R3359,
$$
 10^9\|d(Z-L)\|_{g_B}^2
 <\left(\sqrt{1.072}+\sqrt{10^9}\frac{1.928\cdot10^{-6}}{.22477}\right)^2<1.712
$$
on the shoulder. The disk uses $.007,3.809,.85$ in place of $1.072,1.928,.22477$.

On $h\le 1$ the live costs at $L,Z$ are below $.231,.008$ respectively by R3359 and R3246, including the $.000002$ ppb allowance. Their difference is constant in time, so the price of the unscaled chord is at most
$$
 .231(1-b)+.008b+1.712 b(1-b)
 \le .008+\frac{(1.712+.231-.008)^2}{4\cdot1.712}<.556 .
$$

On $1\le h\le2$ the $Y_1$ and live $L$ costs are below $.373,.231$. The R3359 FIXED_TOTAL lines bound the ordinary differential difference of the first two frozen positions on the two charts by $1.410,3.100$ millionths respectively. This uses exactly the coefficient estimate there, subtracting the two correction arrays before taking absolute values. After adding $2\cdot10^{-16}$ and dividing by the initial stretches $.22477,.85$, the variance coefficient is below $.040$ ppb. This whole transition therefore costs below $.373$. For $Y_0$ the corresponding variance coefficient is below $.101$ by the second change column of R3359. Hence the transition cannot exceed $M(Y_R)$, and the R3107 witness is untouched. Now R3306 applies off this support, $M(Y_*)$ stays unchanged and the squared differential of the step still costs below $.057$ ppb. This proves the asserted drop by R3275 and the signed Gram identity.

## Thickness of the two transitions

**Curvature and reach.** For the second position in R3359 apply the R3179 two-jet test to its full degree-128 increment on piece 13. Denote the resulting trajectory by $Y_2$. We need no price bound at other times here. Use the same 129-point cosine transform with 640-bit inputs and at most 79 additional columns whose cosine coefficient masses are below 15 each. The error bound for the new contraction per component becomes
$$
 79\cdot15(3\cdot79+10)2^{-53}+10^{-22}<3.3\cdot10^{-11}.
$$
The length of each positive mass sum is below 700,000. With angle length 146 and time length 129, the three grid contractions have error below $8\cdot10^{-12},6\cdot10^{-11}$ in the tangent and Hessian respectively, leaving the same $6\cdot10^{-6}$ reserve sufficient. The rational hull comparison uses the original fifteen vectors, since the new term is common to both positions compared.

For the R2778 checks of both signs of curvature on every whole cell, here are lower bounds on polynomial stretch and final margin and upper bounds on the three added-field norms computed as in R3179. Use the scaled disk entries with the same factors $17/16,(17/16)^2$ when undoing the scaling for tangent and Hessian.

Chart | Cells | Stretch | Margin | Position | Tangent | Hessian
---|---:|---:|---:|---:|---:|---:
Shoulder | 1056 | .21231 | .00012787 | $6.892\cdot10^{-7}$ | $2.246\cdot10^{-6}$ | .001147
Disk | 692 | .81764 | .30022 | $4.090\cdot10^{-7}$ | $1.139\cdot10^{-6}$ | .003852

The rational tangent perturbation is below $.000025$ on both charts.

On the outer transition freeze the two original parents at $e$, mix them first and then interpolate with $L$. In each of the two stages take $p=3.54\cdot10^{-6}$ by the table and R3275, $q=.009$, $H=400$, $\sigma=.199$ in R3179. The loss in either signed curvature test is below $10^{-7}$ per stage. The regular live allowance adds less than $3\cdot10^{-8}$ by R3246.

On the inner transition $Z-L$ has first and second jet bounds $.000108,.0094$ by the table and R3246, including the disk rescaling. Its intrinsic differential norm is below $\sqrt{1.712\cdot10^{-9}}$ by the signed estimate. Along the frozen segment we can thus use $r=.000042$ as in R3246 since the relative stretch at $L$ is above $.99999$. With $H=401$ the signed loss including the live allowance is below
$$
 \frac{2(3.02378)(.000108)^2+2r(.0094)+3(401)r^2}{8}
 +3\cdot10^{-8}<.000001 .
$$
The R3179 tube comparison with R2151 holds on both transitions by convexity of the position and differential bounds and the R3246 live allowance. The ordinary stretch stays above $.198$, so adding $.00010$ to the curvature constant suffices. Thus arbitrary continuous convex mixing preserves the full geometry of R3306.

[Differential test](https://github.com/Rogerhu12/math-research-public/actions/runs/49098568608), [source](https://github.com/Rogerhu12/math-research-public/commit/b5268471e73395fae3598100177d2b82a47bc608), [geometry](https://github.com/Rogerhu12/math-research-public/actions/runs/49082804151), [source](https://github.com/Rogerhu12/math-research-public/commit/7a82176599b916724f347e0669e4738df3bc6789). SHA-256 of the new shoulder differential report and of the two geometry reports in chart order

    52ad58a54965d8dad4cfac317f89d71354f5b6ae9878accc9527497106402e16
    9f74dafe6d68a0da8984229e196e0bab3b8913fe5a2e63a00dd9a682c15b1b9f
    ecadae34e75123a75ce62cdf7ed7f2feb2df1ccfa73c975399221940684be398
