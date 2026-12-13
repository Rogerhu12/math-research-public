# R3096. More than .38255 ppb of full-time descent with the two original endpoint positions

On the original marked R2151 sphere let $F$ be the given movie, $P$ the 393-position correction with degree-six time body from R2300, and $E$ the whole-sphere whole-time relative Gram norm in ppb against $F_0^*e$. The following bounds hold for the **same** continuous spatially $C^2$ motion.
$$
 E(F)-E(Z)>.38255,\qquad E(Z)<2.86133.
$$
Both endpoint maps agree exactly with $F$, the reach exceeds $.330655>D_0/10$ throughout, and $\delta_{\rm mat}>.6636545$, $\delta_{\rm E}>.0653545$. This improves R2308's guaranteed descent and absolute bound simultaneously. R2304 still gives a smaller absolute upper bound with less guaranteed descent. The $.01$ ppb requirement remains open.

## The position

Use R2300's first scale option, the finite signed clearance scale $c$ with squared increments in $[-18,18]2^{-40}$, linearly interpolated in the original slab angle at the stored integer nodes of $\texttt{squared_scale_nodes}$. Subdivide each of the 392 physical time intervals equally into sixteen, keeping the same position $P$ throughout. Take the $\texttt{baseline}=0$, $\texttt{objective}=\texttt{relative}$, $\texttt{subintervals_per_393_interval}=16$ record in $\texttt{tighten_signed.substeps}$. At its 6,273 nodes use the stored pair divided respectively by $2^{30}$ and $2^{55}$ for $s,d$, interpolating these linearly in physical time. Take
$$
 Z=\sqrt{1+d}\big((1-s)\sqrt c\,F+sP\big).
$$
At both ends $c=1$ and $s=d=0$. Write $m=(1-s)\sqrt c+s$. After factoring out $m$, the effective step towards $P$ is $s/m$. The program limits $s$ on each entire parent interval by its certified polynomial step times $1-\epsilon$, where $\epsilon$ bounds the preliminary squared-scale deviation. Thus $s/m$ obeys the R2300 or R2308 local curvature, position and differential tests, using whichever certified step was larger. The two-sided support proof of R2300 gives reach at least $\min(.3308,1/3.02424)$ before restoring the factor $m\sqrt{1+d}\ge(1-\epsilon)(1-9\cdot10^{-9})$. The displacement claims use just the terminal map.

## Directional comparison

Let $M=E(F)$ and $B=2.6201420158089<M$ from the directed material witness used by the program. On every subinterval first intersect the outward-rounded physical time span with the original three slab grids of 3,840 angular cells each. Take every cell meeting that span. Bound the signed contraction and expansion of $\sqrt c F$ by $a_-,a_+$ using R2300's two passes. In the absolute pass clip the original signs at $4.33733415$. In the relative pass clip at $B$ and charge $18\cdot2^{-40}(4.33733415-B)$, since an additional global $M-B$ is being allowed. In particular every clipped sign of the first input can be restored by adding $M-B$. For the signed clearance bound itself the same restoration follows from the original decrease outside the remaining cells.

Use $p_-,p_+$ for the signed bounds on $P$ over its entire parent interval. Let $J$ bound $10^9\|d(P-\sqrt c F)\|_{g_*}^2$, adding the correction differential, body interpolation remainder and preliminary similarity change **before squaring**. As in R2300 the signed prices before the final product correction are
$$
 (1-s)a_-+s p_-+s(1-s)J-10^9d,\qquad
 (1-s)a_++s p_++10^9d.
$$
The variance term is paid only for contraction. Each polynomial is tested at both ends and every interior maximum, with exact rational arithmetic after the controls have been chosen. Add $\max|d|$ times the larger absolute input bound plus the variance allowance inside that product. Restoring the missing baseline costs at most $(1-s)(M-B)\le M-B$, since the product correction already used absolute prices.

The computed absolute bound is $2.8613289604075045$ and the relative pass gives $B$ minus the remaining price at least $.3825538428884404$. The displayed claims also allow $10^{-7}$ ppb for frame conversion in the variance term. Indeed even multiplying the entire differential there by $1+10^{-8}$ costs less than this, by R2308's $2.955\cdot10^{-6}$ correction and $8.588\cdot10^{-8}$ remainder bounds.

## Refined input prices and reproduction

All 64 R2300 reports remain in the calculation. On the shoulder parts 0 and 1 and the disk part 0 only, take also the smaller signed bound where supplied by [run 49040615146](https://github.com/Rogerhu12/math-research-public/actions/runs/49040615146), artifacts 16646164647, 16647450307 and 16647831930 respectively. Those three jobs cover their own strips and require no conclusion on the other jobs of that run. For clarity, the additional bound tests
$$
 V=\pm W(g_P-g_*)W-\tau(Wg_*W-I),\qquad \tau=1.5230\cdot10^{-9}.
$$
The polar congruence, coframe truncation and dyadic $W$ are as in R2300. The programs use degrees $(12,d_r,144)$ in the time angle, radial angle and doubled longitude, with $(32,\max(42,\lceil2.45d_r\rceil),384)$ subdivisions. For each unit test direction, linear interpolation costs the sum of the three pure second derivative bounds times the corresponding step squared divided by eight. Discrete cosine differentiation (sine for the odd angular entry) gives derivative samples. The three secant factors of R2300 extend them to the closed parameter product. On subdivided tiles at factors $2,4,8$ the interpolation charge divides by the squared factor. For each shift stencil the maximum complex response defect over frequencies through degree $d$, multiplied by $\sqrt{2d+1}$, bounds its scalar error in units of the uniform norm by Parseval and Cauchy–Schwarz. Telescope the three stencil errors using the preceding absolute row sums. Longitude reflection conjugates the matrix by a diagonal sign, preserving the norm. Finally, for $\|Wg_*W-I\|\le k$ divide the signed excess over $\tau$ by $1-k$ if positive and $1+k$ otherwise. This yields a signed bound against the actual initial metric.

[Full subclock program](https://github.com/Rogerhu12/math-research-public/blob/09703ab48dd527963919b6471bf5f4ec9d5e018a/.github/workflows/larger-6b811939-subdivide-the-geometry-safe-393-blend-clock-with-directed-root-prices.yml), [run 49048311562, job 150870999804](https://github.com/Rogerhu12/math-research-public/actions/runs/49048311562/job/150870999804). The file `whole-time-genuine-393-position-descent.json` has SHA-256 `48920406e8722eab6c84409769a2c59cb3109fdda9d41b5349ffa75c3be45dea`.

[Additional signed tests](https://github.com/Rogerhu12/math-research-public/commit/472463a67b3a32768477f0f6ac72488e13002a61) used the three archives in the order above with ZIP SHA-256 values

```
b51f9fdd878980fc26a76ae771fa5c04427e33e7fe80691b5123b4da37344946
ce6363f1a55cdebd5aa6037f78f5bf9286aa924b07179f77c80773093f788d76
8ac0e774a5e959cb8c6b5f0b05f0e0ec35ce665e4d5598d3f1a61d8e4a02346c
```
