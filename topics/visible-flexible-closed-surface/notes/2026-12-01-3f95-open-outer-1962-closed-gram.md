# Nine more physical steps across the former annulus boundary

Starting at `54a7156f0ed3b85c366aef9c234ce64fe1907f33fa406ea361bc6ed2476f961f`, nine accepted full-meridian Cartesian steps yield `196262a58025aae63874672fb92ab19eca7b9931342de49b5e42c44adc7339eb`. The six earlier positions, 2352 material chart, 216 original 9ac pieces as the geometric base, and the R395 reference metric are the same. Each group of three steps uses its own radial and angular sites. Consecutive digests identify each of the 783-component parameter vectors.

## Separation on the same fixed metric

For 54a7 choose chart 5 at t=0.5165562913907285, angle 2π·4374/16384 and phase zero. The literal Rayleigh coefficients (1,−0.103515625) give relative error greater than **0.07701725256349303**. The interval for the marked material coordinate is [2.22929174658851, 2.229293164792674] and separates the witness from the stationary marker support. The entire new closed surface at every phase has relative error **at most 0.074**. These two bounds give a strict reduction exceeding 0.00301725256.

The six proof levels accept respectively 225, 129, 37, 507, 476 and 4 radial leaves. The corresponding counts of unaccepted parent intervals are 167, 205, 373, 239, 2 and 0. The certificate measures all 216 pieces of the original annulus on the changed position, and charges the stationary markers on eight leaves. Old accepted mass plus all remaining children equals the original mass at each level. The final numerator 15576890575604482885591488987660288 in units of 2⁻¹¹² gives full radial width three. Antipodal reflection supplies the remaining three charts. Body rotation and the stationary-marker gradient allowance cover all phases.

The two reference arclengths used for the physical bases lie in [2.2828769526296995, 2.2828854727216874] and [3.1398967943451113, 3.140064604275455]. Three independently shifted grids gave peaks of 0.070859422935, 0.070983559034 and 0.070985669864. The new field has its own directed diameter bound **3.821853608426166** and its opposing equatorial chords give material motion at least **0.1930000000066398**. The two marked chords differ by more than 0.13415984198292, with transversality greater than 0.11816958787011. This receipt concerns the metric, size and chords. The full normal tube requires the new field's own cover.

## Reproduction

Use the native d15d directory and its six previous physical groups with the checked 54a7 parameter file. Run from the topic scripts directory.

```sh
node 3f95_short_waist_d2_continue_open_positions.cjs solve "$fields" "$base54a7" "$work/1962.json"
node 3f95_short_waist_d2_continue_open_positions.cjs gram "$fields" "$base54a7" "$work/1962.json" "$work/1962-gram.json"
node 3f95_short_waist_d2_continue_open_positions.cjs size "$fields" "$base54a7" "$work/1962.json" "$work/1962-size.json"
```
