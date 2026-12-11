# The 21-unit moving annulus is an exact continuous family of embedded flat surfaces

The [even roll](./R940-an-even-roll-with-far-marks-four-midline-equations-and-only-one-free-disk.md) has an actual continuous solution on the whole signed interval $[-.43,.43]$. On the [fixed smooth domain](./R940-a-fixed-smooth-graph-for-both-full-boundaries-and-the-two-polar-jets-on-the-even-roll.md) the solution is a path of $C^2$ embeddings, with the same first fundamental form $du^2+dv^2$ everywhere and absolute principal curvatures below $1.059$. It retains the marked lower bound $2.7729$ of the rolling core. This is a result on a compact surface **with two boundary components**.

## Finite certificate

The [script](../scripts/r940_enclose_the_actual_four_equation_rolling_family_on_the_entire_time_interval.cjs) and [parameters](../computations/20261211-the-continuous-rolling-return-by-transverse-interval-correction.json) for run 48682877983 use the [physical half-turn parent](../notes/2026-12-10-the-four-midpoint-closing-equations-on-a-real-rolling-annulus-and-the-two-complete-moving-rims.md), input file half-24.json, SHA-256 4fe7204922d9d6eb5df916d79464aa07313517a6ea7f2efe44628948fbbcaff9. The output family.json has SHA-256 7a0ff8592946a376f90b923d4cfbe8eabe03910d568466e55a95d4033fef491a. It gives all interpolation vertices including controls and transverse matrices. Reproduction uses only the three listed local modules and Node built-ins, with the input at the path in the parameter file and the parameter file and output directory as the two command arguments. To check the certificate one may also parse the resulting vertices directly, recompute the endpoint residuals as in makeNode with the recorded half controls, and apply box to successive pairs, keeping the recorded matrices.

The positive half has $D=168\cdot4096$, starts at index 0 and ends at $D$. There are 1,673 distinct ordered nodes. Bisection reached depth 5. Each of the 1,672 final intervals passed. No interval was dropped. Here are bounds rounded out from the computation, before relaxing the arithmetic cutoffs:

|quantity|bound|
|---|---:|
|largest curvature majorant on returns|$<1.058606$|
|largest predictor second derivative bound divided by eight|$<2.370325\cdot10^{-6}$|
|largest transverse defect row sum|$<.330710$|
|largest **joint** contraction cost|$<.899834$|
|minimum of both covering margins|$>.984788$|

The maxima in the second and third rows need not be on the same interval. The joint cost, using each interval's own endpoint residuals, curvature of the predictor residual and defect row sum, is the quantity required. The integration and ball details follow.

## Exact quantities evaluated

Use the [transverse-box theorem](./R940-a-continuous-family-of-exact-closure-roots-and-global-separation-from-small-transverse-boxes.md) with radius $3\cdot10^{-6}$. The real node controls and matrix entries are the binary64 numbers reproduced by parsing the output. The phase at node index $i$ is the exact $.43i/D$. Numerical nonlinear solves and differencing serve **only** to propose these numbers. Both zero-slope and block conditions at node zero are imposed explicitly. Each retained interval uses the same endpoint data as its neighbors.

After subtracting the average of the two roll exit positions, work in the orthonormal frame $(e,Y,H)$ of the theorem. At the right exit, initial position and frame are
$$
 (X_0,4.11\tan t,0),\quad
 T=(c\cos\gamma,s,c\sin\gamma),\quad
 V=(-s\cos\gamma,c,-s\sin\gamma),\quad
 N=(\sin\gamma,0,-\cos\gamma)
$$
where $c=\cos t,s=\sin t$ and $X_0$ has the explicit $10^{-9}$ enclosure in the [first-turn proof](./R940-the-first-turn-has-both-tangent-balls-even-against-the-whole-oblique-flat-wing.md). The angular endpoint is unchanged by smoothing because each centered step preserves its integral. A flat gap of length $f$ adds $fT$ with no frame change. The first nine gaps and turns and half the middle gap suffice.

For a turn put $p^2=1+q^2$, $P=T+qV$, $a=kL$, $Z=p^2a^2$ with $k$ the signed mean coefficient. Define $C(z)=\cos\sqrt z$ and $S(z)=\sin\sqrt z/\sqrt z$ by their entire series. With ramp length $d=.00072$, write
$$
 H_5(v)=v^4(2.5-3v+v^2),\qquad
 A=(L-2d)S\left(Z\left(\frac{L-2d}{2(L-d)}\right)^2\right)
 +2d\int_0^1 C\left(Z\left(\frac12-\frac{dH_5(v)}{L-d}\right)^2\right)dv.
$$
Here $H_5$ is the integral of the quintic step on $[0,1]$. In the rotating plane spanned by $P/p,N$, the accumulated angle runs from zero to $pa$. Reflection about the midpoint gives the integrated complex exponential as $A\exp(ipa/2)$. Indeed the centered angle on the plateau changes at constant rate $pa/(L-d)$ and the two reflected end integrals are conjugate after removing the central angle. Integrating the tangent and rotating the frame therefore give the following increments from the beginning of the turn:
$$
 \begin{aligned}
 \Delta X&=LT+P(A C(Z/4)-L)/p^2-N(a/2)A S(Z/4),\\
 \Delta T&=P(C(Z)-1)/p^2-Na S(Z),\qquad \Delta V=q\Delta T,\\
 \Delta N&=PaS(Z)+N(C(Z)-1).
 \end{aligned}
$$
The maximal magnitude of normal curvature there is $p^2|a|/(L-d)$. For $A$, each integration cell uses the full interval between the endpoint values of the monotone $H_5$ and its exact cell length. There are sixteen equal integration cells in the endpoint residual tests and one in the slab jets. This is direct enclosure of the integral (also for the differentiated integrands), with no numerical quadrature assumption.

## Arithmetic and inequalities

Each scalar stores midpoint-radius enclosures for its value, the four transverse derivatives, and its first and second derivatives with respect to the affine phase coordinate $\lambda$. The latter enclose those at zero correction: insert the exact endpoint differences as first derivatives there, zero for the second, and retain the larger transverse box for the values. There is no need to bound a mixed derivative. For the transverse derivatives themselves the initial columns are the intervals joining the corresponding matrix entries. Norms of the four rows of $I-G_y$ are bounded by sums of componentwise absolute upper endpoints. The script bounds the predictor interpolation remainder by the maximum absolute second derivative divided by eight.

For reproducibility, the interval precautions are as follows.

* Every added radius uses a relative allowance $\eta=3\cdot10^{-14}$ and absolute allowance $10^{-275}$. The endpoints of a two-number input interval include a rounding allowance for both arguments. Fixed decimals and the short expressions for input constants have fewer than 30 rounded operations, with no ill-conditioned subtraction in forming such constants. The interval of $H_5$ uses only dyadic inputs at mesh $1/16$ or coarser, giving exact polynomial values. A subtraction of nearby input controls or angles is performed **after** enclosing each value separately.
* For products of balls $(a,r),(b,s)$ the variation bound is $|a|s+r(|b|+s)$. For a sum of products apply this bound termwise, allowing $\eta$ times the sum of absolute center products for their rounding. The only extra product in the second derivative is twice the product of the two first derivatives. For a composed function the second derivative adds $f''(a)(a')^2$ to $f'(a)a''$. The ball for a square uses the variation $r(2|a|+r)$. Each nonnegative variation sum or product in these formulas uses fewer than 50 basic operations between inflations by $1+\eta$. In binary64 with unit roundoff $2^{-53}$ this costs less than $6\cdot10^{-15}$ relatively, apart from underflow absorbed by the absolute allowance. A reciprocal uses radius $|1/a|\,r/(|a|-r)$ with its denominator checked. Proposed positive square-root endpoints are checked by strict squared comparisons against outward bounds. No libm trigonometric value is needed for verification.
* For $C,S$ the Taylor coefficients through power 15 are generated by division by successive integer pairs and enclosed as scalars. For $|z|\le3$ the remainders for value and first two derivatives are each below $10^{-23}$: the first omitted second-derivative majorant for $C$ is $16\cdot15\cdot3^{14}/32!<4.4\cdot10^{-27}$ and subsequent ratios are below $.004$. The same bound works for the other five tails. Horner evaluation uses ball products and sums. The remainder radii include the chain factors $|z'|$ or $|z''|+|z'|^2$ as appropriate.
* All strict acceptance comparisons have extra room. Use cost below $.9$ instead of one and maximum curvature below $1.077$ for the bound $1.078$. Upper bounds on the neighboring half-spacings have $10^{-9}$ extra, and the spatial cover radii are enlarged by $10^{-8}$ and checked by squaring. Componentwise lower distances subtract $10^{-10}$ before squaring. The reported separation minimum is taken in **length** for the axial supports and in **squared length** for separation of the covers. Both require excess above $10^{-5}$. These comparisons on positions of modulus below 30, lengths below 30 and unit frames leave more than $10^{-9}$ for the final rounded arithmetic. For the dimensionless contraction sum the final nonnegative sums, maximum and division have relative error below $10^{-12}$. The $10^{-9}$ in the half-spacings also covers the final longitudinal threshold comparisons.

## Conclusion

The flat metric and $C^2$ joins come from the explicit ruled formulas. Apply the transverse-box theorem to the retained intervals, with the stated full values and derivatives. At their common endpoints uniqueness uses the same real matrix and correction cube. Reflection gives the negative half including the zero-slope solution at zero. The midline covering checks apply to the full correction boxes and thus in particular to these exact roots. This proves injectivity, and regularity and compactness give the asserted embeddings. The marked core is unchanged. Neither the existence of a common metric extension to a disk nor a diameter bound for a closed extension follows here.
