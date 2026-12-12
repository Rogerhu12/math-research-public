# R2706. Sixteen parts per billion through the first high time interval

**Continuum over the original worst interval.** The R2682 rational position on interval 8 from the stored $1/3$ to the stored $5/12$ has absolute relative spectral Gram error below **16 ppb** for every real time, material point and direction. Use the third denominator fit and the same fixed B initial metric. The R2654 upper bound for the earlier polynomial on this interval was 350 ppb. A comparison of two upper bounds alone does not prove a decrease of the actual maxima. R2702 gives the embedding and displacement conclusions separately.

**Spatial part.** Use the R2686 coarse phase grid of 113 clocks. Each node is specified by the binary64 fraction $\tau$ with $u=(1-\cos(\pi\tau))/2$. Form every cosine cardinal weight at this exact angle and multiply by its own stored $w_j$. Divide the interior terms by the sum of **all** weighted cardinals including both endpoints. This calculation checks $D>.0019$ and interior absolute sum below 25 at every clock. The two Cartesian endpoint corrections enter via their original secant.

Use R2654's notation $A=dP$, $B=dV$, $K=W^T gW-I$ and
$$
 H=W^T\big(A^TB+B^TA+B^TB-D_0^{\rm corr}\big)W,\quad
 D_0^{\rm corr}=A_0^TB_0+B_0^TA_0+B_0^TB_0.
$$
Here $W$ is the angular matrix on a radial cell and the subscript 0 refers to the actual initial surface. Use all 965 shoulder and 634 disk cells, the same radial degree-26 background truncation for the proof only, and the same regular frames, 72 by 384 subdivisions and denominator clearing as R2654. The directed ingredient bounds below allow us to use the following common roundings.

* The enlarged frame bound is $\|K\|<.090$ throughout. The sampled maximum of $\|BW\|_F$ is below .00176. With the R2654 extension factor of at most $1.266(1.62)$ applied to scalar projections, $\|BW\|_F<.0042$ everywhere in space at each test clock. Thus on $g$-unit material directions $|B|<.0045$.
* The measured norm of $H$ is below $2.013$ ppb. Allow $.5$ ppb in addition before applying the spatial extension factors. Hence the correction part of the relative metric, on any such direction, has magnitude at most
$$
 1.266(1.62)(2.013+.5)/.91<5.67
$$
in ppb on the entire surface at the nodes.

**Arithmetic check.** The printed final diagnostic column of the run uses $.05$ ppb and adds a background price. We discard that column in favor of the preceding direct inequalities with $.5$ ppb. The original $A$ estimate of R2654 is unchanged, including the $4\cdot10^{-9}$ transformed Frobenius allowance. For $B$, the maximal combined coefficient row mass is below .013 for each position control. Use .0131 to absorb the floating sum checks. The weighted mass is below $26(.0131)$, with the extra one for the secant. Interior weights use the checked relative $2^{-52}$ export bound plus $2^{-142}$. The endpoint weights use the absolute $2^{-52}$ test. For each output entry the three contractions of lengths 18, 6 and 124 cost at most $3(18+6+124)2^{-53}$ times the weighted mass with negligible underflow as in R2654. Before combining the layers, each row has mass below .251 and the at most seven-term sum occurs only in the unit-mass endpoint part or the initial part. Including its addition and export errors, all entry errors are below $2\cdot10^{-13}$. Since the fitted mass of $W$ is below 4.8, the transformed $BW$ error is below $4\cdot10^{-12}$ in Frobenius norm, using also the R2654 evaluation error for $W$. In particular the frame test with its original $2\cdot10^{-7}$ allowance remains valid. At the nodes $\|AW\|_F<1.6$ follows as in R2654. Even using .0021 for the transformed correction norm there, the two propagated product errors together cost at most
$$
 2\left(2(.0021)4\cdot10^{-9}+2(1.61)4\cdot10^{-12}+10^{-16}\right).
$$
The short kernel arithmetic adds less than $10^{-11}$. The separate return from the truncated radial background to the original costs less than $4(.0042)3\cdot10^{-11}$ in the extended $H$. These all fit the reserve.

**Time part.** The R2686 factor applied to the displacement tangent gives $|B|<.0064$ on the entire time interval. Replace $A$ by the R2618 approximation $A_9$ in the cross term only. Its cost on both the grid and the interval is below $.013$ ppb each way. The resulting correction quadratic form has denominator $D^2$ and numerator degree at most 56. Its extension factor is below 1.415. Finally add the R2259 drift in the B metric, at most 7.71 ppb by R2654. The resulting full error in ppb satisfies
$$
 1.415(5.67+.013)+.013+7.71<16 .
$$
This uses the original drift only once and retains the signed cancellation between the two physical displacement terms through the phase extension.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/0a0de686923e2b36d2b8332db870c22d68e5ff68/.github/workflows/larger-6b811939-rational-slabs-on-the-entire-sphere-with-exact-cosine-phase-controls.yml) · [Public run 48967313230](https://github.com/Rogerhu12/math-research-public/actions/runs/48967313230), parts 0 and 1 with R2682 inputs. Column order as in R2654. Each row ends in the SHA-256 of coupled-report.json.

```
0 8 965 0 [964.0, 351.0, 3.1974814722941507, 3.2, 1.7892066321357292, 0.0006233151489986634, 4.666424739549787, 2.012487554694255e-09, 0.013409320006383618, 0.0005750393483247319, 3203958.0, 0.0422399880201084, 1.1160791450824648e-08] c917cf55013d4a26ef0cd46c9fe1d84af5807e01542987fbfca744e7ef8de74a
1 8 634 0 [633.0, 223.0, 1.182530673469289, 1.1839549258101194, 7.190586993714548, 0.012325930311403518, 1.5580572307022098, 1.179865816194594e-09, 0.022335311171498853, 0.001759605937384064, 3203955.0, 0.08907178500082026, 1.041216654274177e-08] ed5ea0a2d1c87a371dffe9951e2cc028326bc4246f9374a635385226d4aa6829
```
