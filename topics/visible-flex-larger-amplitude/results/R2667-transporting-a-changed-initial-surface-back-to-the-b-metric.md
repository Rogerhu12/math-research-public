# R2667. Transporting an alternate successful initial surface back to the original B metric

Use the original B initial embedding $F^B_0$, the different common initial embedding $E$ of run 48963611880, and its actual positive-time position $Y$. Put $D=F^B_0-E$. This is one explicit 46/33/27-mode physical Cartesian field. The post-transfer target is always $g_B=(F^B_0)^*e$. On each material tangent plane consider the ambient invertible map
$$
 M=dY\,(dE^TdE)^{-1}dE^T+n_Yn_E^T,\quad M=QH,\quad Q\in SO(3),\ H>0 .
$$
Use the appropriate row/column transpose for the two tangent rows stored in the native code. This transports the normalized physical two-frame independently of the ordered local material basis. The differentiated actual position $Y+QD$ contains $dY+Q\,dD+(dQ)D$.

For a material derivative $\partial$, let $K=Q^T\partial M$. Then $H\Omega+\Omega H=K-K^T,\ \partial Q=Q\Omega$. In three dimensions $(\mathrm{tr}(H)I-H)\,\mathrm{ax}(\Omega)=\mathrm{ax}(K-K^T)$, where $[u]_\times v=u\times v$. The full $\partial M$ uses the two Cartesian Hessians, inverse-metric derivative and both normalized normal derivatives. In the disk use the orthonormal polar Hessian (including its covariant terms) in this differentiated frame-invariant contraction. The provisional $QD$ has a priori only $C^1$ regularity at native knots. To evaluate globally $C^2$ positions, preserve $D$ exactly and project the actual derivative of $(Q-I)D$ onto the genuine threefold-knot position space with 40 angular pairs. Independently project $(Q-I)dD$ into the *same genuine position space*. The latter is generally a nonclosed one-form. The four physical directions about R2634 are $Y-Y_B,\ D$ and the two projected displacements. A training minimax fit and half step are included with the direct and integrated transfer line searches.

The table takes the larger of the two independent whole-sphere-grid spectral peaks in ppb for each listed procedure. The frozen-rotation column evaluates the hypothetical frame $dY+Q\,dD$. It has no claim to be the derivative of a Cartesian position. Both projected columns evaluate genuine $C^2$ spheres. The last column minimizes the two-grid maximum over the same candidate index.

| Clock | Original R2634 | Frozen rotation | Actual $Y+QD$ differential | $C^2$ projected physical transfer | $C^2$ integrated ideal form | Best genuine candidate incl. original |
|---:|---:|---:|---:|---:|---:|---:|
| 0.622 | 0.0045437 | 0.0040444 | 9.3768214 | 9.3767956 | 7.1362637 | 0.0045437 |
| 0.972 | 0.0229513 | 0.0052664 | 14.0656558 | 14.0653352 | 10.4929583 | 0.0228309 |

At .972 the alternate position alone costs over 145 ppb against $g_B$. Naively adding $D$ costs over 78 ppb. The pointwise frozen-rotation reading below .006 ppb grows to over 14 ppb when the actual $(dQ)D$ is included. Converting the preferred one-form to a genuine global position in the stated space still costs over 10 ppb. The small joint step slightly improves the starting R2634 .972 peak; R2663 already gives a lower fixed-B sampled result. The .622 control clock favors its original R2634 position. These are finite two-grid tests. The separate strict upper bound in R2698 applies to the alternate initial metric.

[Full source and public run 48968756695](https://github.com/Rogerhu12/math-research-public/actions/runs/48968756695), commit `d1a099cd46f2c4d670bec659b6c2f80d32ed1644`. The alternate source ZIP has SHA-256 8ef39b8158ed447c5124638b6dfa680895f9de74dec649cbcce30cbcbe07eb4f. For the actual output, state and report SHA-256 by time:

- 0.622 `c686b0bc1b5e8304333b8895ed104ea0f3dee2a4d3c09923117b2f5d01821c18` `18e99d5d26e684e3e3f6c6d8348222c785b1216091203636946ccc82442fc1e0`
- 0.972 `35538b62c7b714ea190c37396283f4a42fef90c407a7d7a72235c17473ae0aa0` `5f4f67b29c678b335576bd2f6e2d8b34f8f375163d94c7e1e21d559eefa99716`
