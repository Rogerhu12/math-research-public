# R3248. Combining independent signed positions, heights and labels across the former endpoint

**Proved geometry and finite-grid numerical evidence.** Start on the original $g_*$ with the R3244 construction, so that the Cartesian update $U$ changes the very surface on which the material graph is built. Take the first fourteen R3144 Cartesian words, the fourteen selected R3200 words, the fourteen R3188 heights and the fourteen R3188 projected tangent words. These four lists give 56 columns. Use the full unscaled arrays. The height and the material change are independent even when referring to the same knot of the old library.

Write $r,s,w$ for the absolute sums on the first 28, the following 14 and the last 14 columns. Before storing any chosen coefficients use the common denominator $2^{26}$ and require
$$
 r\le1,\qquad 4r+10s\le19,\qquad 2w\le5.
$$
These checks apply to the **integers** after clearing denominators. All times between adjacent knots use the affine interpolation of the coefficient lists themselves. Convexity gives R3244 (1) at every time. Only the proposed updates vary in this calculation. The support lies in the verified early region, the reach and displacement bounds of R3244 apply to the resulting continuous motion, and the other intervals keep the original $P$.

## Actual directional residual and its derivative

Write $A=P+U$, $J=dA$, $a=JJ^T$, using rows corresponding to orthonormal derivative directions for $g_*$. Take $Y$ to be the array of the three coordinate Hessian entries of $A$, expressed in the same frame. Use a single fixed reference connection or raw coordinate derivatives, since the difference is a combination of tangent rows of $A$. With $n$ the oriented normal, set $b=Y\cdot n$, $F=a^{-1}J$ and $T=ba^{-1}$. The following formulas are in ordinary units. The signed residual before smoothing and projecting, measured against the old metric, is
$$
 R=JJ^T-I-2hb+dh\,dh^T+h^2Tb-(dX\,dV^T+dV\,dX^T+dV\,dV^T).
$$
In particular the term $dh\,dh^T$ must be included even when the height is small.

For fixed signed rank-one test $\Phi=\pm vv^T$ consider the variation in the variables $U,h,V$. In the Cartesian part let $L=\delta J$ and $N=\delta Y$. Differentiating the normal gives $\delta n=-(Ln)^TF$, written as a row, and $\delta b=N\cdot n+Y\cdot\delta n$. The contributions to $\langle\Phi,\delta R\rangle$ are
$$
\begin{aligned}
 U:\quad&2\langle \Phi J,L\rangle-2h\langle\Phi,\delta b\rangle
       +2h^2\big(\langle\Phi T,\delta b\rangle
                   -\langle T^T\Phi T J,L\rangle\big),\\
 h:\quad&2\langle\Phi,-b+hTb\rangle\,\delta h+
             2\langle\Phi\,dh,d(\delta h)\rangle,\\
 V:\quad&-2\langle\Phi(dX+dV),d(\delta V)\rangle.
\end{aligned}
$$
The $h^2$ term follows from differentiating the inverse Gram in $ba^{-1}b$. Thus the proposal method includes the coupling of the base normal to the Cartesian choice. It scales the final derivative into ppb and the physical arrays into nanounits.

## Choosing the coefficients and checking the intervening times

Start with the fourteen unit height and tangent pairs of R3220 and zero Cartesian update. Use the $(297,141,.413)$ mesh. At knot 19 and at every knot from 26 up to the last free knot, add signed tests using the 56 highest current values and the largest in each of 36 consecutive groups of the spatial labels. For each retained test update its linearization at the current physical iterate. Minimize the largest resulting value with the three budgets and a $10^{-7}$ penalty on the sum of absolute coefficients. Record also the active tests of the proposed step. Use truncation toward zero on the common lattice and recheck the actual matrix. If the full proposal gives no reduction, try $.5,.2,.075$ of the difference, accepting the first improvement. Retain the old iterate if these also fail. This is a finite proposal method with no optimality condition imposed on the chosen arrays.

The coefficient vector at and beyond the smaller of knot 34 and the last knot through $1/16$ is set to zero. It is also zero through knot 12. For the new position $A$, add the affine Cartesian increment **before** rebuilding the degree-twelve Gram and the degree-eighteen signed triple product. Test the complete degree-nineteen expression of R3244. For each comparison on the held grids also use the actual derivatives of the two maps at fractions $0,.21,.5,.79,1$, with the label Gram as denominator. These two calculations use the $(347,163,.213)$ and level-two three-shift phase $.451$ grids of R3220. Only a bound uniform in space on the degree-nineteen prices would justify the corresponding small whole-motion Gram estimate via R3244. The finite spatial comparisons serve to check the positions and the intervening times.


## Observed prices

The [workflow](https://github.com/Rogerhu12/math-research-public/commit/4058db26ffa67e7d7fbc4994a3bd7c935c7ef1a6) ran in [job 151053151675](https://github.com/Rogerhu12/math-research-public/actions/runs/49105529411/job/151053151675). The common end is knot 34 at physical time $.03238110933063011$. There are 64,116 training labels. The proposals lower the training peak at knot 19 from $.7072744$ to $.6151741$ ppb and at knot 27 from $1.3603049$ to $.6294863$ ppb to the displayed precision. The coefficient sums at all nine refitted knots are within $.000001$ of $1,1.5,2.5$ respectively.

For each range below both endpoints are included. The entries are upward roundings in ppb on the indicated finite grids. The controls include all degrees in physical time. The direct prices use only the five samples in each interval.

Knot range | Shifted controls | Shifted direct | Partition controls | Partition direct
---|---:|---:|---:|---:
18 through 20 | .701712 | .701712 | .740829 | .740832
26 through 27 | .680250 | .680250 | .711596 | .711599
27 through 28 | .700406 | .700406 | .752826 | .752828
13 through 26 | .739735 | .739735 | .740829 | .740832
13 through 33 | .914553 | .914553 | .975716 | .975027
12 through 27 | .971840 | .971840 | .980821 | .980821
12 through 34 | .971840 | .971840 | .980821 | .980821

The former limiting interval 26 through 27 of R3220 is now below $.712$ ppb on both grids. On both grids the largest control in the new range is on the **first** interval starting at knot 12. The other large value on the inner range is on interval 30. The values on the 22 intervals do not account for any exterior peaks of $P$, in particular those around knot 190. The geometry conclusion is uniform, while the smaller Gram prices in the table still need a spatial enclosure and transfer.

Artifact 16673154496 contains the following files and SHA-256 values.

* `signed-graph-choice.npz` — `473292e5aa3b7f1524073ba48843f516db1e59f9078e649646794285b2476ebc`
* `signed-graph-fit.json` — `38a106f7879fb93fc42545764ae58ee3594ce6b371fab457f6dff807f347456d`
* `signed-graph-report.json` — `a50fa1693a1d32fada0e0556e24e6397578995abbb67620130f6aa1657c149da`
