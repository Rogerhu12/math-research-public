# Historical peaks remain in the complete H2 position, while coarse angular primitives do not settle the free-speed test

The retained full position from run 47309903575 has principal curvature **13.97223023** at a previously known peak omitted from its own working angle grids. Its two earlier independent grids had reported maxima 9.13817 and 5.91376. Those remain readings of those grids and are not upper bounds for the complete field. This new read also finds an ordered-pair reach upper diagnostic of 0.17127388. The separate all-meridian-speed calculation is sensitive to angular quadrature and is not a certificate for the original continuous frame. [Official run 47314260346, job 144977115670](https://github.com/Rogerhu12/math-research-public/actions/runs/47314260346/job/144977115670).

## The same full physical position at the historical sites

The canonical field is the original complete small-core parent, placed at pole height 1.17, plus the saved combined displacement 5c60fe460a08c568290145c2f4a52d1d6aa05737a7aabee079e68cb78776e0e2. It uses the fixed target 59903ff80f277e1b5fbdb4a91233ce6e44af311067cdf37cca16006f4a4416f3. None of the older Green or consistent-primitive displacements is added to this branch. RitzProfile.load, RitzField, and unit controls in all eight mode groups restore its actual position and all six Cartesian jets. The saved mixture file fixes the original position coefficients, orthogonal pose, material phase, pole, target and displacement hash.

The 17 centres are the distinct labelled extrema from the two original periodic-frame working grids in [47305462651](2026-12-04-47305462651-complete-frame-ritz-positions-reduce-derivative-energy-but-fail-the-spatial-guards.md). Each receives offsets \(\{-.0021,-.00063,0,.00063,.0021\}\) in the original radius and \(\{-.0073,-.0021,0,.0021,.0073\}\) in the material angle. Radial offsets are clipped to the annulus. One centre is the unchanged hard-rim point and serves as an inherited boundary check. The other centres and their neighborhoods read the changed complete spatial function. No old spatial solve or amplitude trial is rerun.

| Historical centre \((r,u)\) | New principal curvatures at the centre | Largest absolute curvature in its new neighborhood |
|---|---|---|
| \((.786048412490,3.654307838454)\) | \((.99038527,13.97223023)\) | 13.97223023 |
| \((.720134034519,2.630675687706)\) | \((-7.17909311,-.44824539)\) | 11.29220491 |
| \((.710865151107,3.654307838454)\) | \((-1.38487034,11.43935839)\) | 11.58810825 |
| \((.889782515525,3.654307838454)\) | \((5.63997521,8.47153921)\) | 8.69839155 |
| \((.911097435774,5.302266290759)\) | \((-.05305276,5.92419324)\) | 5.92453843 |

The first row has relative Gram error .63627758 and relative area .62235101. The old metric-lower centres still give errors .69309006 and .69331842. The location near \((.946688192029,2.736923487819)\) reaches .69354866 in the new neighborhoods. The spatial radius at the two earlier enclosing centres remains about 1.26045. Thus changing the finite guard angles had hidden a larger retained curvature, rather than establishing a lower global maximum. The original high angular complement is still present; the new low-mode Ritz displacement did not certify or eliminate it. [The four physical H2 steps](2026-12-04-47309903575-four-hessian-controlled-cartesian-steps-still-fail-the-full-metric-and-tube.md).

The two previously recorded ordered pairs are evaluated on the changed position. Their original material arclength coordinates are inverted using the same frozen metric. For tube test radius .25 the larger two-order ratios are 1.45255680 and 1.45965048. They give upper diagnostics .17211031 and .17127388 for the reach of this finite field. They are not lower bounds and do not inspect every pair. The second pair has radial coordinates .9106771090684191 and .9142468233981338 at common angle 5.324981388339591.

## Every meridian ratio on a finite angular model

For one fixed registered frame define the zero-mean angular primitives
\[
 A=\mathcal I_u[(N_u\cdot T)N],\qquad
 C=\mathcal I_u[(N_x\cdot e)N],\qquad V=T+A.
\]
The [one-speed construction](../results/R938-one-free-meridian-speed-selects-a-rotational-metric-and-the-complete-physical-position-from-registered-gauss-directions.md) gives \(X_x/\lambda=V-qC\), where \(q=P/\lambda>0\), and \(X_u/P=e\). At one latitude put \(E(q)=|V-qC|^2\) and \(F(q)=e\cdot(V-qC)\). For \(\varepsilon>0\), the two necessary and sufficient two-by-two matrix inequalities are
\[
 \varepsilon(E-1-\varepsilon)+F^2\le0,\qquad
 \varepsilon(E-1+\varepsilon)-F^2\ge0.
\]
Both sides are real quadratics in the same \(q\). Intersect their full real interval sets over every supplied angle, and then intersect with \(q\ge0\). Including zero computes the limiting infimum and does not assert that a positive speed realizes an optimum at zero. Forty bisections bound the resulting finite-model infimum numerically. Each reported feasible representative is independently checked with the direct two-by-two eigenvalue formula. This searches the complete scalar domain of that supplied model.

The original paid material sample has 314 radial stations and 277 angles. The new source functions \((N_u\cdot T)N\) and \((N_y\cdot e)N\) receive their first transforms in this test; neither earlier frame projection nor old radial Ritz systems are replayed. Only 3 of the 314 sampled Fourier models admit the one-part-per-million test. Four distinct worst radial stations then receive new angular evaluations with 512 angles and offset .319, and 1024 angles and offset .731.

| Conformal station | 277-angle model infimum | New 512-angle model | New 1024-angle model |
|---:|---:|---:|---:|
| .037498433011 | .29134766 | .08922869 | .05550391 |
| .039569285406 | .22436354 | .03453934 | .06272320 |
| .077606170493 | .18814721 | .05247460 | .01870464 |
| .039180671224 | .16233547 | .13803013 | .01717389 |

These values are not converged angular integrals. At the new angular levels the maximum discarded Nyquist source coefficient in \(A\) is .03317152 and .00935021. Its sampled source mean has norms up to .02172402 and .00918496. The original 277-angle mean reached .15576216. The sampled period quadrature decreases from .00042070 to .00001986 and .00001267; the original symmetric 512-angle period cancellation in 473048 does not control these shifted quadratures. Frame orthonormality remains within \(8.89\times10^{-16}\), which checks a different property.

The quantities labelled lower and upper in the stored output are binary64 bisection bounds for the **sampled Fourier primitive model**. Angular integration error has not been bounded. Consequently they must not be used as lower bounds on the exact continuous-frame problem, nor as an all-\(\lambda\) exclusion of a true carrier. Their substantial variation identifies an unresolved quadrature risk.

The same stored 277-angle data already contain \(|N_u|=26.88171827\) at \((y,u)=(.037498433011,1.709117135471)\), where \(N_y\cdot e=-12.49149092\). The new angle grids give maxima 26.56114097 and 25.28018111 at the four selected stations. These are stronger numerical violations of the separate 6.65 full-area angular-normal gate than the earlier inspected point of size about 9.755. A directed value or derivative enclosure would still be needed for a rigorous exclusion. The gate concerns the template used as the actual normal and does not apply to a general projected position whose true normal is different.

## The reduction to be used next

There is an exact way to remove the most aliased source from this test. Write \(J=\mathcal I_u e\). The frame identities
\[
 T_u=-t e-(N_u\cdot T)N,\qquad e_x=-(N_x\cdot e)N
\]
give
\[
 A=\langle T\rangle-T-tJ,\qquad C=-J_x,\qquad
 {X_x\over\lambda}=\langle T\rangle-tJ+{P\over\lambda}J_x.
\]
The first equality requires only \(t\) to be independent of angle; the second uses the fixed material primitive and differentiation at fixed \(u\). In the existing world-longitude chart all integrals must include \(du=j\,d\Theta\). Differentiating there first without the material transport and the derivative of the zero-mean centre would give a different field.

The next read will use the complete source breakpoints for the angular integrals of \(e\) and \(e_x\), and the identity above for \(A\). Two genuinely new quadrature orders can resolve the observed aliasing without refitting the old frame or attempting a large speed optimization. The current test has selected those stations and preserved its full arrays for direct comparison.

## Reproducibility

Trigger 3e01e80cdcb16243cde42609f0c9095e9c0d2bbb. The interval kernel, entry, configuration and workflow blobs are respectively 3cad82664d6ea144f638c6967ab02d16b6ba6045, 6a2be0fa7f844944e6fc10f8f7e477eb4ffe2e5a, 15d00d7c5b6928dbda59f9c78111f70fbc2a9291 and b34094664cd72ec38848745817db520606a17d8b. Configuration SHA-256 is 052ba86e35c53c9d890d577fa928557d3ce7c1b6dbecce6524bf5fca97d1d95d.

| Complete output | Bytes | SHA-256 |
|---|---:|---|
| historical full six-jets | 75515 | cfcd1611fa3e10ef82c349b0d75717c9028113af1ece94f664afb2589ef0b614 |
| paid full frame with new \(A,C\) and ratio arrays | 21610751 | 6832ce6ee1a74423057dd464bbf11c319e16a0713d46c2a54b441fdee5a12742 |
| new 512-angle functions | 803093 | 1b38142c34da1e2982a8cc1a94e9845664ed867218610705fdf0792bb783a70d |
| new 1024-angle functions | 1614782 | 33dd08da8aafcca3de0e5ae6061942651d9143cd390c5cba0056b1a9e6b8f862 |
| summary | 27322 | 1d938815828cdf3763bfe6f09d16b705b41a7c4acbb77f9dd1cafc128f97517d |

Artifact 15830500669 has 24067593 bytes and SHA-256 48b3eba55ea5a688fb044adbe8a474bc331f5a5ea8aeab100bb339ddd2e8ea0a. The 15665866675 ns outer interval contains the 15040224995 ns scientific interval. Zero old PDE solves, frame-projection FFTs, radial Ritz systems, linear programs or amplitude trials were run. [Official artifact](https://github.com/Rogerhu12/math-research-public/actions/runs/47314260346/artifacts/15830500669).
