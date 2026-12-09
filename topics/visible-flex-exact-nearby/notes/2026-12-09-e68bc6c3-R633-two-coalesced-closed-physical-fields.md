# Two closed C² material fields with all four original R633 turning heights

Both original directional height columns now have explicit closed-surface C² representatives. Their complete physical turning heights agree coefficient by coefficient with the original R633 forward and reverse data. The representatives preserve the true turning brackets, all modes at the two remote ends, the four complete constant heights across the turn pads, and both polar disks. The underlying construction gives six possible pairs differing only in the length of two radial endpoint contributions. The following prices concern these specified fields. The original R633 inverse and its controls apply to the original two weak columns. The bilinear form, source and full five borders for a changed pair require their own comparison.

## Coalescing the original negative P7 intervals

Measure the actual physical height polynomial in each successive original interval in increasing travel time. For the reverse column reverse both the element order and the Bernstein controls. Check that each adjacent pair has identical time and identical physical height in all modes after zero extension. Read the full original interval endpoints as rationals determined by the stored binary64 times, including the local dyadic step fractions. The two chains contain 13,291 and 18,334 polynomials over precisely the original 3,930 native material slabs.

Collect consecutive original intervals until their total width reaches one millionth. Absorb any final shorter packet into the preceding one. On a one-interval group retain the original polynomial. On a longer group evaluate the old piecewise height at each of the eight equally spaced points from 0 to 1 in a normalized group coordinate and select one degree-seven interpolating polynomial by a fixed dyadic computation. The endpoint controls are set from the original physical heights verbatim. The resulting selected controls, viewed as exact dyadics, define the new polynomial. The reconstruction uses the exact inverse of the rational Bernstein collocation matrix to choose its binary64 coefficients. No bound on interpolation error is presumed.

At an interior group boundary choose a single binary64 slope and a single binary64 second derivative per angular mode. The selection uses the two adjacent lengths and the H1 Gram in the companion [local Hermite comparison](2026-12-09-e68bc6c3-R633-optimal-conforming-hermite-seams.md). At each endpoint preserve the height and add two adjacent Bernstein controls. At the left these corrections are h*deltaSlope/7 and 2h*deltaSlope/7+h²*deltaSecond/42. The right-end first-derivative sign reverses. The exact corrections use the selected common dyadic jet minus the original polynomial's exact endpoint jet. The extended arithmetic bounds the differences and resulting control prices. This defines the exact same jet on both sides without requiring that the rounded selected point be the exact rational minimizer. The two inactive middle controls and the two heights are preserved.

For each old interval restrict the new polynomial by de Casteljau to its actual two dyadic endpoints. For radial energy, differentiate on the full group before restricting, and differentiate the old field using its own width. Compare all the resulting Bernstein coefficients directly. For the common jet correction compute the full derivative-control differences after simultaneously adding its left and right corrections. Integrating the squares by the Bernstein Jensen bound includes their interaction. In each group one triangle inequality combines the old-to-group and the group-to-common-jet bounds. Distinct groups then add in integral square. The three measured components are value, physical angular derivative and physical radial derivative. The sums include the true normalized angular mean. Extended precision has at least 63 fraction bits. The operation allowances, evaluation radii and final upward factors are given in the source.

| Direction | Groups | Groups with several old cells | H1 change from coalescing | H1 change from common jets | Combined internal H1 change | Largest internal coordinate radial second derivative |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| F | 13,188 | 103 | 3.387371e−8 | 1.721428e−11 | 3.387552e−8 | 18,526 |
| R | 18,216 | 118 | 1.084177e−8 | 5.621775e−12 | 1.084239e−8 | 12,647 |

The previous uncoalesced arithmetic-mean extension had internal H1 comparison bounds above 1e8. The present prices compare directly with the original accepted P7 polynomials. The measured first-derivative rank at a seam of the old pair and its restriction to that pair and the P355 addition continue to hold.

## True turns, positive extensions and the eight physical slots

At each numerical negative endpoint add an exact degree-seven correction on the smaller of the first or last group width and the prescribed positive cutoff width d. Its height vanishes at both ends. Its first two derivatives vanish at its interior end. Its first two derivatives cancel the exact radial slope and second derivative at the numerical turning endpoint. On the full interval between that endpoint and the positive fixed face use the original angular height exactly, with zero radial slope and curvature. This interval contains every admissible true turn. On the positive wing use the four [quintic extensions through both polar disks](2026-12-09-e68bc6c3-R633-quintic-extensions-through-both-polar-disks.md). Equality of all four complete Fourier heights and both flat radial jets was verified in the join. Each outer cut, including the full angular mean and both radial derivatives, joins exactly to zero on its disk. Thus no additional interface distribution is introduced.

For each of the 4,119 original material elements keep the maxima of the eight real-coordinate frame slots specified by the original physical metric, and also their moduli on both complex angular edges of each strip. Bound the absolute value of each sine or cosine by cosh(3j s), retaining the normalized orthogonal cosine weights. If w is the material scale and u its logarithmic derivative, the three Hessian numerators are h_tau,tau−u h_tau, h_tau,theta−u h_theta and h_theta,theta+u h_tau. In addition to h and the two first derivatives divided by w, include both first derivatives divided by w². To bound denominators on an individual latitude interval, start at either certified true root scale and integrate |u|<1.003. The code keeps the larger lower bound. The joint bound below takes the maximum over all eight slots, all original cells and all normalized two-component coefficient vectors. Cauchy–Schwarz is applied to the F,R bounds on each same cell. It precedes taking the maximum over cells.

| Endpoint choice d | Whole negative H1 change F | Whole negative H1 change R | Real frame, unit pair | Strip .0009, unit pair | Strip .005, unit pair |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1e−4 | .007454711 | .002317872 | 9.977673e7 | 2.526295e8 | 2.216162e20 |
| 1e−6 | .000898013 | .000521950 | 2.834906e8 | 7.135739e8 | 5.883349e20 |
| 1e−8 | .000089831 | .000052204 | 2.834744e10 | 7.135334e10 | 5.688620e22 |
| 1e−10 | .000009014 | .000005231 | 2.834742e12 | 7.135330e12 | 5.686673e24 |
| 1e−12 | 9.318402e−7 | 5.327710e−7 | 2.834742e14 | 7.135330e14 | 5.686654e26 |
| 1e−14 | 1.236720e−7 | 6.303525e−8 | 2.834742e16 | 7.135330e16 | 5.686653e28 |

These are upper bounds. They give no positive lower bound on the physical amplitude, and no obstruction to smooth solutions. The real bound at d=1e−4 would contribute less than 0.001 on its own if the new two-vector norm is below 1.0022e−11. A separate test of the entire physical solution must include the low field and parameter increments, consistent new linear response coordinates, and the relevant angular chart. The previous action, Schur singular value and high coefficient bounds have not been transferred to this pair.

## Material records

The source `r633_coalesced_negative_waves.py` at 8ba2558a04a884892f8e9e99fb1498e1b8885afc and workflow `.github/workflows/exact-nearby-e68-r633-coalesced-native-waves.yml` at 3dc39efc42c34aabc76ab115a053e1784e2e3c9d consumed the 28 previously identified native wave archives and the exact installed mesh. The join separately verified the positive node-jet members against f40198b4f5834da4bddcfd2cc7aec9d858b7f6dee473b807e73272fbf31ecc3f and 9efd4044da5c9eed7b2271212efd43be0d0d24ac413a303ef31e7d637c2bd6b0.

| Run 48327183170 | Job | Artifact | ZIP SHA256 |
| --- | ---: | ---: | --- |
| F native chain | 148385394136 | 16295683580 | 7952672ce10ab07e7d324b25b86c03b25e98e1514dba14730360b725d5b9844a |
| R native chain | 148385394888 | 16296108758 | b43de217b1b2c03bc1048b2a7c19cda3b2465eae8ad4d939006f43b00a74baaf |
| Both whole fields | 148390106108 | 16294909947 | ba95c0f595f69bf34177637383f51b458bc775259f432b3dc165bb22e513d306 |

The two new native node/jet and full element files have SHA256 a9fe6c0323a146c83a795e515939aacac6290b8e7e0c0199a451fdfcf216b7a39 and a2f5e5cbcc1171c00b91a607d015076eb2e1cefe69785d5fcc04aca908a4b3b. For the full material frames `closed-wave-physical-jet-bounds.npz` has SHA256 cca34bfc382760cccbb1c919535bd1b146ad7feb403f74f448358e820c7002d3 and `closed-wave-physical-bounds.json` has SHA256 1b9abe0e1b5bd1e19d0ae4030f2d96e7dfec33686b293301db6e773580bebce2. The F and R jobs actually pulled at 14:42:54.286370554 and 14:42:49.436501329 UTC on 9 December 2026, both at 3dc39efc42c34aabc76ab115a053e1784e2e3c9d. The join pulled at 14:49:19.804363872 UTC at a8ee994df766fc6ed3e7da0a7fc55bddd7bcdc36. All used the original root and topic rule blobs b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12.
