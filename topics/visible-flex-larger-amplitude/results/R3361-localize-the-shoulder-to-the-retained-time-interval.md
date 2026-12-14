# R3361. Localize the shoulder estimate to the interval still in use

On the R3309 motion with R3325 the part outside the left chord costs below $1.19$ ppb. Thus R3329, then R3333, decrease the true maximum against R2698 over all material directions and all times by more than $.004424,.02251198$ ppb respectively. The fractions of the drops proved along the interpolations there hold globally. Indeed the exterior is unchanged and bounded by the respective final ceilings. This also holds after the R3321 and R3337 replacements.

[Direct recombination](https://github.com/Rogerhu12/math-research-public/actions/runs/49207350709). Use R3317 including the ten added columns on the whole original shoulder of piece 13, before cutting out either end. Keep R3179's rational clock and outer polynomial, $n=160,N=640$. R3179's phase factor is below $1.083$. There are only 44 columns, absolute clock sum below $8.933$, row masses below $.000693$, combined spectral mass below $.007624$, native and frame bounds $1.790,4.667$. Each added column uses a single shape, taking exact differences before export. Thus R3179 applies with room to use $.025$ ppb instead of $.023$ in R3317's formula. The maximum over 1125 cells is below $1.519884$ ppb. Report SHA-256

    6dff52222b529d135dbcebe9229ec37407ac1683094cb83225f2982e0b7a9259

**Moving window.** Let $u=(t-.622)/(2/3-.622)=(1-\cos\theta)/2$, taking both endpoints in binary64. For any material unit direction write $H(\theta)$ for R3179's surrogate signed error in ppb over $D^2$ in the time calculation. Thus $|H|<1.520$ globally. On the surviving interval $[.6296172111947489,.6597413423315386]$ the angle $\theta_0$ is in $(.83,2.36)$. Multiply $H$ by
$$
 K(\theta)=\left|\frac1{13}\sum_{j=0}^{12} e^{ij(\theta-\theta_0)}\right|^2.
$$
This preserves the value at $\theta_0$. On the full circle $K\le1$ and at circular distance at least $.25$ from $\theta_0$, $K\le (13\sin(.125))^{-2}<.39$. The numerator degree is now at most 172. The crossing proof of R2558 uses only trigonometric degree, so it applies also to this translated numerator, taking the full circle and reflecting the original nodes across zero.

For clarity the crossing argument at $n=172$ with $\deg q=16$ does not require an even numerator. If $\widehat D^2=|q|^4$, compare a real rational function of numerator degree at most $n$ with $\cos(n\theta-4\arg q-\beta)$ after normalizing its supremum strictly below one. Their difference has alternating signs at the $2n$ cyclic extrema of the cosine. A crossing with derivative larger in magnitude than the phase derivative times $\sqrt{1-u^2}$ would force three crossings in one such interval and at least one in every other interval. Multiplication by $\widehat D^2$ leaves a real trigonometric polynomial of degree at most $n$, since $\widehat D^2e^{i(n\theta-4\arg q)}=e^{in\theta}\overline q^4$. This contradicts its zero count. Integrating the resulting arccosine derivative bound to a nearest phase node gives the stated secant bound. Apply this with $n=172$ to the windowed numerator.

By R2558 the original phase derivative is at least $160-32=128$. Indeed R2686 uses the square of a degree-16 denominator. The new phase adds $12\theta$, increasing every phase gap by a factor at most $175/160$. The secant of $(\pi/8+10^{-6})175/160$ with R2686's factorization allowance is below $1.101$.

[Retained calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/49215956633). Keep cells below $1.040$ in the first run. On the other 290 cells repeat just the spatial estimation at the original nodes $j=120,\ldots,532$ selected by $\theta_j\in[.58,2.61]$. The retained array has 414 rows including the separate reference. Its clock entries 121 through 533 in the original array correspond to the stated zero-based node range. This leaves $[0,.58)$ and $(2.61,\pi]$ on the positive half-circle. The reflected nodes have circular distance at least $\min(.83,\pi-2.36)>.25$. If $m$ is the resulting uniform bound before both time charges, the full bound on that cell within the surviving interval is
$$
 1.101\max\{.39(1.520),m+.000201\}+.000201
$$
since all omitted and reflected nodes are distant. The largest bound is below $1.177757$ ppb. Report SHA-256

    a24f69c92f4acbdb870e3e8a879f516ac94e45b65350ba07e027ea765a5aa1a2

On the disk of 13 use R3305 with R3179 giving $1.00004(.34)+.073+.022<.44$. Use R3293 or R3337 on the right connection and R3325 on all other pieces. The accurate portions are covered by R3293, R3297 and R3301 or their extensions.

**Endpoint comparison.** On R3333 at shoulder cell 484, radial argument $.6015625$ in local coordinates, longitude $.16950487706136336$ (both binary64), direction $(897995,1000000)$ and $v=.476$ exactly, the positive R3313 check exceeds $1.40000467529$. [Run 49213471726](https://github.com/Rogerhu12/math-research-public/actions/runs/49213471726) evaluates the squared scaled axial derivatives with the R3333 factors in 640-bit ball arithmetic. Its subsequent independent-slope fit did not improve the upper bound and is discarded. Thus the true global price on R3333 lies in
$$
 (1.40000467529,1.40091301)\quad\text{ppb}.
$$
Report SHA-256

    8a3966d2b0391ace48fbb9104c58578fc4ff724765fd44c1b3b506d2c5c5fd76
