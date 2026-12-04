# One original material height speed excludes every horizontal shape on the frozen wide reference

**Proved for this registered height and metric.** At $t=39/64$, $u=\pi/2$, the prescribed material height of the circle-50 wide annulus forces a relative metric error greater than **.42431638975582**. The conclusion holds for every $C^1$ choice of the two horizontal coordinates, including arbitrary changes in azimuth. It applies to the height register used in runs 47406186763, 47410745362 and 47412047887. Changing the material height or the reference metric releases the hypothesis.

In the prescribed annulus the reference metric is $g=dt^2/\alpha(t)+p(t)^2du^2$. If a position $X=(X_1,X_2,Z)$ has the specified $Z(t,u)$, its induced metric satisfies
$$
 \frac{I(\partial_t,\partial_t)}{g(\partial_t,\partial_t)}
   =\alpha\big((X_{1,t})^2+(X_{2,t})^2+Z_t^2\big)\ge\alpha Z_t^2.
$$
This directional quotient lower-bounds the greatest relative metric eigenvalue. No curvature estimate or regularity beyond existence of these derivatives is used.

Directed run **47413089589**, job **145321536840**, enclosed the fifth-degree Bernstein height interpolant with its two true input edges. At the lower edge the interval is the hull of the original dyadic native three radial traces at angular index 240 of 960 and the traces evaluated from the binary Fourier coefficients actually used in the finite annulus. At the original label $u=\pi/2$ the Fourier phases are exact fourth roots of unity. At the upper edge the reader differentiates the registered analytic cap height twice; for $(S,H,\mathrm{cut},h)=(1.14,1.39,.605,.945)$ in its stored binary representation and the current axis, this meridian has height $H-Sh+Sh\cos\theta$ with $\theta=\mathrm{cut}+(1-t)L/S$. The radial lapse at the selected rational station was evaluated from the frozen dyadic Hermite coefficients by exact rational de Casteljau interpolation. The resulting enclosures are
$$
 \alpha=1.1649921471158620122640562304\ldots,\quad
 Z_t\in[1.105711271935656\ \pm 4.56\,10^{-16}],\quad
 \alpha Z_t^2\in[1.424316389755823\ \pm 7.18\,10^{-16}].
$$
The resulting obstruction is many orders above one part per million. It is independent of the choice of horizontal shape basis, normal-ball budget and material azimuth. The lower-rim datum here is the specified native reconstruction. Transferring to a different, unarchived continuous shoulder input would require its own bound on the incoming height traces.

The worker checked 9 angles and 24 rational radial stations and reran zero shape optimizations, amplitudes, or complete Cartesian layouts. It took .7911 seconds, with 1.6669 seconds for the wrapper. The official output is artifact 15882038826, 2609 bytes, ZIP sha256:8f8804531bb030d11c80eb489b9256843e040798c501326cc7de150ddf5395e8. The summary has 2337 bytes, SHA-256 6d623c8621d6a4af21a8cc05142a82bd5e873caf5c491af6ff609799f650e45c. The input reference and final saved controls have SHA-256 254777a626238fb8bc07bb26fb73987574e2cc06f023cde0e83ae14120f02009; the workflow head was 948ca38fa4e65555aefadbb918e17fedd51f1f22, directed kernel e95601b58810677399a0cd183e95351d13285249, entry e9b7791ab5010ce204c50b9bf8b5654859407441, configuration f0dd7a21845f5d693961c865416daf1f2c2d5ecc.
