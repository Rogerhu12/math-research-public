# R3127. Five actual poses on one Schur-corrected initial sphere

**Numerical evidence.** This calculation varies one initial position and all five moving positions simultaneously. Recomputing the Gram matrix of the **same new initial position** for every test gives the following spectral peaks in ppb. Both shifted checks are independent of the solver grid.

Time | Shift .317 | Shift .863
---:|---:|---:
.625 | .00814717 | .00824347
.6378843750000001 | .00636633 | .00622980
31/48 | .00698924 | .00698197
.650625 | .00819829 | .00831181
2/3 | .00714433 | .00748630

All sampled maxima here are below $.01$ ppb, including **both ends**. The largest sampled absolute principal curvature is below $3.00930$ on the new initial surface and below $2.86877$ over the five poses. These are numerical tests. Bounds on the entire sphere and on the intervening time intervals require additional work. The initial surface changes from R3018. Its metric must be used also for any extension.

## Positions

Use the R3018 joint state and original dyadic conventions. The five times, in storage order, are the two interior pressures, $31/48$, $5/8$, $2/3$. At each moving time take the same background and R3018 third-level prescription. Thus the two pressures use interpolation of the B endpoint corrections at $.61845,.23$ respectively, and the other three times use the full three B layers at that time. Add the $(1229,768,92)$ correction belonging to each time. At the first pressure also add the R3070 $(434,284,132)$ field. Keep the R3018 initial position including both of its additional fields. Denote these six positions by $X_i$, $0\le i\le 5$.

Let $A$ be the R2546 Cartesian band with $274,180$ radial cells graded by $.76$ and 72 angular slots in each component. For the six archived vectors $z_i$ take the actual positions $X_i+A z_i$ with the exact seam and pole rules. The signed changes in the waist mark were allowed to vary. Their measured absolute values were below $4.34\cdot10^{-8}$.

## Joint solver

Use the orthonormal frame of $X_0$ for training. Flatten a symmetric matrix as $(a,\sqrt2 b,c)$. Write $R_i$ for the flattened Gram of $X_i+A z_i$ minus identity and $J_i$ for its differential. In units of $10^{-11}$ form $D_i=10^{11}(R_i-R_0)$ for $i>0$. For a cap $c$ and positive $\rho$ use the sum over poses, points and both eigenvalues of
$$
 \tfrac12\big[(|\lambda|-c)_+^2+\rho\lambda^2\big].
$$
Write $h(x)=x-\operatorname{clip}(x,-c,c)$. In the eigenframe, a generalized Hessian has entries
$$
 \rho+\mathbf1_{|\lambda_+|>c},\quad
 \rho+\frac{h(\lambda_+)-h(\lambda_-)}{\lambda_+-\lambda_-},\quad
 \rho+\mathbf1_{|\lambda_-|>c}.
$$
For a repeated eigenvalue use the same slope in all three entries. In the computation the slope convention extends to a gap below $2\cdot10^{-13}$. The mixed entry prices changes of eigendirection. If $M_i$ is the positive square root of these weights times the orthogonal frame change, set $b_i$ to the eigenframe gradient divided by those square roots.

For increments in units of $10^{-11}$ the quadratic model sums
$$
 \| b_i+T_i y_i-M_iJ_0 x\|^2,\qquad T_i=M_i J_i,
$$
with diagonal damping on the initial and five moving blocks. Factor each $H_i=T_i^T T_i+P_i$, where $P_i$ is $4\cdot10^{-14}$ times its undamped diagonal floored at $10^{-7}$. For a given initial increment $x$, the conditional solution is
$$
 y_i=H_i^{-1}T_i^T(M_iJ_0 x-b_i).
$$
The reduced system for $x$ has matrix
$$
 P_0+J_0^T\sum_i M_i^T(I-T_i H_i^{-1}T_i^T)M_i J_0.
$$
Precondition with the same expression after dropping each $T_i H_i^{-1}T_i^T$. Define $P_0$ by the same diagonal convention applied to the undamped preconditioner. Update all five conditional minimizers along the initial Krylov path. At iterations 3, 7 and 12 test the actual quadratic change of the Gram along several step lengths. Use the smallest objective to advance and store the tested state with smallest training spectral maximum separately.

Five successive $(c,\rho)$ pairs were $(.60,.15),(.76,.04),(.84,.009),(.89,.002),(.92,.0005)$. The best training peak after these stages was $.008161$ ppb rounded upward. The training grid used five midpoint radii per trial cell and 239 interior midpoint angles per quadrant plus endpoints. For each shifted check use seven radii per distinct interval of the $(1229,768,92)$ mesh, its knots and the $(434,284,83)$ knots, and 377 interior angles per quadrant plus endpoints. Evaluate both derivative columns of every Cartesian surface and change to an orthonormal frame of $X_0+A z_0$ before taking the norm.

[Run 49056317602](https://github.com/Rogerhu12/math-research-public/actions/runs/49056317602) and [source](https://github.com/Rogerhu12/math-research-public/commit/d7c5c05cc3be6f4dca661732b0a6e644c361edfd). The five fourth-level state archives are 16641545037, 16641575731, 16644011466, 16644262798 and 16646421261. The additional left correction is from 16647117254. The program checks the shared arrays against 16635048695 before fitting. SHA-256 of archive 16653577795, its state and its report

```
79d394520b2db3a8647dfdd7374c9d18913f5414d3f19ba2f62b8f889f28c94c
c23d8bec8ab2cd52584d5f36d285d83b19b58c4943a6ae0c6637fc5a94cc1b48
b6a8d2f3574ed324f7fc0d3e79b34ac07b86353807c308d1d46c00a0c77660d1
```
