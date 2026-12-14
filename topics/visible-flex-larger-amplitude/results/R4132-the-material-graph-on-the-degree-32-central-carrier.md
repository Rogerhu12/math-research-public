# R4132. The material graph on the degree-32 central carrier

Use R3524 pressure on R3719 piece 36, without the scaled patch. Apply R3924's graph for this arc and the same material inverses and smoothing. The curvature proof of R3924 remains valid since it already charges the patch by absolute values. On the images of the seven strips numbered $66,26,111,0,196,818,1045$ from zero in SEQUENCE at all angles and all times the resulting price in ppb is below $.38488$.

In [49353130260](https://github.com/Rogerhu12/math-research-public/actions/runs/49353130260) take second half then first. Use the R3736 exact Bernstein numerators of degree 64 for $10^9(g_{\rm mov}-g_B)$, with the initial Gram and both differential series, on the union of R3719, R3524 and graph radial strips. On these strips the R3719 tangent degrees after trimming are at most ten. CENTRAL_RAW gives masses below $6,5$ for numerator and tangent per row. Use the time tail and rounding charges of R3736. For the second jet, apply Markov in radius to the tangent error **before** trimming, with factor $2\cdot119^2/w$ on width $w\ge .00006$, and angular Bernstein with factor 183. The tangent clock error before trimming is below $6\cdot10^{-38}$ by PHYSICAL_RAW_TAIL $<2\cdot10^{-38}$ and chart stretch below three. For the trimming also sum the derivative-weighted tails directly as in R4048. These are below $10^{-15}$ by NUMERIC_RESERVES.

For degree $n$ let $u$ be the Chebyshev argument on the half in increasing time order. Convert Bernstein data to Chebyshev using the exact integer coefficients of
$$
 B_j^n((1+u)/2)=
 {n\choose j}(-1)^{n-j}\frac{(z+1)^{2j}(z-1)^{2n-2j}}{4^nz^n},
 \qquad u=(z+z^{-1})/2.
$$
Thus take Laurent coefficient $k$ twice except at zero. The row sums are at most two by the positive partition on $[-1,1]$ and the cosine coefficient formula. Each output row therefore has additional mass error below $4\cdot10^{-14}$ times its input row mass bound, with the same rule for derivative-weighted masses. Use R4068 compression except that all 20 radial powers of the numerator are allowed.

In time take the union of the 14 pressure and 20 material clocks including the two ends. Take both affine weights by exact clock ratios rounded after division. On each subinterval use Lobatto degree at least 24, at least the retained numerator degree, and greater than the retained tangent degree. The run checks both weight and time basis errors against Arb, below $10^{-14},10^{-11}$ respectively. The second jet uses the uncompressed tangent as in R4036. BASIS4132 checks all material radial basis rows against R4064 at degree 20. Use R4064 for angle. Physical angles take the same 288 intervals with degree 18 as R4036. R3540 now uses $b<.500$ for the old Gram and $b<.250$ for the mixed part, so allow $10^{-7}$ on these tails.

For the additional graph price apply R4068 on the whole actual subinterval. In time write the old half-coordinate as $a+bv$ with $|a|+b\le1$, $0<b<.2000002$. For an ellipse parameter $\rho$ and $r=(\rho+\rho^{-1})/2$ use $\cosh(k\,\operatorname{arcosh}(1+.2000002(r-1)))$ on a time mode $k$. Indeed any $v$ on or inside that ellipse obeys
$$
 |a+bv+1|+|a+bv-1|\le 2+2b(r-1).
$$
This bounds the supremum by the cosine formula on the larger ellipse. Here one uses the ellipse **supremum** in time in place of the power mass. The initial denominator is constant in time. To bound the discarded Chebyshev coefficients, their sum above $n$ is at most $2M\rho^{-n-1}/(1-1/\rho)$ by contour integration, so use the geometric factor as well.

Use R4036 and R4068 throughout for the nonlinear samples with the following reserves. 

Here are sufficient bounds, verified by ROW_MASSES. Use, before rotation, tangent mass below 100 and second derivative mass below 1000 per row, and after rotation total masses below 60 and 1000 respectively. The second derivative mass counts the derivative-weighted first column and the two angular derivatives of the tangent columns using physical frequencies. Use exact division by the local radial half-width $d$ for its definition. Around the binary64 exports the recorded masses enlarged by $10^{-8}$ relatively suffice for the same rounded entries. Take $d>2\cdot10^{-25}$. In particular the Markov charge from the clock approximation for the second derivatives is below $8\cdot10^{-9}$. Here the degree of the position, hence of its derivatives, before the computational trims is at most 119. On the first-column series that enters $xx$, the $j$-th radial power must be weighted by $j/d$. If $d<10^{-10}$ in a subsequent use, require NARROW_JET to check by balls that conversion with this weight costs below $10^{-9}$ per Bernstein row, before rotating in time. For larger widths the ordinary relative rounding applies termwise. For time Bernstein rows the conversion and trimming are paid once, by convexity, separately from the calculation of the binary64 interpolant.

Use R3736's pre-interpolation cost and the compressions of R4084. Keep $.00012$ before interpolation on the signed price, $10^{-5}$ for angle dilation, $10^{-6}$ for aliases. By the transform bound above the rotation costs at most $33(4\cdot10^{-14})$ times the relevant pre-rotation bound per tangent or second derivative series and $65(4\cdot10^{-14})10^5$ for the old numerator. For evaluations allow $2\cdot10^{-13}$ of the respective masses besides the $10^{-11}$ clock error. Indeed each spatial contraction path has fewer than 1200 roundings including the power tables, and the time series have at most 65 terms. Thus take $10^{-9}$ for the tangent, $2\cdot10^{-6}$ for the numerator, $10^{-7}$ for the second jet. In the last allowance include also the preceding trimming and clock charges, and the pressure errors on restoring the Hessian as in R4036.

For the old signed part, the pressure row is now the nonnegative two-entry interpolation with sum one. Allow $4.2\cdot10^{-8}$ on each pressure differential entry at a node by R3740 and the weight checks. With the pressure differential bound $1300$ in nanounits (R3524, also the initial pressure) the nodal price allowance besides the old numerator is
$$
 6\sqrt6(2)(4.2\cdot10^{-8})+4(1300)10^{-9}+10^{-7}<.000007.
$$
For the graph part apply R4036 with the indicated jet and field bounds, using $.000035$ per node. Indeed if the largest unscaled field control is below 24 (here below $5.13$ by R3924 MATERIAL_COEFF), R4064 gives at most $3\cdot10^{-11}$ times that control for each component value error and $2.7\cdot10^{-8}$ times it for a derivative. Thus allow $1.1\cdot10^{-9},1.3\cdot10^{-6}$ on values and derivatives even for the two-component field, in nanounits. The first-jet error of $2\cdot10^{-9}$ gives unit normal error below $2\cdot10^{-8}$. With velocity bounds $1.21,40.1$ and height and gradient bounds $10.01,1001$ in nanounits, the nodal cost of the tangent term in R4040 is below
$$
 6\big(3(1.3\cdot10^{-6})+8(1.1\cdot10^{-9})+40.1(2\cdot10^{-9})+1.21(10^{-7})\big)
 +4\cdot10^{-9}(3(40.1)+8(1.21))<.000026 .
$$
The remaining terms cost below $.000007$, by $2(10.01)(10^{-7}+8(2\cdot10^{-8}))$ plus $16(1.1\cdot10^{-9})$, the derivative-square error below $10^{-11}$ and $10^{-6}$ for the denominator replacement. Use R3964's cardinal estimate at degrees $20,18,64$, giving individual bounds $2.92,2.86,3.70$ and product below $31$. This leaves
$$
 .0019-.000131-31(.000009+.000035)
$$
for the arithmetic following interpolation.

For the time transform the measured output entries below six imply input entries below 400. Indeed the exact inverse has row sum at most 65, the forward absolute row sums are below $2.01$ and the forward roundoff per coefficient is below $5\cdot10^{-14}$ times the input maximum by 140 roundings. Thus this step has uniform polynomial error below $1.4\cdot10^{-9}$. Either price test fits $.0002$ for postprocessing. In the moment test of R4128 there are now at most $65\cdot21\cdot19$ modes. Use $6(2.01)^2$ per numerator coefficient as there and $2.5^3$ for the filters. With at most 300 roundings on each path the grid evaluation error summed over the three entries is below $.000002$. The analogous denominator grid allowance is below $10^{-8}$. Apply the moment bound directly to the computed coefficients, accounting for the two further transforms as in R4128. The smaller-eigenvalue checks hold on both signs. For the R3800 Hessian and phase alternative the absolute masses of the positive curvature-error terms need only their relative rounding enlargement, and in the time lift use the same 65-term and absolute row estimates with $s-h_g>.02$.

 The computed interpolation polynomial can be bounded by the phase and second derivative test or independently by R4128's tenth moments at $(36,42,\max(96,3n))$ on each coordinate block with the same numerator allowance. The COMPLETE_GRAPH readings before R3580 and R3924 conversions (divide by $1-2.2\cdot10^{-9}$ and add $.00018$) are below $.384694,.369144$ respectively.

SHA-256

    4156ea65a54653c2662beab07dd55e26333f8786ca90aae9386ea155fcc2b56e
    6c26021b46b2f269f8f1886060d75532c1e28b8afc42b0f3978256dabe27296f
