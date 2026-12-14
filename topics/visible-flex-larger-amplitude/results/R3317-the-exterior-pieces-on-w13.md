# R3317. The 25 exterior pieces on W13

On the R3309 movie the whole-time R2698 price outside piece 13 is below **1.171 ppb**. This retains exactly the maps, marked intervals, reach and amplitudes. No decrease of the true peak is inferred from a tighter bound.

**Twenty-four shoulders.** Use job 150886479229 of R3203 for the fifteen retained B pieces, jobs 151044841857 and 151044841859 of R3362 for the transfer. In each case use column 7 of the SURFACE_SLAB maxima (zero based), in ppb. Write $B(m)$ for the R3203 shoulder formula and
$$
 T(H)=1.262\left(\frac{1.35(H+.00103)+.00003}{.9782}+.000201\right)+.000201.
$$
Here R3305's degree-19 argument applies to every shoulder since both R3362 jobs have SPECTRAL_COMBINED below $.007624$, column 8 below $.013406$ and the same R3362 mass bounds. Pair by piece number. Use $P=B(m)$ except where the R3227 shoulder bound $P$ is given directly.

Pieces | $m$ | $P$ if direct | $H$
---|---:|---:|---:
0,1,2,6,7 | .343 | | .108
10,11 | .37825 | | .187
12 | .263 | | .195
17–19 | .328 | | .250
20,22–24 | .231 | | .279
3–5 | | .891 | .081
8 | | .707 | .157
14–16,21,25 | | .643 | .283

In each row $1.00004P+T(H)+C<1.171$ with $C=.032$ on the last three rows and zero elsewhere by R3305.

**Shoulder 9.** [Direct check](https://github.com/Rogerhu12/math-research-public/actions/runs/49198574587). Append the ten R3362 displacement columns, with $W$ at the reference and $W+\sum_j\ell_jD_{9j}$ at each test time, to the R3227 calculation before forming either Gram. Use $256$ cosine subintervals, so degree $64$ costs $\sec(\pi/8)<1.083$. Use the same $112,432$ space mesh and the union of all knots. The R3179 reserves apply without change. There are 28 correcting columns with absolute clock sum below $7.442$, entry masses below $.000543$, combined spectral mass below $.008$, and the native and preconditioner bounds are $3,4.81$.

On 1125 cells use the R3227 sharper estimate $A'$ in ppb and R3179's $.023$ reserve. The last column is the following price in absolute units, displayed here in ppb, where $k$ is the measured reference defect and $m$ the raw grid price in ppb.
$$
 1.083\left(\frac{\min\{1.32(m+.023),(A'+1.563(.023))/.948\}+.002}
 {1-1.32(k+2\cdot10^{-7})}+.000201\right)+.000201 .
$$
The maximum is below 1.059451 ppb, including $10^{-7}$ ppb for under 100 arithmetic operations with divisors above $.9$. Report SHA-256

    b568b44a4649a161a88d799aec4ec17045b4fef5efc6073fb473693911e6b402

On every exterior disk use $1.00004(.823)+.073+.032<.93$ by R3203, R3227, R3305 and R3362. The surviving live supports of R3249 and the right chord of R3297 preserve $1.171$ by R3245 since $1.171-.010002>.55(1+1.171\cdot10^{-9})$. The earlier $3/4$ interfaces are internal to the accurate interval by R3281. R3126 covers the terminal interval.
