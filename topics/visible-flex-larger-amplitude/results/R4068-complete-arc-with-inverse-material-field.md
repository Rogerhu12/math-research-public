# R4068. A complete arc on the pressure sphere with an inverse material field

Use R3924 on 33. Take the graph amplitude one. Its true price on this entire piece is below $.257$ ppb. [49300297283](https://github.com/Rogerhu12/math-research-public/actions/runs/49300297283) checks six parts, taking the radial index modulo six. Use all the old and new knots from zero through the final graph knot, including the old pressure edge. Take zero pressure updates beyond that edge. Use the fixed pressure reference including its initial displacement throughout.

Use R4036 for the signed price. In evaluating (1) of R4040 the program uses the same component products in the order of the Cartesian sum. Compare the two implementations on the first strip in each part, first angular group and first time interval. The difference is below $10^{-9}$, and the R4036 arithmetic applies over all remaining cells as well. Use R4064 for the full basis test including both sides of every material interface.

**Separate analytic bound.** Use R4048 separately on each new radial strip. Improve R4040 as follows. Let $Z$ be the nonconstant Gram after conjugation by the central inverse square root. For its mass $\eta<1$,
$$
 \det(I+Z)^{-1/2}=\exp\left(-\tfrac12\,\operatorname{tr}\log(I+Z)\right)
$$
has mass at most $(1-\eta)^{-1}$. Indeed the exponent has mass at most $\sum_{j\ge1}\eta^j/j$ by submultiplicativity and the trace estimate in dimension two. Absolute convergence proves the identity using the branch through one, also as power series. Thus take $1/[\lambda(1-\eta)]$, also using $\lambda$ as the divisor for the nonconstant mass, and allow $\eta<.93$.

For the lower eigenvalue $\lambda$ use the larger of $.21^2$ and the following bound. At the nine equally spaced radial coordinates in $[-1,1]$ and 257 equally spaced quadrant angles, take the smallest eigenvalue of the full R3800 Gram polynomial. Deduct $10^{-6}$ and the sum of absolute coefficients of its three entries, each weighted at radial power $j$ and physical angular frequency $2m$ by
$$
 j(j-1)/128+(m\pi/256)^2/8.
$$
This uses ordinary linear interpolation in the two axes without cross terms, taking scalar projections before interpolating. Uniform radial coordinates are dyadic and cosines and sines use Arb phases as in R3800. The rounding allowance suffices by fewer than 1000 roundings per path, coefficient mass below $10^5$, and the R3800 Gram error before compression.

For the recorded radii the angular exponential arguments are below ten, so in R4048 use 96 terms with twice the next term. With positive sums and the strict cap on $\eta$, allow the factor $1.02$. Denote the three costs obtained before this factor by $e_x,e_q,e_t$. The interpolation cost to add is bounded by
$$
 1.02(e_q+3e_x+9e_t),
$$
using R3964 for degrees 18 and 16 in that order.

**Arithmetic.** In NUMERIC_RESERVES the discarded second jet is below $7.2\cdot10^{-15}$, the unweighted second-jet masses are below $17.43$ and time degree never exceeds 15. Use only the compressed tangent and Gram in R3800's mixed pressure calculation, with their radial degrees at most 10 and 16. R4048's uncompressed second jets enter only the graph contribution. For radial half-width $d\ge10^{-12}$ one must account for division by $d$ on restoring $xx$. Use the recorded uncompressed binary64 coefficients as the defining polynomials of the auxiliary interpolation test. Thus export error needs to be charged only on the real strip. Since encode3800 checks every Arb entry within $2^{-82}$ of the saved dyadic, an upper bound for this additional uncertainty in a second jet is
$$
 2\cdot2^{-82}(34)(249)(210)/10^{-12}<7.4\cdot10^{-7}.
$$
There are at most 34 time entries including the initial one, at most $3\cdot83$ modes per time, and the sum of radial factors is at most $1+\cdots+20$. The angular derivatives cost at most 165 times the unscaled uncertainty. The ordinary relative binary64 rounding on the recorded masses fits R4036. Allowing $8\cdot10^{-7}$ extra in both second jets costs less than $.0002$ ppb directly by (1), since
$$
 2(3\cdot.396+3.63)(8\cdot10^{-7})/.044 < .0002 .
$$
Here the cross product divided by the initial area has norm less than $1.000001$ by R4040. First-jet export errors already fit R4036. The three interpolation norms have product below 27 by R3964. The full chart allowance besides the displayed interpolation cost can use $.00173$, since
$$
 .00012+27(.000012+.0000011+.000025+.000001)+.0002<.0014.
$$
This leaves more than $.0003$ for angular aliases, the additional short sum and rounding. Use the reported denominator with subtraction of $10^{-6}$.

Here `raw` uses the binary64 midpoint conversion, while the Gram convolution uses the checked dyadic. Both the midpoint and exact entry are within $2^{-82}$ of that dyadic. Comparing them costs twice this amount plus binary64 rounding on the reported differentiated masses.

The COMPLETE_GRAPH maxima before the common R3580 divisor and the $.00018$ graph and $.0002$ export charges are below $.249374,.249016,.245655,.248553,.249536,.249356$. The support exterior on this shoulder costs below $.039$ by R3976, and the disk below $.128$ by R3972. Both ends are unchanged.

**Narrow strips.** Disregard the numerical prices wherever $d<10^{-12}$. Both outermost strips are wider (their inner ends are near $.00251853,3.16153863$), so each omitted run lies between two priced endpoints of total separation $w\le2.872\cdot10^{-9}$ since SEQUENCE has 1435 strips. The preceding wider-strip price bound below $.249917$ holds at both endpoints before averaging.

Interpolate in radial position, with time, angle and chart unit direction fixed. Use $2.41,5.61,275$ on the initial position $X$ from R4192, and $3,8,10000$ on $Y$ by R3860. Thus $G=g_X$ and $g_Y$ have second derivatives bounded by $1390,60200$ respectively by the product rule, with continuous first derivatives. The pulled metric $D=T^*G$ has radial second derivative below $1420$. Indeed, $|DV|<10^{-8}$ by R3924. For the radial polynomials of degree at most three with widths $>.0039$ as checked in R3924 on knots_r, two Markov steps give
$$
 |\partial_x DV|\le b=18\cdot10^{-8}/.0039,\qquad
 |\partial_x^2 DV|\le c=144\cdot10^{-8}/.0039^2.
$$
Differentiate $G(T)[DT e,DT e]$ twice with $|G|<6$, $|DG|<28$ and $|DT|\le a=1.000001$. This costs at most $1390a^4+28ba^2+4\cdot28a^2b+12(b^2+ac)$. Also $D\ge .21^2(1-10^{-8})^2I$. All derivative bounds apply almost everywhere.

Before averaging, the extra graph Gram
$$
 J=-2h\,\mathrm{II}_Y+dh\,dh^t+h^2g_{N_Y}
$$
has Lipschitz constant below $10^{-4}$ by R3924, since the first term costs at most $16|dh|+2|h|(10000+80)$ and the others together below $10^{-10}$ using $|D^2N_Y|<50000$. Linear interpolation of the inequalities $\pm10^9(g_Y+J-D)\le pD$ at the endpoints, with $p<1$ in ppb and $D>.044$ on unit vectors, therefore adds less than
$$
 \frac{10^9+1}{.044}\left(61620 w^2/8+10^{-4}w/2\right)<.0048
$$
in ppb. Apply the endpoint estimate before smoothing, then choose the common radius as in R3924.

SHA-256

    5653db8b47889365613aaed1a039c6f5525e6b3eb5d6dd4bb26b5c0ec73e1233
    8d167493f987f1257c61b24b4633c7aa1b5e3b1c2f252b0a04d8443b10bef312
    9fe91eee78c3664b905f8b3289e68a69f6a574a190a4e5f05ebbb4561328d0ae
    74cf145b202b63dc6efbfb216ded530a5e8ea7beee73c88137ed24ae69b75de5
    b7573576c3525f57f72672b1452ee5397e747a42615152a96cd615ed717520a1
    74484d920456d38042bba79de788d3baffea1e98b733b3a9a85d13d46369ade0
