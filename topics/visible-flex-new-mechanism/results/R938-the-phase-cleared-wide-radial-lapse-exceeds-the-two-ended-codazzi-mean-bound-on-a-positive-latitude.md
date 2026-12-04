# The phase-cleared wide radial lapse exceeds the two-ended Codazzi mean bound on a positive latitude

**Proved for exact $C^2$ isometries.** The ring-50 reference selected in run 47419769690 admits no exact $C^2$ Euclidean immersion of the prescribed hard pieces extending to a closed embedded sphere of reach at least one tenth of its diameter. The hard parameters are $S=1.14$, $H=1.39$, $\theta=0.605$, $h=0.945$ and the original cap axis. The radial change has amplitude $3/16$ and rise fraction $1/5$. The obstruction comes from the angular mean of the second fundamental form inside the annulus. Run 47419769690 had passed the registered hard-rim distance comparisons for every angular shift.

## The necessary estimate

Write the rotational metric as $ds^2+P(s)^2du^2$ in meridional arclength. Write $n,m,\ell$ for the signed shape form on the meridional, mixed and angular unit tangents. Choose the global sign so the convex waist has negative angular curvature. With angular average denoted by a bar, the weak Codazzi equation on the full periodic latitude gives
$$
 Z=P\bar\ell,\qquad dZ=\bar n\,dP .
$$
For $C^2$ data one can derive this identity distributionally by integrating the coordinate Codazzi equation against a test function of $s$. Periodicity removes the angular derivative. A closed surface satisfying the reach condition has principal curvatures of magnitude at most $10/D$. Its two hard poles give $D\ge 2H$, hence we may take $B=5/H$ throughout. If $K>0$ on a latitude, the continuous shape form is definite there, and its sign is constant around that circle. The identity $n\ell=K+m^2$ then gives $P K\le B |Z|$.

At either end $j$, integration gives $|Z(s)|\le |Z_j|+B\operatorname{TV}_{[j,s]}P$. The signed total curvature of the physical waist gives $Z=-1$ there. The known nondecreasing protected radius up to the left port gives $|Z_L+1|\le B|P_L-1|$. For the upper polar donor let $y=\sin\theta_R\sin u$, $b=\sqrt{1-y^2}$, $d=\sqrt{1-h^2y^2}$, $c=\cos\theta_R$ and $a=\sin\theta_R$ at the physical join. Its actual shape mean in the same orientation is
$$
 Z_R=-\frac{S h}{P_R}\operatorname{mean}_{u}\!\left[\frac{d c^2 y^2}{h^2 b^3}+\frac{a^2-y^2}{b d}\right].
$$
Indeed the two orthogonal coefficients of $dN\cdot dX$ in the donor coordinates $(w,y)$ are $Shbd$ and $Sh/(bd)$. The angular rates satisfy $w_u=-c y/(h b^2)$ and $y_u^2=a^2-y^2$. The complete quarter circle was covered by 512 intervals.

## Directed comparison

In the stored coordinate $t$, let $ds=\rho\,dt/\sqrt\alpha$ with $\rho=1+(3/16)b_0(t)$, where $b_0$ is the previously registered clamped lapse window. Then
$$
 P K=\frac{\alpha P_t\rho_t-(\alpha P_{tt}+\tfrac12\alpha_tP_t)\rho}{\rho^3}.
$$
On each of 384 radial cells the computation encloses this quantity using the complete restricted Bernstein polynomials and an interval enclosure of the window. The sum of cell width times $\sup|P_t|$ encloses the variation from either end, including the whole cell under test. Cell 121 has endpoints $187601946077745377/1152921504606846976$ and $95224110521121765/576460752303423488$. Throughout this cell $K>0$, the two-ended upper estimate gives $|Z|<1.591966$, and
$$
 P K-B\min_j\bigl(|Z_j|+B\operatorname{TV}_{[j,s]}P\bigr)>1.4474440127636382 .
$$
This contradicts the latitude estimate. The argument uses exact Gauss and Codazzi equations. A single metric approximation at relative error $10^{-6}$ requires a separate stability argument. The nine-point obstruction in run 47422168617 concerns the saved physical positions and independently applies to changes of the rotational reference.

## Reproducibility

Official run 47423909844, job 145359313186, completed with status 0. It spent 0.106360936 seconds on the new inner calculation, repeated zero hard-phase comparisons and solved zero spatial fields. The workflow commit was `cbbc9f50e7c4f787d75e898874c2b661786b606b`. The operator blob was `8751ee7eac5f72fc7cb8d753dc6f4deefa06b164`, the entry blob was `d770994ed2b595538f0f9c6cbee256efc1863cb5` and the configuration SHA-256 was `de171e19ff64a3875ba93c9675d78c85f5857d7f5c3e6b02b8f5293e27176b5d`. The 1,144-byte summary has SHA-256 `f6023380d4b359811577a100f17fa64980b87ffa30f43845d03e369d0e2f5e59`. Artifact 15889893106 has 1,857 bytes and ZIP SHA-256 `6023e15c69b4be3bd00af775d6a81c0bf651ca9d5da0bdbd8de71458bf58a7cc`. [Official calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/47423909844)
