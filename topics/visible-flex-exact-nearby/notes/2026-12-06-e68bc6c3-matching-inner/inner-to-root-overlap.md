# Uniform annular comparisons through both root overlap circles

On the genuine R422 family \(t=0,\ 0\le s\le1/16,\ z=y-.005s\), the two outer barriers of R438 extend to \(z=.0396930675426871\), covering the two fixed physical circles \(y_1=.04000773303589903\) and \(y_2=.0809975075090277\). Both angular signed R403 numerators exceed \(1.0128\,10^{-9}\) and \(A-W>.47336\) everywhere from this new left edge to \(z=.6032064861910349\). On the further part use R438. This statement constructs the outer barriers on the full overlap. A second sign condition on their relative heights and those of the root pair is needed for a global crossing.

Use the material trial, narrow uniform shooting tube, independently checked \(\rho=aK/(1-v^2)^{3/2}\) factors and sign identity of [the inner annulus proof](inner-to-gate.md). The new portion comprises 744 complete material leaves numbered 456 through 1199 inclusive. The independently checked square-root and derivative-coefficient inclusions have clearance above \(5.4906\,10^{-11}\) throughout the new portion. The backward bootstrap now covers 3663 consecutive leaves under the same initial setting \(p=.00000477\) at the R438 joining circle. The physical additional weight \(\rho p\) there is at least .0001747625. Over the new complete interval the maximum additional weight is below .000345918. At its left edge \(p<.000009798\) and \(\rho p<.000008066\).

For every parameter in this strip, all physical \(y\in[y_1,y_2]\) have their material coordinate in the union of the leaves 456 through 1208 inclusive. The total material width in that deliberate over-cover is less than .04134218. Here \(dy=dz\) for each fixed parameter. The true ODE \(v'=-aK<0,\ a'=v\), the rim values \(a_*<1.15,\ v_*<.568\) and \(y_2<.081\) give \(a<1.197\). In fact the same bound holds on the over-cover through physical radius .08131. Both \(p\) and \(\rho\) are nonnegative. Use the per-leaf physical upper weight already used in the sign check, which is the product of the upper \(\rho\) and left \(p\). Thus
\[
 \int_{y_1}^{y_2}a\rho p\,dy\le1.197\sum_{j=456}^{1208}h_j(\rho p)_{j,\mathrm{upper}}
 <7.025678\,10^{-7}.
\]
The sum and comparisons are performed with outward decimal integer arithmetic at scale \(10^{30}\). This integral bound concerns the extra weight. The weight already present in the Hermite trial and the true signed heights on the two fixed circles enter separately in the root matching test.

Generate the trial and geometry as in the inner annulus proof. Run the additional segments with the same source before assembling the whole budget.

~~~sh
node run-parts.mjs "$WORK/inner-trial.json.gz" "$WORK/inner-geometry.json" "$WORK/inner-parts" 456 1200
node guard.mjs "$WORK/inner-parts" "$WORK/inner-geometry.json" 456 1200
node budget.mjs "$WORK/inner-parts" 456 4119
~~~

