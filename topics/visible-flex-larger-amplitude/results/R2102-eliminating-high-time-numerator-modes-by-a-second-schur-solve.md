# R2102. Eliminating high time numerator modes by a second Schur solve

**Proved elimination, numerical physical checks.** Continue R2054 section 0 (126 saved updates), this time with its positive degree-nine time denominator held fixed. Add a penalty on the highest cosine coefficients of the position-correction numerator. Each fit includes its initial position and uses its own physical first form. In particular the two smaller errors do not constitute a refinement in a single given metric.

## Algebra

Let $D_i$ be the damped diagonal normal blocks before the time penalty, $S_i$ the block coupling time $i>0$ to the first position and $g_i$ the gradients including the penalty. Each block $F_i$ is a column of scalar filter coefficients Kronecker the identity. The extra normal term is $F^TF$ for $F=[F_0,\ldots,F_{n-1}]$. Write $\lambda=Fv$. The equations at $i>0$ give, for $W_i=D_i^{-1}$,
$$
 v_i=-W_i(g_i+S_iv_0+F_i^T\lambda).
$$
Consequently, with
$$
 Q=I+\sum_{i>0} F_i W_i F_i^T,\quad
 E=F_0-\sum_{i>0} F_i W_i S_i,\quad c=-\sum_{i>0}F_iW_i g_i,
$$
we have $Q\lambda=Ev_0+c$. The remaining initial row becomes
$$
 (D_0-\sum_{i>0}S_i^TW_iS_i+E^TQ^{-1}E)v_0
 =-g_0+\sum_{i>0}S_i^TW_i g_i-E^TQ^{-1}c.
$$
This follows by direct substitution. The first two terms on the left are the Schur complement of the damped physical normal matrix. They are positive definite together since the damping diagonal is positive. The added term is positive semidefinite. This proves the solvability of both reduced linear systems.

For $n$ cosine times, form the normalized type-I cosine coefficient map (divide by $n-1$ and halve the end coefficients), scale its columns by the actual positive denominator at the time nodes, and take its rows in descending degree, with the row weights below multiplied by $\sqrt n$. Keep the original nodal horizontal waist coordinates as the mark targets. Compare physical forms as in [R2098](R2098-varying-the-positive-time-denominator-under-a-shared-gram-fit.md). The smooth curvature threshold is 2.971 and the initial radius threshold 1.6525.

|Section|$(D,M,K)$|Training grid|$n$|$10^6s$|Weights|Saved updates|
|---:|---|---|---:|---:|---|---:|
|0|27,23,13|59,39,39|22|.9|.28,.09,.022,.004|95|
|1|30,25,15|64,42,42|19|.7|.20,.04,.01|87|
|2|27,25,14|60,40,40|28|.6|.35,.085,.025,.007|66|

The direct uniform checks use $(151,73,312)$. The independent cosine-time evaluation on these same spatial probes uses the R2098 convention. Errors are in ppm. The component estimate is numerical. The table does not infer a uniform spectral, curvature or tube bound.

|Section|Uniform times|Uniform spectral|Cosine spectral|Peak time|Component estimate|Curvature|Initial diameter|Half-chord change|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|127|1.6650067|1.6704302|0.7835883|1.6771123|2.9785651|3.3049122|0.66499999|
|1|109|0.7544060|0.7547373|0.8043807|0.7627945|3.0029776|3.3044968|0.66500000|
|2|163|0.9550374|0.9550374|1.0000000|0.9550578|2.9876349|3.3045893|0.66500000|

## Reproduction and interrupted states

Use the R2098 environment and auxiliaries. Each linked script prints its complete program for coupled.py. [fit.py](../scripts/r2102/fit.py), SECTION 0, 1, 2, run 48814806465 reached 94, 66 and 66 accepted updates respectively. The third case finished. The first two stopped when the governing instructions changed. [restore.py](../scripts/r2102/restore.py), run 48839831957, tested exact equality against freshly regenerated denominator parameters. This did not hold on the new runners. That attempt made no updates. [finish.py](../scripts/r2102/finish.py), SECTION 0 and 1, run 48850422102, reads the actual saved parameters and original mark targets and rebuilds the filter with those values. The squared losses on restoration were $5.595941141\cdot10^{-12}$ and $5.971680449\cdot10^{-13}$, consistent with the two archived values to eight significant figures. It continues only the unpaid 1 and 21 accepted updates. The free-coupled-shoulder workflow produced the following output ZIPs, by run label, section, artifact and SHA-256.

```
Filter 0 16547470296 2cd12a11428a4290d0f691449f7e6c25551f9c97feb72fb0ea407853df275936
Filter 1 16547397335 30fff3e8768795e8d07645f1328dfa9b5ec2f6e001ba154d2dc2aab689d45af0
Filter 2 16545888231 d207417a7d757c7a391d26b49658fcd045100b14b939edac2e7f2e621fd6cd49
Finish 0 16557962306 bb1a7ba41647874c5ccc648e4b051c63fb719d2b4b2a5c18d896ef1a82b40a8f
Finish 1 16559987992 5c05a02981282ddc058d3935320bb1b1f200ecc4ba70af19c9885a672cc45253
```
