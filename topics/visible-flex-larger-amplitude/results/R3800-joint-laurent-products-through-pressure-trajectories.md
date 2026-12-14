# R3800. Laurent products in time for the pressure trajectories

In [49233788213](https://github.com/Rogerhu12/math-research-public/actions/runs/49233788213) use the R3740 motion on arcs 20,38,61 in that order. On the R3664 radial strips $0,58,11,23,79,185$, with all material angles and times, prices are below $.50312,.51989,.38563$ respectively. This is a local test of direct cancellation with the underlying moving Gram.

Form the R3442 time Chebyshev coefficients, including the two secant ends and seven degree-eight displacement columns, on each old interval. Use Arb at 640 bits through the spline contractions and radial substitutions. Discard trailing time and radial powers of the initial and moving differentials only up to combined absolute mass $4\cdot10^{-17}$. This is additional to R3442's clock tail below $1.01\cdot10^{-24}$ per unit native mass. Replace each remaining coefficient by a multiple of $1/S$, $S=2^{82}$, checking absolute error below $1/S$ against the ball. This adds below $10^{-18}$ by $42\cdot2\cdot3\cdot21\cdot83/S$. By R2159 and R2694 the resulting Gram error in both positions together is below $10^{-6}$ in ppb chart units.

For each Cartesian component let $d$ be the common retained radial degree, $t$ the time degree, $k$ the time index, $j$ the radial index, $m$ the angular frequency and $a$ equal to 165 on horizontal components and 164 on the vertical. Pack the integer coefficient twice in each variable, even when indices coincide, at
$$
 (t\pm k)(2d+1)331+331j+(a\pm m)/2.
$$
For angular sines negate the minus copy and carry the common factor $1/i$ outside. Thus ordinary polynomial products with shift one on the vertical component give the Gram coefficients with positive-frequency indices at $(2t+k)(2d+1)331+331j+165+m$, now at physical angular frequency $2m$. For the symmetric triple the first and last entries receive a minus sign on squaring $1/i$, and the middle entry is a sine series. In particular angular index and radial power cannot carry into the next digit. Multiply by $2$ for each nonzero frequency and divide by $16S^2$. For $E=10^9(g_{\rm mov}-g_B)$ do the subtraction before division, at time index zero only. Also retain $G=g_B$.

On each pressure cubic retain all coefficients of $E,G$ and of the original tangent series $T,B$ apart from discarded absolute masses below $2\cdot10^{-6},10^{-9},10^{-9},10^{-9}$ respectively. In ppb test $W=E+V$ in R3740 notation. Radial degrees are at most 16 since tangent degrees are at most 10 and the pressure fields have degree six. Use spatial degrees $(16,24)$ on the R3740 cells. For angular frequency 330 or less, R3540's Laurent tail from degree 25 costs at most
$$
 \frac{2b^{25}\exp(b^2/26)}{25!(1-b/26)},\qquad b=1.81 ,
$$
per unit mass. For a mixed product start at degree 19, using $b=.905$, since the other factor is a polynomial of degree at most six. Its Chebyshev mass is below $\sqrt{14}\cdot1050$ by orthogonality. Even twice the discarded mass for alias, with $10^5$ for $G,E$, 200 per tangent, both transposes and the two maps gives below $10^{-9}$ in either matrix. Take time degree
$$
 n=\max(11,\deg E,\deg T+3)
$$
using the retained time degrees. Thus time interpolation is exact. Apply R3740 with $s-h_G>.02$ and
$$
 \frac{vs+h_W+.003}{s-h_G-10^{-6}}
$$
then apply R3580.

For losses, R3740 before interpolation costs below $.00012$ including the four additional truncations in $W$. The sampled time rows use $n\le32$, with error below $10^{-11}$ per Chebyshev entry, by at most $10^{-15}$ argument error, derivative at most 1024 and second-kind recurrence amplification at most 33 per addition. For the phase tables use Arb rotations at 640 bits through frequency 330, then binary64. Even interval rectangular propagation costs less than $10^{-80}$ before conversion by at most a factor two per step. Thus even with 1000 roundings per path at $2^{-52}$ the error in evaluating $E$ of mass below $10^5$ is below $1.1\cdot10^{-6}$. For tangent interpolation use pointwise time coefficient norms. By Chebyshev orthogonality for each unit projection, the absolute sum is below $1.57\sqrt{65}$ since the time degree here is at most 32. Spatial evaluation costs below $10^{-10}$ on mass 200. Thus $10^{-9}$ per tangent suffices. The pressure row evaluation uses R3740's raw allowances unchanged. The tensor interpolation amplification is below $5^3$ by its cardinal argument. Taking $.000012$ per mixed sample, $1.1\cdot10^{-6}$ for $E$, and $.0002$ for transforms and sign arithmetic as in R3740 gives below $.003$. For $G$ charge $10^{-6}$ including alias, truncation, rounding and the positive phase interpolation test as in R3740.

SHA-256

    b0cfbbc88017cd2d9be75cec9f0c72e36c4d957695d268cbc248de4cc7b92ebb
    9de0508fd8b1b21d72cc32ab2c7eafc53971a4662b3c2284e6d0949b207477ca
    79c4d2f95fc2a73125991349007e9524906e3604df61270be5890daed072d42c
