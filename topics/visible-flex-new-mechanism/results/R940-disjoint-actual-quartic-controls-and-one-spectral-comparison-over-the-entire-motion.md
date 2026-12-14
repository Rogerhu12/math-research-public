# Independent spatial changes in the complete quartic motion

**Interval result on the full moving sphere.** There is one smooth comparison metric for the following second position field with uniform relative spectral error strictly below **75 ppm**. The sphere remains spatially $C^2$, continuous in that topology, embedded with reach at least $.298672>.1D_0$, and $D_0<2.986716$. One time has both $\delta_{\rm mat}>.300157D_0$ and $\delta_{\rm E}>0$. The estimate is above one ppm. This proof establishes a bound on one input and leaves convergence under refinement open.

## Positions and affected cells

Use exactly the [complete two-grid quartic field](./R940-an-all-time-interval-bound-for-the-two-grid-quartic-position-field.md) with control digest 214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe. To it add exactly the records listed below. The left column is the key of the input archive in the reconciliation program. Task refers to the index in the source, starting at zero.

| Key | Task | $c$ | $w$ | $k$ | $v_*$ | Records | Maximum ppm | Geometry leaves |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| local96 | single | 96 | 3 | 71 | .2408 | 18 | 74.3 | 7260 |
| local37 | single | 37 | 3 | 50 | .12191 | 7 | 74.3 | 8765 |
| other710 | 0 | 64 | 3 | 71 | .2408 | 5 | 74.95 | 8392 |
| other711 | 1 | 63 | 3 | 50 | .12191 | 3 | 74.85 | 13549 |
| other712 | 2 | 97 | 4 | 50 | .12191 | 69 | 74.85 | 15748 |

For angular center $c$, half width $w$ and radial cell $k$, the changed pairs are
$$
 c-w-2\le j<c+w+2,\qquad k-2\le l<k+3.
$$
Each pair uses cells $j$ and $239-j$ including their mirror copies. In physical angular cell units let $B_3$ be the centered cubic cardinal spline. On side zero use angular variable $u$ and on side one $240-u$. For the mode indexed by $(n,m)$ sum the translates $B_3(u-i)$ over integers $c-w\le i\le c+w$ with weights one for $m=0$, otherwise $(i-c)^m/(w^{m-1}C_n)$ where $C_0=150$ and $C_n=w$ for $n>0$. Use these modes in order
$$
 (1,0),(0,1),(2,0),(3,0),(1,1),(0,2),(1,2),(2,1).
$$
Multiply by $2.25(v-v_*)^n/(n d^{n-1})$ for $n>0$ and by one for $n=0$ on cell $k$. Here $v_*$ is the listed radial center, with auto denoting the midpoint, and $d$ the half width of cell $k$. Use quintic Hermite polynomials outside that cell, matching its two-jets at both ends and going to zero through order two at nodes $k-2,k+3$. All boundary two-jets thus vanish. No extension changes the polar chart or the waist.

Each chosen.json record gives a side, a control index $0\le i<284$ and the eight integer Cartesian triples to multiply by $10^{-10}$ in the unscaled chart. The position increment goes into control $i-4q$ on every adjacent independent link $q$ with $4q\le i\le4q+4$. It also enters displacement control $i$. In particular a shared endpoint changes exactly once in each incident piece. The angular reversal on the other side is implemented by negating the odd powers of the local angular polynomial. The true control 284 retains its original exchange symmetry, so reflection in time is continuous there.

## Verification and assembly

| Key | Pinned input | Run and job | Artifact | Archive SHA-256 |
|---|---|---|---:|---|
| local96 | [source](https://github.com/Rogerhu12/math-research-public/blob/58802b08d579639741171a91ed8e37aec7c9b043/topics/visible-flex-new-mechanism/scripts/r940_restore_the_real_high_belt_contact_by_local_quartic_rows_and_all_three_material_variations.py) [workflow](https://github.com/Rogerhu12/math-research-public/blob/58802b08d579639741171a91ed8e37aec7c9b043/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [run 49328964474](https://github.com/Rogerhu12/math-research-public/actions/runs/49328964474) 151792533725 | 16777900005 | 658d768d6bc801e4236104a49c968d7a24e14e146dacf75febaf8877137ee980 |
| local37 | [source](https://github.com/Rogerhu12/math-research-public/blob/26a4a937b7ac3d5cca7568bb468ca1c2eda8eb23/topics/visible-flex-new-mechanism/scripts/r940_reach_the_second_exposed_contact_at_quartic_belt_cell_37_with_real_compact_fields.py) [workflow](https://github.com/Rogerhu12/math-research-public/blob/26a4a937b7ac3d5cca7568bb468ca1c2eda8eb23/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [run 49337468392](https://github.com/Rogerhu12/math-research-public/actions/runs/49337468392) 151823122568 | 16780984662 | 4675139786e8f1d3655334d316e05261e9fd4fb4a333109ef7b7a42b581a81bc |
| other710 | [source](https://github.com/Rogerhu12/math-research-public/blob/c06f27b2232314b6db5709832d75219e590c74f2/topics/visible-flex-new-mechanism/scripts/r940_pay_all_high_contacts_in_the_first_two_groups_of_the_belt_motion_on_their_full_supports.py) [workflow](https://github.com/Rogerhu12/math-research-public/blob/c06f27b2232314b6db5709832d75219e590c74f2/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [run 49343900738](https://github.com/Rogerhu12/math-research-public/actions/runs/49343900738) 151846351299 | 16787676364 | dfc65e3d7fd045c7f99e944b26ffcd63392484be15c43529441c8088b92393d5 |
| other711 | [source](https://github.com/Rogerhu12/math-research-public/blob/c06f27b2232314b6db5709832d75219e590c74f2/topics/visible-flex-new-mechanism/scripts/r940_pay_all_high_contacts_in_the_first_two_groups_of_the_belt_motion_on_their_full_supports.py) [workflow](https://github.com/Rogerhu12/math-research-public/blob/c06f27b2232314b6db5709832d75219e590c74f2/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [run 49343900738](https://github.com/Rogerhu12/math-research-public/actions/runs/49343900738) 151846351504 | 16787843431 | bac1b2378d4dcfe53a047ffb24d06e6840ece332efa6152f9ec496e7e0e95404 |
| other712 | [source](https://github.com/Rogerhu12/math-research-public/blob/c06f27b2232314b6db5709832d75219e590c74f2/topics/visible-flex-new-mechanism/scripts/r940_pay_all_high_contacts_in_the_first_two_groups_of_the_belt_motion_on_their_full_supports.py) [workflow](https://github.com/Rogerhu12/math-research-public/blob/c06f27b2232314b6db5709832d75219e590c74f2/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [run 49343900738](https://github.com/Rogerhu12/math-research-public/actions/runs/49343900738) 151846351082 | 16789701056 | 46494cf17f5f3fbc05690342efe39f708d4569b12fce4f6fb3415e7ba489cc31 |

| Key | chosen.json SHA-256 | support.json SHA-256 |
|---|---|---|
| local96 | abead0cf93538bc6fc2749b33dccabdaa460aed560691e6b88949c7b977b4cdd | 8969afe957f1e6a3cf779944835124d09083a4b15ffc1c7cc9723057bdfd5a92 |
| local37 | 36b35a9721df09fb5b6247ffa32d90a80a502f9545266d9f618e8437fcd0ead1 | 7fa54fdc0a1ba75cbb690eac6e3b3db8002c2f143cbee4b7a4670c17b47fb48e |
| other710 | 9a9aa79bd2d9c3eaba2092c20ed80e49ffa2fcb2f1f4da894557b70b63196c68 | af9b451b3ef4e225007794ff74f5121a4c8e28c2eca76ec24de7b1efae6e7f0c |
| other711 | 8c3ffe7149dee3d5a72356960b1b4762ba4d109d242061609f15adb1be74d76a | 3aea45fba778cdc2389925b0ac12b0caa2315337b22efb17634013dd6504ec87 |
| other712 | d791792fef472aed13cc1e882e1d02b55b0d373f26542425d1bf8f49deb04248 | 8202c96ded6423f9bcdae616faae85d576187711428c7617d5fae0ffeab267f2 |

The support.json file in every archive checks both paired cells over the affected rectangle. Each test uses all 142 real time intervals, including the reversed and exchanged half. Both curvature signs, the combined displacement from the base and all degree-eight Gram coefficients are checked on the changed positions by the [same interval tests](./R940-an-all-time-interval-bound-for-the-two-grid-quartic-position-field.md#complete-interval-computation). The chosen.json records specify the geometry exactly. The floating optimization used to obtain them is outside the proof.

[Reconciliation source](https://github.com/Rogerhu12/math-research-public/blob/133b1e1c6ab55671b71486eddb6a056da17a33ce/topics/visible-flex-new-mechanism/scripts/r940_assemble_every_real_quartic_sector_replace_all_260_changed_pairs_and_bound_motion.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/133b1e1c6ab55671b71486eddb6a056da17a33ce/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49352770540](https://github.com/Rogerhu12/math-research-public/actions/runs/49352770540), job 151878263624. Archive 16792131532 SHA-256 10900b22b2df1071e5a936a57fb9091b179c18e9b5aa4669b9313be40ce78415. The merged.json digest is 7b4428b4103caad0e822019738ec09ce1a85fc33d6c056e618602e936e817e67.

The reconciliation checks the original and replacement digests, every expected index set, the length of each table and disjointness of the paired rectangles. The latter excludes simultaneous changes on either physical side. Replace all old tests inside the rectangles, whether or not the old threshold was already good. The combined record has 260 altered pairs and 11980 unchanged pairs. All 12240 pass, with 3543020 geometric leaves, zero unresolved tests and displacement below $.00014$. The spectral counts at the verified thresholds are as follows.

| ppm | Pairs |
|---:|---:|
| 74.3 | 242 |
| 74.5 | 12 |
| 74.6 | 1 |
| 74.75 | 11974 |
| 74.85 | 3 |
| 74.95 | 1 |
| 75.0 | 7 |

By strictness, compactness in time and convexity of both inequalities in the comparison metric, the local comparisons give a single smooth global metric as in the unmodified result. Its position criterion also gives the claimed diameter, reach and embedding bounds here. The waist chord measurements at the beginning and end of the first link are unchanged. Applying the [critical-value argument](./R940-an-all-time-interval-bound-for-the-two-grid-quartic-position-field.md#simultaneous-displacement) to the new initial sphere proves both displacement statements together.
