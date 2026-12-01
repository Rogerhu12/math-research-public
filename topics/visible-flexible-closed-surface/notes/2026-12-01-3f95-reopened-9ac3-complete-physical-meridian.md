# Nine Cartesian steps across the former R443 boundary

The complete 2352 material chart on the R458 position 93c5 fixes the R395 metric and both antipodal equatorial material marks. A new group of 783 Cartesian coefficients on 28 meridian spans and angular modes through 9 now moves the interior dividing circle and the adjoining former R443 annulus. The new group ends with a zero two-jet at the outer equator. Across the inner equator it uses the same odd/even antipodal parity as R458. Its source and coefficients specify true three-dimensional positions at every phase.

The new group's length is the meridian arclength all the way to the outer equator. The preceding six groups and the material map retain the former complementary arclength. They extend across their old boundary by zero displacement with two vanishing derivatives. The bare 9ac3 and d15d node at the common boundary agree in all 369 binary64 entries. At the outer equator the constant vertical first and second meridian traces have exact values 391/160 and 5/2. The original four marks stay attached to their physical charts.

The first, second and third fits accepted three actual steps each. Their coefficient SHA-256 values are bf76ed046736aa86876950b833b7b18de8ba1f0190e53644285494bd5d9133d3, 29853ff237b8349e402e729131954aea363305c2863f264a14b44a5e0874d349 and 54a7156f0ed3b85c366aef9c234ce64fe1907f33fa406ea361bc6ed2476f961f. All comparisons here use the single registered R395 metric.

| Independent meridian × angular grid | Offset | Total peak | Former annulus peak | Largest absolute principal curvature |
|---|---:|---:|---:|---:|
| 71 × 149 | .37 | .076226225 | .011661599 | 2.594061679 |
| 109 × 181 | .73 | .076324156 | .011658579 | 2.594083084 |
| 151 × 223 | .53 | .077089185 | .011669212 | 2.594071620 |

Each grid includes the original complementary radial knots and the six prior groups' additional knot sites. The angular tiles cover the whole circle. All displayed maxima are rounded upward. An earlier unsliced host evaluation ended with exit 137. The completed tiled observations use all the original requested nodes and six physical derivatives.

The new position's directed initial diameter is at most 3.82614733744075. The two opposite equatorial material witnesses have unchanged positions at each endpoint, and their directed chord-length difference gives an O(3) material bound above 0.19300000000663. The minimum vertical transversality of the four distinguished image marks exceeds 0.11761409210, and the change in endpoint distance between marks 2 and 3 exceeds 0.13691798682. Endpoint image incongruence follows once the new full embedding is certified.

## Directed transport on the reopened interval

Write the old Volterra variables as \(P,B\), with \(P'=A B\) and \(B=(\int P\,dF)/F\). On the appended interval, \(F>0\) and \(F'\ge0\). At the left and right ends of one panel write \(\lambda=F_0/F_1\) and \(h\) for its length. For \(h\sup|A|<1\), both functions stay in \([-C,C]\) where \(C=\max(|P_0|,|B_0|)/(1-h\sup|A|)\). This follows by bounding \(P-P_0\) by \(h\sup|A|\sup|B|\), and by expressing \(B\) as a convex combination of its initial value and previous values of \(P\) on the same panel.

With interval operations, first enclose \(P\) using this absolute bound. Take the hull of \(B_0\) and \(\lambda B_0+(1-\lambda)P_{\rm box}\) to enclose the whole panel of \(B\). Reintegration encloses \(P\) and both right endpoints. This step accommodates both signs of \(A\) throughout the full appended interval. The original and complete arclength enclosures are passed explicitly to their respective groups. The normal-tube verifier on the reopened band requires positive vertical meridian derivative and cylindrical radius above the angular reference axis. The fixed outer equator is the only zero of height on this band when those gates hold everywhere. All other charts use their original degree test.

The separate continuous metric and normal-tube calculations use the actual modified annulus. Their terminal receipts will determine the certified whole-surface bounds.

```sh
node scripts/3f95_short_waist_d2_open_outer_band_positions.cjs solve INPUT INPUT/open-outer-band-group.json
node scripts/3f95_short_waist_d2_open_outer_band_positions.cjs observe INPUT INPUT/open-outer-band-group.json
node scripts/3f95_short_waist_d2_open_outer_band_certificate.cjs gram INPUT INPUT/open-outer-band-group.json gram.json
node scripts/3f95_short_waist_d2_open_outer_band_certificate.cjs size INPUT INPUT/open-outer-band-group.json diameter-and-marks.json
node scripts/3f95_short_waist_d2_open_outer_band_certificate.cjs tube INPUT INPUT/open-outer-band-group.json geometry.json 15
```
