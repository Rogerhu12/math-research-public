# R3580. Full-time decreases on two fixed pressure references

Use R3524's full initial position $X$ with metric $g_*$. On all three R3442 motions insert the same straight segment from $X$ to B on $[0,1/128]$, compressing the original time range affinely to the rest. Original maps are retained as labelled maps. Geometry of the segment follows by R3524 attenuation and R2694, with position increments below $2.061\cdot10^{-9}$. Thus $D<3.306939$, reach exceeds $.3307$, $\delta_{\rm mat}>.66288$ and $\delta_E>.06458$ by R3442.

## Initial price

In units of $g_B$ the Gram increment of $X$ costs below $A=2.2$ ppb. Use the R3442 initial rows from the native and spectral background at time zero, adding all three static spline layers as there. Repeat R3442's radial restriction and spectral expansion with the R3516 radial knots in the common subdivision. On each resulting fitted rectangle take $T$ the resulting B differential and $U$ the R3524 derivative increment in nanounits. Write $G=T^tT$ and $V=T^tU+U^tT+10^{-9}U^tU$. The disk and the remaining shoulder are unchanged.

For $G,V$ apply R3540 on each spline angle interval and use 65 radial Lobatto points as well. The two interpolants are exact in radius for the retained polynomials since the maximum degree is 64. Test $H=A G\pm V$ directly with both signs. If $C$ are its tensor Chebyshev coefficients and $s$ is the minimum sampled eigenvalue, check
$$
 s-\sum_{ij}\left((i\pi/64)^2+(j\pi/32)^2\right)(|C_{ij,11}|+|C_{ij,12}|+|C_{ij,22}|)/8 > .005 .
$$
Indeed successive linear interpolation in the two cosine phases costs at most the displayed sum by the pure second derivative bounds.

[The two parts](https://github.com/Rogerhu12/math-research-public/actions/runs/49214163765) cover the 416 radial cells and 72 angular intervals per cell with computed left sides above $.03506$. For R3540 the pre-interpolation angular masses are below $10^7$ by tangent mass 100 and the derivative hulls of R3524. The alias loss is below $10^{-18}$.

Use the R2850 coefficient arithmetic with R3442 inputs, retaining radial powers through 30 for the spectral fields. The summed discarded mass is below $5\cdot10^{-13}$ by the checked local expansion. Allow $5\cdot10^{-10}$ per tangent entry. Indeed the spectral restriction multiplies 120 columns at checked absolute mass below 100. The subsequent dot products use 33 powers and 166 harmonics at absolute mass below 100. The run checks phase abscissae and angular tables against Arb within $2\cdot10^{-15},3\cdot10^{-13}$ respectively. Powers through 32 cost below $10^{-13}$ each. Even 2000 roundings at $2^{-52}$ on each indicated mass fit this allowance together with the coefficient conversions.

For $U$ the R3516 position allowance is below $10^{-10}$ in nanounits. Forward differences cost at most $12/.00399$ times this, with another $10^{-8}$ for evaluation. In fact the affine radial parameters have error below $3\cdot10^{-13}$ from converting centers and half-widths and dividing by the increment width. Each Bernstein basis through six has absolute derivative sum at most twelve. Even $5\cdot10^{-12}$ error in the tensor basis in row sum costs below $10^{-8}$ including summation, with control components below 1500. The angular dilation is included in this allowance.

Hence sample sign matrices are within $5\cdot10^{-6}$ in operator norm by $|T|<1.56,|U|<670$ (R2159, R2506 and R3524), using $\sqrt6$ times the entry errors. In each entry tensor cosine transformation amplifies maximum error in samples to coefficient absolute sum by at most $2\sqrt{65\cdot33}<93$ by discrete orthogonality with half endpoint weights and Cauchy-Schwarz. The run uses two direct half-endpoint cosine products with entries checked within $2\cdot10^{-16}$ before weighting. On sign entries below 110, row sums at most two and fewer than 300 roundings per product chain cost below $10^{-10}$ per coefficient. Thus the additional loss including the sampled eigenvalue error is below
$$
 6\cdot10^{-6}+3(\pi^2/4)(93\cdot5\cdot10^{-6}+65\cdot33\cdot10^{-10})<.005.
$$

## Whole-motion comparison

On the inserted segment the price in B units against $g_*$ is at most $A+.0095/4$ by the chord identity and R3524's initial column bounds with stretch $.22$. For each original true price $M$ the new price satisfies
$$
 \frac{M-A}{1+10^{-9}A}\le M_*\le\frac{M+A}{1-10^{-9}A}.
$$
Indeed retain the old maximizer for the lower estimate. For the upper estimate bound the old portion by the triangle inequality and include the segment using $M>.427$. R3442's $566.448,520,321.785,8.90$ give two strict decreases. Applying the same construction to R3719 also gives a whole movie below $(A+.444445)/(1-10^{-9}A)$.

## A separate fixed initial position

Take $X_s=B+s(X-B)$ with $s=1/128$, using this one initial map throughout a new sequence. Replace $A$ in the comparison by $.024$. Indeed
$$
 10^9\|g_{X_s}-g_B\|_{g_B}\le sA+.0095s(1-s)<.024 .
$$
This is the same chord identity at the initial position and the added segment has its squared gradient reduced by $s^2$. Geometry persists by the same attenuation. Take the four consecutive motions of R3442, then R3719. This now gives four strict decreases. For the last two use $.78190-.024>.693+.024$ and $.52842466-.024>.444445+.024$ with the denominator changes each costing below $10^{-7}$ at these bounds. The final price is below $.468446$ ppb. Both comparisons still leave refinement to $.01$ ppb open.

SHA-256 in part order

    15b533c07f1f0aa888f02233d0b4065b46153dbb3ee593012e11d5842ad49e3b
    951c15cb0932dcce49d72f0b261ccd41aaa0001299a7cde45fa83a1c9637db7f
