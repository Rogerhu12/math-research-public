# R3193. An autonomous thick left extension on the twenty-two-position sphere

Keep all twenty-two R3189 positive maps, the same initial map and induced metric $g'$, and both R3082 endpoint displacements. Put
$$
 a=.697,\quad b=.703125,\quad
 f=.692271845143987,\quad e=.6922718674957288,\qquad
 r=m+2^{-34}
$$
with binary64 decimals and the R3189 midpoint $m$. There is a continuous path in spatial $C^2$ of embeddings with reach $>.3307>.1D'_0$ throughout $[0,1]$ whose maximum relative spectral error in ppb is below $20.18$ on $[0,1]$ and below $.01$ on $[e,r]$. On the new portion $[e,a]$ the half-distance of the two fixed opposite waist marks decreases strictly from between $.90487808$ and $.90487809$ to between $.90174683$ and $.90174684$. Together with R3189 this proves strict decrease on all of $[e,r]$. In particular the same two material marks lose more than $.01768$ in half-distance there. The earlier and later portions still require tolerance estimates.

## Positions

Use the three **full** R2698 world maps in the ordered vector $Y=(Y_a,Y_{.622},Y_b)$ and the final clamped quintic field map $A$ with 553104 coefficients. Take $W,Z$ from the archive below. For $0\le j<8$ and $1\le k\le3$ put
$$
 D_{jk}=\sum_{\nu=1}^3 W_{jk\nu}Y_\nu + A Z_{jk}.
$$
Use the archive's positive power columns, taking the last index of $W$ in the displayed order. In particular do not use rounded zeroth columns to transfer the endpoints. With $v=8(a-t)/(a-e)=j+s$, $0\le s\le1$, set
$$
 F(t)=Y_a+\sum_{i<j}\sum_{k=1}^3D_{ik}+\sum_{k=1}^3s^k D_{jk}.
$$
Every scalar and control entry is interpreted as an exact dyadic. The two definitions at a join then agree identically. Spatial smoothness follows by the fixed constraints and the common charts. On $[a,r]$ retain R3189 exactly.

The time variable above runs opposite to the order of the archive. Each new direction was solved in the current physical tangent frame with the waist variation of the free coefficients constrained to zero. The forcing terms include the existing Gram residual and the quadratic products of lower orders. The verification uses the resulting positions directly.

[Eight-step solve](https://github.com/Rogerhu12/math-research-public/commit/8aa664ae1675ccfd1a7714751bcc6f9741058e18), [run 49040404728](https://github.com/Rogerhu12/math-research-public/actions/runs/49040404728), artifact 16648878213. ZIP, report and NPZ SHA-256

    45c7f96c18421ed23348c35d656ee8e4073dcb40ef3419d629d33eb05924f32e
    dcae29aee9cde65089eec029914be7b9c34075add46f1ad07d8f168595f99f3b
    14cb40a1cff7a4958d161e4c3a01d38d54393d11a1fd455b9e41c665fac9752e

## All labels, all intermediate times

Change each cubic to Bernstein form by rational inversion on $0,1/3,2/3,1$. For $U_i$ the resulting differential controls use
$$
 G_k=\frac{1}{\binom6k}\sum_{i+j=k}\binom3i\binom3j U_i^T U_j,\qquad 0\le k\le6.
$$
Test both signs $g'\pm10^{11}(G_k-g')$ on the complete R2698 partition. Apply the same radial truncation, integer rounding and angular convolution, using ordered pairs with their exact binomial weights. These weights are nonnegative and sum to one, so the tangent mass bound ten, tail below $5\cdot10^{-20}$ and rounding within $2^{-84}$ suffice with the same $2\cdot10^{-5}$ reserve. If required subdivide both signs together by exact midpoint de Casteljau. Positivity at each leaf control proves the result on the whole closed leaf by convexity. At the two waist marks take the horizontal cosine sums on the actual maps. Three times each successive Bernstein difference bounds the velocity by the convex hull property.

For the curvature test use the same controls of the physical tangent and Hessian. At $s=(1-\cos\theta)/2$ the cosine coefficients are given by the rows
$$
 \frac1{32}
 \begin{pmatrix}
 10&6&6&10\\
 15&3&-3&-15\\
 6&-6&-6&6\\
 1&-3&3&-1
 \end{pmatrix}.
$$
Use R2778 for both signs at $3.02378$ with the scaled disk columns. Here there is no time tail. For each harmonic and jet the radial sum discarded beyond degree 24 is below $10^{-18}$. The exports cost at most $2^{-52}$ relative plus $2^{-130}$ absolute per entry. Each control row has absolute mass below 300 for every scalar component. The four-term dyadic contraction therefore fits the R2778 allowances, with the final $6\cdot10^{-6}$ reserve retained.

The following minima include the interpolation and arithmetic costs. Each row covers four consecutive pieces and all radial cells of the indicated chart.

Pieces | Chart | Cells each | Gram margin | Stretch | Curvature margin | Lower mark speed per local step
---|---|---:|---:|---:|---:|---:
0–3 | Shoulder | 1278 | $.000003211$ | $.21716$ | $.000325$ | $.00039140520$
0–3 | Disk | 834 | $.0005322$ | $.70740$ | $.32323$ | $.00039140520$
4–7 | Shoulder | 1278 | $.000006886$ | $.21716$ | $.0004442$ | $.00039140520$
4–7 | Disk | 834 | $.0021577$ | $.70740$ | $.32661$ | $.00039140520$

For the support argument compare with the R2151 map at the rounded time $a+(.622-a)(2j+1)/256$, separately on each piece. Subtract it at every Bernstein control before taking absolute sums of powers and harmonics and combining world components in quadrature. Restore the disk columns by at most $c/r_{\min}$ on a cell of midpoint $c$ away from zero. The bounds for position, shoulder differential and disk differential are below $.00038,.00156,.00268$ respectively. Thus in R2694 the normal sine is below $.0069$ and the normal distance below $.007$ by division by $.22777,.86250$ on the two charts. The support surplus is at least $.11476-.00038-(1.987947+2\cdot.3308).007>0$. This proves embedding and the focal reduction, since the argument applies independently to each closed interval.

[Full verifier](https://github.com/Rogerhu12/math-research-public/commit/e86d4aae97cdcf7658f97280c56ade89659e5aa9), [run 49052287860](https://github.com/Rogerhu12/math-research-public/actions/runs/49052287860), parts 0–11. Within each group of six the shoulder comes first, then the disk, with cell indices modulo three on each. Report SHA-256

    5c7a073c91e8045c10da12afadc43feb1cdc767077705df662c22c8b6349d43a
    cb204710a3c6c9fa4c98f09d8ed748c98525f1bb7a6b6ea054691f2aac77009b
    7ddfe8bdc37add8edff5af8b81f0952b3cea9dcb3ac295cb505907fa5ecebc28
    44e6812e2e46fa673d6bc9a0d929faccc07680f36ee90bd2e50ee4bf71aac777
    204fec7917345f155dc8d50b4712f40a365fcf0d980002cbe5f599a9c7b15565
    f477b9dc875c2621fffd18d11515b18da1bbecf53c6a01be675ace2b457a2078
    568dc9d7848240228ef367291a9f34113d6269c68fa42f74e2b10088d1676d1d
    1a68b9e8215a2d4c38a075016cbda2b31499722ec706badd4c2056c3b7529af4
    52bdd1871725baf9f0faabd0c277340057946ac7ba380dccada721bfa2a1b2f4
    76b0a2f8e7007f15f59e77df4b96d3f9889defc1ebf423520b7c6cf31c7eb1b4
    b797155265d919e06284979545b822fce93864a1f2bd641fd83e58fc9747b60a
    e4f597000bf97cc9531e89548907a9861e86f095e85e3b4cdf37b5de2e442b6b

## Left attachment

At $[f,e]$ interpolate the actual maps $Y_R(f),F(e)$ affinely before transport. Use the R3198 change of material labels with fraction zero at $f$ and one at $e$. Use the identity labels until $m$ and keep the complete R3189 motion after $m$ and before $f$. The ends match exactly. At the two waist marks the relabeling fixes the labels by the reflection argument in R3161, since the new field obeys the same reflections. The half-distance of the first endpoint exceeds the second by between $1.49011\cdot10^{-8}$ and $1.49012\cdot10^{-8}$ from direct ball evaluation. Thus the marks continue approaching each other throughout the chord.

Put $D=F(e)-Y_R(f)$ and let $g$ denote the initial B metric. Subtract the complete R2151 native weights and spectral controls, and merge the displacement rows on identical grids. The sums of the absolute jet coefficients on the common partition give these upper bounds, restoring positive-radius disk columns as above in each order.

Chart | Cells | Position | Differential | Hessian
---|---:|---:|---:|---:
Shoulder | 1278 | $7.902\cdot10^{-7}$ | $.00002166$ | $.001594$
Disk | 844 | $4.013\cdot10^{-8}$ | $.000005152$ | $.003387$

The same R2698 signed test proves $g-2\cdot10^9(dD)^T dD>0$ everywhere. Thus the squared differential difference on any $g$-unit direction costs below $.5$ ppb. The R3026 chord comparison gives a price relative to the untransported moving reference below $12.191$ ppb as in R3161, taking $r=s$ in its price inequality and replacing $16.2,.006$ by $12.19,.01$ using R3166. The transport costs below $7.9825$ ppb by R3198. Including the product term and using R3198 elsewhere gives the claimed $20.18$ ppb.

For nonlocal support add the displayed differences to R2798 at time $f$. The result fits R3157. On any segment metric the relative differential norm of $D$ is below $.000023$ by the preceding signed test and the B error bound. R2778 and the table give Hessian norms below 400 even after restoring disk scaling. The R3010 second derivative allowance is below $3.02378(.00002166)^2+.000023(.003387)+600(.000023)^2<5\cdot10^{-7}$. This is absorbed by the R3006 piece 14 margins $.00000608,.27843/(17/16)^2$ multiplying the weight of the B endpoint. The other endpoint already passes the same two signs by the full test above. This gives the full chord tube, which persists under the change of material labels.

[Chord verifier](https://github.com/Rogerhu12/math-research-public/commit/e788eb1c505bf3548ed9b5d9c5888192bc4f71c8), [run 49054688275](https://github.com/Rogerhu12/math-research-public/actions/runs/49054688275). The endpoint time $f$ is the last lower iterate of 35 bisections of $[.690,.694]$ against the target half-distance $F(e)$ at the marks plus $2^{-26}$. The chosen times satisfy $e-f=3\cdot2^{-27}$. Report SHA-256

    6c806aea60a79c946e9a308a5077b6dd427db50f6b48988c66450bfccab3480e
    dbd4d1d2bae6a63a228c240eea377f3f3f7b9ea0036e4ced95d046daf69f5d85

## Compatibility with the R3173 joint motions

For the three joint levels of R3189 use the same extension on the left of $.697$, now with their own R3162 relabeling on the joining chord. The entire replacement lies on piece 14, after $2/3+10^{-6}$ and hence off the supports of the R3090 exterior joins. The coarse rule changes pieces 8 and 13, so all three B parents agree on this piece. At $.697$ the same full R2698 position is used on all levels. The joining chord costs below $21.80$ ppb by its pretransport estimate and R3162. Every other new position costs below $.01$ ppb. Consequently both strict decreases in each of the first three R3178 rows persist, and the last row holds on the enlarged accurate interval of this result. Indeed the two lower witnesses on the unchanged core remain, and every added part of the enlarged interval is already below $.01$ ppb on all three levels. All twenty-two R3189 prescribed maps and all three full-time reach estimates are retained.

Alternatively use the final R3218 motion as the third level with the R3198 relabeling on the new chord. The fine whole-time bound is then $20.18$ ppb, since the chord fits this price and the two R3218 window changes lie outside the replacement. Keeping the old joint fine level immediately before it preserves R3218's additional strict global drop above $5.64$ ppb. Indeed its lower witness on the strip just beyond $2/3$ is untouched.

The extra R3181 position, both its attachments and its accurate neighborhood can be retained unchanged at every level because their support is disjoint from the replacement. The R3185 extension is likewise unchanged. The continuous comparison in R3177 still applies because the common exterior bound and the core laws are unchanged. Its comparison at fixed material progress uses the normalized loss of half-distance on the enlarged interval, with common end values and strict decrease at each level.
