# R3261. Through both reverse positions on one accurate interval

Use R3241 and R3245. On $[q,s_2]$, where
$$
 q=.622,\quad a=.697,\quad s_j=q+(a-q)j/32
$$
with binary64 $q,a$, the motion now has relative Gram error below $.01$ ppb on every material tangent against the unchanged R2698 metric $g'$. This includes $5/8$ and the full interval from the original $.622$ position through the two positions of R3237. The half-distance of the marked pair decreases strictly by more than $.00315514$. The R3241 long interval, the twenty-six prescribed positive positions with their accurate neighborhoods, the endpoint maps and the two R3082 amplitude bounds all persist. The motion on $[0,1]$ is continuous in spatial $C^2$, has reach $>.3307>.1D'_0$ and costs below $8.572$ ppb on the moving R3358 exterior. Accurate coverage of every time remains open.

## The two position polynomials added to the true background

At $j=0,1$ and $0\le x\le1$ use
$$
 v=(j+x)/32,\qquad t=q+(a-q)v,\qquad
 F(t)=P(t)+(1-v)D_q+vD_a+A\sum_{i=0}^8 L_i(x)B_{8j+i}.
$$
Use $P,D_q,D_a,A$ from R3181. Here $L_i$ are the cardinal polynomials at $i/8$ and $B$ is the array of seventeen physical correction rows below. All stored coefficients are exact dyadics. Both verifiers check equality of the three rows $B_{8j}$ with the respective fields of R3237, including zero at $q$.

[Position solve](https://github.com/Rogerhu12/math-research-public/commit/350cf4e2cc8965fb184812245e48c34ca66e8a5d), [run 49103812315](https://github.com/Rogerhu12/math-research-public/actions/runs/49103812315), artifact 16677914414. ZIP, report and array SHA-256

    19c19aaf29b7e7fda57029a366fd16ee55eae760df59b74827d1176209ac52f9
    cd5971cf59f2daf017168ac1d4c60dd2d235eeb03a5487056b155caba7bf8ed3
    fe1b3412148afa1eb47e5cf50f527141d5918dfc0bcc01083bdf0d7796875d01

The search used internal clocks as in R3233. On the second interval the quartic through alternate rows gave numerical prices above $.01018,.01070$ ppb on phases $.317,.863$. The octic gave prices below $.009388,.009752$ respectively. On the first interval both octic checks were below $.008871$ ppb. These checks served to select the two laws.

## Signed Gram tests

Follow R3233 with the exact degree-eight correction. At the normalized nodes $i/n$ interpolate the rational weights $f/D$ of $P$ and enclose $f-DI_n(f/D)$ in Bernstein form over a positive lower bound on $D$. Apply R3165 for the relative tangent error $\eta$. Recover the differential controls by rational inversion and form every polarized Bernstein product. Test both signs together over the complete time interval using a common subdivision. With multiplier $M=100100000000$, R2698's spatial costs and its $2\cdot10^{-5}$ reserve, minimum margins on the 1278 shoulder and 834 disk cells are as follows.

$j$ | $n$ | Upper $\eta$ | Shoulder lower margin | Disk lower margin
---|---:|---:|---:|---:
0 | 12 | $2.553\cdot10^{-17}$ | $.0000010122$ | $.00099465$
1 | 12 | $3.244\cdot10^{-17}$ | $.00000017211$ | $.00029202$

Hence the true error is below $M^{-1}+2\sqrt{1+M^{-1}}\,\eta+\eta^2<10^{-11}$ on both closed intervals.

[Source](https://github.com/Rogerhu12/math-research-public/commit/c15240ed142f4186f3bd94361b038d71d5047a83), [metric run 49121936904](https://github.com/Rogerhu12/math-research-public/actions/runs/49121936904). Report SHA-256 by increasing $j$, shoulder then disk in each

    fc6b7562430bafbb7e47b789f84bcc1b4b281b95605f71aad33fdffa8926b9d7
    d07b222e2ba06e83261320a7fa3f4b6d1af24403aee3555b1f59483db0210f13
    130d8ffda0c3ec39b7bccf257be9322e08c7dce1e3875d361d13a9e7c34a7199
    16da757dc60d57c0d2a0120ce84628704703adf1d728d252a0d98cadf8b52047

## Full time and full thickness

Apply R3233's regular two-jet calculation at $3.02378$ on both charts with the $6\cdot10^{-6}$ reserve. Bound the true rational weight error by the sum of absolute Bernstein coefficients of the residuals divided by the positive denominator bounds. The sum is below $10^{-45}$ before the native and spectral gains. Use the eleven physical displacement columns with the paired estimate of R3189, including the versions after subtraction of the comparison map. The weighted position and derivative masses are below $1.034$. The two signed tests on 1234 shoulder and 812 disk cells give the following lower bounds. The last column encloses the true forward speed of decrease of the marked half-distance by Bernstein division on eight equal subintervals.

$j$ | Time degree | Shoulder stretch, margin | Disk stretch, margin | Speed
---|---:|---:|---:|---:
0 | 28 | $.21733,.00008402$ | $.81765,.42592$ | $(.67245822,.67403408)$
1 | 28 | $.21731,.0012877$ | $.81765,.42265$ | $(.67215740,.67374125)$

Against $P(t)$ the position and the two regular differential changes are below $.000102,.00072,.00283$. Thus the support slack remains positive by R3157. The marked half-distance is above $.95184670560$ at $q$ and below $.94869155561$ at $s_2$.

[Geometry run 49121936325](https://github.com/Rogerhu12/math-research-public/actions/runs/49121936325) at the same commit. Report SHA-256 in the same order

    deecd8a924867d804969498f36f4c2a4d044af7b4eb7eae0f99bd537605baf69
    3b466747726e585b32ffd6b2fc7b7c8710b2a21d28b2f39e4e4025fbb702a01a
    8b834c35c203442331fb10320c8e82484c0e803118922b99e5b169d3676401bb
    2ad05fb34e202749da2a0070c071e7038b785f49e7e93de7c4b7eacab664e804

Keep the left part of the original R3358 support at $q$, where the two constructions give the same full surface. Keep the right R3245 chord at $s_2$ including its accurate neighborhood. Remove the old attachments inside $[q,s_2]$. The common value at $s_1$ is exactly the prescribed map $X_1$. All labels agree across the three joins. The exterior witness above $4.03$ ppb on piece 21 is unchanged.


On R3257's exterior $L$ make the identical replacement. Use its left half-support at $q$ and R3257's right chord at $s_2$, with their own centers $.55,1.50$. At each join the accurate endpoint is unscaled. Thus the $2.217$ ppb estimate and the R3249 conclusions on thickness under the stated exterior tests hold with the same entire accurate interval and all twenty-six positions.
