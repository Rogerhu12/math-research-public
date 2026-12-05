# R431. A strict second circular moment at the low-frequency face center

**Proved, intermediate.** Use the R422 rectangle and let
$$
 d_2(t,s)=\pi^{-1}\int_0^\pi (C_{g_{t,s}}[Q_*]-C_*)\cos(4\theta)\,d\theta .
$$
At $(t,s)=(0,0)$, $d_2>0.0000039461$. Continuity preserves the sign on a relatively open neighborhood in the R422 rectangle. Its size is unspecified. This computation tests the physical frozen donor, a single edge point and its second moment. The other faces, a simultaneous two-moment zero and equality of the full circular function remain open.

## Model, outward comparison and material normalization

At this parameter $\omega=5.3,c=.0196$. The R422 true pole condition and R427 four-jet code enclose the amplitude by $[2.9944369909,2.9944369913]$. On the selected meridian the true boundary radius is $1.149811934814812376\ldots$. The corrected 192-mode boundary polynomial in R427 supplies an exact physical comparator. Its primitive has cosine coefficients $a_*^2 b_j/(2j)$ after discarding the additive constant, with the sign convention of the R405 checker. The integers defining $b_j$ are the donor's first 192 mixed numerators plus the published R427 corrections, on denominator $2^{52}$.

The degree-288 root pressure polynomial has fourth cosine coefficient $P_2(0)=.00720280651608\ldots$. Define two pressures at the rim and on the root collar by
$$
 P_s=P+s(0.000066-0.0006 y),\qquad s\in\{-1,1\}.
$$
Here the subscript denotes the comparison sign. Independent physical-potential characteristics with these pressures start from the same exact boundary primitive. The R405 signed differential inequalities and the two comparison overlaps below put the genuine comparator pressure $a_* C[\widehat Q_{192}]$ between these two polynomials at every angle.

The inner comparison uses an independently selected 208-mode annular potential with 579 selected knots. For $U,\bar A$ interpolated as in R403 write
$$
 A=\bar A+2vU+a U_y,\quad B=U_\theta,\quad D=K+B^2,\quad Z=A+s W .
$$
We add the radial primitive with derivative $s aW$. The R403 numerator multiplied by the appropriate comparison sign is
$$
 s\{Z(vD+aD_y)-aD(A_y+sW_y)-Z^2(B_\theta+vZ)\}.
$$
Testing both signs requires $A-W>0$. The trial scalar $W$ is piecewise affine. It was selected backwards from $W=.000065$, enforcing the displayed flux with a design forcing of $1.3\,10^{-6}$ increased by $1.5\,10^{-5}$ on $.607\le y\le.628$. The trial-selection rule plays no role in the sign implication. The certificate uses the true R427 radial jets, R403 exact Laurent products and outward angular extrema. It splits at every Hermite and weight knot and recursively bisects intervals as required. The four residue classes modulo 4 certified 954, 964, 956 and 947 terminal intervals after 231, 241, 234 and 225 bisections. Their respective minimum signed-numerator lower bounds exceeded $8.22\,10^{-11},8.16\,10^{-11},1.52\,10^{-10},5.10\,10^{-11}$. Both signed numerators and $A-W$ are strict over all 2890 generating intervals from $y=.03498035215128916$ to $1.489060476292595$. On the constant-curvature part use the R403 exact spherical solution with $k=.8683807516516086$. Between $y=1.1806324723003123$ and $1.489060476292595$ the smaller auxiliary weight alone gives polar comparison gaps respectively greater than $6.37\,10^{-7}$ and less than $-1.99\,10^{-7}$. Piecewise-affine endpoint tests show that the selected weight exceeds it by more than $6.62\,10^{-7}$ everywhere on that closed interval. The root and annulus comparisons thus extend to the regular pole as in R403/R405.

## Root-collar verification

For each sign choose a separate degree-384 cosine reference potential $q$ and interpolate its zero-mean coefficients and those of $P$ by radial Hermite cubics. Its scalar derivative is $a\bar A_{\rm root}$, with $\bar A_{\rm root}$ an independent Hermite cubic. Put $p=q_\theta,w=q_{\theta\theta}, n=a^4 K+p^2$. In the next formulas $L=P_s$. The four numerators used in R405 are
$$
\begin{split}
 G&=a^2L^2p_y+nL_\theta-2pwL,\\
 G_1&=L G_\theta-2G L_\theta,\\
 N_F&=a^3LL_y-aLw-vn,\\
 N_D&=n-a^2Lq_y .
\end{split}
$$
The first two give the transport residual and its angular derivative after division by $a^2 L^2,a^2L^3$, respectively. The last two give the signed pressure inequality and the error in the scalar primitive after division by $a^3L,a^2L$. The code expands $G_\theta$ analytically, cancelling $2pwL_\theta$. On the last 40 cells it subtracts $a^2L$ times a chosen affine radial scalar from $N_D$ and restores its exact cell average. All four residuals are evaluated before taking widths.

For clarity, the continuous-polynomial estimate behind the root checker follows. Write $x=2\theta$; map each radial cell to $u=(1+\cos z)/2$. The centered parts of the geometry are polynomials of degrees at most $3,3,2$ for $a,v,K$; the uniform remainders from R403 may be treated as arbitrary independent dummy constants in these polynomials, then selected pointwise. For each fixed choice the four numerators have bounds $(3m,17),(4m,20),(2m,17),(2m,15)$ for their degrees in $(x,z)$, with $m=384$. A trigonometric polynomial of degree $d$ and supremum $M$ satisfies $\sup|f''|\le e^2d^2 M/2$: apply the maximum modulus principle inside and outside the unit circle to get $|f(x+it)|\le M e^{d|t|}$, then use Cauchy's estimate at radius $2/d$. The bilinear interpolant on the mesh $\Delta x=2\pi/8192,\Delta z=\pi/128$ therefore differs from the function by at most
$$
 \eta M,\qquad \eta=(2.719^2/16)((d_x\Delta x)^2+(d_z\Delta z)^2)<1 .
$$
The angular parity gives the omitted half of the circle. Center even fields at the grid midrange and odd fields at zero. Inflating the observed centered range and its sample errors by $1/(1-\eta)$ bounds the complete closed cell. The same estimate on the component fields supplies all the R405 transport constants. This proves a continuous bound in both variables independently of the model-selection grid.

The FFT samples use each exact dyadic coefficient and R403's validated roots of unity. At a binary butterfly stage the local complex error is bounded by $12\,2^{-52}$ times the incoming coefficient one-norm, including twiddle conversion. There are 13 stages. The code charges $5\,10^{-13}(1+\sum|a_j|)$ for every derivative transform. Hermite values charge the larger endpoint value radius plus the step times the larger slope radius. Hermite derivatives charge three times the value radius divided by the step plus twice the slope radius. Each receives an additional $10^{-13}$-scaled coefficient and evaluation allowance. Radial jet radii come from fixed-point enclosures with an extra $10^{-13}$ for conversion. Addition and multiplication radii use ordinary absolute-error propagation plus $10^{-14}$ times one plus operand size or product size. Each grid field and its shape estimate receives a further absolute $10^{-12}$. These pads also cover the rounding of the affine parameter in the cosine coordinate. The code verifies directly the exact initial primitive and its first two angular-derivative distances from its numerical reference; they are below $8\,10^{-18}, 2.2\,10^{-17},2.1\,10^{-16}$.

Use the R405 comparison of the two transported jets. On each of 436 closed radial cells start from the a priori growth envelopes $.04,.6$. Their computed upper derivatives are strictly smaller and give new integral upper bounds for the actual jet errors. Repeating this bound five times on the final 40 cells remains valid by induction. The complete collar signed differential lower bounds are respectively greater than $.00036747,.00036757$. Cellwise integration bounds the actual potential error. At the two crossing radii the R403 Laurent bound is applied to the angular difference of the two physical trials. Integrating the radial cubics and the affine weight on the full union of their 288 knots gives an outward upper bound $3.650\,10^{-7}$ on $\int aW\,dy$. After all scalar-primitive and angular errors the two R405 crossing surpluses exceed $3.7290\,10^{-7}$ and $3.7320\,10^{-7}$, on $[.04000773303589903,.0809975075090277]$. These crossings give both barriers starting at the same boundary data.

## True circular moment

In the material $\pi$-average, the fourth cosine moment of $P(0)/a_*$ is at least $.0031321672257850816$. The absolute moment of the pointwise pressure width costs at most $.000036542415071587$, using $\langle |\cos4\theta|\rangle=2/\pi$. R427 costs exactly the upper allowance $97(0.000000090968+0.00000001823609)=.00001059279673$ to pass to the true frozen mixed field. The certified upper donor endpoint in [the negative circular-moment table](../notes/2026-12-05-a95a6ced-negative-rim-circular-moments.md) is $.0030810858835361703$. Subtracting all three bounds gives the stated sign.

## Reproduction

The independent selector and checking scripts are in [the center checker directory](../notes/2026-12-06-e68bc6c3-matching-pulse-center). With Node 24.22.3 the SHA256 digests of the uncompressed selected trial JSON are `c283822cf4e90419a4a122774ffbb142d8551cd05bc80bc90d8389c540249ee8` (root) and `2d1d84d9edb938d6bc166e63bcbbfdeee763eb04dd170ffc3b71c4273694a63d` (annulus). The optional metric-table cache is verified against its full SHA256 on every read. All larger arrays are generated locally.

```sh
node select.mjs root /tmp/R431
node select.mjs inner /tmp/R431
node metric-table.mjs /tmp/R431
node root-check.mjs /tmp/R431 -1
node root-check.mjs /tmp/R431 1
node inner-check.mjs /tmp/R431 annulus
node inner-check.mjs /tmp/R431 polar
node join.mjs /tmp/R431
```
