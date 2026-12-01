# R445. A closed continuation of the material-margin annulus with a two-sided normal tube

The same R395 target metric is frozen on all six material charts, including its four original marked patches. Let \(\mathcal E(X)\) be the supremum of the operator norm of \(g^{-1/2}(X^*e-g)g^{-1/2}\) over the closed torus and \(0\le h\le\pi/2\). The complete finite field with SHA-256 `f6d0bf19c409a461fbdebc2b199744a053acc02fa35ea12fde07ae835733e19d` satisfies

\[
 \mathcal E(X)<0.113053086610379,\qquad
 \operatorname{reach}(X_h)\ge 0.3833,\qquad D\le3.832833147318899 .
\]

The immediately preceding 180-control finite position satisfies \(\mathcal E(X_{\rm prev})>0.11829367437705\); the complete child satisfies \(0.11076519074626<\mathcal E(X)<0.113053086610379\). This proves strict whole-domain descent on the same fixed target with a separation greater than 0.00524058. The certified ratios are \(\operatorname{reach}/D>0.10000435324\) and \(\delta_{\rm mat}/D>0.05035439649\). The initial and final images are noncongruent under every Euclidean isometry, including reflections. On the retained annulus alone the full operator error is at most \(5.987501084685967\cdot10^{-7}\). The one-part-per-million target for the complete torus remains open. [R443](R443-exact-material-margin-band-and-closed-diameter-bound.md)

## Field and six seams

The two retained halves use the same original 216 radial pieces and their original material coordinates as R443. The exact retained coefficient digest is `9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e`. The producer checks all 80073 binary64 coefficients against the corresponding original 224-piece archive `0794feadba4ff5329b44aac1698a2b74bee83e206838422fbf2ca7a612591f1e` before fitting. The cut is the original stored knot \(v_*=0.5564285714285715\) interpreted as a binary64 rational. The larger 224-piece extension has a separate two-point obstruction. [R442](R442-closed-geodesic-support-at-two-retained-waist-inlets.md)

The numerical position stages used 91 Cartesian coefficients, followed by 180 coefficients and a combined least-squares and signed peak correction. In run 46581764259, job 142417805255, the accepted step counts were 10, 20 and 2. The control hashes in order were

1. `6e3d4991ed43a4eadc58529bbe91dbc71cb6f9384faac6a66502e524ec12d178`
2. `31593a4671dfb468d7c2890547e5e560bb5ceb872c85835c7441028796668e69`
3. `59824cb2f29464252248452bf396e4664ad80e9f4fc0a7922882dc43b5238542`.

On the final independent finite grid the third step group reduced the spectral peak from 0.11833628418974114 to 0.11068424126379915. The certified field above is a new finite position assembled from the last controls. Its lower inner wall occupies 64 quintic Hermite pieces, its flat annulus 48, and its lower outer wall 64 up to \(v_*\). Each node stores the three Cartesian coefficients of the position and its first two native radial derivatives through angular frequency 40. At the cut the complete Hermite table uses the literal retained endpoint row. At each curved/flat joint the position, its two radial derivatives and their angular derivatives come from the common flat row with exact coordinate-change multipliers \(1,25\sqrt2/4,625/8\). At the inner equator the shared value is odd under the material half turn, the radial first derivative is even, and the even part of the radial second derivative equals \(-400/391\) times the first derivative. The consumer performs these three exact coordinate adjustments after reading the byte table. No sampling tolerance enters the seam definition.

For the upper half the lower chart \(5-j\) is read at \(1-t,u+\pi\) and centrally inverted. The bare motion is \(R_hP_j(t,u-h)\). The four original vertical marks are added afterward at fixed material centers. These formulas include both equators, all curved/flat joins, and the two retained-band joins. They give a single \(C^2\) periodic position family with four different identifiable local regularity exponents.

## Metric and normal-tube enclosure

Every complementary radial leaf starts inside one of the native pieces. The directed calculation evaluates \(E-e,F,G-g\) at its midpoint, combines them with their respective radial derivative intervals over the leaf, and then divides by bounds for the original target. At fixed radius and fixed signed Rayleigh direction the numerator is an angular trigonometric polynomial of degree at most 80. The closest of \(N\) angular nodes and the trigonometric Bernstein inequality bound the continuous maximum by division by \(1-(80\pi/N)^2/2\). For the marked charts \(db^2\) occurs in both metrics. The true remaining cross terms are bounded by \(2\sqrt{1+U}\,\lvert db\rvert_g\), where \(U\) is the unmarked operator bound on the leaf. A separate enclosure uses the actual zeroth through second derivatives of the marking heights to bound positions, tangent vectors and second forms.

Write \(\nu=-(X_t\times X_u)/|X_t\times X_u|\) on the three lower charts and transport it across the seams. The two Sylvester tests for \(I/r\pm II\), with \(r=3833/10000\), give \(|\kappa_i|r<1\). To control global normal segments use cylindrical coordinates and the generating circle of radius \(A=69/80\). Along \(P_s=P+s\nu\), put
\[
 C(s)=\big(P_s-Ae_\rho(P_s)\big)\cdot\nu,\qquad
 C'(s)=1-A\,\frac{|P_{xy}\times\nu_{xy}|^2}{|P_{s,xy}|^3}.
\]
The negative half follows from \(C'(s)\le1\). The positive half uses the lower derivative bound with \(\rho_s\ge\rho-r\), or 32 closed offset intervals where this is sharper. On every complementary leaf, \(\rho>0.43021957\), \(C(s)>0.0000536098\), and the least signed Sylvester margin exceeds \(0.00008990\). The R443 receipt `60dd12d68779…` from run 46578892372 uses the same axis and gives \(C(0)-0.385>0.03927827\), \(1-AJ^2/(\rho-0.385)^3>0.96506106\), and \(\rho-0.385>0.99745854>A\) on the retained field. The displayed derivative therefore gives \(C(s)>0.04097827\) for every \(|s|\le0.3833\) there.

Projection to world azimuth and to \(\arg(\rho-A+iz)\) is a local diffeomorphism on every one of the offset tori. The unoffset complementary region satisfies \(\max(|z|,A-\rho)>0.40480637\), so the positive equatorial ray has its single preimage on the retained outer equator for a fixed azimuth. On the retained sheets \(z_v>1.320396\), so the outer equator is their unique zero-height circle. There \(\det(P_{xy},U_{xy})>2.06218\) and \(P_{xy}\cdot e_r(u)>1.38032\) give strictly increasing azimuth and winding one. Projection degree is preserved throughout the offset homotopy, making each offset a single graph. At fixed projected coordinates, oriented radial height is strictly increasing in \(s\) because \(C(s)>0\). Thus the entire two-sided normal map is injective. Compactness and the nearest-point normal condition give the claimed reach. The complementary bound on \(2|P|\) and the corresponding R443 bound on the centrally symmetric pair of retained bands give the stated diameter, including mixed point pairs, for every phase.

## Complete partition and endpoint witnesses

| Angular nodes | Radial tests | Outstanding leaves | Exact paid native radial width |
| ---: | ---: | ---: | --- |
| 2048 | 712 | 91 | 166218010622060131/72057594037927936 |
| 4096 | 433 | 122 | 271538206345328075/108086391056891904 |
| 8192 | 816 | 219 | 8807784487472786953/3458764513820540928 |
| 16384 | 438 | 0 | 2878282690421251/1125899906842624 |

Each continuation checks the field, band, source, radius, angular axis, diameter and Gram budgets against the previous receipt. It subdivides only the previous unproved closed radial intervals. Their interiors are disjoint, and their total rational length plus inherited paid length is exactly \(2+v_*\). Symmetry supplies the other half, with both signs of the height perturbations enclosed. The final receipt SHA-256 is `8911bcb4a7ca66d04edc41114baebd3fb954635995eca099adfac9d0c803b4af`.

At the retained equator, the difference of the two diametrically opposite marked material chord lengths, divided by two, is \(890055401587249083/4611686018427387904\). This is a lower bound for the maximal pointwise displacement after any rigid registration, including orientation reversal. For image noncongruence the four distinct Hölder exponents identify their four centers intrinsically to the embedded images. In the marked disks \(|\nu_z|>0.98844131\), so each exponent survives projection to a local height graph; the quintic background has bounded local third derivatives on each side of a radial knot. The second and third upper markers, at angles \(2\pi/3,4\pi/3\), have endpoint chord lengths whose absolute difference exceeds 0.1424237865799077. The directed calculation uses the actual flat polynomial at \(t=1/12\) in the lower chart, exact angular values at multiples of \(\pi/6\), the upper chart's half turn and central inversion, and the common endpoint world rotations. A congruence would preserve this identified pair distance. The images therefore have positive separation modulo rigid motions.

## Reproduction

Frozen science commit `769b55e27c837780b4d73d4a55cca271f347490d`; workflow `e69922dd28a649ea97b7a08094bc2c82086b07d5`; trigger `f96a4aa9d111423f2978fe683c48aad8ff97a30b`. From the topic directory, run the same finite point fitting and directed cover with

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python scripts/3f95_short_waist_d2_prefix_closed_run.py --science scripts --out /tmp/r445
```

The reusable arithmetic is in `3f95_short_waist_d2_prefix_finite_cover.py`. Run 46581106783 independently regenerated all three control identities and the final finite field. Its first cover attempt stopped on two independently imported Python interval classes. The successful run above uses one common directed arithmetic module throughout.

## Finite parent separation and three material meshes

Run 46582814699, job 142421331546, reproduced the complete finite child byte-for-byte and constructed the two earlier finite positions from their actual preceding controls, using the same chart knots, cut and exact seam conventions. At fixed radius the point consumer encloses the actual Cartesian tangent vectors and the original metric, then takes a directed lower bound on the absolute largest eigenvalue of the resulting normalized two-by-two difference. The angular index refers to the frozen 256-point full-period node bank. The three witnesses are on chart 5 outside every marked patch at phase zero.

| Finite field SHA-256 | Native radial coordinate | Angular index | Strict global lower bound |
| --- | --- | ---: | ---: |
| `1438128c1a8cce3ad47696743a52f71e9e9c872766695c589809c6bc868209c8` | 626482876736003/14073748835532800 | 58 | .13117275189353 |
| `51298f9d9298f87e85b06e21384efeba5d95168a2fe6e75bea5d38cc910be1b7` | 14409106164928069/28147497671065600 | 64 | .11829367437705 |
| `f6d0bf19c409a461fbdebc2b199744a053acc02fa35ea12fde07ae835733e19d` | 8144277397568039/112589990684262400 | 69 | .11076519074626 |

The same job emitted and reparsed the three ASCII STL files from the actual final finite coefficients. The sampling includes local radial and angular lines through the four identifiable marked disks. Each emitted file has 6120 vertices, 18360 undirected edges and 12240 faces, with two opposite face orientations per edge, positive signed volume and Euler characteristic zero. The maximum resolved vertical mark height is 4.778766296709015 × 10⁻⁹.

| Phase | File | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| 0 | R445-material-margin-0.stl | 3757049 | `7d50a5cd4abd99986c87eb3c3de206d2cce3664d7c44ec2fcf2bac65a27ca104` |
| π/4 | R445-material-margin-1.stl | 3751367 | `405eae70646bc00301f9e935cd5f0e95d199886b045edf5ec5a45948cbdcfbb5` |
| π/2 | R445-material-margin-2.stl | 3761610 | `91129d834a53ae353cb79a91818e223b813ea1bf844f48490c0e663284c73e1d` |

The mesh and witness source is frozen at `36394c6f63b77d90e0baf1a702139fd9b841430f`; trigger `d6b46c5f7464131f681086d6b78bb051cf7c5c3f`. The reproduction command is

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python scripts/3f95_short_waist_d2_prefix_meshes.py --science scripts --out /tmp/r445-meshes
```

The runner generated the mesh files in temporary storage. At this registration there is no separately delivered persistent copy of these three new files.

## Exact embedding of the three exported triangular surfaces

Run 46586323984, job 142432999475, reproduced the three ASCII files in the mesh table byte for byte. The frozen source was `69bce937b6d1eb523fef50c67b87e124be1e9c56`. Its `3f95_short_waist_mesh_embedding.py::verify` parsed each decimal coordinate as an integer after a common power-of-ten rescaling. The scale exponents for the three files were 40, 44 and 40. Every facet passed the strict test for positive orientation of the two-angle projection about the reference circle of radius 69/80. The selected regular projected ray had exactly one oriented preimage on each mesh. Every vertex link was a single cycle, every edge had two opposite incidences, the complexes were connected and the exact Euler count was zero. These checks certify that each of the three actual piecewise linear tori is embedded. The subsequent failure in this job occurred while checking the metric of a separately fitted cooriented family, after all three mesh checks had succeeded.
