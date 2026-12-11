# R2112. A strict obstruction for the specified continuous waist trace and the true polar caps

**Proved.** At clocks 30 and 32 there is no exact shoulder on $27/16\le x\le16/5$ with the original metric, the R2080 true repaired cap traction, the specified R2016 continuous Fourier waist traction, the R2028 elliptic orientation and both principal curvatures bounded by 3.014 in magnitude. The signed boundary load exceeds the entire continuum support by more than .1136 and .1271, respectively. Even a uniform change of .04 in the incoming material unit traction vector would leave a strict excess at both times.

The waist data here are a precisely defined numerical boundary function. Take the exact dyadic entries of the two R2016 section-1 tensor-increment arrays on 768 angles at clocks 30 and 32. Interpolate each by the real trigonometric polynomial with modes through 384, taking a cosine Nyquist term. Add the exact physical $t$-affine combination of the two endpoint covariant angular and mixed shape components at $x=27/16$. This definition fixes the entire material circle. The trace produced by a hypothetical exact Cauchy evolution from $x=0$ has a separate propagation error question.

Use the R2092 field trained on $49\times288$ at each clock. For $P=(\operatorname{tr}B)I-B$ and $E(W)=\operatorname{sym}\nabla W$, Codazzi requires the uncentered total boundary load to equal $\int P:E(W)\,dA$. The pointwise support $H_c(K,E)$ from R2032 bounds the integrand from above. The identity also holds for a $C^2$ immersion. Its second fundamental form is continuous and Codazzi holds distributionally by differentiating the Gauss formula and commuting the ambient derivatives. Testing against smooth boundary cutoffs and sending the cutoff width to zero yields the two continuous boundary tractions.

| Clock | Incoming load enclosure | True polar load enclosure | Total load lower | Integrated support upper | Strict excess lower |
| --- | --- | --- | ---: | ---: | ---: |
| 30 | $[1.8143077,1.8199303]$ | $[-1.529670,-1.5158770]$ | .2846 | .171 | .1136 |
| 32 | $[2.4769381,2.4826839]$ | $[-2.093766,-2.0816743]$ | .3831 | .256 | .1271 |

**Waist and polar boundary integrations.** Directed arithmetic reconstructs the full real discrete Fourier transform from exact samples and interval sine/cosine values at all grid angles. Keep the first 96 modes explicitly. The sum of the absolute coefficient bounds on higher modes is below $2.05\cdot10^{-8}$ for each component and both phases. On each of 65,536 closed angle intervals, evaluate the low modes at its midpoint and add the derivative-sum bound times half the interval width, plus the high tail. Enclose the original endpoint shape components and the same test weights on that interval, then sum with its angular measure.

For the polar bound use the R2096 whole-disk conormal sandwich. With $a=\phi'$, $q=1-a^2$, $\eta=\arcsin(b/\sqrt q)$, the R2076 weak load density per material arclength is $J(b)=A\sec\eta+B\tan\eta+w_T'\eta$. The R2060 turning density $\omega(b)$ has total integral $2\pi$ on the exact cap. Thus one may enclose the integral of $J(b)-\lambda\omega(b)$ on a conormal interval about $b_0$, then add $2\pi\lambda$. The derivative used for its remainder is
$$
 {A\sqrt q\,b+Bq+w_T'(q-b^2)-\lambda(kb-\phi'')\over(q-b^2)^{3/2}} .
$$
The code intersects the enclosures at zero and one fixed binary-rational multiplier, using 65,536 closed angular intervals. The multiplier only selects a valid identity.

**Continuous support bound.** Restore the original ODE for the metric and the exact dyadic material field coefficients. On closed radial–angular boxes form the metric, its first derivatives, the Gaussian curvature from the endpoint immersion, and the two eigenvalues $\alpha\ge\beta$ of $E(W)$ in a material orthonormal frame. For $K<0$ test the two admissible endpoint spectra, and for $K>0$ also include the possible stationary maximum $-2\sqrt{K\alpha\beta}$ when both strain eigenvalues are positive and the critical point can lie in its allowed interval. Boxes meeting zero include both curvature branches. Multiply the signed upper support by the positive area factor, with outward arithmetic also when that upper value is negative. The following bounds cover all four consecutive radial ranges, with dividing indices $1080,1322,1564,1806,2048$ in units of $1/640$.

| Clock | First range | Second range | Third range | Fourth range |
| --- | ---: | ---: | ---: | ---: |
| 30 | .031136 | −.106871 | −.011249 | .257015 |
| 32 | .041210 | −.150971 | .017079 | .348530 |

At clock 30 all four use 4096 angular intervals and radial width $1/5120$. At clock 32 the first, second and fourth use that same refinement. The already directed $1024$-angle, $1/1280$-radial third-range bound suffices. Adding the four upper bounds proves the first table. The R2108 material weights are below 2.48 for both fields, so changing the waist traction by at most .04 alters either load by less than .10. This supplies the stated robustness. The stronger ceiling required to settle the exact $0.1D_0$ reach scale and certification of the actual Cauchy propagation remain separate.

**Reproduction.** The [waist enclosure](https://github.com/Rogerhu12/math-research-public/actions/runs/48896669266), [true polar integral and first support enclosures](https://github.com/Rogerhu12/math-research-public/actions/runs/48895957561), and [refined support enclosures](https://github.com/Rogerhu12/math-research-public/actions/runs/48897415594) use the same workflow path at commits `e32d3af8e90f89531a14b6fdefa949d3c2a79a33`, `28af97cb2f49c30d561d9eef29dd1b9638802b9f`, and `d4a44258263d0e5ce6462d3bcce75c59822173b6`. The exact test vectors originate in R2092 artifact 16578589303. The waist increments come from R2016 artifact 16566560870. R2096 supplies the certified polar barriers.
