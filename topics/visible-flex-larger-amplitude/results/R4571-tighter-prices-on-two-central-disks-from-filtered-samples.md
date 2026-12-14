# R4571. Tighter prices on the two central disks from the existing filtered samples

The R3719 disks of pieces 36 and 37 cost below $.0536$ and $.251$ ppb respectively. This holds also on the corresponding disks of R4195 and R4199, since the pressure fields vanish there. Keep all surfaces and the original labels unchanged.

### Interpolating the twice-filtered data

For the scalar unit-step filter $H=I-.31\Delta^2$ with centered second difference let
$$
 h(\theta)=a-b\cos\theta,\qquad a=1.62,\quad b=.62,\quad d=2.18.
$$
Every real trigonometric polynomial with frequencies in $[-d,d]$ satisfies
$$
 \sup_x |f(x)|\le\sqrt{1.31}\sup_{k\in\mathbb Z}|(Hf)(k)|.
$$
In fact let $s\in[0,1]$, $l=\pi-d$ and $c=\cos(2\pi s)$. Use $W_s(\theta)=e^{is\theta}z_s(\theta)$ on $[-d,2\pi-d]$, taking $z_s=1/h$ on $[-d,d]$ and extending it over the remaining interval by the straight complex segment from $z=1/h(d)$ to $e^{-2\pi is}z$. Then $W_s$ is continuous periodic, with square integrable weak derivative. Its Fourier coefficients $w_j$, with basis $e^{ij\theta}$, satisfy for $B=.285$
$$
 \left(\sum_j|w_j|\right)^2\le
 \frac{\pi B\sinh(2\pi B)}{\cosh(2\pi B)-c}
 \left(A+J/B^2+
 \frac{lz^2(2+c)}{3\pi}+\frac{z^2(1-c)}{2\pi l B^2}\right),
$$
where $A,J$ are the integrals on $[-d,d]$ of $h^{-2}, |(1/h)'|^2$ divided by $2\pi$. Indeed apply Cauchy-Schwarz with weights $1+((j-s)/B)^2$, then Parseval to $W_s,W_s'-isW_s$. The last two terms are the integrals on the linear part. The prefactor is the sum of the reciprocal weights, by periodizing $B^2/(B^2+x^2)$ with period one and summing its Fourier coefficients $\pi B e^{-2\pi B|k|}$ at $s$.

With $D=a^2-b^2=2.24$ use
$$
 A\le aD^{-3/2}-\frac{l}{\pi(a+b)^2}<.424,\qquad
 J\le\frac{ab^2}{2D^{5/2}}<.042 .
$$
The full-period formulas follow by differentiating the mean $D^{-1/2}$ of $1/h$ and using the zero integral of $(\sin\theta/h^3)'$ for $J$. The displayed coefficient bound is linear fractional in $c$. At $c=1,-1$ respectively, using $.96<l<.962,\ z<.51$, it is below
$$
 1.26(.424+.080+.042/.285^2),\qquad
 .641(.424+.027+.129/.285^2),
$$
both below $1.31$. Thus the series is absolutely convergent. For each frequency in the required band $h W_s=e^{is\theta}$, giving $f(k+s)=\sum_j w_j (Hf)(k+j)$. Apply this along both axes, with the same scalar coefficients on every matrix entry, to obtain the factor $1.31$ on the norm.

### Stored disk calculation

Use parts 0 and 2 of [49196144295](https://github.com/Rogerhu12/math-research-public/actions/runs/49196144295). On the 812 strips of either disk the degrees are at most $37,398$ in the radial cosine variable and material angle as in R3719, including the radial square on positive-radius strips. The largest steps are $\pi/56,\pi/576$, so both normalized frequencies are below $2.18$. The reflected arrays use even radial reflection and angular conjugation by $\operatorname{diag}(1,-1)$, preserving operator norms. The kernel computes both filters even at stride two. Entry 10 (zero-based) of PRICE_TOTAL bounds their combined norm by $.023556$ and $.122191$ respectively, after the radial multiplier used at the nodes, before undoing that multiplier. The raw arithmetic cost from entry 8 is below $.000635357$. With the displayed three-term coefficients, errors cost at most $2.24^2$ times this amount, below $.00320$. A further $.00001$ covers rounding the filters and the radial scalings. Indeed the residual matrices at the nodes before scaling have norm below one ppb by entry 9 and the raw allowance, the multipliers are at most one, and the short sums and products and final norm require fewer than 100 roundings on absolute masses below 20 ppb. This also covers representing the two decimal coefficients in binary64.

Keep R3719's frame defect below $.10$, restoration of the radial scale by at most $1.266$, and all other arithmetic and time factors. Thus the full price on disk 37 is below
$$
 1.083\left(\frac{1.266\cdot1.31(.122191+.00320+.00001)+.000002}{.90}+.0000201\right)+.0000201<.251.
$$

On disk 36 replace $.122191$ by $.023556$ to get below $.0536$.

SHA-256 of coupled-report-36.json and coupled-report-37.json

    2516991e59ff4cbc027dd84774ca78448a35ce4d17a7c6e48be287a91a86e5ea
    7ca30edb7515cf47ed50f36899539dedf1461e8cb147bc579671a0b1af89fd5d
