# R3181. A twenty-second accurate position with both physical attachments

Take the last R2698 motion in R3218. Keep its initial map, the induced metric $g'$, both R3082 endpoint displacement bounds and all twenty-one accurate positive positions of R3173. Put
$$
 q=.622,\qquad a=.697,\qquad t_j=a-(a-q)j/32,\qquad j=9 .
$$
Use the stored binary64 $q,a$ as exact inputs and keep $t_j$ rational throughout. At every label and direction, the relative Gram error stays below $.01$ ppb on $[t_j-2^{-51},t_j+2^{-51}]$. The motion has reach above $.3307>.1D'_0$ and error below $20.18$ ppb on $[0,1]$. It is continuous into spatial $C^2$ and keeps the full R3165 and R3126 intervals. This leaves a gap from the new position to the R3165 interval.

## Maps

Write $P$ for R2151, $Y_q,Y_a$ for the two full R2698 maps and $D_r=Y_r-P(r)$. With the final 553104-coefficient physical spline map $A$ and row $Z_j$ of the archive below, set
$$
 F_j=P(t_j)+(j/32)D_q+(1-j/32)D_a+A Z_j.
$$
The entire change is between $t_j-2^{-21}$ and $t_j+2^{-21}$. For each of those two exterior times $f$ use
$$
 t=(1-s)f+s t_j,\qquad M_s=(1-s)Y_R(f)+sF_j,\qquad
 \rho=\min\{1,s/(1-2^{-30})\}.
$$
Here $Y_R$ is the physical B motion before transport. Use the R3198 label change at fraction $\rho$. Both exterior times lie inside piece 14 away from the supports of the R3090 exterior joins and the R3157 modification. The labels at $s=0$ agree with the unchanged portion of R3218. At $s=1$ they are the identity and both formulas give the same $F_j$.

[Direct solve](https://github.com/Rogerhu12/math-research-public/actions/runs/49052038536), artifact 16654577993. ZIP, report and NPZ SHA-256

    64efc784c4977722895dd25803e818b8e263b893d4b5466ea192a41f5e8e9717
    0229914e12ca34a85c804bd7c23776ec799f72a98231e9291328975c099a1dfc
    9f155450d00df3b9b35a0984797927f92ac9ff5f0fd54319fd38cded9a367ac4

## Entire sphere and both chords

Use R3153's tests on the material partition containing both endpoint grids. At $F_j$ test both signs of $g'\pm10^{11}(dF_j^TdF_j-g')$ with the R2698 truncation and integer convolution and $2\cdot10^{-5}$ reserve. With $D=F_j-Y_R(f)$ test $g-2\cdot10^9(dD)^TdD>0$ using the original B metric $g$. For both curvature signs at $3.02378$ use the two cosine coefficients of $F_j-D/2+(D/2)\cos\theta$ with the R2778 interpolation charges and $6\cdot10^{-6}$ reserve. The two input arrays for $F_j,D$ have jet masses below 300 per scalar component. Both charts and both complete chords passed. The table gives lower bounds through the curvature column and upper bounds on the physical differences thereafter. The columns for $D$ use the same disk restoration and mixed Hessian convention as R3165.

Chart | Cells | Center margin | Stretch | Curvature margin | Position | Differential | Hessian
---|---:|---:|---:|---:|---:|---:|---:
Shoulder | 1278 | $.00008277$ | $.21748$ | $.00005321$ | $.000000852$ | $.00001435$ | $.001087$
Disk | 844 | $.002783$ | $.81765$ | $.35548$ | $.000000148$ | $.000007095$ | $.003045$

The nonlocal support estimates follow by adding the differences to R2798 at each $f$, within R3157. Thus the curvature tests give the full reach claim. The mark at the horizontal waist has half-distance from its opposite between $.91574727$ and $.91574728$ at the center. Its forward speed of decrease on both chords lies between $.66556170$ and $.66556179$ by the full horizontal cosine sums. The R3198 relabeling fixes these marks by the reflection argument in R3161.

As in R3173 divide the center margins by $2.5,11$ respectively, and multiply by $.01$ to obtain a price below $.01-3.3\cdot10^{-7}$ ppb. On $1-s\le2^{-30}$ the labels are unchanged, and the additional cost is below $200\cdot2^{-30}<3.3\cdot10^{-7}$ ppb. This proves the claimed closed interval. On the full chords use the R3161 comparison to the moving initial metric with $0\le\rho-s\le s/(2^{30}-1)$ and the R3166 exterior price. In ppb the estimate before transport is below
$$
 \frac{12.19(1-s)+.011s+.501s(1-s)+168s/(2^{30}-1)}
 {1-1/6000000-10^{-14}}<12.191 .
$$
The verified squared differential difference costs less than $.5$ ppb on $g$-unit directions, included with the initial variance in $.501$. The R3198 charge below $7.9825$ and the product term give the claimed full-time estimate.

[Verifier](https://github.com/Rogerhu12/math-research-public/commit/e9bc46be7483a87e966e1714d326e49ecff9caa4), [run 49080874907](https://github.com/Rogerhu12/math-research-public/actions/runs/49080874907), parts 0 and 1. Report SHA-256

    578a71b4ed04d7aee5bf01e437d9f54d7c191f6e17c099192ca0c7c13888e3d8
    68b176d1496cf397c204fb313e679104a5d86708c2f4833498824e8719df069d

## Joint refinements

The new position can be kept on all the R3177 motions. Its support lies beyond $2/3+10^{-6}$ on piece 14 where all three B parents coincide. For the R3177 comparisons that use R3198 labels the new chords therefore work unchanged. On the extra preceding fine level of R3173 use R3162 labels at the same fractions. Its charge below $9.6025$ keeps the chords under $21.80$ ppb and the accurate neighborhood is identical. None of the three comparison windows or the R3218 lower witness near $2/3$ is touched. Thus the two joint drops, the continuous comparison on the core, and the additional strict whole-time drop survive with all twenty-two positions.
