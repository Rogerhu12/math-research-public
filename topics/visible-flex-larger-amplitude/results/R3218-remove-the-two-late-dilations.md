# R3218. Removing the two late dilations gives strict whole-time improvements on both joint refinements

**Proved.** Use the three joint levels of R3206 on B and, separately, the three joint levels of R3173 on the R2698 sphere. On each input keep all three levels and append one further change to the fine motion. Write $E$ for the true maximum over all directions, the whole sphere and $[0,1]$ in ppb.

Input | Previous fine $E$ above | New $E$ below | Decrease above | Prescribed positive positions retained
---|---:|---:|---:|---:
B | 27.23 | 12.19 | 15.04 | 13
R2698 | 25.82 | 20.18 | 5.64 | 21

The original two strict joint drops are followed by this additional strict global drop. The last change modifies the connections and on R2698 also the labels. The two earlier transitions do the spatial and temporal refinement. The new motions keep all closed windows uncut and retain continuity into spatial $C^2$, embedding, displacement bounds and reach $>.3307$ throughout. The new R2698 motion retains the accurate R3165 arc, all the stated neighborhoods and R3126. Neither full-time upper bound reaches solver tolerance.

## Actual maps and cost of the four connections

On B keep the R3178 fine motion including R3019, with or without the R3206 insertions. At **both** late exterior strips use $U=(1-s)Y+sL$ of R3090 without the dilation of R3046. Keep all four cutoffs unchanged. Reach before dilation was proved by the signed segment estimates of R3046 and R3090, using $k=3.02388$ on the live strips. This removal leaves the endpoints and their jets in the material variables unchanged.

Here $Y=Y_R$, $L=P(t)+V(e)-P(e)$, and $V$ is the corresponding refined interval. Put $D=V(e)-Y(e)$. Upper bounds below are in ppb on $g_B$-unit vectors. The column $B$ bounds $10^9|d(L-Y)|^2$ on the active strip. $A$ bounds the relative price of $V(e)$.

End $e$ | $A$ | $B$
---|---:|---:
$1/3$ | 9.86 | 1.01
$3/8$ | 9.86 | .021
$5/8$ | .54684 | 3.34
$2/3$ | .54684 | 1.27

Use R3090 for the first row. In [run 49046533772](https://github.com/Rogerhu12/math-research-public/commit/9ba68dbbc703b5ffa47438ff1295a4d5689e8f36), parts 6, 7 and 10, the R3090 test $g_B-M(dD)^T dD\succ0$ gives the following lower bounds on passing multipliers.

End | Chart | Cells | $M$
---|---|---:|---:
$3/8$ | shoulder | 1234 | $5\cdot10^{10}$
$3/8$ | disk | 812 | $15\cdot10^{10}$
$5/8$ | shoulder | 1234 | $3\cdot10^8$

The tests include the full rational interior of $Y$ at the two clocks. Use the same R3010 rounding and interpolation reserve as for R3090. Report SHA-256 in order

    63bd312474268d7f772af454871127f92074e4bfb53e9c4dad9648983dc0e1a3
    cbf976dcaab1b715a542466d6226b436566825735e605807b8273b0a4fe49165
    01be82907262f1accb054c830a12d42c20acbcd4780d6d5a6c33d4a284e488f0

At $5/8$ on the disk and $2/3$ on both charts, R3038 bounds the differential in millionths by $2,8,1$ respectively, using shoulder then disk at $2/3$. Divide by $.22477$ on the shoulder and $.79$ on the disk by R2159 and R2506. In particular the **disk alone** at $2/3$ allows $.007$ for $B$. These bounds include room to add $2\cdot10^{-11}/.22477$ to the differential norm as in R3090.

On each strip the live price of $L$ is below $A+.09(1-s)$. By the squared chord identity and R3166 the price of $U$ is below
$$
 12.19(1-s)+As+(B+.09)s(1-s)\le 12.19 .
$$
The inequality follows row by row from $A+B+.09<12.19$. On the two interiors the prices are below $9.86,.54684$ by R2838 and R3019. Elsewhere use R3166 and R3206.

For the R2698 version use this undilated B modification on the two windows and four connections, with the R3198 label change there at transport fraction zero. Use the R3198 rational-parent motion elsewhere. The support separations of R3178 and R3173 ensure exact matching, including all the prescribed positions. On the changed region the price is below $12.19+7.9825(1+12.19\cdot10^{-9})<20.18$. On the two windows separately it is below $17.85$ and $8.53$. In particular one may also use this last motion directly as the fine level after the first two levels in R3178 with the R3173 insertions: all four rows still decrease strictly twice.

## Lower bounds for the actual previous motions

Use the strip to the **right** of $e=2/3$ at any time with $s=1/2$, which exists by continuity. On the disk $Y(e)$ costs below $.34$ ppb. Indeed the new map of R3179 is exactly $Y(e)$ there since the correction on piece 13 vanishes at its ends. Its disk bound covers the closed piece. The right-hand endpoint of the inserted arc costs below $.341900$ by R2959, unchanged by R3019. At this live time both $Y(t)$ and $L(t)$ therefore cost below $.39$ on the disk, since their tangent changes cost less than $.09/2$ in ppb by R3090.

The old squared scale divides by $1-110.5\cdot10^{-9}/4$. At every disk direction the resulting signed excess in ppb is strictly above
$$
 \frac{(110.5-.007)/4-.39}{1-110.5\cdot10^{-9}/4}>27.23 .
$$
None of the later marked supports intersects this strip. For the previous R3173 joint version take a material pole before transport. The R3162 transport has no dilation and costs below $1.4+.0025$ ppb there by its disk estimate and R3106. It maps the pole to a pole: it commutes with the two horizontal coordinate sign changes by the spline parity, the symmetric distance formula and uniqueness of the projection. The common fixed labels are the poles. Thus after transport the old excess exceeds
$$
 27.23-1.4025(1+27.23\cdot10^{-9})>25.82 .
$$
These witnesses give strict decreases independently of where the two new global maxima are attained.
