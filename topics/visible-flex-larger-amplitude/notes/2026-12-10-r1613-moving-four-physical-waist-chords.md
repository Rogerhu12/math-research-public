# R1613. Four real waist chords, free angular fields and two remaining metric errors

[Full original manifest and recovery information](https://github.com/Rogerhu12/math-research-public/blob/d3fd1185de50bde89951b91614297b90d6bd55ea/topics/visible-flex-larger-amplitude/notes/2026-12-10-r1613-moving-four-physical-waist-chords.md)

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
The prescribed orthonormal-frame discrepancy has diagonal $k+m^2,0$ and cross term $m$. Each original row gives the peak spectral norm at all three successive orders, then the most refined peak $|m|,|k|$, an exploratory curvature maximum for $x<5.5$ and the worst Gram latitude. The dense angular sample is shifted and the radial mesh is distinct. Curvature uses a finite-difference meridian derivative. These are the physical position columns to quadrature precision. The circulating shear in the turned trial is left to the pointwise fit; the proof's separate rotation correction is not imposed here.

## Free waist, tilt.py, FREE_RING

Use $\theta=\arctan(1.5\alpha h\sin 2q)$ and $v=-2\alpha b\sin(2q)/r$ plus independent sine series in both fields. Unlike a restriction to $2\bmod 4$, this permits vertical modes divisible by four. The corrections have radial basis $T_l(2\tanh^2(\eta x)-1)$ with $\eta=.51,.39,.46$ in the three words. Their factors are $r^2$ for heading and $\tanh^3(.83x)$ times $r$ for vertical frequency two or $r^2$ otherwise. Both waist planar shape and pole Hessian can change. Only at $\alpha=0$ are multiples of four imposed. Orders $(n,J)$ count radial modes per field and maximum half-frequency. Here and for the pinned trial the three words use respectively (8,4),(13,7),(19,10); (9,5),(15,8),(21,11); (10,6),(16,9),(22,12). They follow the parameter down, up and with independent starts as specified in the source.

The original table linked above gives Gram, three orders, shear, transverse, curvature, x, marks minus targets for these parameter values in order.

- Word 0 uses 0.332, 0.331, 0.32, 0.28, 0.24, 0.16, 0.08, 0.
- Word 1 uses 0, 0.08, 0.16, 0.24, 0.28, 0.32, 0.331.
- Word 2 uses 0.28, 0.16, 0.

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

The original table linked above gives Gram, three orders, shear, transverse, curvature, x, marks minus targets for these parameter values in order.

- Word 0 uses 0.332, 0.316, 0.276, 0.23, 0.18, 0.12, 0.06.
- Word 1 uses 0.025, 0.075, 0.125, 0.175, 0.225, 0.275, 0.325.
- Word 2 uses 0.25, 0.2, 0.15, 0.1, 0.05.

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

With the listed parameter $p$, take $\theta_0=p\pi/2$, $\alpha=e\sqrt{\cos^2\theta_0+\rho^2\sin^2\theta_0}$, $\rho=1,.8,.58$ respectively. Shift the seed sine to $\sin(2q-\theta_0)$, retaining the original $g$. Include both sine and cosine corrections, plus a constant heading, in the interior states. At $p=1$ keep only sines for multiples of four and cosines for frequencies $2\bmod4$ for the diagonal mirror. A zero vertical column for frequency zero is inactive. The mark vector is given by the differences of the horizontal radii at $(0,\pi/2)$ and $(\pi/4,3\pi/4)$ from the angular primitive. Half-turn symmetry makes each radius half a real opposing chord. Target $2\alpha s_\alpha(\cos\theta_0,\sin\theta_0)$ with weight 25.
Orders are (7,4),(11,6),(15,8); (8,4),(12,6),(16,8); (8,5),(12,7),(16,9).

The original table linked above gives Gram, three orders, shear, transverse, curvature, x, marks minus targets for these parameter values in order.

- Word 0 uses 0, 0.1, 0.25, 0.4, 0.55, 0.7, 0.85, 1.
- Word 1 uses 1, 0.85, 0.7, 0.55, 0.4, 0.25, 0.1.
- Word 2 uses 1, 0.75, 0.5, 0.25.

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
