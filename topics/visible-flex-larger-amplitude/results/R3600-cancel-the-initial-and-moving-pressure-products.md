# R3600. Cancel the initial and moving pressure terms

On arcs 33 and 61 of R3608 the full errors are below $1.555$ and $2.030$ ppb respectively. Add R3454's $.508,.493$ to the respective B-unit numerator transfer bounds $1.046,1.536$ below and divide by $1-2.2\cdot10^{-9}$ by R3580.

Use [33](https://github.com/Rogerhu12/math-research-public/actions/runs/49215108268/job/151403620373) and [61](https://github.com/Rogerhu12/math-research-public/actions/runs/49217945041/job/151412662220). Take the 892 common radial strips in the pressure support and 72 angular intervals, each normalized to $[-1,1]$. For R3442's initial and moving differentials $B,Y$ retain radial powers through 6, Chebyshev modes in $z=1-2u$ through 8 ($u$ fractional time) and angular Taylor factors about interval center through degree 10. Charge absolute mass of omitted radial and time coefficients plus retained mass weighted by $(.01095m)^{11}/11!$ at frequency $m$. These tails are below $1.66\cdot10^{-12},1.385\cdot10^{-8}$ respectively beyond the old conversion errors. Retained mass before angular expansion is below 100 with $m\le165$.

For R3516 pressure differentials $D_0,D$ in nanounits test
$$
 G=B^t B,\qquad V=Y^tD+D^tY-B^tD_0-D_0^tB .
$$
Use $13\times17$ spatial Lobatto samples and expand $V$ exactly through time mode 9 by $2zT_i=T_{i+1}+T_{|i-1|}$ since $D$ is affine. Spatial degrees of $V,G$ are at most $(12,16),(12,20)$. For $G$ the absolute angular product series is dominated by $\exp(3.62x)$ per pair of factors. R3540's Laurent argument from degree 17 bounds angular alias by
$$
 10^4\frac{4(1.81)^{17}\exp(1.81^2/18)}{17!(1-1.81/18)}<10^{-5}.
$$

Let $s$ be minimum sampled eigenvalue of $G$ and $v$ maximum sampled sum over time modes of generalized spectral radii of $V_i$ against $G$. Take R3580's interpolation loss $h_G$ at degrees $12,16$ and $h_V$ summed over $V_i$. On every box $s-h_G>.02$ and
$$
 C=\frac{vs+h_V+.006+2200\,\mathrm{tail}}{s-h_G-10^{-7}}<1.046,1.536
$$
respectively. At samples $CG\pm V$ have margin $(C-v)s$ up to rounding. Interpolation costs at most $Ch_G+h_V$ for every time by $|T_i|\le1$. Outside the support the change vanishes.

Use R3442 and R3580 conversions. Apart from tails allow $10^{-8}$ per tangent matrix uniformly in time. Angular centers use 640-bit Arb trigonometry, the frequency times displacement is below 1.81, total expanded mass below 620. Even 5000 roundings at $2^{-52}$ on this mass cost below $10^{-9}$, with power and phase errors below $10^{-12}$ per factor. R3516 position allowances below $2\cdot10^{-10}$ give $1.7\cdot10^{-6}$ differential error by R3580. Thus with tangent and increment norms below $1.57,1050$ by R2159, R2694, R3532 and R3608, sampled $V,G$ reconstructed at any time cost below $.00006,4\cdot10^{-8}$ including 200 product roundings on mass $4\cdot620\cdot1050$. R3580 interpolation amplifies by less than 30. Tangent tails cost $2200\,\mathrm{tail}$ for $V$ and below $10^{-7}$ for $G$.

For exact sample radius $m$ numerator entries are below $3m$ for $m>0$. R3576's trace-half and determinant ratios cost below $10^{-10}m,10^{-10}m^2$ by 20 roundings on masses $36m,18m^2$, denominator above $.0015$ with error below $2\cdot10^{-14}$. Hence square-root loss below $.00003m$ (zero at zero), costing $.0002$ in the sign test. Arb cosine tables with row sums at most two and 300 roundings on sampled entries below 10 by $v<C$ cost below $10^{-10}$ per coefficient. Allow $.00001$ for Hessian sums and scalar arithmetic. Together with $.000016$ for alias and $10^{-9}1050^2$ for the quadratic difference on unit directions the losses fit $.006$.

SHA-256

    c1c47904cbef77a5ef3cd0fa22de2c7b6fc76010dcb64c3f242f280b4a588f07
    3ccaa17336976868b8ea04cb9f0e6ffe3c869ff78d67be563b758cf2864d00cb
