# R3225. A cubic pressure correction between the direct and autonomous positions

**Proved.** Use R3221 at and after the exact direct clock $t_{11}$ of R3205. Extend its accurate neighborhood at that clock to the left as far as
$$
 u=.669087146256279,
$$
a stored binary64 time. All twenty-four R3205 positive positions remain. On the new interval $[u,t_{11}]$ every direction at every point has relative Gram error below $.01$ ppb on the same R2698 metric $g'$. The marked half-distance decreases strictly from above $.92028966128$ to below $.91886892138$. Initial position, both R3082 amplitude bounds, continuity in spatial $C^2$, full-time maximum below $8.572$ ppb with the R3358 exterior and below $20.18$ with the R3217 exterior and full-time reach $>.3307>.1D'_0$ hold simultaneously. Accuracy on all remaining times is open.

## The cancellation used for the cubic

Let the two prescribed ends be $Y$ and $Y+D$. At a fixed reference unit tangent use the corresponding lower-case letters for the evaluated differentials. Put
$$
 X(x)=Y+xD+x(1-x)U(x),\qquad 0\le x\le1.
$$
For $e_F=|dF|^2-1$ in this direction the exact identity is
$$
 e_X=(1-x)e_Y+x e_{Y+D}+x(1-x)H,\qquad
 H=2\langle y+xd,u\rangle+x(1-x)|u|^2-|d|^2.
$$
This isolates the quadratic deficit of the secant. For either sign $\sigma$ and threshold $\tau$, put $a=\tau-\sigma e_Y$, $b=\tau-\sigma e_{Y+D}$. Where $a,b>0$, enough to stay strictly within that sign's threshold is
$$
 \sigma H<(\sqrt a+\sqrt b)^2 .
$$
Indeed $(1-x)a+xb-x(1-x)(\sqrt a+\sqrt b)^2=((1-x)\sqrt a-x\sqrt b)^2$. The coefficient on the right of the criterion is the largest constant possible from these two endpoint deficits alone, by taking $x=\sqrt a/(\sqrt a+\sqrt b)$. This argument is pointwise. Neither a common maximizing material nor agreement of the endpoint errors is necessary.

In the search solve for $H$ close to zero at $x=1/3,2/3$, independently. Use the full symmetric forms for every test label, with projected linear solves in the 553104-coefficient position space of R3181, keeping the mark functional of the correction at zero during the linear step. The factor $x(1-x)$ is divided out algebraically. The linearly interpolated $U$ gives a cubic in position, encoded by the two interior additive Bernstein controls below. The whole-domain proof tests the actual signed forms of $X$ directly and does not require the search residual to vanish.

## End maps from exact positive powers

Let $Y=F_{11}$ be the direct map of R3205 and $\mathcal Y$ the complete R2698 maps at $.697,.622,.703125$ in this order. For a row of weights and spline controls write
$$
 \Phi(W,Z)=\sum_{\nu=1}^3W_\nu\mathcal Y_\nu+AZ
$$
with the R3181 clamped operator $A$. All stored entries denote exact dyadics and archive indexing starts at zero. Take the map at $e$ from R3193 (the end of all eight cubics in the order of generation). Add $\Phi$ of every positive-power pair of the following archive rows, summing the six columns of each row.

Archive | Rows
---|---
[16652734070](https://github.com/Rogerhu12/math-research-public/actions/runs/49053062741) | $0,1,2,3$
[16658159260](https://github.com/Rogerhu12/math-research-public/actions/runs/49065210471) | $0,\ldots,k-1$

Call the resulting sum including the initial map at $e$ the position $Q_k$, for $k=14,16,18$. The verifiers check the ZIP, report and NPZ hashes of both archives, respectively

    974a0533e001064764c2e311167a016b9cde3e90e99b3e060998b9e9244a1a31
    68cf5c00fa63cceea554d41ab905053409e2a18a666cc938e5add139b22774e5
    b9cbd7c123a4aa743e6c3b5081478e49f2da57590c4f878ca8e2419df104b6c2
    3895d6a96b71e2f4218a515b80945992b52140eb5f733da7ea07e43bfbe818da
    37c791e3e51299142600140fbfa38710d183c3576d6f63012231826f610d39d0
    e5f0b665a3f10196b46656dd26850bb8cb53e14032dd96a8f61474d2589a4288

Use the normalized clock $z=(t_{11}-t)/(t_{11}-u)$. On the three intervals bounded by $0,1/6,3/5,1$ let $x$ run affinely from zero to one in each. On the first use $D=Q_{14}-Y$ and
$$
 U(x)=3A\big((1-x)B_1+x B_2\big)
$$
with the two rows of the array B14 from [run 49091526918](https://github.com/Rogerhu12/math-research-public/actions/runs/49091526918), artifact 16669428559. ZIP, report and NPZ SHA-256

    f1befdd588bb676810efa7a2106e4a8ddda3f90780226b8aa27d0e77f2594632
    dc94fb9290998b893f72694e514b84cc340f32c064a992fee63dfba389e89e23
    f7084eeb26d907e82b74c6c3c8611b6f54545b544878e77886ea4cb99f3bd5bc

On two held grids of 3385607 labels each the sampled maximum squared differential difference of the ends exceeded $187$ ppb. The cubic cost estimates over the eight time subintervals were below $.009398,.009454$ ppb respectively. The endpoint difference is retained in the solver and in the verification.

On the remaining two intervals use $k=14,16$ respectively. Write $H_i=\Phi(W_i,Z_i)$ from the first five positive-power columns, indexed $0$ through $4$, of rows 4 and 5 respectively of [archive 16665315729](https://github.com/Rogerhu12/math-research-public/actions/runs/49083425127). Use
$$
 Q_k+\sum_{i=1}^5 x^iH_{i-1}
 +x^6\left(Q_{k+2}-Q_k-\sum_{i=1}^5H_{i-1}\right).
$$
In particular the stored sixth power is immaterial. ZIP, report and NPZ SHA-256

    63cfba3be792a3de3fc5108217e1e31e456a113156015a5b2db68fe48459983a
    da67e41399c5115f0311594e8df1e0e89fbdcb30fb1b35e24dd24f2b75024670
    554e1681e3146b4de477b5e02c3a9569b94ce6ff4eaf45ce6f558468b41152e2

All joins are exact in the material coordinates. No use is made of the intermediate archived trajectories between the prescribed maps.

In the independent check [run 49096850325](https://github.com/Rogerhu12/math-research-public/actions/runs/49096850325), phases $.317,.863$ each used 3385607 labels. The two last prices are below $.009864,.009885$ ppb across both sets. This check alone would not justify using the earlier rows. For example the price for the archived step from 13 to 14 at phase $.863$ exceeds $.010013$. The direct cubic avoids this entire step. SHA-256 for the two held reports in phase order

    6a7bf2e1c0dd5d533c551190dacb8d9292d3dc143b37c1a5a14b90a934747739
    d105fdea0af31c3fa11c68811d3a82aefb2e75c6e97fd97f1bc4cdea9bc0e7b1

## Whole sphere and full time

Use R3193 with degrees $3,6,6$ on the three pieces. For a degree $n$ convert $x^k$ by the coefficients $\binom{i}{k}/\binom{n}{k}$ at $i=0,\ldots,n$. Use the R3189 time stride with the R2698 radial truncation, integer rounding, interpolation costs and $2\cdot10^{-5}$ reserve. Apply both signed tests at $10^{11}$ on the $1278+834$ cells with full time Bernstein products, using midpoint subdivision on demand. The two-jet conversion uses the finite cosine series of the Bernstein weights, with the R3193 truncation and export bounds and $6\cdot10^{-6}$ reserve at $3.02378$. For speed take $n$ times the differences of the marked half-distances on successive Bernstein controls.

Piece | Gram margin | Shoulder stretch, margin | Disk stretch, margin | Mark speed per piece above
---|---:|---:|---:|---:
Cubic | $.0000030383$ | $.21735,.00033683$ | $.70740,.36079$ | $.0002465243$
First sextic | $.0000070421$ | $.21714,.00008505$ | $.70740,.35943$ | $.0005871077$
Second sextic | $.00000022394$ | $.21714,.00018656$ | $.70740,.36068$ | $.0005871077$

For support compare the cubic to R2151 at the binary64 rounding of $t_{11}$. On each sextic use two equal subdivisions and the R2151 time $.697+(.622-.697)v$ rounded to binary64, taking $v$ at the midpoint of the corresponding half in the progress intervals $[.3466796875,.3583984375]$ and $[.3583984375,.3701171875]$. The R3193 absolute sums for the changes of position and the two chart differentials give bounds $.000419,.001639,.002662$ respectively. This fits the support test since the tangent lower bounds $.22777,.86250$ give normal sines below $.00720$, hence normal distances below $.00721$. With the R2694 constants even
$$
 .11476-.000419-(1.987947+2\cdot .3308)\cdot.00721>.095
$$
remains.

[Cubic verifier](https://github.com/Rogerhu12/math-research-public/commit/33c337addf6c63464c987a9bdb85cbc9a506877c), [run 49099408461](https://github.com/Rogerhu12/math-research-public/actions/runs/49099408461), and [sextic verifier](https://github.com/Rogerhu12/math-research-public/commit/4b96b89f5aab37c467d43d863b73b21bfa7f43dd), [run 49101045616](https://github.com/Rogerhu12/math-research-public/actions/runs/49101045616). Report SHA-256 by piece group, shoulder then disk within each group

    c5d48b770fd03de01b6863ccd56cc7bc5279659493cdb9510e602893e2a8878f
    3ada9182fab3abc1bce6249982725b13343fdafbb35dc04108523a55320077b3
    ca07edae16ffcb8284c29298f280f297b173794139f2381dda6588a66c16c95c
    07a3ad767df73424c7b5714c3ed7ec9802377efbf0383c8be7134f680ff68140

## Full attachment

Use $f=.6690871239045372$ as stored. On $[f,u]$ interpolate affinely from the actual B position $Y_R(f)$ to $Q_{18}$ with R3198 labels at the same fraction. The time $f$ is the last lower iterate of 39 bisections between the stored $2/3$ and $.694$ against the half-distance of $Q_{18}$ plus $2^{-26}$, and $u=f+3\cdot2^{-27}$. By ball arithmetic the marked half-distance decreases here at a speed between $.66666703$ and $.66666704$. Off the replacement retain R3221, with the same B position on piece 14 available before $f$.

Apply the R3181 attachment tests, with the differences taken by subtraction of all position coefficients including the two native and spectral bodies. The first three columns after cell count are upper bounds. The last two are lower bounds on the full chord including R2778's final $6\cdot10^{-6}$ reserve.

Chart | Cells | Position | Differential | Hessian | Stretch | Signed margin
---|---:|---:|---:|---:|---:|---:
Shoulder | 1278 | $.000000205$ | $.000007105$ | $.000524$ | $.217519$ | $.0010457$
Disk | 844 | $.000000027$ | $.000007451$ | $.003247$ | $.81765$ | $.36518$

The nonlocal bounds follow by adding the changes to R2798 within R3157. The signed test $g-2\cdot10^9(dD)^TdD>0$ holds on both full charts with $D=Q_{18}-Y_R(f)$ and $g$ the B metric. Thus R3193 applies to the price of the entire chord with the same variance bound, giving below $12.191$ ppb before transport and $20.18$ including the label cost. Relabeling preserves the two marks and all images.

[Attachment verifier](https://github.com/Rogerhu12/math-research-public/commit/2f651b568c5cfa109eac4fc1ddc7ef116356bc5d), [run 49088358388](https://github.com/Rogerhu12/math-research-public/actions/runs/49088358388). Report SHA-256 in chart order

    112d5f73d756753de4e816d800bd71970279383e4e0c41c5086d6e19ab7946a6
    befa5d24cf5c1a7cc1dbf92603ed885977a63da9b5921c86eaa81f2aa6b2c8d1

The same positions can be used on all R3205 joint levels, with their own exterior labels on the chord. The replacement is disjoint from the four R3218 strips and both improved B windows. It keeps the R3177 core and its common exterior bounds and gives the same R3197 comparisons with the independent witness at $5/8$. All new positions on the accurate interval have common labels and costs below $.01$ ppb on every level.

## On the R3221 moving exterior

Keep the two R3221 connections to the moving exterior $U$ of R3358 at the long accurate interval. At the isolated $t_{10}$ keep both R3205 chords from the center out to width $2^{-57}$ and connect the remaining parts by the same scaled formula as in R3221. The R3205 differences after contraction are below $.000000792,.00001549,.003042$ in table order. Retain the right R3205 connection there in the following precise sense. Keep the same unscaled part of the right chord over the first $2^{-55}$, using $H=F_{11}+2^{-34}(Y_R(t_{11}+2^{-21})-F_{11})$. Its labels are the identity and its full price is below $.01$ by R3205. For the rest use the R3221 scaled connection from $H$ to $U(t_{11}+2^{-21})$. At the left use the scaled chord from $U(f)$ straight to $Q_{18}$. In particular the old connection to $Y_R(f)$ is omitted here.

For the new left attachment the preceding table gives bounds $.000000205,.000007451,.003247$ on the position, regular differential and Hessian relative to $Y_R(f)$. On the right, R3205 gives bounds below $.000000770,.00001867,.003035$ relative to the exterior $Y_R$, still valid for $H$ by contraction. Both meet the R3314 hypotheses $.000024,.0095$ on the two derivatives, yielding its $.00002840,.00981$ after changing to the exterior $U$. Apply R3221's argument at $m=8.572$ at both ends. Thus the global bound, full reach, piece 21 witness and the global drop from R3354 persist with all twenty-four positive positions. This construction also preserves the whole long accurate interval of R3221 and the two small neighborhoods of R3205. No monotonicity assertion on either scaled chord is required.
