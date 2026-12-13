# R3165. A continuous accurate extension to .7084375 through the R2698 position

Interpret binary64 values exactly. Use the stored values $a=.697$, $b=.703125$, $c=.735$, $d=.7084375$. On the fixed R2698 sphere and its induced metric $g'$ the accurate arc now reaches $d$. More precisely, for every real time in
$$
 [.6968020049151551,\,d+2^{-44}]
$$
the moving position has reach above $.3307$ and relative spectral error below $.01$ ppb. Its two opposite material waist points have strictly decreasing half-distance. The left portion is R3157 up to $b$. The addition begins at exactly its R2698 sphere at $b$.

## Position on the new interval

Put $u=(t-b)/(d-b)$, $s=(t-b)/(c-b)$, $r=(c-b)/(b-a)$, $h=r(s-s^4)$. Write $P$ for R2151, $D_j=Y_j-P(j)$ for the R2698 positive displacements, and $A$ for the physical spline map with 553104 coefficients on the final grid. Use the stored nodes $0=\xi_0<\cdots<\xi_4=1$ of archive 16647402696 as exact dyadic numbers, and let $L_i$ be their Lagrange polynomials. Use the fields $Z_i$ with identifiers $2i$ in archive 16628415426 and $V_i$ with identifiers $i$ in the new archive. The added motion is
$$
 \begin{aligned}
 X(t)={}& P(t)-hD_a+(1+h-s^4)D_b+s^4D_c\\
 &+\sum_{i=1}^3\sum_{j=1}^3 r^j(s^j-s^4)\frac{L_i^{(j)}(1)}{j!}A Z_i
 +\sum_{i=1}^4 L_i(u)A V_i.
 \end{aligned}
$$
It is the position quartic fitted over the rational background. No matching of time derivatives is used.

[Position solve](https://github.com/Rogerhu12/math-research-public/actions/runs/49001676943), ZIP `70150a5f799858c63f4fa5a1310fbb929549cd1a3dd0af107ac53f552dbdd08b`, NPZ `3aa6d06e47f9122606666a2527c22e28b7bac660ff15c385a6be14306151fab8` and report `57b9cae6761f8f3f8dfebe7186370f6d1a13df47bed1869a8fffa94c5a834811`. Two separate dense grids gave below $.00398$ ppb. The following estimates concern all labels, directions and intermediate times.

## Metric

Interpolate the background at $u=j/n$ with $n=16$, retaining the exact correction. For each rational scalar weight $f/D$ use a positive lower Bernstein coefficient of $D$ and the largest absolute Bernstein coefficient of $f-DI_n(f/D)$. Sum the resulting bounds. To pass to tangents multiply by the sum of the control gains and $\sqrt{2}/.20$ from R2159 and R2798. The native radial gains use the five derivative controls of each quintic, including the seam conversion. For the disk angular entry use radial differentiation from the vanishing value at zero, then multiply by frequency. Spectral radial gains use the coefficient masses with multipliers $j^2$ in the Chebyshev basis and the actual interval factors. For the disk polynomials the change of basis is integer arithmetic followed by a power-of-two divisor. The resulting interpolation error on any $g'$-unit vector is below $1.261\cdot10^{-18}$.

Use exact rational conversion to degree-$n$ time Bernstein controls. With $A_i$ their spatial differentials the degree-$2n$ Gram controls are
$$
 G_k=\frac{\sum_{i+j=k}{n\choose i}{n\choose j}A_i^T A_j}{{2n\choose k}} .
$$
Test $g'\pm115\cdot10^9(G_k-g')$ on the entire material sphere. When necessary subdivide both signed forms together by midpoint de Casteljau. The leaves cover the parent exactly. Positivity on every control passes to every time by convexity. Each spatial control uses the R2698 power truncation below $5\cdot10^{-20}$, integer rounding within $2^{-84}$, mass below ten per tangent component and stride 367. The normalized weights of all ordered pairs sum to one also after subdivision, so the same $2\cdot10^{-5}$ reserve after both interpolation costs covers the polarized products. There were no open cells on the common 1278 shoulder and 834 disk cells, with final margins above $.000008292$. With $\epsilon=(115\cdot10^9)^{-1}$ and tangent error $\delta$, the true error is at most $\epsilon+2\sqrt{1+\epsilon}\,\delta+\delta^2<8.696\cdot10^{-12}$.

[Metric verifier](https://github.com/Rogerhu12/math-research-public/commit/d693e340053f8a22ea79422fc6f96ed84afe1327) and [run 49046865024](https://github.com/Rogerhu12/math-research-public/actions/runs/49046865024), parts 0 through 7. SHA-256 of the reports in order

    9cc66a1a211fd65fc2800aa0412a84a50d038b4922fcc0a4ffdc38de1245bb4b
    4404e1957f69713e40809cace57f42d1856cf74a9b01132ef1a7f09e1c373024
    696697993749178eea7ff1afe3da59a1a16b17c9ae91bd4bdd12f957275de612
    5ee1caaa4ee8a2fcc82e0af7d9515110049dcc2214b0dfa493750197b75c6615
    251adf391595f8ba89a9a4946790951cc776e6a25fdd44cdbfa8c6031ef1367a
    4b85af29bf3065a9e4d15b49a452a1c0bfbc56fb0aab47e66e59147d88d2b32d
    ebe239537ce87898977ae00b628e9ebdfb4522766f9ea547626c8e2a31739d52
    57c85793bd924f3cc0d911e23826ab52c9a7780d1f3f3245e721b35a77a8a370

## Tube and two moving points

Apply the R2778 spatial two-jet calculation with degree 32 in time. Bound the rational coefficient remainder directly by Bernstein conversion of numerator minus interpolant times denominator. The sum of errors is below $10^{-45}$. The checked native knot spacings exceed $10^{-6}$ and the seam-adjusted quintic controls are below $10^9$. Two differentiations, including the polar cancellations as in R2778, cost below $10^{30}$ after summation over all modes. The raw spectral jet masses before interpolation are below $10^{25}$. Convert the global spectral coefficients as in R2850 and keep 31 radial powers before the disk scaling. The discarded mass is below $5\cdot10^{-13}$. The added ten displacement columns have time coefficient mass below 500 together and component masses below 100. The checked exports and the contractions with these ten columns fit the R2778 bounds with $6\cdot10^{-6}$ final reserve.

Subtract the radial, angular and time-angle interpolation errors for each curvature sign at $k=3.02378$. The chartwise singular values and remaining signed margins exceeded $.21624,.001331$ on the $1234$ shoulder cells and $.81765,.30373$ on the $812$ disk cells. The displacement and the two regular differential norms over $P(t)$ are below $.000102,.00101,.00281$ respectively by combining the two differential column bounds $(.000232,.000974)$ on the shoulder and $(.000976,.002624)$ on the disk in quadrature. These fit R3157. Hence the R2694 support argument yields embedding and the same focal reduction. At the marks compute the horizontal cosine sum with the true rational terms. After reduction to a common numerator and denominator, enclose the derivative by Bernstein division on eight equal intervals. The half-distance decreases from between $.89769674$ and $.89769675$ to between $.89418976$ and $.89418977$ with speed in $(.657960,.662304)$.

[Two-jet verifier](https://github.com/Rogerhu12/math-research-public/commit/216f564f5e348bb282d41f97739d666aa09673e3) and [run 49054791724](https://github.com/Rogerhu12/math-research-public/actions/runs/49054791724), parts 0 through 5. SHA-256 of the reports in order

    0386c12899037a29d2b588af5e8ccfd3de0943786a123b88177d77473dd417ad
    04c6b5372f11ac8f1d75dce239a2a2dc6244cbe3c51d5b38f3ace87851015a16
    55334e92e174ecaff51c362d182d697af5f519bcc0a98369ee8c196ad8eef421
    a7907a2d015bf2449a50da4f558f97e05e33b7696d6aca9125125cfaf1690696
    29e3ee10a94e74425bea1c1697d77048bfa51c74e669b5c19f8de1e25cdee6e4
    6e09d333b4819b986360c4966e850be2ea92747b49f57cd7f4461863c3753fc3

## Rejoining the whole movie

Keep the left R3157 connection with R3162 relabeling. Replace the right one by the straight chord
$$
 M_s=(1-s)Y_R(f)+s X(d),\qquad
 f=d+2^{-26},\qquad t=(1-s)f+sd .
$$
Use the R3162 change of material labels with fraction $\rho=\min(1,s/(1-2^{-18}))$. The change is the identity on the intervening accurate arc. Leave the R3161 motion unchanged beyond $f$. Thus all fifteen prescribed maps, the R3126, R3153 and R3161 accurate neighborhoods at the later times with their respective bounds, and both endpoint displacement bounds are retained.

Let $D=X(d)-Y_R(f)$ before transport and let $g$ be the original B initial metric. Directly combine the two R2151 weight vectors with opposite signs, merging the displacement controls on identical knots. The two endpoint representations are exactly those above and of B piece 16. On the common 1234 shoulder cells and 812 disk cells, the position, differential and Hessian bounds for $D$ in regular frames are
$$
 (5.965\cdot10^{-7},.00001567,.001214),\qquad
 (4.100\cdot10^{-8},.00000718,.003509).
$$
These are sums of absolute powers and harmonics followed by Euclidean component norms. The mixed entry counts twice in the triangle sum for the Hessian. On positive disk cells use $(c/r_{\min})^j$ at order $j$ to undo the scaling by radius divided by midpoint $c$. The R2710 discarded mass below $10^{-18}$ per mode, the relative $2^{-52}$ plus absolute $2^{-130}$ exports and the positive sums fit the displayed rounding. Separately use R2698 on $g-2\cdot10^9(dD)^T dD$ with the same $2\cdot10^{-5}$ reserve as above. It is positive throughout, so $10^9 |dD v|^2<.5$ on every $g$-unit vector.

Adding the differences to R2798 at $f$ fits R3157 for the nonlocal support. The relative differential bound for $D$ on every segment metric is $.000023$, by the B error below $16.2$ ppb and the triangle inequality. Both Hessian norms are below $400$ by R2778, the displayed change and the disk scaling. Even taking the worse of each chart's bounds, the R3010 second derivative price
$$
 3.02378(.00001567)^2+.000023(.003509)+600(.000023)^2 < 5\cdot10^{-7}
$$
is absorbed by the B endpoint contribution since R2986 gives margins above $.0000654$ and $.2204/(17/16)^2$. This proves both curvature signs along the entire chord. Relabeling preserves the image and therefore the reach.

At the two opposite marks the half-distance falls by more than $9.829\cdot10^{-9}$ along this chord by direct ball evaluation. The marks are fixed by the relabeling as in R3161. The left chord keeps the strict pretransport decrease in R3157 by the same argument.

Use $12.19$ ppb from R3166 at the exterior endpoint. As in R3161, allowing for $0\le\rho-s\le s/(2^{18}-1)$, the price in ppb before relabeling against the moving initial metric is below
$$
 \frac{12.19(1-s)+.00870s+.501s(1-s)+168s/(2^{18}-1)}{1-1/6000000-10^{-14}}<12.191.
$$
Here $.501$ includes the initial segment variance. The R3166 transport cost is below $9.6025$ ppb. Including the product term and using R3161 elsewhere gives a price below $21.80$ ppb throughout the whole motion, with reach above $.3307>.1D'_0$ and continuity into spatial $C^2$. For $1-s\le2^{-18}$ the labels are unchanged. Against $g'$ the B endpoint costs below 185 ppb and the price on this terminal stretch is below $.00870+186\cdot 2^{-18}<.01$ ppb as in R3161. This proves the stated interval including $[d,d+2^{-44}]$. The remaining time domain still needs a uniform tolerance proof.

[Direct difference verifier](https://github.com/Rogerhu12/math-research-public/commit/fdb8a6dac8567b7898545d277e9ff9f3cb6230c3) and [run 49052057983](https://github.com/Rogerhu12/math-research-public/actions/runs/49052057983), parts 0 and 1. Report SHA-256 in order

    074d530d5438ba674245850b0ceec5d3a37c6ffa1e35394c3a85b9c18cf5ac36
    53977aa7fbe8e51d0ce02dac6b71ef93789125357af63bbd59ab73b434ff3c76


