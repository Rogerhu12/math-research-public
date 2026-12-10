# R1613. Four real waist chords, free angular fields and two remaining metric errors

[Result](../results/R1613-turning-the-waist-while-preserving-the-tube-and-the-angular-metric.md). These independent finite fits target both missing functions, not the averaged certificate. They test fixed $g$ from the actual R1600 surface. Their internal $x$ coordinate runs from the waist toward the full pole. There is no truncation to an annulus with a model endpoint condition. The tests are floating point on grids, with a check out to $x=7.45$; they do not certify continuous paths or exact isometries of open pieces.

Reproduce the sources with [restore_original_modules.py](../scripts/r1613/restore_original_modules.py) OUTPUT in a fresh directory from [basis.py](../scripts/r1613/basis.py) and [variants.json](../scripts/r1613/variants.json). Integer pairs are half-open zero-based slices of those source lines. Each entry point has its own selector, values 0,1,2, and no external arrays. Use Python 3.12, numpy 2.2.6, scipy 1.15.3, OPENBLAS_NUM_THREADS=2, OMP_NUM_THREADS=4.

## Position, constraints and audit

In units of $r$, write $A=\sqrt{g_{qq}}/r,\ H=g_{xq}/(r^2A),\ D^2=g_{xx}/r^2-H^2$. Take the physical derivative
$$
 Y_q/r=(i\exp(i(q+\theta))\sqrt{A^2-v^2},v)=A T .
$$
The horizontal part is complex notation for two real components. Both fields are $\pi$ periodic. The vertical one has no constant term. Thus the primitive closes and is determined up to translation. Use the mean-zero angular primitive plus a vertical center. Physically, before the center velocity, $W=Y_x/r$ is obtained by integrating $\partial_x(rAT)/r$ around the ring, with odd frequencies horizontally and even vertically. Determine the center velocity in these units by requiring
$$
 \langle A[|W|^2-(W\cdot T)^2-D^2]\rangle=0
$$
for the updated $W$. Use the higher real root; a nonpositive discriminant or lost horizontal speed rejects a trial. The optimized columns are
$$
 m=(W\cdot T-H)/D,\quad k=(|W|^2-(W\cdot T)^2)/D^2.
$$
The prescribed orthonormal-frame discrepancy has diagonal $k+m^2,0$ and cross term $m$. Each row below gives the peak spectral norm at all three successive orders, then the most refined peak $|m|,|k|$, an exploratory curvature maximum for $x<5.5$ and the worst Gram latitude. The dense angular sample is shifted and the radial mesh is distinct. Curvature uses a finite-difference meridian derivative. These are the physical position columns to quadrature precision. The circulating shear in the turned trial is left to the pointwise fit; the proof's separate rotation correction is not imposed here.

## Free waist, tilt.py, FREE_RING

Use $\theta=\arctan(1.5\alpha h\sin 2q)$ and $v=-2\alpha b\sin(2q)/r$ plus independent sine series in both fields. Unlike a restriction to $2\bmod 4$, this permits vertical modes divisible by four. The corrections have radial basis $T_l(2\tanh^2(\eta x)-1)$ with $\eta=.51,.39,.46$ in the three words. Their factors are $r^2$ for heading and $\tanh^3(.83x)$ times $r$ for vertical frequency two or $r^2$ otherwise. Both waist planar shape and pole Hessian can change. Only at $\alpha=0$ are multiples of four imposed. Orders $(n,J)$ count radial modes per field and maximum half-frequency. Here and for the pinned trial the three words use respectively (8,4),(13,7),(19,10); (9,5),(15,8),(21,11); (10,6),(16,9),(22,12). They follow the parameter down, up and with independent starts as specified in the source.

|word|parameter|Gram, three orders|shear|transverse|curvature|x|marks minus targets|
|---:|---:|---|---:|---:|---:|---:|---|
|0|0.332|1.280e-15/1.780e-15/1.850e-15|8.875e-16|1.772e-15|2.904|6.631|free|
|0|0.331|0.000006903/2.517e-7/8.675e-9|3.905e-9|8.673e-9|2.904|7.204|free|
|0|0.32|0.00008401/0.000003020/1.040e-7|4.685e-8|1.040e-7|2.904|7.204|free|
|0|0.28|0.0003824/0.00001308/4.500e-7|2.029e-7|4.499e-7|2.904|7.204|free|
|0|0.24|0.0007074/0.00002310/7.945e-7|3.588e-7|7.944e-7|2.904|7.204|free|
|0|0.16|0.001437/0.00004304/0.000001479|6.702e-7|0.000001479|2.904|7.204|free|
|0|0.08|0.002436/0.00006285/0.000002159|9.812e-7|0.000002159|2.904|7.204|free|
|0|0|0.005427/0.002686/0.001253|0.0005734|0.001253|3.077|1.228|free|
|1|0|0.004864/0.002216/0.002119|0.0005984|0.002119|3.119|0.2258|free|
|1|0.08|0.004837/0.002225/0.002122|0.0006068|0.002121|3.124|0.2258|free|
|1|0.16|0.005093/0.002234/0.002170|0.0006085|0.002169|3.124|0.2258|free|
|1|0.24|0.007254/0.002242/0.002195|0.0006158|0.002193|3.123|0.2258|free|
|1|0.28|0.008240/0.002246/0.002201|0.0006172|0.002199|3.124|0.2258|free|
|1|0.32|0.009140/0.002249/0.002208|0.0006153|0.002206|3.122|0.2258|free|
|1|0.331|0.009372/0.002250/0.002208|0.0006154|0.002206|3.122|0.2258|free|
|2|0.28|0.0001609/0.000005120/1.147e-7|6.374e-8|1.108e-7|2.902|0.1447|free|
|2|0.16|0.002693/0.001693/0.001021|0.0005898|0.001021|3.379|1.013|free|
|2|0|0.002685/0.001693/0.001021|0.0005897|0.001021|3.379|1.013|free|

Run 48586740879; words in increasing order.

ringfit.json (SHA-256):

- 0: 7a681f5c41459e1f5a9421decd225da55e3d6bcfd1da1acfaa79185cd2fdf801
- 1: a9571a7d1667c530b22d2ab8060c92ac74dcba33d01e6213a5c9a719d04b565c
- 2: d698361c3f3f7e7d603645710a1adc3ce7d83d2b82e1f3c9fdbabc88a966d864

ringfit.npz (SHA-256):

- 0: bf363ae1ba8f927111e4dea00cc293df6e0f515dad0d1f3fb610ef48954211c1
- 1: f4309e99647acfcac5cf40964e1bdee268f2b10e3ef4d7c4029e5fb710dde3d8
- 2: 1403122c255041ac4ded27cc083c7113b218d99d6f9df20fab79fd370d4b3cb3


Small errors for labels near $.332$ do not imply motion. In this free family the finite coordinates can approximate the unchanged starting state for any nonzero label by canceling the seed change. In particular the initial support and curvature readings persist almost unchanged on much of the descending path. At the hard terminal there is a residual around $10^{-3}$.

## Two pinned half chords, lockok.py, PIN_RING

Add 45 times the difference between the signed half-chord contrast and $2\alpha s_\alpha$. The half chords are the symmetry-axis coordinates of the true angular primitive at $q=0,\pi/2$, not its input coefficients. This is a penalty: the marks column gives its actual mismatch. The initial preflight locked.py, run 48587270700, stopped in all three derivative checks before any solve: it reused a symbol for the transverse derivative instead of differentiating the angular column in the mark row. The corrected run below uses the stored angular derivative. All three preflight sources are identical across selectors.

|word|parameter|Gram, three orders|shear|transverse|curvature|x|marks minus targets|
|---:|---:|---|---:|---:|---:|---:|---|
|0|0.332|1.280e-15/1.780e-15/1.850e-15|8.875e-16|1.772e-15|2.904|6.631|-3.331e-16|
|0|0.316|0.002744/0.002175/0.001925|0.0005285|0.001925|5.055|0.2456|0.000002844|
|0|0.276|0.009330/0.008988/0.009453|0.005402|0.009240|5.617|0.2456|0.000005489|
|0|0.23|0.01567/0.01304/0.01381|0.003972|0.01379|6.602|0.2456|0.00001207|
|0|0.18|0.01102/0.01369/0.01396|0.006370|0.01380|3.965|1.228|-2.037e-7|
|0|0.12|0.01148/0.01054/0.008726|0.003609|0.008674|4.254|1.474|-0.000005985|
|0|0.06|0.007841/0.006355/0.004927|0.002144|0.004912|4.846|0.8187|-0.000003153|
|1|0.025|0.004713/0.005098/0.003924|0.001002|0.003924|3.799|0.2258|-0.000001087|
|1|0.075|0.01110/0.01311/0.01242|0.002327|0.01239|4.480|0.2258|-0.000004228|
|1|0.125|0.01698/0.01812/0.01806|0.003895|0.01796|4.584|0.2258|-0.00001486|
|1|0.175|0.02156/0.03592/0.03244|0.01141|0.03195|7.085|0.2258|-0.000003673|
|1|0.225|0.02299/0.02743/0.03011|0.01097|0.02969|7.756|0.2258|0.000002157|
|1|0.275|0.01744/0.01804/0.01639|0.008803|0.01619|6.267|0.2258|-0.000002847|
|1|0.325|0.002021/0.001668/0.001376|0.0003898|0.001374|4.130|0.2258|5.387e-7|
|2|0.25|0.01133/0.01163/0.01091|0.003752|0.01090|6.649|0.2170|0.00001603|
|2|0.2|0.01352/0.01829/0.01378|0.004997|0.01378|4.924|0.2170|-0.00001121|
|2|0.15|0.01100/0.01083/0.009996|0.004415|0.009854|4.641|1.519|-0.000003089|
|2|0.1|0.009810/0.007861/0.007311|0.003915|0.006836|4.896|1.519|-0.000003836|
|2|0.05|0.005655/0.004486/0.004163|0.001696|0.004032|4.558|1.519|-0.000002341|

Run 48587614735; words in increasing order.

marked.json (SHA-256):

- 0: aa08bf8d9d611b1f43f8150ebf95cc7594a5f9533e9c47c13105cd4ff8269c98
- 1: d25a3188f79e2ddf141697dac94f79cef46cfbfe322b94b06f6ff30391eaf58a
- 2: 4ae197c6df71e310d2ba50f8ea0fc0ce7501532a67f7bb784babd153df45bdf7

marked.npz (SHA-256):

- 0: 255325d38186bf3460d3ff5796469a66f764bd79f9b96ba55ce0392e990b488a
- 1: 9b81a279bbacd770b743a42e2bc82b3f9712b3a94e2b5a91c7207c728551f631
- 2: c1e55caaa2ab68bfc2b1b9e6484ca5650fe273a0b64de26c2c3e71167db414c6


## Four opposing half chords, turn.py, TURN_RINGS

With the table parameter $p$, take $\theta_0=p\pi/2$, $\alpha=e\sqrt{\cos^2\theta_0+\rho^2\sin^2\theta_0}$, $\rho=1,.8,.58$ respectively. Shift the seed sine to $\sin(2q-\theta_0)$, retaining the original $g$. Include both sine and cosine corrections, plus a constant heading, in the interior states. At $p=1$ keep only sines for multiples of four and cosines for frequencies $2\bmod4$ for the diagonal mirror. A zero vertical column for frequency zero is inactive. The mark vector is given by the differences of the horizontal radii at $(0,\pi/2)$ and $(\pi/4,3\pi/4)$ from the angular primitive. Half-turn symmetry makes each radius half a real opposing chord. Target $2\alpha s_\alpha(\cos\theta_0,\sin\theta_0)$ with weight 25.
Orders are (7,4),(11,6),(15,8); (8,4),(12,6),(16,8); (8,5),(12,7),(16,9).

|word|parameter|Gram, three orders|shear|transverse|curvature|x|marks minus targets|
|---:|---:|---|---:|---:|---:|---:|---|
|0|0|1.154e-15/1.638e-15/1.691e-15|8.393e-16|1.681e-15|2.899|5.861|-1.110e-16, -2.220e-16|
|0|0.1|0.01699/0.01457/0.01370|0.006651|0.01283|6.151|1.589|0.00001593, -0.00007987|
|0|0.25|0.04531/0.03727/0.03670|0.01861|0.03633|8.040|1.589|0.00007351, -0.0001701|
|0|0.4|0.07284/0.05759/0.04682|0.01857|0.04682|8.864|0.2980|0.00007340, -0.0001336|
|0|0.55|0.09597/0.08307/0.05919|0.01758|0.05893|10.25|0.2980|-0.00006398, 0.00001415|
|0|0.7|0.1089/0.08831/0.06805|0.01779|0.06619|12.23|0.2980|0.0001151, 0.00007989|
|0|0.85|0.1172/0.08792/0.07196|0.01950|0.07165|16.99|0.2980|0.00001727, 0.00007235|
|0|1|0.1218/0.08589/0.07560|0.01843|0.07558|18.21|0.2980|-7.321e-13, 0.00008824|
|1|1|0.1584/0.1050/0.1019|0.02730|0.1019|9.008|0.2829|-1.883e-12, -0.0001344|
|1|0.85|0.1589/0.1086/0.08859|0.03122|0.08825|12.30|0.2829|-0.00005234, -0.00009666|
|1|0.7|0.1579/0.1507/0.1284|0.05405|0.1284|13.77|0.2829|0.0001095, -0.00006322|
|1|0.55|0.1462/0.1429/0.1320|0.04653|0.1319|14.84|0.2829|-0.00004128, -0.000003363|
|1|0.4|0.1241/0.1016/0.08126|0.03550|0.08102|8.546|0.2829|0.00007635, -0.0001218|
|1|0.25|0.07129/0.06563/0.05242|0.01361|0.05238|7.150|0.2829|0.00002261, -0.0001212|
|1|0.1|0.02719/0.02679/0.02315|0.005312|0.02305|5.107|0.2829|-0.000005649, -0.00005960|
|2|1|0.06469/0.04896/0.04561|0.02330|0.04560|9.440|1.415|-1.115e-12, -0.0001012|
|2|0.75|0.07109/0.05404/0.04289|0.02369|0.04227|9.706|2.358|-0.0001173, -0.0001132|
|2|0.5|0.07601/0.05400/0.04679|0.01986|0.04489|8.920|1.037|0.0001178, -0.0001200|
|2|0.25|0.03993/0.03973/0.03449|0.02069|0.03419|6.967|1.697|0.00005753, -0.0001312|

Run 48588585740; words in increasing order.

turned.json (SHA-256):

- 0: 278fc268ae20e3cb1c53e205005fab143e0baaf65fcaf093c91e70fd25676788
- 1: eb072e1da92f89af6e0c69009fb9f396d795c789161a79640e1c577b780e54f4
- 2: 6ad03e4ed48b440102ed2e1d6f5755dace4f81b711d188d5e945a759bd4896df

turned.npz (SHA-256):

- 0: 921bb4dd048f2614f96e880359ed50bde391d70572cfcba571978fe9a95ea8be
- 1: 0c642f1b2ef5fa158f2b81986f705d3347901fdce6e32d4b5f669117396f17a3
- 2: 3411d622d45ddf57e070320c99255a9e9363d5fc0166d29348867ce6c7109e0e

The narrow marks miss cannot compensate for the large Gram and curvature errors. This is not an obstruction to the physical turn; even the four target distances are extra conditions not required by the reflection argument.
