# R2262. A shared height on a moving transverse field with independent position corrections

**Measured physical sections.** Use one scalar material spline $a$ at all times on a smoothed moving transverse unit field $N_t$, and independent added positions $V_t$:
$$
 Y_t=P_t+aN_t+V_t,\qquad V_0=0 .
$$
Here $P$ is the exact representative specified in R2151, evaluated numerically. Compare every section to the metric of the actual $Y_0$. The six choices of $a$ and $N_0$ give six separate initial surfaces. R2210 concerns exact unit normals without $V_t$.

Project the consistently oriented unit normal into the $(84,75,43)$ two-chart position space by separate longitude and radial pseudoinverses. Save the binary matrices and coefficients, repair the six endpoint conditions, and normalize the vector field, differentiating the normalization twice. The unnormalized length exceeds .96 on the two calculation grids. Use a scalar quintic radial basis with even cosines, even waist jets, the common seam rule and the scalar polar constraints. Pin the scalar value at the first waist mark to zero. The independent fields use the complete moving band of R2162 and its waist pin. Subdivide the scalar knot intervals as in R2246. In the Schur system the common column for a scalar test $b$ is the difference of the two physical first variations in directions $bN_0,bN_t$. Each nonlinear projection retains the full difference of the squares for $bN_0$ and $bN_t+\Delta V_t$, including their cross terms. Eight iterations were accepted in each computation. This test uses no curvature cuts.

The new material check uses seven radial probes at offset .213 in each moving interval, the ends, the longitude mirrors and $4L+9$ shifted angular probes. Times follow the R2246 prescription with the counts below including zero. The last two columns are the maximum absolute principal curvature and position change from $P$ in millionths of a length unit, respectively, with the latter scaling applied only to position.

|Section|Scalar grid|Subdivision|Moving $L$|Knot fraction|Times|Peak ppb|Curvature|Position × $10^6$|
|---:|---|---:|---:|---:|---:|---:|---:|---:|
|0|16,10,12|7|43|.53|18|.416843|3.118277|135.738|
|1|20,14,14|6|47|.61|20|.477825|3.045998|112.441|
|2|24,16,15|5|48|.60|22|.531561|3.019292|80.540|
|3|20,14,16|7|54|.68|21|.423697|3.013496|75.539|
|4|16,11,19|8|51|.64|24|.377702|3.014683|97.625|
|5|29,18,13|5|52|.69|19|.408544|3.053048|108.906|

The relative metric peaks all occur at the terminal time. The curvature peaks occur at zero for sections 3 and 4 and at one for the others. Only section 3 passes both the position and curvature cuts of R2194 on these samples. Section 4 has the lowest measured error here but exceeds the sufficient position allowance. No length, tube, or full-interval claim is made from these readings.

[graph.py](../scripts/r2262/graph.py) prints the computation for the R2162 environment with SECTION 0 through 5. [Run 48907467221](https://github.com/Rogerhu12/math-research-public/actions/runs/48907467221), ZIP identifiers and SHA-256.

```
GraphFix 0 16588229437 35fbf336a37d590de21c92045d4d609cf6f06684784340ada09c2dfaefa675e6
GraphFix 1 16589336968 84fc3e8138673143cb99080835370d139bebf5e869a83476e9a690ededcadf6b
GraphFix 2 16589412704 045c5cf49ea920e8e410c0d417c5db68aad1a294153f790da5492ee89feefd22
GraphFix 3 16589969016 6b03fbedf46fa447ef2d410cda1e7f5932e38801847034e35825325c41149ccd
GraphFix 4 16589588759 69b246dfc604e342998c59866eafcf08ca0f82e2428cdb71d6227c4fced6545c
GraphFix 5 16591355125 673d1c8a4cc1460ade042f5c612f153573b73c2b795e82113363f10213b63128
```
