# R9012. Six further positive-curvature latitudes exclude the C² neighborhood of the actual 46c position

The fixed 53d metric and the physical field 46c37c8a have opposite Gaussian-curvature signs at six specific material points. Consequently a C² neighborhood of that position contains no exact realization of 53d. The same conclusion holds for the proposed cyclic average of the complete first form of 46c, with its mixed term retained. The previously certified four definite circles and the measured finite Gram improvements remain valid.

## Actual marked coordinates

Let v denote the original outward radial coordinate on each sheet. On curved charts evaluate the physical body at w=v+(v−1/40)p(v), where p is the indicated chart's 53cc quintic. On flat charts use the unchanged inner part and the previously registered affine-normalized outer marking. The consumer evaluates the B-spline by exact rational de Boor on the literal binary64 knots and control values. The old target curvature is always computed at material v, the physical curvature at w. On the flat test points the marking is the identity. All angular fractions below denote u/(2π) at time zero.

For the alternative metric, take E,F,G to be the complete circumferential means of the three physical first-form components. On the moving waist use this fixed cyclic average, pulled back by the fixed material marking; outside retain the unchanged metric. Each previously rotational inner join has identical position and first two jets there. Locally changing longitude by an integral of F/G diagonalizes the metric, with radial coefficient J=E−F²/G. Its Gaussian curvature is

$$K=\frac{J'G'/J+(G')^2/G-2G''}{4JG}.$$

The consumer uses E′=2〈V·A〉, F′=〈A·U+V·M〉, G′=2〈U·M〉 and G″=2〈M·M−A·H〉, where V,U are the first derivatives and A,M,H the three spatial second derivatives. The last equality is integration by parts in longitude. For the true old 53d reference its D3 parity gives F=F′=0 exactly. The angular mean uses a directed 762-node full-circle lattice, represented by the entire cyclic sector, sufficient for every finite trigonometric polynomial product. The meridian integrator uses 5120 outward panels. The physical Gauss curvature uses the determinant of the unnormalized second form divided by the squared determinant of the first form.

| Chart | Material v | u/(2π) | Fixed 53d K lower | Complete mean K bound | Physical K upper |
|---|---:|---:|---:|---:|---:|
| 5 | 4/125 | 43/381 | .03672513265 | <−.01198338668 | −.02007426501 |
| 0 | 1/32 | 86/381 | .03341774979 | <−.01282904612 | −.02088420217 |
| 0 | 17/1000 | 38/127 | .00088495668 | >.02671694641 | −.03075897201 |
| 5 | 3/200 | 3/127 | .00010678533 | >.01883580898 | −.03364136520 |
| 4 | 47/100 | 67/381 | .00011826237 | >.00011624061 | −.00046217028 |
| 1 | 23/50 | 124/381 | .00036131861 | >.00035742779 | −.00021771301 |

The corresponding first two physical curved coordinates are approximately .03199696417 and .03124957244; the consumer retains their full rational values. At each point in the table the physical Gaussian curvature is a continuous function of the second jet on the open set of immersions. Any sufficiently C²-close position therefore still has negative Gaussian curvature at that material point. Gauss's equation for an exact realization of the fixed metric requires its strictly positive intrinsic curvature there. For the full cyclic-mean candidate the third through sixth rows give the same contradiction. This eliminates the stated neighborhoods only. No positive lower bound on the C⁰ Gram error or obstruction to other positions for either target follows.

The comparison also tests all three new target components on all eleven retained radial grids. The largest observed drift relative to the old diagonal entries was 1325.03847 ppm for E, 140.45303 ppm for G and 1.13768 ppm for |F|/√(E_old G_old). On the matched old angular grids the peak decreased from 1355.61987001 to 1228.95885392 ppm. On a separate common 385-angle cyclic sector per retained radial row the respective peaks were 1355.62028204 and 1228.88944678 ppm. The comparison includes the full mixed term at both stages. On the 1069-radial-grid sample, 743 rows had old target K>.0001 and 15 of those contained a sampled physical K<−.0001. The finite survey supplied witnesses for the displayed directed tests. The split between positive and negative curvature at further latitudes is the next physical repair target.

## Reproduce the directed result

Use the released 46c archive and its independently produced step4-cert.json, together with the literal inputs from the 512-span continuation. All paths below are relative to that reproduction directory.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -u fdae-r476-signed-curvature-witness.py --scripts "$S" --native "$P/native.npz" --reference "$P/metric.npz" --overlay r474-xyz01/step-1.npz --field r476-chiral03/step-4.npz --certificate r476-chiral03/step4-cert.json --warp r474-warp02/step-3.npz --out r476-curvature-directed.json --arc 5120 --angles 762 --test 5 4/125 43/381 --test 0 1/32 86/381 --test 0 17/1000 38/127 --test 5 3/200 3/127 --test 4 47/100 67/381 --test 1 23/50 124/381 --test 5 1/40 0 --test 0 1/40 0 --test 4 3/10 0 --test 1 3/10 0
```

Consumer SHA-256 513359c5e8d5e7b22dbc0801bcb0aec808ab3fe12c1a200215a7504f300b32c6. The field coefficient is 46c37c8a4996faee09cf431743184802f91d64f124239785a57161f5d355ea7a and its archive is 2991a8330cc7095ff2b10a4cccbe205eb1e42e1f00c2ecdf605947c0eeeff82d. The geometry consumer confirmed the physical parent, fixed marking and cyclic coefficient identities before this comparison.

The mean-metric survey producer is fdae-r476-frozen-mean.py, SHA-256 0be94776e121d1b6c409958227e423d1ecce2c07709adcc7b18965a2c2777726. Its physical grid reader is fdae-r476-grid-cache.py, SHA-256 d35c6353ebaea1989ac64d5e2d8ad541d1020382b415d8f46506a6e3918588fe. The full spatial parent and its valid four-circle geometric statements are [R9010](R9010-cyclic-field-without-meridian-mirror.md); the four circles are a subset and do not supply signs on the rest of the positive-curvature domain. Subsequent repair must change the actual physical two-jets at the witnesses, and then audit its own metric and geometry.
