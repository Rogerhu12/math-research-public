# R2702. Full-time geometry under rational interpolation of actual position controls

**Whole-time geometry of the rational motion.** Take exactly the third fits on 8 and 13 of [R2682](R2682-positive-common-denominators-on-the-two-hard-physical-intervals.md) and exactly the other 24 pieces of R2642. The R2694 conclusions extend to this continuous path of spatial $C^2$ embeddings, including
$$
 D_0<3.306938,\qquad \delta_{\rm mat}>.66289,\qquad
 \delta_E>.06459.
$$
The reach truncated at $.3308$ still equals the focal radius truncated there. In particular this extension does not require finding an interpolating path between two separate choices of acceptable geometric positions.

**Signed time cancellation.** The new point is that on 8 some of the actual test nodes have interior cardinal absolute sum greater than 24, far beyond the $\sqrt{32}$ budget for the old polynomial. We combine the physical derivative controls **before** taking their spatial absolute sums. At all the fine phase nodes of R2686 the following are bounds on the rational interior part $N/D$ and its two regular derivative columns in units of $10^{-6}$, excluding the original position and the secant.

Interval|Clocks|Shoulder|$x$|$q$|Disk|$r$|$q/r$
---:|---:|---:|---:|---:|---:|---:|---:
8|177|21.21|91.63|570.72|.995|4.63|1.33
13|149|7.76|32.67|246.88|.062|.392|.305

Apply the R2694 control-row transformations to all fifteen interior fields, using their common spatial knots. The disk Greville division is linear in the angular coefficients at each row, with a zero row at the origin. The same is true for both the position controls and the scaled first-difference controls. For every one of these scalar arrays use the signed combination with weights $\ell_j w_j/D$ evaluated at the exact phase nodes. Take the Euclidean norm of the three componentwise absolute Fourier sums after forming this combination. Then maximize over rows and test times. Positivity and linear reproduction give the node bounds in the table for the continuous spatial charts.

For the time extension one can apply R2686 directly to every unit projection of the resulting physical vector at a fixed material label. Its form is $ND/D^2$ with numerator degree at most 32. The factor is below 1.415. Thus the bounds for all times are less than $\sqrt{32}$ times the R2694 row 4 in every column. The other terms in R2694 are unchanged. This proves the claims by the same normal and support estimates. The same argument applies to any continuous interpolation between the polynomial and rational interiors by spatially constant convex weights. Their endpoints agree. This does not transfer a metric estimate between the two paths.

**Arithmetic.** Construct the derivative rows and phase weights in 320-bit balls, exporting each scalar with checked error below $2^{-52}|x|+2^{-125}$. On both charts each component coefficient in the transformed arrays has absolute value below .001, and the sum of absolute weights is below 25. Thus the absolute product sum in a fifteen-term contraction is below .0251. With the two export errors, product and addition roundoff this is less than $3\cdot10^{-16}$ error per output scalar, allowing twice the number of scalar operations times $2^{-53}$ for the dot product. Summing 62 absolute values per world coordinate and taking the three-vector norm costs less than $10^{-12}$ in total absolute error, including the preceding contraction error. This uses the unit Lipschitz bound for the norm and positive sums for squares and absolute values. The table rounds upward with this allowance.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/be9c3ba25775987343160abaf5f40c7d7b03bfac/.github/workflows/larger-6b811939-physical-normal-and-position-support-on-every-rational-phase-row.yml) · [Public run 48967595234](https://github.com/Rogerhu12/math-research-public/actions/runs/48967595234). The program checks the R2682 weight records and archived fields by their exact hashes. The records below give part, control type (position, radial, angular), number of nodes, largest individual input coefficient, largest combined row norm. The SHA-256 values of coupled-report.json follow, in part order 0–3.

```
0 0 177 1.9684531361469934e-06 2.1206092667551204e-05
0 1 177 1.1891915663648157e-05 9.16211458003173e-05
0 2 177 4.491652645840877e-05 0.0005707137067036413
1 0 177 5.74634584201794e-07 9.941617474387914e-07
1 1 177 2.0777709119857696e-06 4.627445357395274e-06
1 2 177 9.707034814836403e-07 1.3268733080192472e-06
2 0 149 6.798338996746493e-07 7.756918083255835e-06
2 1 149 3.888907756080841e-06 3.2667794484975236e-05
2 2 149 2.6162864752130435e-05 0.00024687157277442616
3 0 149 3.771271874895618e-08 6.185883167547237e-08
3 1 149 1.292917634243149e-07 3.9181120106315184e-07
3 2 149 8.364474385919306e-08 3.0413888282225415e-07
18612e97eaacfa482a6e786551df20d986116690a73673b7c3fce9f82cea6ad3
50946a2b33b1b2f981439b738a8079aae4bb0fb0b6434be504b59bd6c8a9169d
a7cc901957774a7fccf5fcc8a130573a361ac7b5b0a98c31d8824400242880c0
d6bd54eac54db56af4dbd7503dddef9f007f3af440551de35cba669fe923a6b8
```
