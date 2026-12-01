# R460. A closed refinement that moves the former outer annulus

For the original R395 material metric, the closed 54a7 family has relative Gram error at most **0.07900000000000001** at every material point and time. Its direct predecessor 2352 has a verified error of at least **0.08254469523163153**. The new family has reach at least **0.3833**, initial diameter at most **3.826147337440751**, material motion at least **0.1930000000066398** modulo all Euclidean isometries, and distinct endpoint images modulo Euclidean isometry. The metric target of \(10^{-6}\) remains open for this closed family.

## The actual change in position

The two base archives are d15d and 9ac3. The six earlier physical groups in order are 6de7, ee6d, 5bef, 6ad9, e7c4 and 93c5. R458's 2352 material map remains fixed. Add a seventh Cartesian group of 783 controls, with 28 radial spans and Fourier modes through nine, over the **complete** half meridian. Three successive groups of three accepted steps end at coefficient SHA-256 54a7156f0ed3b85c366aef9c234ce64fe1907f33fa406ea361bc6ed2476f961f. The [production note](../notes/2026-12-01-3f95-reopened-9ac3-complete-physical-meridian.md) identifies the intermediate fields and commands.

The old and new groups use their respective arclength normalizations. The first six groups have zero displacement and zero first and second derivatives at the former dividing circle. The material map extends there by the identity to second order. The 369 entries of the d15d and 9ac3 base traces agree. The seventh group moves this circle and the adjoining 216 outer pieces. At the outer equator it has zero two-jet. At the inner equator the Cartesian Fourier coefficients obey the original even and odd antipodal reflection rules. These properties give one closed \(C^2\) position through the six charts for every \(0\le h\le\pi/2\). Common rotation covers the moving position contributions at all times. The four original local height marks retain their fixed material centers.

## Complete fixed-metric comparison

At phase zero in the actual 2352 field choose chart 5, \(t=0.5170851370851371\), \(u=2\pi(12080)/16384\), and the Rayleigh direction \((1,0.080078125)\). Its material arclength lies in [2.2299896305059828, 2.2299910560129828], past the marker support. Direct evaluation from the physical archive and the original metric gives the lower bound above.

For 54a7, start with all 392 original radial intervals of charts 3 through 5, including the altered 216 outer intervals. Bound both signs of the actual normalized Gram difference on each closed radial interval and the entire angle, including radial variation and the original metric at the registered material point. The two arclength ranges are enclosed independently. The localized mark estimate charges eight leaves an additive allowance at most 0.000245172715351692. The six levels accept 226, 129, 33, 537, 416 and 4 leaves, for 1,345 terminal leaves. The exact accepted radial numerator is 15576890575604482885591488987660288 in units of \(2^{-112}\). This is width three, with zero unresolved mass. Reflection supplies the other half. The comparison gives a strict gap exceeding 0.00354469523 on the same fixed metric. The full Gram transcript SHA-256 is 3274a1ac1b19251b2eae6b39f835ac713bf77bb5cc7881838efa0dfd81322f1a.

## The new family's normal tube

Use the actual position and its first and second derivatives, including the four marks. At a cell with unit normal \(n\), interval positivity of the two matrices \(I/0.3833\pm II\) gives the strict principal-curvature bound. The angular projection uses generating-circle radius \(A=0.8625\). At every normal translate \(P_s=P+s n\), \(|s|\le0.3833\), the lower bound on horizontal radius excludes the rotation axis and the support
\[
 (P_s-A e_\rho(P_s))\cdot n
\]
is positive. The curvature bound and the positive support make projection onto the two toroidal angles a local diffeomorphism. The complementary charts exclude the positive meridional ray by height or radius. On the outer part the proof bounds \(P_{t,z}>0\) and \(\rho>A\), and the retained outer equator has height zero and winds once. This gives degree one at the central surface. Continuity preserves the degree for all normal translates. At fixed toroidal angles, distance from the generating circle strictly increases with signed offset, with derivative equal to the reciprocal of the normal component of the meridional ray. Consequently the normal layers are embedded and mutually disjoint, giving the asserted reach.

The table lists newly accepted angular and radial cells. At each level the unfinished radial cells are bisected and their unfinished angular indices are exactly subdivided.

| Angular subdivision | Accepted | Unresolved |
|---:|---:|---:|
| 128 | 12,191 | 12,897 |
| 256 | 19,692 | 31,896 |
| 512 | 17,889 | 109,695 |
| 1,024 | 294,747 | 144,033 |
| 2,048 | 460,812 | 115,320 |
| 4,096 | 355,685 | 105,595 |
| 8,192 | 317,815 | 104,565 |
| 16,384 | 418,260 | 0 |

At the final level the exact angular denominator is 8,192 and the radial denominator is \(2^{112}\). The full accepted numerator is 127605887595351923798765477786913079296, exactly \(3\cdot8192\cdot2^{112}\). The final global lower margins are \(3.220409415756518\times10^{-8}\) for the two signed curvature tests, \(7.490833976442345\times10^{-7}\) for translated normal support, 0.04252365591045936 for horizontal radius clearance, and 0.41070283263555457 for the degree test. Each interval outside the original 9ac dividing circle uses the modified 54a7 position in this coverage.

## Diameter, endpoint motion and physical meshes

The verified size bound gives \(\mathrm{reach}/D>0.10017910085\). The distance of the two opposing equatorial material points belongs to [2.7696231028888567, 2.7696231028889167] initially and [3.1556231029021964, 3.1556231029022586] finally. An isometry preserves their distance, so half its change gives \(\delta_{\rm mat}/D>0.05044238576\) including reflections. The four distinguishable regularity marks are transverse with margin greater than 0.11761409210644. The chord between the second and third marks changes by more than 0.13691798682446. These labeled features of the embedded endpoint images certify \(\delta_E>0\).

| Phase | STL bytes | SHA-256 |
|---|---:|---|
| 0 | 3,745,298 | dd849d07e0bcdca0908741cc92f438e7094b4f8099b4eaec822a00123a4f1eaf |
| \(\pi/4\) | 3,741,735 | ff0dc0808e4091b8575fc33dcca2f7edede613830850e02fd1954a9face7074a |
| \(\pi/2\) | 3,751,232 | 29d93b235864a86dcb0741d2f3e9fe6c04bbab4108ad24974b645eceac7c58e2 |

The three generated meshes each have 6,120 vertices, 18,360 edges and 12,240 oriented triangles. Integer tests on their stored decimal coordinates give closed connectivity, Euler characteristic zero, positive projected facet orientation and one crossing of the regular ray. The mesh verification digest is 8c333217bba8a22ee4b79d582f39f2e2bcafb2325fef112114a560387d95ad12. All three files are individually below five megabytes.

The certificate and the physical mesh generator are [open_outer_band_certificate.cjs](../scripts/3f95_short_waist_d2_open_outer_band_certificate.cjs) and [open_outer_band_meshes.py](../scripts/3f95_short_waist_d2_open_outer_band_meshes.py). The 1962 continuation changes the seventh group again and requires its own geometric proof.
