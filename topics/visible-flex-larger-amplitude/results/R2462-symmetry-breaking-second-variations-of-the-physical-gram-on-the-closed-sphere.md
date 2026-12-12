# R2462. Symmetry breaking second variations of the physical Gram on the closed sphere

Fix the fine R2386 section-1 movie at the six stated times. Take an additional position $v$ transforming under any one of the seven nontrivial characters of the coordinate reflection group, relative to the natural vector action. Label it by the bit mask $1,2,4$ for the x,y,z mirrors. Use the same fifth-degree radial elements on both charts, eliminating three entries at the rim by the full two-jet relation. Reverse the waist parity when bit 4 is set and change the angular parity and sine/cosine choice by the other two bits. Keep the regular disk Taylor jets through order two. Fix one waist value in each sector carrying a rigid motion.

Let $r$ be the whitened Gram error, $Jv$ its first variation, $Q(v)$ the whitened square of the gradient. Use the sum of squared Frobenius norms on a sampled octant and its seven reflected copies with equal weights, divided by eight. In the pulled-back material frame half the copies have opposite linear term and all have the same constant and quadratic terms. Thus **exactly**, at any real step $s$,
$$
 E(s)-E(0)=s^2(\|Jv\|^2+2\langle r,Q(v)\rangle)+s^4\|Q(v)\|^2.
$$
Negative quadratic cost requires the ratio $2\langle r,Q(v)\rangle/\|Jv\|^2$ to be less than $-1$. A direction with zero denominator is tested by the numerator directly.

Search by 40 steps of orthogonalized Krylov iteration in the Cholesky coordinates of the normal matrix (diagonal penalty $2\cdot10^{-14}$ times its diagonal floored at $10^{-6}$). Reproject the gauge. Re-evaluate both extreme Ritz directions by position gradients with **no** penalty in the reported ratio. Each of A,B,C gives the lowest ratio found over seven characters and its mask. The final column is the largest C ratio. A and B use 4 probes per radial cell at shift .394, C uses 5 at .5. The three spaces have counts $(115,78,37),(169,117,56),(214,153,66)$.

|time|A|mask|B|mask|C|mask|C upper|
|---:|---:|---:|---:|---:|---:|---:|---:|
|0.703125|-0.00004030|4|-0.00035750|2|-0.00063367|2|0.07871013|
|0.776|-0.01575853|7|-0.10677447|6|-0.12127707|6|0.01169792|
|0.856|-0.00035948|7|-0.00127419|6|-0.00344902|1|0.02859618|
|0.916|-0.00182370|3|-0.00954561|6|-0.02961522|6|0.00373988|
|1|-0.00004845|4|-0.00014200|4|-0.00030589|4|0.13147426|
|0.015225383132953851|-0.00005350|4|-0.00066741|3|-0.00165250|3|0.00023500|

The most favorable direction found at .776 offsets about 12.13 percent of the positive linearized cost. The quartic along every reported ray has its minimum at zero. This does not certify the extremal eigenvalues, a lower bound on the uniform metric error, or stability after reoptimizing the symmetric part.

Use the [program and inputs](https://github.com/Rogerhu12/math-research-public/blob/d01ff99d32eb1260b1adf4ae4f9516009004fb76/.github/workflows/larger-6b811939-free-coupled-shoulder.yml) and [run 48935080134](https://github.com/Rogerhu12/math-research-public/actions/runs/48935080134) with SECTION 0 through 5 in time order as displayed. The three starting archives are R2386 sections 6,7,8. SHA-256 of coupled-report.json in order

~~~text
3b8e02cf519b8c021ca41d46e4be50f2f72ad6e853bfe380452f2a3eb8ba222d
3a48bace8ac400c0d80a6130dea4db52b770d58970bac49ed716e651de7b32be
9cae1051bf4540dde432460a20c716664b0555be70f1f64aaf58d2e225a6b82c
3a34f35a6447a3ab26004e45b952d536987844db993a99d7fbb51ed437e39f8d
f89d684005a79d14034ff813fc363237bb839dc9a0d7e340026cd3ef5dca9250
55cb7b5c986249c1bbf4284cdb6f9ac6c38b2e93a4bc76d3c9d814bbb33edaa4
~~~
