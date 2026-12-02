# A genuinely enlarged cyclic-threefold position space on eleven retained grids

Starting at the 256-span, degree-25 aa0a position, insert the missing uniform knots into the actual untrimmed C² quintic at the same triple equator; retain both threefold polarizations and zero-extend the Fourier spectrum to degree 37. The refined space has 513×75=38,475 real native slots before fixing the equatorial witness. The same 53d metric, 4492 base, 53cc marking, six charts and time interval are used. The ten old angle grids retain both halves of the actual cyclic sector. An eleventh grid has 1069 nominal radial divisions, 211 angular divisions per former half, and offset .6289. It exposes a 1532.4961 ppm peak at the unchanged physical parent, above the old ten-grid 1484.6691 ppm. Refinement by knot insertion alone leaves the position and the old observations unchanged to roundoff.

The observer retains the base Cartesian two-jets in their finite angular Fourier representation on each radial row. In the horizontal plane factor out exp(iu). This leaves only multiples of three, as in the vertical component, and at most the original degree-75 spectrum. The finite transform over one full cyclic sector has enough points for exact Fourier reconstruction in exact arithmetic. The actual binary64 reconstructions are checked against the independent six-jet producer on each of the eleven angular grids. The radial spline factors remain sparse. The larger retained observed maximum falls through five accepted Cartesian updates.

| Position coefficient | Eleven-grid maximum (ppm) | Maximum sampled absolute principal curvature |
|---|---:|---:|
| 8a3fc292, exact-space transfer | 1532.49612381 | 2.68768273 |
| 3b481634 | 1481.19129324 | 2.68768614 |
| d49c603f | 1439.69218230 | 2.68771313 |
| 6d66b0a5 | 1409.92145778 | 2.68776963 |
| b635f20c | 1401.27977249 | 2.68786141 |
| 46c37c8a | 1355.61987001 | 2.68786753 |

The full spectral-envelope gradient passed centered directional derivatives on the refined field at relative errors 2.077e−8 and 1.887e−8. The first refined step used the original dense-quadrature Sobolev factors. The next four use the same band metric assembled by 32-node blocks and stream the base tangent evaluations. The small floating-point accumulation differences make the two producer options explicit in the commands. A previous eager eleven-grid job was killed before a field was written. A separate first compressed process was killed after atomically writing its first accepted step. These events did not create extra accepted positions.

At terminal 46c, the independent cyclic verifier establishes C² embedding at every phase, D<3.694629320, δmat/D>.05013223684 and an endpoint distance witness >.15854453094, hence δE>0. The two flat-circle determinant lower bounds exceed 3.0630942e−7 and 3.0635154e−7 with positive meridian entries. The two curved-circle determinants exceed .0054449014 and .0060955204 with negative meridian entries. The normalized k=3,6 phase invariant at physical v=.7 is <−.00002226905 and <−.00002252565 on the respective sheets. All-angle nonplanarity extends across every latitude of the two former rotational shoulders. The field retains only cyclic-threefold symmetry in its producer and preserves a finite chiral signal. These are spatial coordinate updates: the continuous phase law is unchanged. No independent temporal solve or 1 ppm result is claimed.

With the inputs and aliases in the preceding C3 note, the two actual solver invocations and terminal verifier are:

```sh
export MALLOC_ARENA_MAX=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
common=(--scripts "$S" --native "$P/native.npz" --base-overlay r474-xyz01/step-1.npz --reference "$P/metric.npz" --warp r474-warp02/step-3.npz)
refine=(--spans 512 --degree 37 --min-odd .000004 --ell .030 --temp-ppm 20 --step-ppm 140 --new-grid 1069 211 .6289)
python -u fdae-r476-stream-refinement.py --reproduce-first-refined-step "${common[@]}" "${refine[@]}" --warm r476-chiral01/step-3.npz --allow-warm aa0a0100436687fce996277ca9e05b3e7984787e0b2bf6d660049c30cf220873 --out r476-chiral02 --steps 1
python -u fdae-r476-stream-refinement.py "${common[@]}" "${refine[@]}" --warm r476-chiral02/step-1.npz --allow-warm 3b4816340e4d99c86f653a270c7fb33fc9069056c506586a562987ff6f604e22 --out r476-chiral03 --steps 4
python -u fdae-r476-chiral-certificate.py --scripts "$S" --native "$P/native.npz" --reference "$P/metric.npz" --original "$P/field.npz" --overlay r474-xyz01/step-1.npz --release r476-chiral03/step-4.npz --warp r474-warp02/step-3.npz --out step4-cert.json --angles 6144 --arc 2560
```

Final coefficient 46c37c8a4996faee09cf431743184802f91d64f124239785a57161f5d355ea7a, archive 2991a8330cc7095ff2b10a4cccbe205eb1e42e1f00c2ecdf605947c0eeeff82d. The compressed observer and band assembly source is 0dce671d7520d9a5d8a1baf734b3c342911efc6ca4391c925192af86ec9f1083. The earlier C3 producer and interval consumer are unchanged.
