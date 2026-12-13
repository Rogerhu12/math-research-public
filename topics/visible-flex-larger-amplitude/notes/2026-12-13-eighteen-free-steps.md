# Eighteen further physical steps and a reusable second-order choice of velocity

This is a numerical continuation from the R2698 map at $.697$ toward its map at $.622$. The endpoint maps of the full movie, its initial map and the initial metric $g'$ remain fixed. On the eighteen new pieces the maximum of the sampled Gram control prices in ppb was below $.009619$ on one held grid and $.009627$ on another. The half-distance of the same two opposite waist marks increased from $.91309759$ to $.92028966$ in this reverse ordering, rounded to eight decimal places. A full domain bound, a tube proof and a left attachment are still required.

## The positions

Let $Y$ denote the ordered triple of complete R2698 maps at $.697,.622,.703125$. Let $A$ be the final clamped spline operator with 553104 independent coefficients. For each row of degree $d$ use
$$
 D_k=\sum_{\ell=1}^3 W_{k\ell}Y_\ell+A Z_k,\quad
 X(s)=X(0)+\sum_{k=1}^d s^k D_k,\qquad 0\le s\le1.
$$
All stored entries denote exact dyadics. Start at $Y_1$. For every new row take the preceding $X(1)$ as its constant term, never a separately rounded copy. The three archives give the following successive rows.

Archive | Rows used, starting at zero | Degree | Array columns used, starting at zero
---|---|---:|---
[16648878213](https://github.com/Rogerhu12/math-research-public/actions/runs/49040404728) | 0–7 | 3 | 1–3
[16652734070](https://github.com/Rogerhu12/math-research-public/actions/runs/49053062741) | 0–3 | 6 | 0–5
[16658159260](https://github.com/Rogerhu12/math-research-public/actions/runs/49065210471) | 0–17 | 6 | 0–5

The [last workflow](https://github.com/Rogerhu12/math-research-public/commit/a7175514df4014e55e39a253175866d54c3d2045) checks the first two archives against their ZIP, report and NPZ digests. The corresponding SHA-256 values for the third archive are

    3895d6a96b71e2f4218a515b80945992b52140eb5f733da7ea07e43bfbe818da
    37c791e3e51299142600140fbfa38710d183c3576d6f63012231826f610d39d0
    e5f0b665a3f10196b46656dd26850bb8cb53e14032dd96a8f61474d2589a4288

On the symmetry class of these maps the positive horizontal waist coordinate at the first mark is the half-distance between the two marks. Denote the coordinate functional by $m$. With the first two members of $Y$ as reference, the progress parameter is
$$
 p(X)=\frac{m(X)-m(Y_1)}{m(Y_2)-m(Y_1)} .
$$
The archive's nominal progress runs from $29/128$ to $.3701171875$ on the new steps. This parameter guides step selection. The measured marks come from the full positions themselves.

## The speed constraint

Use the current position $X$, its relative Gram residual $R$ and the symmetric product $B(U,V)=\operatorname{sym}[(dU)^TdV]$, written throughout in a $g'$-orthonormal frame. Set $L(V)=2B(X,V)$. In each step the three trial directions use the same weighted projected linear solve. Begin with $D=(Y_2-Y_1)/16$ and add a field $Az$ of zero horizontal waist functional to reduce $L(D)$. The second direction $P$ is a field of this kind chosen to reduce $R+L(P)$. The third one $S$ begins from
$$
 \frac{Y_1-Y_2+\lambda(Y_3-Y_1)}{16},\qquad
 \lambda=\frac{m(Y_2)-m(Y_1)}{m(Y_3)-m(Y_1)},
$$
and gets its own zero-waist correction. Thus only the first direction drives the marks. The inner solver supplies the negative preconditioned gradient. If $r$ is the weighted residual and $v$ the weighted image of a search direction, the scalar update is $-\langle r,v\rangle/\|v\|^2$.

Choose $V=aD+bP+cS$ by successive supporting planes for the spectral norm of $R+L(V)$. The objective, with $q$ bounding the computed maximum of that norm times $10^{11}$, is $q-.065a$. Use $q\ge .76$, $1/8\le a\le1$, $.45\le b\le1.85$, $|c|\le2$. Round $a$ down to a multiple of $1/64$ and scale the other entries by the same factor. Then solve the higher powers using the lower-order products, with a further multiple of $S$ at each order. A final contraction $s\mapsto hs$ is selected by the degree-twelve Gram test, so that the nominal advance is $ha/16$.

In seventeen of the eighteen accepted steps the retained $a$ was exactly $1/8$ and $b$ was $.45$. Only row 1 gave a larger $a$, namely $.421875$. The final contraction was $1$ on rows 0–8, 10, 12, 14 and 16, $.75$ on 9 and 11, and $.5$ on 13, 15 and 17. The last two columns below are upper roundings of the computed maxima on each held grid.

Row | Nominal progress at end | Measured half-distance at end | Phase .317 | Phase .863
---|---:|---:|---:|---:
0 | .234375 | .91348900 | .008190 | .008190
1 | .2607421875 | .91480999 | .007939 | .007926
8 | .3154296875 | .91754982 | .009283 | .009322
13 | .3466796875 | .91911545 | .009397 | .009453
15 | .3583984375 | .91970255 | .009619 | .009627
16 | .3662109375 | .92009396 | .009619 | .009627
17 | .3701171875 | .92028966 | .009537 | .009396

Each held test uses 3385607 material labels and converts the Gram polynomial to Bernstein form separately on the two halves. The maximum sampled absolute principal curvature at the ends and midpoints was below $2.872$ on both grids. This calculation alone gives no certified reach. Report SHA-256 in phase order

    e8d506d1d1e27857d805b667eaf605754b2959e89d4dd9730faafbf58ad0d824
    6d1a050c4ec098eac7cc628ec23bfc7b2f23ea8d6d754bfc105187529a170429

## A second-order alternative for any such family

The first-order choice of speed ignores every product $B(V,V)$. These products can be included before committing to any speed. Given candidate directions $V_i$, only the first of which has nonzero waist functional, take a zero-waist second-order field $H_{ij}$ for each unordered pair and put
$$
 C_{ij}=(2-[i=j])B(V_i,V_j)+L(H_{ij}).
$$
One may use the same projected solver to reduce each $C_{ij}$. The fields are fixed once selected, regardless of how accurately that solver inverts the linearized operator. For $V=\sum_i x_iV_i$ take $H=\sum_{i\ge j}x_ix_jH_{ij}+T$ with another zero-waist $T$. Then the first three Gram residual coefficients of $X+sV+s^2H$ are exactly
$$
 R,\qquad \sum_i x_iL(V_i),\qquad \sum_{i\ge j}x_ix_jC_{ij}+L(T).
$$
The same identity holds when terms of degree three and above are subsequently added. The half-distance for the quadratic position is $m(X)+sx_1m(V_1)$ while the first mark is on the positive ray.

A further zero-waist direction is available from the incoming polynomial itself. If $V_-$ is its terminal velocity and $m(V_-)\ne0$, take $V_-m(V_1)/m(V_-)-V_1$. Its use lets the trial velocity include the actual previous tangent. With four directions the ten pair solves suffice to test any combination of the coefficients in this quadratic model. The resulting choice still requires a new test on the complete position polynomial because terms of degree three and higher can change the peak. Saturation of the first-order bounds is a property of this search procedure and supplies no obstruction to the underlying motion.
