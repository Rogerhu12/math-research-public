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

## The motion with eleven disjoint changes

**Second full interval result.** Start directly from the same unmodified two-grid table. Apply exactly the following eleven changes. This list supersedes all five edits in the first statement. It retains the first two and replaces the other three. All coordinates, radial polynomials, cubic cardinal weights, two-sided insertions and integer units use the definitions above. The uniform error for one smooth metric on this complete motion is strictly below **74.75 ppm**. All the diameter, reach, immersion, embedding, time continuity and simultaneous displacement statements remain true.

| Key | Task | $c$ | $w$ | $k$ | $v_*$ | Records | Maximum ppm | Geometry leaves |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| local96 | single | 96 | 3 | 71 | .2408 | 18 | 74.3 | 7260 |
| local37 | single | 37 | 3 | 50 | .12191 | 7 | 74.3 | 8765 |
| cross620 | 0 | 62 | 4 | 71 | .2408 | 8 | 74.5 | 9812 |
| nextSix0 | 0 | 105 | 2 | 71 | .2408 | 3 | 74.3 | 5680 |
| nextSix1 | 1 | 108 | 2 | 76 | auto | 5 | 74.5 | 5838 |
| cross621 | 1 | 62 | 2 | 50 | .12191 | 6 | 74.3 | 10406 |
| end1180 | 0 | 116 | 2 | 78 | auto | 2 | 74.6 | 5683 |
| nextSix2 | 2 | 108 | 2 | 50 | .12191 | 5 | 74.5 | 5723 |
| cross622 | 2 | 97 | 2 | 50 | .12191 | 9 | 74.3 | 9989 |
| nextSix3 | 3 | 106 | 2 | 58 | auto | 3 | 74.3 | 5775 |
| nextSix4 | 4 | 20 | 2 | 60 | auto | 2 | 74.5 | 16408 |

| Key | Pinned input | Run and job | Artifact | Archive SHA-256 |
|---|---|---|---:|---|
| local96 | [source](https://github.com/Rogerhu12/math-research-public/blob/58802b08d579639741171a91ed8e37aec7c9b043/topics/visible-flex-new-mechanism/scripts/r940_restore_the_real_high_belt_contact_by_local_quartic_rows_and_all_three_material_variations.py) [workflow](https://github.com/Rogerhu12/math-research-public/blob/58802b08d579639741171a91ed8e37aec7c9b043/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [run 49328964474](https://github.com/Rogerhu12/math-research-public/actions/runs/49328964474) 151792533725 | 16777900005 | 658d768d6bc801e4236104a49c968d7a24e14e146dacf75febaf8877137ee980 |
| local37 | [source](https://github.com/Rogerhu12/math-research-public/blob/26a4a937b7ac3d5cca7568bb468ca1c2eda8eb23/topics/visible-flex-new-mechanism/scripts/r940_reach_the_second_exposed_contact_at_quartic_belt_cell_37_with_real_compact_fields.py) [workflow](https://github.com/Rogerhu12/math-research-public/blob/26a4a937b7ac3d5cca7568bb468ca1c2eda8eb23/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [run 49337468392](https://github.com/Rogerhu12/math-research-public/actions/runs/49337468392) 151823122568 | 16780984662 | 4675139786e8f1d3655334d316e05261e9fd4fb4a333109ef7b7a42b581a81bc |
| cross620 | [source](https://github.com/Rogerhu12/math-research-public/blob/5132807c512dd29bbfba4b18b1ff159bf5fdc1d9/topics/visible-flex-new-mechanism/scripts/r940_use_the_two_angular_footprints_at_center_62_on_distinct_radial_levels.py) [workflow](https://github.com/Rogerhu12/math-research-public/blob/5132807c512dd29bbfba4b18b1ff159bf5fdc1d9/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [run 49350879270](https://github.com/Rogerhu12/math-research-public/actions/runs/49350879270) 151871512359 | 16791486797 | d5a1886166e69a104dc8011be5f3e7313c92755b1be9046940a9b9b9928e5bbe |
| nextSix0 | [source](https://github.com/Rogerhu12/math-research-public/blob/de49e50e71e08ab2aa6374104d0c67d2aa0b549c/topics/visible-flex-new-mechanism/scripts/r940_fit_the_six_remaining_pairs_of_the_new_quartic_pressure_table_on_every_changed_rectangle.py) [workflow](https://github.com/Rogerhu12/math-research-public/blob/de49e50e71e08ab2aa6374104d0c67d2aa0b549c/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [run 49351370718](https://github.com/Rogerhu12/math-research-public/actions/runs/49351370718) 151873284442 | 16790538201 | 2a9bfa79c8c9e80dbc504067ec82985385c55ab055f8912b68c24e57c61707b8 |
| nextSix1 | [source](https://github.com/Rogerhu12/math-research-public/blob/de49e50e71e08ab2aa6374104d0c67d2aa0b549c/topics/visible-flex-new-mechanism/scripts/r940_fit_the_six_remaining_pairs_of_the_new_quartic_pressure_table_on_every_changed_rectangle.py) [workflow](https://github.com/Rogerhu12/math-research-public/blob/de49e50e71e08ab2aa6374104d0c67d2aa0b549c/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [run 49351370718](https://github.com/Rogerhu12/math-research-public/actions/runs/49351370718) 151873284334 | 16791088950 | 5f072c4f697316f5e15939ac987642ff3fc65a437d4085a02449f9bea2d762ab |
| cross621 | [source](https://github.com/Rogerhu12/math-research-public/blob/5132807c512dd29bbfba4b18b1ff159bf5fdc1d9/topics/visible-flex-new-mechanism/scripts/r940_use_the_two_angular_footprints_at_center_62_on_distinct_radial_levels.py) [workflow](https://github.com/Rogerhu12/math-research-public/blob/5132807c512dd29bbfba4b18b1ff159bf5fdc1d9/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [run 49350879270](https://github.com/Rogerhu12/math-research-public/actions/runs/49350879270) 151871511903 | 16789358785 | b02e65c602e5edb955d6592e027a3a3683d5bac30b2e7eb1c41baad2f800aeed |
| end1180 | [source](https://github.com/Rogerhu12/math-research-public/blob/7a20f316daebf97273e09a6f2b84db68521b9d51/topics/visible-flex-new-mechanism/scripts/r940_correct_the_last_high_quartic_cell_next_to_the_angular_exchange_plane.py) [workflow](https://github.com/Rogerhu12/math-research-public/blob/7a20f316daebf97273e09a6f2b84db68521b9d51/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [run 49353046805](https://github.com/Rogerhu12/math-research-public/actions/runs/49353046805) 151879260355 | 16790394875 | 5a47541a277a9150f3d5f6a93f217043c3fc575f4ec9e776f59ed49d0528f430 |
| nextSix2 | [source](https://github.com/Rogerhu12/math-research-public/blob/de49e50e71e08ab2aa6374104d0c67d2aa0b549c/topics/visible-flex-new-mechanism/scripts/r940_fit_the_six_remaining_pairs_of_the_new_quartic_pressure_table_on_every_changed_rectangle.py) [workflow](https://github.com/Rogerhu12/math-research-public/blob/de49e50e71e08ab2aa6374104d0c67d2aa0b549c/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [run 49351370718](https://github.com/Rogerhu12/math-research-public/actions/runs/49351370718) 151873284235 | 16792510692 | 816fac9ed25b50e53dead8de48153048adcc3709a630d85ff12d9e41ffe731af |
| cross622 | [source](https://github.com/Rogerhu12/math-research-public/blob/5132807c512dd29bbfba4b18b1ff159bf5fdc1d9/topics/visible-flex-new-mechanism/scripts/r940_use_the_two_angular_footprints_at_center_62_on_distinct_radial_levels.py) [workflow](https://github.com/Rogerhu12/math-research-public/blob/5132807c512dd29bbfba4b18b1ff159bf5fdc1d9/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [run 49350879270](https://github.com/Rogerhu12/math-research-public/actions/runs/49350879270) 151871512551 | 16791593981 | 676780585a251924027c3ce38a68044a061b3837240e7e7336c9130d05c89450 |
| nextSix3 | [source](https://github.com/Rogerhu12/math-research-public/blob/de49e50e71e08ab2aa6374104d0c67d2aa0b549c/topics/visible-flex-new-mechanism/scripts/r940_fit_the_six_remaining_pairs_of_the_new_quartic_pressure_table_on_every_changed_rectangle.py) [workflow](https://github.com/Rogerhu12/math-research-public/blob/de49e50e71e08ab2aa6374104d0c67d2aa0b549c/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [run 49351370718](https://github.com/Rogerhu12/math-research-public/actions/runs/49351370718) 151873284278 | 16792787734 | 5e925d701cc61a47a5ab4ef0c8cb003237b7a01beb770c3ad56dff845ec9aa85 |
| nextSix4 | [source](https://github.com/Rogerhu12/math-research-public/blob/de49e50e71e08ab2aa6374104d0c67d2aa0b549c/topics/visible-flex-new-mechanism/scripts/r940_fit_the_six_remaining_pairs_of_the_new_quartic_pressure_table_on_every_changed_rectangle.py) [workflow](https://github.com/Rogerhu12/math-research-public/blob/de49e50e71e08ab2aa6374104d0c67d2aa0b549c/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml) | [run 49351370718](https://github.com/Rogerhu12/math-research-public/actions/runs/49351370718) 151873283661 | 16792423965 | 373c88d6652696bec78bf1edd26d7b54f13b0ffdf4f2ac4dc13c0cf4bc248662 |

| Key | chosen.json SHA-256 | support.json SHA-256 |
|---|---|---|
| local96 | abead0cf93538bc6fc2749b33dccabdaa460aed560691e6b88949c7b977b4cdd | 8969afe957f1e6a3cf779944835124d09083a4b15ffc1c7cc9723057bdfd5a92 |
| local37 | 36b35a9721df09fb5b6247ffa32d90a80a502f9545266d9f618e8437fcd0ead1 | 7fa54fdc0a1ba75cbb690eac6e3b3db8002c2f143cbee4b7a4670c17b47fb48e |
| cross620 | 4375333d26aa21640dafc177c63a1c3c4cc954d94f8912e57ea923d48968a502 | e4bdb5096f4f66b64698001299db8eeb75908506c8bc2ff27c8b029f8f55fa8d |
| nextSix0 | 359167c5d40321cf9a5aa41f08d579b4dfe7ec2ea7f17781939c8cd02614cf3c | bd357c426de3c2f448c4aefc1c58cde728eded2372af852d43cade143dcf17c8 |
| nextSix1 | 4c476515a5753510cb80f933ec8ebd2386f59fac2bb578b69a808c85ac995722 | fe033fb16e0bd3e7d01c617488b648ad7ed59ddaedb987473c2020d0ab3bdc42 |
| cross621 | a5bb685c3dc5770de5647bfeccbe77db59dac7f674d63799fb0a10bf2970467c | 23c1d656cc7df64ddee6dad888e181fd2d76605f4de4601275da91a985ff9843 |
| end1180 | 054659c16484071265a4ed56d599f5df94c48745cd98443f3da2107da66677a4 | dcf24acaf432b19d57889b281dfcd2ac385f17b6a5a3a2f43b07c327a2e9b12e |
| nextSix2 | 15811240606df7a4f5c72811650b0b7047e5e0eb476304b1a26dcc742ea0e144 | 238d7dd6f43de9832728443f18ccbc72d1942478aac09a5fca0ce33b0827f9b5 |
| cross622 | 3d05f5011b03f8ce688853afa9f0052c3abb0eac2088ac58844397b112458980 | 64c11b3bf37ba429eb8e5cbe21b42deca7d7dca6b6e8fbd53a51c35d5173eee3 |
| nextSix3 | f4fefc935ab85af312c2eba07441f7fa66f268ee7fcc47fe65e7f256b7e57e73 | b9ae92b435cf8d772acc1a288e284235b517555a561573586c16fc5edf163cac |
| nextSix4 | d52d3fffc728d4f0580123a4e38d653b22185decd52f4060e7467142e8af09ce | bb8f4f36102a9a278fd768857a24527e0655469aeb9b53eadc570cc8938913c0 |

[Reconciliation source](https://github.com/Rogerhu12/math-research-public/blob/6ddb035b40b0b791aca2194866be46ec653c376b/topics/visible-flex-new-mechanism/scripts/r940_verify_every_original_and_changed_pair_of_the_eleven_footprints_on_the_full_quartic_motion.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/6ddb035b40b0b791aca2194866be46ec653c376b/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49358473675](https://github.com/Rogerhu12/math-research-public/actions/runs/49358473675), job 151898697985. Archive 16792974287 SHA-256 702d909f06673a4b89e14d4052af72906c63484f7e8a1be7c246a2555c00ff9c. The merged.json digest is 046b072cb93dc5e19c8d37797afee82fbf301df41d958bfea00bd78aceca24b4.

The reconciliation checks the original and replacement digests, every expected index set, the length of each table and disjointness of the paired rectangles. The latter excludes simultaneous changes on either physical side. Replace all old tests inside the rectangles, whether or not the old threshold was already good. The combined record has 480 altered pairs and 11760 unchanged pairs. All 12240 pass, with 3543028 geometric leaves, zero unresolved tests and displacement below $.00014$. The spectral counts at the verified thresholds are as follows.

| ppm | Pairs |
|---:|---:|
| 74.3 | 460 |
| 74.5 | 19 |
| 74.6 | 1 |
| 74.75 | 11760 |

The rectangle centered at 116 has angular half width two, so its two outer edges are at 112 and 120 in the lower angular half. At 120 both this support and its partner vanish through second order. Rectangles with consecutive indices may meet along edges, but on each such edge all changed two-jets of these terms vanish. The checks therefore assemble exactly as in the first result. In particular the comparison metric can be chosen globally, with no synchronization of the local trial matrices between spatial cells. The one ppm bound and convergence under fixed-input refinement remain open.

## A fixed comparison at 570 physical times

**Proved for the reference with eleven disjoint changes.** Take the original positions at $j/4$, $j=0,1,2,3$, in each of the first 71 links and add the last endpoint. Use these 285 poses and their 285 reflected partners. The middle pose counts twice. Write $G_i$ for the induced tensors at these fixed times. For $e=75\cdot10^{-6}$ put
$$
 S_{i,+}(h)=(1+e)h-G_i,\qquad
 S_{i,-}(h)=G_i-(1-e)h.
$$
The specific $g$ studied here has [curvature jumps](./R940-the-intrinsic-curvature-of-the-fixed-quarter-clock-comparison-jumps-at-three-material-seams.md) that exclude an exact $C^2$ immersion. Define $g$ at every material point by maximizing
$$
 L(h)=\sum_{i,\pm}\log\det S_{i,\pm}(h)
$$
on the set of positive definite slacks. This specifies one intrinsic $C^1$ tensor over the full sphere, independent of any mesh used to evaluate it. Every selected pose has relative spectral error less than $74.99989037$ ppm with respect to $g$.

Indeed, let $H$ be a common comparison at $e_0=74.75\cdot10^{-6}$ from the full motion above. Each slack at $H$ dominates $(e-e_0)H$. Existence, uniqueness, regularity and symmetry follow by the [finite log determinant argument](R940-a-coordinate-independent-common-metric-from-finitely-many-time-Bernstein-inequalities.md) applied to these individual forms. In particular the slacks confine the domain to a bounded set, the objective tends to minus infinity at its boundary and its Hessian is negative definite. Transitions between material frames add constants to the objective. The stationarity condition in the direction $H-g$ gives
$$
 \sum_{i,\pm}\operatorname{tr}\big(S_{i,\pm}(g)^{-1} S_{i,\pm}(H)\big)
 =2\cdot 2\cdot570=2280 .
$$
Every summand is positive. Bounding the largest eigenvalue of each conjugated positive matrix by its trace gives
$$
 S_{i,\pm}(g)\succ \frac{e-e_0}{2280}H
 \succeq \frac{(e-e_0)(1-e)}{2280(1+e_0)}g
 \succ 1.0963\cdot10^{-10}g .
$$
Here $(1-e)g\preceq G_i\preceq(1+e_0)H$ supplies the second inequality. This proves the numerical margin.

### Error from evaluating this center

At a trial matrix $Z$ with strictly positive slacks form the three dimensional positive operator $B=-D^2 L(Z)$ and let $r^2=DL(Z) B^{-1} DL(Z)^T$. All derivatives here are with respect to the three independent entries of a symmetric tensor in any fixed chart. For $r<1$ one has the following bound in quadratic forms,
$$
 -a Z\preceq g-Z\preceq a Z,\qquad a=e\,r/(1-r).
$$
To prove it, write $U=g-Z$ and abbreviate the indices by $j$. Put $A_j=S_j(Z)^{-1/2}(S_j(g)-S_j(Z))S_j(Z)^{-1/2}$ and let $q^2=B[U,U]=\sum_j\operatorname{tr}(A_j^2)$. If $\lambda$ runs over the eigenvalues of all $A_j$, then $\lambda>-1$ and $|\lambda|\le q$. Consequently
$$
 rq\ \ge\ (DL(Z)-DL(g))[U]
 =\sum_\lambda\frac{\lambda^2}{1+\lambda}
 \ \ge\ \frac{q^2}{1+q}.
$$
This yields $q\le r/(1-r)$. For any vector $v$ the two slacks at the same $i$ give
$$
 (1\pm e)|U[v,v]|\le q\,S_{i,\pm}(Z)[v,v].
$$
Adding and using their sum $2eZ$ proves the claim. If $a<1$, any tested form with lower and upper generalized eigenvalue bounds $l,u$ relative to $Z$ has bounds $l/(1+a),u/(1-a)$ relative to the exact fixed $g$, for $0\le l\le u$.

The [evaluation program](../scripts/r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion.py) uses floating point Newton steps. A certified use of the last bound requires enclosing the slacks and derivatives. Later changes in the physical positions, angle or time resolution leave the defining 570 reference forms unchanged. The margin proved above concerns the selected poses. The earlier full 74.75 ppm comparison uses $H$, and its full time guarantee does not automatically transfer to this $g$.

### Enclosures on the same physical motion at three labels

**Proved by interval computation.** Use the left angle panel $j$ and its normalized argument $x\in[-1,1]$, radial cell $k$ and its Bernstein argument $t\in[0,1]$. For the reference with eleven changes and the exact $g$ of the preceding section, the maxima over all times and tangent directions at these individual labels lie in the following intervals. The maxima over just the 570 defining times lie in the same respective intervals.

| $j$ | $k$ | $x$ | $t$ | Maximum, ppm | Bound on the decrement | Time leaves |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | 50 | $-1/5$ | $1/12$ | $(74.95313350,74.95313375)$ | $1.593\cdot10^{-9}$ | 142 |
| 93 | 60 | $3/5$ | $1/4$ | $(74.96127702,74.96127710)$ | $4.835\cdot10^{-10}$ | 143 |
| 30 | 50 | $3/5$ | $1/2$ | $(74.94387575,74.94387600)$ | $1.645\cdot10^{-9}$ | 144 |

[Source](https://github.com/Rogerhu12/math-research-public/blob/44ba765c8d4b4f70e4bd79e311f85f500fa8a88c/topics/visible-flex-new-mechanism/scripts/r940_enclose_one_fixed_intrinsic_center_and_the_full_intervening_physical_links_at_three_material_labels.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/44ba765c8d4b4f70e4bd79e311f85f500fa8a88c/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49371866380](https://github.com/Rogerhu12/math-research-public/actions/runs/49371866380), job 151946560595. Archive 16800161597 SHA-256 4dc1d1b9d2cc286ec9ee5383a035643ee40c8a79df764ba16bbc2d465662821b. The fixed-clock.json SHA-256 is a1db0dbd22d4385f3bbc6536239ef092205a86857a31dd49439453adf080e571.

All three paired cells are disjoint from the eleven rectangles. The program reconstructs the base positions and the 285 quartic controls exactly as in the full certificate. At the reflected panel $239-j$ it reverses the angular argument and the angular derivative sign. It evaluates each of the two derivative columns in the common material frame at the specified arguments. The initial Gram is reduced to the identity by a single triangular change of basis at that label, kept at all times. For derivative control matrices $J_i$ on a quartic link the degree-eight controls of its Gram are
$$
 B_k=\sum_{i+j=k}\frac{\binom4i\binom4j}{\binom8k}
 \frac{J_i^T J_j+J_j^T J_i}{2}.
$$
Evaluating these polynomials at the specified quarter clocks, including both copies of the center, gives the 570 matrices of the fixed comparison.

The floating point optimizer proposes the three independent entries of $10^6(Z-I)$ rounded to decimal rationals. In these variables all 1140 matrix slacks scaled by $10^6$ are verified positive definite and strictly below $200I$. Each Hessian contribution to $-D^2L$ is at least $(1-e)^2/200^2$ times the identity in the three variables, since the symmetric Frobenius norm dominates their Euclidean norm. Thus $200\|DL\|_1/((1-e)\sqrt{1140})$ bounds the decrement. Interval evaluation gives the bounds in the table and the preceding estimate gives $-aZ\preceq g-Z\preceq aZ$.

For any tested symmetric form $X$ the spectral error $p$ relative to $Z$ is the maximum absolute eigenvalue of $Z^{-1}(X-Z)$. This is $(|\operatorname{tr}|+\sqrt{\operatorname{tr}^2-4\det})/2$ for that matrix. The error relative to $g$ lies between $(p-a)/(1+a)$ and $(p+a)/(1-a)$ by testing individual directions. The lower bounds use actual times. For the upper bounds subdivision uses the convex combination of the Gram controls on each time leaf, so a common upper bound for all its controls covers every intervening time. In these three cases at most two additional leaves beyond the 142 original links suffice. There is no inference from these point checks to a spatial neighborhood.

## Two actual times nearly attain the bound before a twelfth change

**Interval result.** For the motion with eleven disjoint changes the infimum of the uniform relative error over all common metrics, in ppm, is in
$$
 (74.74843790108,\ 74.75).
$$
At a single material point two actual times force the lower endpoint. A further compact physical change removes this particular obstruction. On its entire support the new all-time comparison is strictly below **74.25 ppm**. At this stage the inherited global upper bound was **74.75 ppm**. The twelfth field still has $D_0<2.986446$, reach at least $.298672$ throughout and a simultaneous $\delta_{\rm mat}>.300184D_0,\ \delta_{\rm E}>0$.

[Source](https://github.com/Rogerhu12/math-research-public/blob/c42dc24cacaf929d646918ade67908a1aa25e7b4/topics/visible-flex-new-mechanism/scripts/r940_a_two_pose_obstruction_outside_eleven_regions_and_a_true_local_quartic_position_change.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/c42dc24cacaf929d646918ade67908a1aa25e7b4/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49370797837](https://github.com/Rogerhu12/math-research-public/actions/runs/49370797837), job 151942741062. Archive 16799857560 SHA-256 69078fb51feb997f9b3540fbb1bdf8bdcd456d2da15c0931c8dee651788fb8c1. The chosen.json SHA-256 is 970612a45263c4642443e5fef0dff81e2de424620c77331e57ce8abe0e48b628. The support.json SHA-256 is 48fd2cd06171a8fb6a416ea2aab86951dcb3149366b841df666fbfa27411bb37.

### Two-time lower bound

In the coordinates of the preceding test take $j=6$, $k=50$, normalized angular argument $x$, radial fraction $t$ and time fraction $u$ in link 21, numbering links from zero. Use the second time at the reflected endpoint corresponding to the beginning of link 0. The exact rational inputs are
$$
 (x,t,u)=10^{-9}(-306890212,103048978,411285846).
$$
No old compact change of the eleven acts on this paired cell. Use the derivative Bernstein controls of the two-grid motion, with panel 233 evaluated in reverse angle and with its angular column negated. The orthogonal ambient exchange can be omitted in the Gram. Form the first Gram $Y$ after evaluation of all five time controls at $u$. Let $X$ be the second Gram at the endpoint.

If a common form has relative error at most $e$ for $X,Y$, the ratio of their squared values on any one nonzero vector is between $(1-e)/(1+e)$ and $(1+e)/(1-e)$. In particular,
$$
 e\ge\max_{\lambda\in\operatorname{spec}(X^{-1}Y)}
          \frac{|\lambda-1|}{\lambda+1}.
$$
This quantity is attained for just these two forms by $(X+Y)/2$. The source evaluates the two roots of the characteristic polynomial of $X^{-1}(Y-X)$ by trace and determinant with outward arithmetic. In ppm the right hand side lies in $(74.74843790108,74.74843790109)$. The original coarser choice $(-1/5,1/12,1/3)$ gave only $(74.69405548545,74.69405548546)$. The floating point search merely proposes the three integers. The test uses exact fractions. This lower bound also applies to any alteration preserving the two first derivatives at the two specified times and point. It does not rule out changing those derivatives.

### Actual change and full support test

Use the eight fields of the preceding construction, at angular center 6 with width 2, radial cell 50 and $v_*=.12191$. Use precisely the 33 nonzero side and time records of the new archive. The powers of the centered radial monomial and of the angular weight, in order, are $(1,0),(0,1),(2,0),(3,0),(1,1),(0,2),(1,2),(2,1)$. Their scale and the two quintic continuations are given by the source. All control increments have integer coordinates in units of $10^{-10}$ before multiplication by the common position scale. The program adds each change to the corresponding displacement and to every incident quartic. The middle and the waist are unchanged. The added fields vanish through order two at the outer edges. Their paired indices $2\le j<10,\ 48\le k<53$ are disjoint from the eleven previous rectangles.

The same two-time test at the same rational coordinates now gives $(73.79594027130,73.79594027131)$ ppm. The independent full tensor and geometry verification of the 40 affected pairs gives 15, 3, 21 and 1 passes at 73.25, 73.75, 74 and 74.25 ppm, respectively. The last pair is $(9,50)$. There are 7125 geometric leaves and zero failed tests. The full displacement window of $.00014$ passes throughout. Replace all tests on the 40 pairs and retain the previous certificates on their complement. The comparison and tube arguments are unchanged. Every new index has radial level below 79, so the [initial diameter estimate](./R940-tight-initial-diameter-and-a-wider-tube-test-for-the-complete-quartic-motion.md#what-may-change-in-the-first-frame) still applies. The new global estimate allows a new single metric. It does not assert this estimate for the fixed 570-form center above.

## A whole-motion price below the exact lower bound of the preceding physical family

Keep exactly the twelve actual position fields above. On this single continuous motion there exists a smooth positive metric $h$ for which, at every time and every material point,
$$
 (1-74.7482\,10^{-6})h\prec dF_t^\top dF_t\prec(1+74.7482\,10^{-6})h.
$$
The preceding eleven-patch motion requires more than $74.74843790108$ ppm even with an arbitrary choice of metric. The twelfth change therefore strictly improves the whole-motion price. It preserves the bounds $D_0<2.986446$, $\operatorname{reach}(F_t)\ge .298672>.1D_0$ and the simultaneous $\delta_{\rm mat}>.300184D_0$, $\delta_{\rm E}>0$.

The previous certificates cover the closures of all 520 changed material pairs. The first eleven fields account for 480 pairs at most 74.6 ppm, and the twelfth covers the other 40 at most 74.25 ppm. On the complement the verifier reconstructs both actual sides on panels $j$ and $239-j$. It reverses the latter angular coordinate and its tangent sign, keeps the earlier 123 position increments, and degree-elevates the 43 affine and 28 cubic links before adding the five true controls on each quartic. The 285-control table SHA-256 is `214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe`. Each material pair supplies one reference and $2\cdot71\cdot5$ position-derivative controls, each represented by 36 polynomials. Their degree-eight Bernstein Gram products enclose every intermediate time on all 142 links. Both matrix signs pass on the same comparison form of each local box. The strict inequalities give open neighborhoods, and convexity permits the smooth partition of unity used above across box boundaries and symmetry seams.

| Group | Native job | Complement pairs | 74.6 ppm | 74.73 ppm | 74.7482 ppm |
|---:|---:|---:|---:|---:|---:|
| 0 | 152002531294 | 2308 | 2302 | 6 | 0 |
| 1 | 152002531303 | 2333 | 2325 | 8 | 0 |
| 2 | 152002531557 | 2338 | 2338 | 0 | 0 |
| 3 | 152002531433 | 2353 | 2353 | 0 | 0 |
| 4 | 152002530920 | 2388 | 2384 | 3 | 1 |
| Total | | 11720 | 11702 | 17 | 1 |

The only pair using the final threshold is $(84,76)$. With the 520 changed pairs, coverage is $12240/12240$. The upper bound leaves open both a whole-motion 1 ppm certificate and refinement for the same fixed input. [Pinned source](https://github.com/Rogerhu12/math-research-public/blob/afafac73fa0dbe71147da8e47fda2ba15ecdcb06/topics/visible-flex-new-mechanism/scripts/r940_reprice_all_unchanged_material_cells_of_the_twelve_patch_motion_on_the_continuous_clock.py) · [All five job logs and per-pair archives](https://github.com/Rogerhu12/math-research-public/actions/runs/49387526753).

### Further subdivision of the remaining eighteen pairs

Run 49406379918 split each of the eighteen complement pairs above 74.6 ppm once in radius on its quintic tangent controls, then restricted the angular evaluation to smaller intervals when required. No physical data or comparison criterion changed. Five pairs now pass at 74.65 ppm, five more at 74.68 ppm and two at 74.71 ppm. The other five pairs previously at 74.73 ppm retain that certificate, and $(84,76)$ retains 74.7482 ppm. The whole-motion upper bound remains 74.7482 ppm. [Source](../scripts/r940_verify_the_highest_remaining_prices_on_the_same_twelve_patch_motion.py) · [All four native groups](https://github.com/Rogerhu12/math-research-public/actions/runs/49406379918).
