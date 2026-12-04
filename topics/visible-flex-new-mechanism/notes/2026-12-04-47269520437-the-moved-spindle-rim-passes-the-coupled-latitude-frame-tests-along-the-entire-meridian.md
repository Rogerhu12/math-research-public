# The moved spindle rim passes the coupled latitude frame tests along the entire meridian

**Computer-assisted interval bounds and separately identified numerical evidence, 4 December 2026.** Moving the physical receiving rim from $P=0.55$ to $P=0.5455024611671766$ produced a single registered two-mirror input whose signed frame and displacement tests have positive margins over the whole meridian. This is an input to a search for the off-mirror surface. Its two prescribed mirror curves, the two-dimensional hard pieces, and their boundary data do not determine the intervening embedding.

The upper piece is cut at the new physical circle of the same $h=0.94$ ruled spindle. Its 512 original material labels are unchanged. The frozen length is $L=0.9015276440355579$ and the pole height is $H=1.219982696097145$. The initial radius is $0.8190605938780902$. The terminal material slope in the finite definition is $-7205759403764707/9007199254740992$, and the terminal acceleration is zero. The two actual terminal normal curvatures of the finite rim are $-0.9564193600988745$ and $-1.444816263620393$. The two angular matching errors were $-1.11\times10^{-16}$ and zero. The two retained poles give the true diameter lower bound $D_0=2H=5494313615541555/2251799813685248$. The necessary curvature budget used here is $10/D_0=4503599627370496/1098862723108311$.

## What holds continuously

The final radius is the saved rational piecewise polynomial. Both prescribed radius moments are exact. The Bernstein bounds on both mirror shape operators are strict at the stated budget. The six physical end discrepancies have a joint componentwise upper bound of $5.028\times10^{-14}$, with each interval recorded separately. This last statement bounds the end discrepancies of these specific curves and finite world traces.

The interval reader split every zero of the curvature-sign carriers in the selected definition. The 24- and 72-subdivision reads covered 2,450 and 7,346 cells. Both left inconclusive cells. The 216-subdivision read covered **22,034 cells** and obtained the following strict lower bounds over the full radial ranges of the respective tests.

| Registered quarter-latitude test | Strict lower bound on its allowance minus its required displacement |
| --- | ---: |
| General coupled frame and position | 2.62210309 |
| General signed rotation | 1.31518453 |
| Positive-curvature coupled frame and position | 0.00266709758 |
| Positive-curvature signed rotation | 0.00418820419 |

The smallest positive-curvature margins were enclosed in span 89, subcell 0. The unrestricted and signed tests use the original mirror frames and the same $p$. The interval claim concerns the necessary constraints between those frames on each latitude. It gives no angle-by-angle spatial first or second fundamental form of a connecting surface.

## Registered full-rim read

The different test, along the meridians joining the two finite entire rims, used 512 original angle labels. Both frame curves had winding $-1$. The negative relative quaternion lift was excluded at index 256 by a signed excess greater than 3.48403. The positive lift survived the tested labels. The largest *lower endpoint* found for the frame-and-chord obstruction occurred at index 407, where the individual excess lay between $-1.2590$ and $-1.2478$. The largest lower endpoint for chord minus length was $-0.0388141$ to the shown precision. These are tests at registered labels. The interval at 407 encloses its own value. Two independent floating-point layouts had maximal physical residuals $-6.4897\times10^{-9}$ and $-3.1924\times10^{-10}$, respectively.

## Cost and reproducibility

Run [47269520437, job 144828405406](https://github.com/Rogerhu12/math-research-public/actions/runs/47269520437/job/144828405406) used head `7dd30428a29559fbb09654e89d628bba8ece9ebe`. The restored driver and inherited-direction adapter were committed at `c5f72ba365fd1d50a1c00fe99cb2a5abce9f9d91` and `c6c60aa536d008216eb79f1182e3a7fece7e55cc`. The configuration commit was `2c5b06afb10d1c4e7dd335da85a7a6ab330830d2` and its SHA-256 was `23d300968407121568d6b605ef986bd790cd00b31c9842890f4e5e7c909d982d`.

The preceding run 47268762988 had already paid for the first 1,147-row, 187-variable linear program, the physical rim-radius derivative check and one full-scale physical trial. Its trial result did not reach the saved checkpoint. The recovery reused the archived direction and the two preceding derivative checks. It measured four new fractions on that direction, $0.80,0.55,0.27,0.12$, and solved four new linear programs with 1,147, 1,114, 1,113 and 1,113 rows. Each direction had four new full physical trials, for **20 new trials**, each with a restored endpoint vector. In order, the five accepted fractions were $0,1,1,1,0$. Across the two runs this totals five distinct linear programs and 21 physical trials, of which 20 have their complete trial results. No shoulder, spindle, or original derivative solve was repeated. The recovery's outer time of 79,815,858,711 ns includes its scientific time of 79,010,983,692 ns.

Artifact `15811160001` has 557,737 bytes and ZIP SHA-256 `70a0e4b8c8b54901a37f5a4ff0081a805a6c23fe6354f65f077cb03e57d563d9`. The following are the exact member identities in the official receipt.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `current-cut-and-mirror-controls.npz` | 1077 | `11beccc4f51bf59071c2543b47f0e106128ef0704d3d4915639680dce8551ae2` |
| `held-meridians-after-moving-the-rim-20.npz` | 148940 | `ef9c2b9969306aa98aedd63ba2af680a7b943ea50cbfb7e4a0367071b33b7c88` |
| `held-meridians-after-moving-the-rim-32.npz` | 235640 | `2aecc0547a3e1c078796fd5b948350f59d0ac4ec301118dddd45d51ff52a5223` |
| `new-closed-bridge-axes-and-radius.npz` | 17899 | `861d3ecff041895dabb1ba859a9add99f37bfb0f673622e018481d12832b8123` |
| `new-exact-radius.json` | 13370 | `161791070aa2da98e8c5f32bee77dd4434fb31b13e353d223db1cdc1c2dcee5c` |
| `new-full-receiving-rim-in-true-material-labels.npz` | 103574 | `43991caad7d9359bc486a19d7f0c21de0d090c50f5d18fc6d93c238e19f8f7f8` |
| `new-two-changed-meridians-at-their-selected-length.npz` | 7493 | `089bf62a426b7d7fae64369e649e158725924d366aa0fe915edc52f32c85a16f` |
| `summary.json` | 258331 | `f5c5f557c47039e8dd800fdc64e27fbc6680964e98497048f7dba8ff0bc20b65` |

The complete map between the mirrors, its uniform metric error, its continuous normal tube and convergence at one fixed material metric remain open.
