# R3979. Finer waist cells on the original reference

Replace only the fields of R3783 on the direct R3719 arc. Keep all the same prescribed labels, initial metric, time domain, mesh maps and endpoint displacements. With prices in ppb the new true whole-motion maximum satisfies
$$
 .41411<M<.415905<.41687.
$$

Use the simultaneous finite realization choices of R4083, adding the witness below to the new member's list before choosing. This gives an eighteenth strict decrease. Use binary64 $.985$ times the V[1] row of [16713088502](https://github.com/Rogerhu12/math-research-public/actions/runs/49199281756/artifacts/16713088502). The 193 radial cells now use the stored full knot sequence knots_r, dropping the first and last three knots to get the material partition. Keep the same ghost and zero controls. The three negative knots are exact reflections, so the cubic field has the same parity across zero. The last nonzero translate ends at the last material knot. Its continuation by zero is $C^2$.

**Control extraction.** On each cell $[l,r]$ put $u=(x-l)/(r-l)$. Apply three de Boor basis recursions in Arb with this affine argument and the stored knots. For each active basis polynomial $p$ use Bernstein row
$$
 p(0),\quad p(0)+p'(0)/3,\quad p(1)-p'(1)/3,\quad p(1).
$$
The rows over active basis functions are nonnegative with sum one at every control by knot insertion, also checked to $10^{-70}$ at the coefficient level. Apply R3783 with this extraction and each cell's actual width. For inverse widths below 264, maximum absolute coefficient sum below .139 per original control, $10^5$ unit roundoffs and derivative multiplier at most $\max(320^2,6\cdot264\cdot320,24\cdot264^2)$, the $.0003$ charge on each sampled jet covers also the conversion and length-four contraction. [Hulls](https://github.com/Rogerhu12/math-research-public/actions/runs/49217945092), counts $1280,162$, give $|V|<.0065$, $|DV|<.25$ and intrinsic height bounds $.062,21.08,44636$.

**Realization.** The direct 36 of R3719 has reach above $.33071$ since R3179 gives $\min(.3308,1/3.02378)$ there. Use this only where the cutoffs of R3783 permit activities. Use R3518's extension on $h/2$ and then multiply the extension by two. This permits $80000$ for the intrinsic Hessian, with gradient below $100$. The rescaled ambient height error is at most $4\cdot10^{-7}$, the Hessian bound is $92000$, and the rescaled gradient at the old surface is below $103$ by R3518's chord projection and $2\sqrt{8\cdot46000\cdot2\cdot10^{-7}}<1$. The R3474 selection and smoothing therefore fit the same $4.01,291$ allowances, and
$$
 (1-291\cdot10^{-9})/((.33071-4.01\cdot10^{-9})^{-1}+.000092)>.330694 .
$$
The additional height price $6.2\cdot4\cdot10^{-7}$ still fits with the $.000094,.000001$ graph and transverse costs. Use R3522's material inverse with its $.000001$ allowance and R3783's total realization budget of $.00012$.

**All clocks.** [Gram](https://github.com/Rogerhu12/math-research-public/actions/runs/49222164192), use R3783 on the new 1427 strips. At each local radial sample evaluate the same four polynomials and their radial derivatives in Arb before conversion. The absolute derivative sum is at most $6\cdot264$ by the Bernstein form. Keep the R3783 degrees, using R3138 with ten nodes, $c=3/8$ and counts $200,1344,288$. The factor remains below $.00355$. The frame and squared inverse-area factors remain below $1.36,1.5$ by R2558 with $(43,933),(92,796)$. For the triple product use every third clock. Its interpolation norm is at most $5\sec(\pi/6)<5.78$, covered along with the same restoration charges as in R3530 since the height cap here is below $.10$.

In $\delta$ replace $3.31$ by $3.84$ and $.0000031$ by $.0000045$, allowing the larger error amplification of the three filters. Indeed for $s\in[0,1]$ the sum of the magnitudes of the two negative Lagrange weights at $-k,1+k$ ($k=1,3$) is proportional to
$$
 s(1-s)\prod_{1\le l\le4,\ l\ne k}(l(l+1)+s(1-s)).
$$
Thus the absolute row sum is largest at $s=1/2$, where the five coefficients and their reflections have numerators $39690,-8820,2268,-405,35$ over $65536$. Their absolute sum cubed is below $3.84$. As in R3498 this uses the original cardinal weights for sample errors and the convex representation for exact filtered values. Filter evaluation of raw matrices has only dyadic coefficients, with sup norm factors $2.5$ rather than $2.24$ at each step; $(2.5/2.24)^3<1.45$. Initial, native, absolute correction and combined masses through order two are bounded by $(2.370,2.986,4.127),(2.356,2.821,4.091),(.00243,.165,.082),(2.368,2.983,4.127)$. The six upper prices after the signed division, omitting strip 721 in group 1, are below $.404381,.410,.405392,.409992,.412904,.410783$ respectively.

For strip 721 repeat with $260,2304,480$ intervals using part 0 of R4083 and its smaller normal-product allowances. Keep $c=3/8$ and R3138. The factor is now below $.000070$, checked from
$$
 \prod_{s\in\{69\pi/260,933\pi/4608,114\pi/480\}}
 (1+63s^{10}/262144)-1.
$$
The triple uses every fifth clock. Hence in R3783's formulas use
$$
 \delta=3.84(d_0+.000026+.000035)+.0000045,\qquad
 B_*=m+\delta+.000070(p+\delta)/.999930+.000070+2.7(d+.0000002).
$$
Retain the same final signed division and bounds on $d,\kappa$. The printed bound uses $.000068$ for the combined return. Add $.000002/(1-\kappa)$, pricing the strip below $.415785$ in the linear test. The generalized raw norm on strip 721 at time, radial, angular indices $287,88,825$ exceeds $.41453555$. R4083's subtraction with $k_0<.00654295,\ d_0<.000159657,\ d<.000001363$ gives above $.414236$ before realization with the extra $.000002/(1-\kappa)$ deducted. Include the witness clock with full weight as there and pay $.00012$ in either direction.

SHA-256 of the fit state, extraction report, six signed reports in order and R4083's first report

    759a325c497012bdb3013d288ba00906562c8484121fc3617cca74cbda446a09
    9f3ec16601deb65d0318a3d1b630c1486e1fdad660419553d865f561f265bf59

    e87787d20e8dd553acdd837a9574e5849ed6606e8f0ce90e19a81ff6bcd9a97b
    e2fb6867a038c090fe18adc786cce32df2f7c94079409a31ce769e96028ba005
    77f47323a105be5e3c17654b3cc19dc72d406877d111473ae531336a05831950
    4b1acc90ceec7201b03374ba3a316e360a76ef30ba3f264e257026fea3779cda
    1e386f011a8a6f199bda704c1fc75b10a3d36047192d89fc1053479984f9f32f
    c581d4cebdacab44e4a6ea5cf8d0611592ddad5ab6bcdba88303b2e1d0dcb039
    cd5b48cd3d21fd2ec17464ed718c70c69aa434d568711475cd8047260e9fc099
