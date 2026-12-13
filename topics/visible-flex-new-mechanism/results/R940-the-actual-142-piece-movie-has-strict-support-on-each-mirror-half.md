# The actual 142-piece motion has separate strict supports on its two material hemispheres

**Proved.** For the [142-piece physical motion](./R940-a-complete-142-piece-closed-motion-at-148-ppm-with-marked-change-above-0-3000607.md) take
$$
         q_{\rm north}=(0,0,.68),\qquad q_{\rm south}=(0,0,-.68).
$$
At **every material point and every time**, with the center belonging to that material half and $N$ the outward unit normal,
$$
                         (X-q)\cdot N>.012 .                            \tag{1}
$$
Both inequalities hold on the seam. In contrast [no whole-surface center](./R940-three-stations-of-the-long-movie-have-no-star-center.md) is possible at several stations, including the corrected initial pose. By [mirror cancellation](./R940-different-support-centers-on-opposite-sides-of-a-material-mirror.md), the signed area estimate and the saturated chord alternative apply with these centers, and persist for symmetric approximations sufficiently close in spatial $C^1$. For example one may add both support bounds with threshold $.01$ to the initial polynomial approximation of the fixed middle search, keeping its other strict inequalities. There is no claim that all later optimizers inherit them.

## Continuous check

Use [the support verifier](https://github.com/Rogerhu12/math-research-public/blob/347a16113ba2d21eafa954b9afe782ab35f6e730/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/347a16113ba2d21eafa954b9afe782ab35f6e730/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49151509379, archive 16692413170 SHA-256 0f62d47dce1a6747e05567d1ed54492c0e0f43a5f41c8fc82d1e8efa6c068c58. The two configurations use the identical inputs of the cubic and affine portions of the cited motion respectively. The only support threshold in this check is .012. All coefficients imported as binary64 are read as exact rationals, the shift is the decimal rational .68, and real elementary functions and the angular and radial arithmetic are enclosed at 184 bits.

|portion|initial cells|verified leaves|SHA-256|
|---|---|---|---|
|support0.json, 28 cubics|470400|483840|146291ee09c7a2984f57c8525341d55bc634c73b4af7764ee184a1795a16651d|
|support1.json, 43 links|1052640|1073280|4fb88df27f1ce539f84436aaaea4ec63d38816d9d3647f3bd7f417ee48e76ff2|

For the cubic part each of 240 angular panels has 70 radial spans and all $7\cdot4$ time pieces. The affine part has 102 radial spans, the 44 original vertex fields, and the two specified changes at vertices 32 and 41 with support choice zero. The first vertex includes its full correction. The two hemisphere and quadrant symmetries and exchange at reversed time then cover the remainder.

Use the enclosed degree-17 angular expansion of the original proof with the same physical branches, evaluated on the whole centered interval $[-1,1]$. At any fixed time control let $F$ be position before multiplication by the positive real scale $a$, $U$ the positive meridian derivative divided by the length parameter, and $V$ the angular derivative divided by the perimeter parameter. On the final radial span also cancel the common factor $1-v$ from the angular derivative, giving its regular limit at the pole. All three rows are in radial Bernstein form. In the time variable the verifier takes the hull over the two or four time controls as appropriate, and likewise over the radial controls of each component. Put $W=V\times U$ with the outward sign. It checks a positive lower bound for
$$
            F\cdot W-(.68/a)W_3
$$
which, multiplied by $a$, exceeds $.012$ times the square root of the sum of the squares of the separate upper bounds on $|W_i|$. This implies (1) by the normalized normal formula, including the regular pole limit. Both runs have zero misses, no angular splitting, and maximum subdivision depth one, a radial bisection by de Casteljau. Thus there is no time sampling in this test. The physical surfaces and metric are unchanged. It does not improve their 148 ppm bound.
