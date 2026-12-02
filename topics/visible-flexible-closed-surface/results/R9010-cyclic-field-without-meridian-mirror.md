# R9010. A cyclic-threefold closed field with no fixed meridian mirror and four definite circles

Start with the released Cartesian field 1683bd24 and keep the frozen four-chart material map 53cce18e. At every positive wave number retain two independent real coefficients at every free radial control rather than enforcing meridian-reflection parity. For k=1 mod 3 the complex horizontal coordinate has a complex coefficient multiplying exp(iku); for k=2 mod 3 it multiplies exp(−iku). At multiples of three the vertical height has a sine and a cosine. The vertical angular mean is real. These are the complete cyclic-threefold Cartesian modes through degree 25. The new sector includes all former grid angles and their reflections in the sector of length 2π/3. Each of the same ten meridian grids uses the full spectral relative Gram, including the signed mixed component.

A finite additional height sine of wave number 6 seeds the opposite polarization on both R475 negative-curvature annuli. Its Greville control profile is .00003·64w³(1−w)³ with w=min(1,min(q,1−q)/(4q_c)). At every step preserve the amplitude constraint on the normalized relative Fourier phase at both material-trace tests, the original k=3 shoulder cosine positivity, the anchored equatorial controls, and the four signed elliptic-circle gates. The endpoint map remains the same four-chart diffeomorphism. The material labels and phase range are unchanged.

| Actual extra coefficient | Ten-grid peak (ppm) | Maximum sampled absolute curvature |
|---|---:|---:|
| c7111063, finite C3 seed | 1623.18876437 | 2.68741409 |
| b6028d47 | 1558.66353466 | 2.68759890 |
| f5ae6ab2 | 1530.03721210 | 2.68762488 |
| aa0a0100 | 1484.66906416 | 2.68768273 |

The independent centered difference of the full-node spectral-envelope adjoint has relative error 4.013e−8. The release seed cost is measured on the enlarged sector; eliminating one polarization or replacing the mixed term by zero would change the problem.

For the terminal physical field, on each flat *physical* latitude v=.7 let a and b be complex height coefficients at angular wave numbers 3 and 6, with real and imaginary parts in the convention cos−i sin. A fixed meridian reflection u ↦ 2α−u preserving height would make both a exp(3iα) and b exp(6iα) real. It therefore forces Im(b conjugate(a)²)=0. Parseval extraction on an entire C3 period is exact for the finite trigonometric polynomial: the 384-node full-circle lattice has 128 distinct nodes in the 120-degree sector, and the sampled integrands have degree at most 81. Directed production of the original and trimmed cap jets and the full untrimmed cyclic field encloses Im(b conjugate(a)²)/|a|² in

| Flat chart | Outward interval at v=.7 |
|---|---|
| 4 | [−.000023425397, −.000022271825] |
| 1 | [−.000023144842, −.000022522309] |

The fixed radial marking commutes with material meridian reflection; after composition the same two curves occur at their material preimages. At every phase the two Fourier phases shift together, leaving the obstruction invariant. Thus neither complete physical strip admits a fixed meridian longitude reflection paired with a vertical ambient mirror. The increasing material marking fixes the two boundaries of each R475 strip and maps the strip to itself. The material preimages therefore also lie in the negative target-curvature strips. This certificate excludes the stated mirror relation of the spatial field. It does not classify involutions preserving its second form or prove an essential closed asymptotic curve.

On each former rotational shoulder, the exact Bernstein control argument for the cosine at k=3 still makes every noninitial latitude nonplanar. The second-form verifier now covers the whole 120-degree sector, including the opposite half. With 2560 directed arclength panels and 6144 angles, both flat v=.3 circles are positive definite, with L>.0003135011 and determinant >3.0759286e−7. Both curved v=.025 circles are negative definite, with L<−.87458268 and determinant >.0054426654. At the curved circles the increasing registered change of basis preserves inertia. The two phase polarizations give separate rational bounds on perturbation size and its derivatives. Their sum plus the 4492 trimmed difference yields the intrinsic differential bound .04656843 and displacement bound .000727577 relative to the certified original R436 parent. The original short-chord projection estimate proves a C² embedding for every phase. For the actual aa0a field, D<3.694629003, δmat/D>.05013224114, and the marked-frame endpoint test distance is >.1585448473. This gives δE>0. Reach for this new position and a whole-domain 1 ppm fixed metric remain open.

## Reproduction

Use the S, P, 4492 overlay, 53cc map and 1683 supplement from the previous released-shoulder note. The C3 producer loads the preceding released-waist source by its published or local filename.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -u fdae-r476-chiral-release.py --scripts "$S" --native "$P/native.npz" --base-overlay r474-xyz01/step-1.npz --reference "$P/metric.npz" --warp r474-warp02/step-3.npz --warm r475-released02/step-3.npz --allow-warm 1683bd246986611e89d127abb338a82f6110e30c33d73550dd2170eec348120e --out r476-chiral01 --spans 256 --degree 25 --odd .00003 --min-odd .000004 --steps 3
python -u fdae-r476-chiral-certificate.py --scripts "$S" --native "$P/native.npz" --reference "$P/metric.npz" --original "$P/field.npz" --overlay r474-xyz01/step-1.npz --release r476-chiral01/step-3.npz --warp r474-warp02/step-3.npz --out step3-cert-v2.json --angles 6144 --arc 2560
```

Final coefficient aa0a0100436687fce996277ca9e05b3e7984787e0b2bf6d660049c30cf220873, archive baab769160e4692aa8d05eb3b76bc4b144f0487bcf44520343aaad069e299594. Producer 95137aeb6521928710dd023b70f0278930985548618ef4bfda0303443bb51296, verifier 3f7b75372635c50a3b91efcfdc44b74f704b65982f4958dc89313d787e282b29.

## Proof dependencies and the refined field

The complete material surface, exact marked circles, fixed reference and registration are those of [R9007](R9007-released-shoulders-and-four-definite-circles.md). The coefficient-array hashes above select the new finite physical field, not a surrogate displacement norm. The verifier reads the literal new Cartesian two-jets, validates the complete cyclic basis and exact pinned controls, and includes both independent polarizations in its rational control bounds. Its full-sector interval transform and second-derivative angular bounds give the four entire-circle signs. Every phase is a material angular translation of the same closed field; the scalar bounds and Fourier obstruction are invariant under that translation. The original marked-frame argument includes reflections in E(3). Together with the short-chord projection argument of [R474](R474-repaired-R436-curved-circles-and-embedded-family.md), the displayed bounds prove the stated whole-time geometry. They do not certify a new normal tube.

The same literal verifier also accepts the physically refined field 46c37c8a4996faee09cf431743184802f91d64f124239785a57161f5d355ea7a. For this field its bounds give D<3.694629320, material/D>.05013223684 and a marked-frame endpoint witness >.15854453094. The two flat determinant lower bounds are >3.0630942e−7 and >3.0635154e−7 with positive meridian entries; the curved ones are >.0054449014 and >.0060955204 with negative entries. The two normalized relative phase invariants are <−.00002226905 and <−.00002252565. Thus the same proof applies to that second physical field separately. Its exact-space transfer, five actual updates, eleven retained grids, six-jet reconstruction check and reproduction commands are in the [spatial refinement note](../notes/2026-12-02-fdae-c3-physical-refinement.md). Those Gram maxima are finite observations and remain far above the required 1 ppm. The independent time-variable solve and each new field's own reach remain open.
