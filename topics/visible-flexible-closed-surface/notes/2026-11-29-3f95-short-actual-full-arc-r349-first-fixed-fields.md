# Actual full material donor to the original R349 closing cap

Public Actions run 46278100171, job 141393837467, completed on 2026-11-29. The new complete donor, its actual six physical interface jets and both receiving pole pieces occur in the same boundary-value construction. The independent bridge residual is still .1256271251 at its best geometry-admissible fine state. This experiment retains the construction and its finite observations.

## Physical sources and joins

The source `scripts/3f95_short_arc_donor.cjs` from 62c12a3ad8cd66603249492cd1ac8dceba215ecb uses material curvature .63 up to .89 then the C4 ninth-degree smoothstep with moment width approximately .055236512217743367. Both donor and bridge position use the same exact arclength curve Gamma defined by the R317 moment. The binary seed .9029504732703 and its fitted width generate the saved coefficients. Independent directed evaluation of the mathematical finite map must enclose the exact implicit moment and its true curve. On the donor the reference position is Gamma+s e_z. All three actual displacement PVA rows are interpolated by quintic Hermite polynomials in physical s. At the .781 outlet the bridge retains Gamma and uses all literal D3 modes of the displacement PVA. The gate retaining the original rigid shoulder on [.877,.883] by [.400,.406] is inside that outlet. The upper receiving port is the original W=0 R21 half at native s=1.84, scale 1.015, height -.055. It uses all retained original material to the R349 pole and its reflected copy. The true historical R262 nonzero correction would require a distinct interface field.

The committed field writer is 8bb4b273a43f8c5f275cb5b02ba367d81ce8aae9, six-jet bridge driver fe13d2f3e2f4e4c1a0c70396dfb8f085e7029062, driver content SHA256 `bdb8638469bcfaad0d7641306339f92129f4d04d651454c1cd6072b7f035345e`, and original 3,112,330-byte R21 input SHA256 `359d491cd592962d467fdd538013977ee9a92070346de41c227d9ca3e1ef3bd0`. The dependency carrying the complete angular-mean Jacobian is d3b05c161d. The run used Node 24.22.3 and Python 3.12.14.

## Two complete finite physical fields on one collar target

Their common fixed collar target is ds²+f(s)²du² with the quartic, .018 ramp and constant negative-curvature portions specified in the generator. Five shifted radial samples per true quintic span and shifted full material angles gave:

| Nodes / modes / radial subdivision | Radial spans | Max relative Gram | Max curvature | Min R347 support | Max norm |
|---|---:|---:|---:|---:|---:|
| 3072 / 500 / 48 | 144 | 3.77481158701835e-6 | 5.27788656 | .5076242553 | 1.37398747 |
| 6144 / 960 / 128 | 384 | 5.55049227305334e-8 | 5.27507712 | .5076241936 | 1.37398794 |

The coarse PVA/manifest SHA256 are `8db3ddc8828cbf1ea7fe68e75b307c9d7ee98624ba69633367a66c272cd82938` and `5f9ad4a77867fa18c3a7b2492081899bc7c895da0b01f936ad8158868bb622c5`. The fine 26,638,920-byte PVA/manifest SHA256 are `eb08b027b0d8f09e4a57ee5a31986a8a41757980844e019daebac9d10f7c2a36` and `385d5799a024f1212e6096d2be7e3835839de1c1f000c78429658749e07e6ccc`. The fine collar’s grid-only nodal Gram peak is 1.91796046e-8, smaller than the independent inside-span peak. This table reports binary observations; continuous enclosures require the directed consumers.

## Design and frozen metric

The placement screen tested 78 full-cap-admissible (scale,height,L) combinations. It selected L=.73. The original R349 receiving-position certificate at this placement gives norm <1.876132, mixed mother-to-arm distance <3.655310, W support >.13097, lower height >.63064 and principal curvature <8.33750. The actual initial maximum endpoint chord was 1.0048243 against designed meridian length 1.1054147. Forty-two dynamic metric steps took the unguarded final residual to .027981725, but norm 2.2779672, mixed 4.3262693 and curvature 9.147762 violate the geometric budgets. The geometry-admissible design state was step 6, residual .23619532, coefficient SHA256 `fcd43828ad5bcea11022af4202ff9be957440adb0176e7939c52190174ff69a3`.

Freeze the actual 181-angle E,G means of this one design, with width-.0001 endpoint anchoring. The target identity is `ace7e2bd1d1117c9ad2a7bcaef33ac358a35d56faaa08b93c565ccfe050a0edd`; its runner file SHA256 is `3de4ee5c85addc728a1912fefee2bc88b6358b0eeaae950461de4b986de8c924`. Both nested solve spaces use this target.

| Radial / angular space | Chosen step | Independent peak | Max curvature | Min support | Max norm | Max mixed |
|---|---:|---:|---:|---:|---:|---:|
| 24 / 14 | 6 | .16360197441630012 | 8.49342971 | .49790601 | 1.86841346 | 3.72763884 |
| 48 / 22 | 8 | .12562712508110452 | 8.48963461 | .50273893 | 1.86870737 | 3.73198831 |

Coarse and fine accepted coefficient SHA256 are `4aa67f7f1df3b9ca8bf82a74f6c5b51f06d1ce2918940cd9ccf0a28f111337e3` and `1bda1289fc7c1b98f0ee9b6b00e21001f732f28326d5b14685b0a9977c7994af`. The independent grids have 242×216 and 314×216 nodes. Both physical seams reproduce the two native six-jet inputs at less than 9.33e-15 in the observer. The native receiver uses analytic mixed jets: the exact finite Fourier series has angular derivatives through fourth order before composition with the inverse material map. The scalar implicit derivatives give the nine physical traces in `Setup.native_entrance` (blob 6d8835f0dfe851c4402596099e039b18e2110295). A continuous bound must still pay its angular inverse enclosure and rounded evaluation. The fine guard’s terminal residual .06828819 came with curvature 8.961283. Constraints on the actual updates are needed for this branch to progress.

Reproduce by running `node scripts/3f95_short_arc_field.cjs 3072 500 48 "$TMP/coarse"`, then the same command with `6144 960 128 "$TMP/fine"`, and `python scripts/3f95_short_arc_r349.py --manifest "$TMP/fine/manifest.json" --work "$TMP/bridge"`. The runner retained the accepted fields until its job finished and printed their identities. The run did not establish the closed bridge's metric precision or all-phase reach.