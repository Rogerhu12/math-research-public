# R2230. Curvature rows in the common physical Schur complement

**Numerical design on six new inputs.** Start with R2151 and use the normal-content initial directions of R2186 together with the full eight-block R2162 moving space. In all six designs the peak absolute principal curvature on independent material probes at the fitted times is below 3.014067. In R2198 it exceeded 3.0234 in every design. The smallest of the six new measured metric peaks is .370089 ppb, while R2198 reached .308245 ppb on another input.

For each initial step $v$ the eliminated moving step is $d_i=x_i+Y_i v$. At a tested immersion $F$ in one chart, let $\kappa$ be the signed extreme principal curvature and $u$ the corresponding unit material direction in its induced metric. At a simple extreme eigenvalue the derivative in position direction $W$ is
$$
 D\kappa[W]= n\cdot(D^2_{uu}W-dW\,\Gamma_F(u,u))-2\kappa\, dF(u)\cdot dW(u).
$$
Indeed the normal variation on the tangential component of $D^2F$ gives the connection subtraction, and differentiating the denominator gives the last term. In any regular frame the same computation uses the same connection convention for both Hessians. To differentiate $|\kappa|$ multiply by its sign.

Apply the curvature row to $Y_i$ for moving sections and to the initial normal-content basis at zero. Sample the two outer time ranges $t\le.12$ and $t\ge.81$ and retain separated violations of 3.014. In the factored Schur metric project the common step against these rows by the nonnegative dual with a $10^{-6}$ ridge after row normalization. Recompute the active rows up to four times. The possible choice at an eigenvalue tie and the resulting projection are only used for proposals. Apply the R2198 quadratic correction once and test decreasing step fractions in the actual weighted Gram norm. Use six factorizations. Evaluate all times, interior ones included, on another spatial grid with six probes per cell at offset .271. The errors compare with each actual new initial metric after the six-jet repair.

|Section|Moving counts|Initial degrees|Knot fraction|Positive clocks|Peak ppb|Time of peak|Max absolute curvature|
|---:|---|---|---:|---:|---:|---:|---:|
|0|125,84,48|23,23,14|.38|18|.370089|.989074|3.014066|
|1|129,89,49|25,23,15|.60|19|.704053|.985471|3.013883|
|2|145,98,54|26,25,15|.70|17|.646128|1|3.013576|
|3|152,102,55|24,23,14|.58|22|1.023010|.990393|3.013738|
|4|146,96,54|29,25,16|.54|19|.418449|1|3.013817|
|5|174,116,64|26,23,14|.65|19|.506797|.985471|3.013703|

All six curvature peaks occur at $1$. Every sampled position change from R2151 is below $.00003507$. The smallest measured peak comes from the first, coarsest design. The resolutions, initial data and time sets vary between rows. A refinement test must freeze one row, include intervening times and retain its own initial metric. Neither curvature between probes nor the full tube is certified by these values.

[curvature.py](../scripts/r2230/curvature.py) prints the R2162-environment solver for SECTION 0–5. [Run 48900686910](https://github.com/Rogerhu12/math-research-public/actions/runs/48900686910), ZIPs and SHA-256.

```
Curb 0 16588290079 a501debab7d03e19ce7742c6497379f8440ea02ebda28f893fdd1921961f0a66
Curb 1 16587345343 0a989d3ba740228fc7496189fc49aa549694b7fe54c478c6c65d0e0901b0f9d4
Curb 2 16588612701 f91eda9c14ed608aff30967f41115ec9dca9e736123f394d4088f23c666547ea
Curb 3 16588075140 8f3b0a30bb34e6a080ece36fa3eb87ba19feb27eaa8921522e2ea35afa5af7bb
Curb 4 16588278175 999cde167ef6b503da34f5b985aa8f759cdde85266f4739ced6d5e353fd4c042
Curb 5 16587983490 8f19c7e5d23f00ab8e0fd1a7f4e5bace7dc3fabf53567186f6348ce31f2129ad
```
