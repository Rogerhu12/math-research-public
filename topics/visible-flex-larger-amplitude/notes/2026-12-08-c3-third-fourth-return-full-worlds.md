# Third and fourth order returns of the threefold two-pole comparison

The complete finite Cartesian comparison develops two regular polar pieces and a signed-curvature collar. The first angular mode has frequency 3. The northern reference is given by `reference(-.55,2.475)`, the southern curvature parameter is 3.5, and the collar data are `[2.22,.81,.7]`. The first-order matching selects the southern cut and scale. The order-two frequency-6 correction comes from `quadfast.assemble`. These data fix the reference throughout this calculation. Each amplitude separately defines a radial target. Decreasing the amplitude changes both the body and its radial target.

## Cold reproduction

Place `c3_cubic_return.js`, `c3_cubic_audit.js`, `c3_fourth_return.js` and `c3_cubic_cold.js` next to the previously published `c3_transfer.js`, `quadfast.js`, `quadcheck.js`, `c3_active_cold.js`, `c3_active.js` and their published sibling dependencies. The four Git blobs, in that order, are `ae1de18ac7065cfff54b326d1a17c5de8348c5ec`, `ba72f73e96221f04b71794bf0be25d93c4ecc091`, `a6d4b60304b5baf06e6f23b078995cbcba371953`, and `3b4ec0c645777ad6f9d10a6600053361490a5b41`. Each command regenerates the coefficients from the reference data.

```sh
node c3_cubic_cold.js 160 64 3
node c3_cubic_cold.js 160 64 4
```

## Two-pole return

Write one mode as $$Y_j=P\cos(jq)e_r+Q\sin(jq)e_\theta+W\cos(jq)e_z.$$ The forcing at third order is the symmetric product of the first and second Cartesian derivatives of the displacement expansion (the two factors are $dY_1$ and $dY_2$). At fourth order it is $dY_1^T dY_3+dY_3^T dY_1+dY_2^T dY_2$. From these tensors $S$, take $A=-[S_{qq}]_j/(2r)$, $L=-[S_{sq}]_j$, $D=[S_{ss}]_j/2$, with cosine projections for $A,D$ and sine projection for $L$. In meridian arclength and with $p=\cos\theta$, $w=\sin\theta$, the exact coefficient equations are
$$P=A-jQ,\quad rQ'=-(j^2-1)pQ+jwW+L+jpA,\quad wW'=jpQ'-pA'-D.$$

For the homogeneous system the trace equals $r'/r$. If $h=(Q_R,W_R)$ is the regular homogeneous polar field, $J=\det(h,(Q,W))/r$ thus has derivative $\det(h,f)/r$, where $f$ is the inhomogeneous right side. Its regular initial value is zero. The implementation integrates $J$ and fixes a particular solution with zero $Q$ at the rim, then reconstructs the interior field. Both poles use their full affine boundary lines. The northern reversal changes the sign of the vertical component of the pair. The final integration of each polar homogeneous mode uses half-step fourth-order Runge–Kutta. All derivatives for the physical principal curvatures use the Cartesian world and its radial and angular jets.

At order three the resonant frequency 3 has normalized unpaid gap -123.8077544166 and raw determinant -1.657052e-11. An order-two axisymmetric physical displacement $m\,64 t^3(1-t)^3 e_r$ on the collar, with $t$ its normalized arclength, has zero value, first and second derivatives at the rims. It changes the metric means consistently on the collar and contributes its full derivatives to the order-three tensor. The normalized response is 1.129561610400, giving $m=109.6069070308$. Fixing the homogeneous northern third-order amplitude to zero gives the southern amplitude -959.077303570. Mode 9 has determinant 0.097763813367 and amplitudes $(-5.451573870,70.84984804)$. The largest retained two-component return error is $4.7\times10^{-12}$. At order four the mode-6 and mode-12 determinants are -0.4742765764 and 25.52735493, with amplitudes $(-326.6016475,-8857.894817)$ and $(7.310270543,671.7693316)$.

An independent normal-variation check integrated the physical axial-coordinate kernel
$$F(z)=\frac{16}{r}\left(9\frac{r_{zz}}r B^2-(B_z-r_zB/r)^2\right).$$
For the meridian perturbation $Ae_r+We_z$ the unnormalized pairing is $\int F(A-r_zW)\,dz$. On this reference the normalized endpoint multiplier is approximately $-0.38183333$. The particular bump has integral $-2.95825829$ and response $+1.12956161$. Integrating the absolute kernel gives $46.78354$ for a radial coefficient and $51.70302$ after multiplying by $\sqrt{1+r_z^2}$ for normal displacement. Any compact collar normal correction of this type has estimated coefficient sup-norm at least $6.2713$, which costs at least $0.1411$ at amplitude $.15$. These are numerical quadratures.

## Actual finite worlds

Each entry uses the full polynomial Cartesian world. The columns give its peak relative Gram defect in the original chart, the peak after per-latitude angular arclength registration including its radial derivative, actual peak principal curvature, maximum distance among the 20,354 diameter samples, their product and the seven-mark lower bound divided by that sampled diameter. Pole-to-pole closure, curvature, diameter, support and metric accuracy at finite sampling do not certify continuum bounds.

|Order|Amplitude|Gram|Registered Gram|Curvature|Sampled diameter|Product|Mark ratio|
|---:|---:|---:|---:|---:|---:|---:|---:|
|3|0.001|3.324198e-8|1.348766e-8|2.0941544|3.98007393|8.3348892|0.001728407|
|3|0.002|5.323234e-7|2.235980e-7|2.0969032|3.98016164|8.3460135|0.003454789|
|3|0.004|0.000008545639|0.000004212290|2.1023346|3.98033496|8.3679961|0.006893724|
|3|0.008|0.0001384631|0.00009145948|2.1127443|3.98066473|8.4101268|0.01366283|
|3|0.015|0.001771057|0.001634254|2.1283940|3.98113701|8.4734280|0.02485326|
|3|0.15|4.691246|9.036927|19702.648|13.8256117|272401.15|0.4443314|
|4|0.001|1.748705e-9|1.697437e-9|2.0941544|3.98007393|8.3348892|0.001728407|
|4|0.002|5.646986e-8|5.449207e-8|2.0969032|3.98016164|8.3460136|0.003454789|
|4|0.004|0.000001835860|0.000001753177|2.1023350|3.98033496|8.3679976|0.006893724|
|4|0.008|0.00006012294|0.00005695687|2.1127506|3.98066472|8.4101518|0.01366283|
|4|0.015|0.001419386|0.001383308|2.1284709|3.98113688|8.4737340|0.02485326|
|4|0.15|3.933310|280.3286|687666.77|30.4344852|20928784|0.1794830|

Doubling the three smallest amplitudes multiplies the cubic-world Gram defect by about 16 and the quartic-world defect by about 32. At $.002$ both sampled peak errors are below one part per million and the measured seven-mark ratio is $.003455$. At $.15$ the third-order world has sampled support $-2.3060$ and the fourth-order world $-3.0353$. The respective curvature–diameter products exceed $2.7\times10^5$ and $2.09\times10^7$. Thus the strong input does not satisfy the thickness condition. The return computation uses finite polar expansions, without an all-orders convergence estimate or a whole-surface fixed-metric refinement. A bare material phase preserves its image. An image-changing grip remains an additional condition on any eventual closed isometric solution.
