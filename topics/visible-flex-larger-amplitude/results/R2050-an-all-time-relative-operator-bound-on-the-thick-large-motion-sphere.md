# R2050. An all-time relative operator bound on the thick large-motion sphere

On exactly the [R2046](R2046-the-normal-tube-and-two-displacements-of-a-single-rational-sphere.md) motion let $g$ be its initial induced metric. Then at every point, for the full motion,
$$
      (1-.000260)g \le g_t\le (1+.000260)g .
$$
In particular this single bound includes the mixed term in an orthonormal frame. It holds simultaneously with the lower bounds $.33185,.6649,.1457$ for reach, material displacement and image displacement of R2046. Conversely this particular motion does **not** admit any fixed reference metric giving relative error $10^{-6}$.

## Positive controls for the two matrix inequalities

Use [gram.py](../scripts/r2046/gram.py) on the exact R2046 data. After the radial conversion there, write $A_{ia}(q)$ for each dehomogenized $3\times 2$ derivative control at angle $q$. Its indices are time and radius. The columns are the physical first derivatives in the chosen chart, with angular column divided by radius on the disk. Set
$$
    t_i=\binom8i w_i,\quad r_a=\binom da y_a ,
$$
where $y$ is the radial denominator of degree $d=5$ or $7$. All weights are positive. Form the symmetric matrices
$$
   G_{kh}=\frac{\sum_{i+j=k,\ a+b=h}t_it_jr_ar_b A_{ia}^{T}A_{jb}}
   {(\sum_{i+j=k}t_it_j)(\sum_{a+b=h}r_ar_b)} .
$$
Both ordered pairs are included. By multiplication of Bernstein polynomials, the Gram matrix has these controls and the squared denominators. Thus for each $h$ one first combines in time with weights $(\sum_{i+j=k}t_it_j)/\binom{16}k$ in degree 16, giving $C_h(t,q)$. At time zero write $H_h(q)=G_{0h}(q)$. The final positive radial combination is the same at every time.

Put $\epsilon=.000260$. Test, for each $h$ separately, both matrices
$$
               S^\pm=\epsilon H_h\pm(C_h-H_h).
$$
Use the 2048 equally spaced angles starting at zero. Conjugation by $\operatorname{diag}(1,-1)$ gives the reflected half. Set $T$ equal to the largest computed initial control trace at this $h$ on the grid, plus $10^{-6}$. Subdivide in time at midpoints as needed, retaining the original $H_h$. The test subtracts $(.00093\epsilon T+3\cdot10^{-9})I$ from each signed control, then requires both diagonals positive and determinant above $10^{-19}$.

The arithmetic reserve below gives $S^\pm>.00093\epsilon T I$ at the grid angles for all times by convexity. Adding the two signs gives $H_h>0$ there and also $S^\pm<2\epsilon T I$. At fixed $t$ and fixed unit vector $v$, the function $v^TS^\pm v$ is a trigonometric polynomial of degree at most 28. Subtract the midpoint of these last scalar bounds and apply the constant-denominator secant estimate of [R2026](R2026-a-rational-phase-grid-for-the-full-space-time-relative-gram-operator.md). As $\sec(28\pi/2048)-1<.00093$, the all-angle lower bound is strictly positive. This holds for every direction. Combining in radius proves the claim, also at the pole by the regular rotating frame. The spatial immersion needed for relative errors follows independently from R2046.

## Rounding bounds

Use the R2046 arithmetic conventions with $u=2^{-53}$. The radial conversion and seam correction are rational. The trigonometric values use Arb at 128 bits, with the absolute errors of their binary64 conversions explicitly checked below $10^{-15}$. Each 15-term evaluation of a derivative component has absolute coefficient sum below 18 by the check on converted values (allow $18.001$ for the exact sum). Even allowing 50 rounding steps per term on its accumulation path gives absolute error below $2\cdot10^{-13}$. Each computed component has modulus below 12. A scalar product has absolute product sum at most 432 on these data, and error below $2\cdot10^{-11}$ including input errors.

In one convolution control there are at most $9\cdot8$ summands. Binomials are exact integers. The positive scalar sums for each weight normalization have at most nine terms. Allowing 300 rounding steps on each term's path, including divisions and both normalizations, costs at most $432(300u)/(1-300u)$ on the computed products. Hence $4\cdot10^{-11}$ bounds the entry error and the trace allowance in $T$ suffices. Time weights before subdivision have relative error below $40u$.

At the observed depth of at most four there are at most 64 pair averages along any path. At stage $l$ the weight error is below $(40+2l)u$ by positive averaging. Perturbations of each normalized pair multiplier including division and the following product and addition cost less than $(90+5l)u$ relative to that multiplier. By convexity the entry error remains below
$$
  4\cdot10^{-11}+433u\sum_{l=0}^{63}(90+5l)<8.2\cdot10^{-10}.
$$
This also justifies the modulus bound 433 inductively. Positive weights stay in normal range by the input checks. Subnormal additive errors on coordinates contribute less than $10^{-260}$. Including $H_h$, sign arithmetic, the scalar shifts and twice the entry bound for the operator norm costs below $2\cdot10^{-9}$. For the computed shifted entries $a,b,c$ passing the test, $a,c>0$ and $b^2\le(1+8u)ac+10^{-300}$ by the rounded product comparisons. The diagonals are below .01 by the opposite sign checks and the measured trace maxima. This determinant test therefore loses less than $10^{-14}$ in the lower eigenvalue, within the reserved $3\cdot10^{-9}$.

## Reproduction and obstruction

Run 48789516020 at d7c26e7e4bfd25828578a07f3875143746bb0d35 using the R2046 environment. Read archive 16524547854 with inner SHA256 6cb39d1e94dd2f24dd80c4ebfd13c1e4884abc0fd03c38b6334adf553cac0427. Sections 0 and 1 respectively cover even and odd radial indices on both charts. They each handled 84 cells, visiting 1,922,048 and 1,914,626 time tree nodes including parents. Both returned zero misses, no early exit and maximum depth four. The largest computed trace was below 9.151.

At the shoulder knot of index 43 and $q=\pi/2$ let $e,f$ be the squared lengths of the same radial derivative at the two endpoints. The exact rational cardinal-angle test returns $|e-f|/(e+f)>10^{-6}$ (approximately $2.4673251\cdot10^{-5}$). A common reference value $s>0$ for which both lengths squared lie in $[(1-\eta)s,(1+\eta)s]$ requires this ratio at most $\eta$. This excludes one ppm even allowing a new reference. The upper estimate is for this finite object only.

Uncommitted report ZIPs by section with SHA256

- 16524845776  56fc867819c423ca2da1f5c8d3c15ac4700cfb43748d79df1a7bfa80656bcae4
- 16524761061  737668f455eb6c4f85f42279a213eadd2eb0e5683fed081d2f167a82aa288312
