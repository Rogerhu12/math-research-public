# Two fixed smooth supports remove the local position jump but require new material coordinates

[Run 47368481306](https://github.com/Rogerhu12/math-research-public/actions/runs/47368481306), job 145164649579, created two genuinely new fixed finite-center entropy supports. It used the two current original contracted rim point sets, radius .255, and temperatures 2e-7 and 2e-8. The fixed-center radius-tensor identity and six-jet moments were reused from the already registered analytic entropy construction. The old .26/.002/.0002 bodies, all active-peak position programs, and all old material clocks were not repeated.

The new positions have one fixed smooth support definition over the complete normal sphere. They remove the observed candidate-count switching at the previous failed foot. At the same central raw coordinate, new finite-difference offsets decrease the position increments with the offset and recover the analytic first derivatives:

| Temperature | Offset | Maximum local position increment | Errors in the two first derivatives |
|---:|---:|---:|---|
| 2e-7 | 0.00002 | 0.00009062072964933509 | 8.67972640230468e-9, 0.00001841513649626221 |
| 2e-7 | 0.000002 | 0.000009049781623878232 | 2.383125303115007e-9, 1.9035691962030455e-7 |
| 2e-7 | 2e-7 | 9.04855461301803e-7 | 7.255300646622104e-8, 7.864248054860744e-8 |
| 2e-8 | 0.00002 | 0.0001058957959356903 | 0.000057083128741179076, 0.04473780885960511 |
| 2e-8 | 0.000002 | 0.000010589667200981975 | 5.191550014819489e-7, 0.00045932293752305064 |
| 2e-8 | 2e-7 | 0.0000010581511591260835 | 5.780663024132684e-7, 0.000004315249573608965 |

These finite diagnostics validate a local implementation reading. Smoothness and convexity of the fixed support follow separately from its analytic definition, with support-radius tensor at least .255 times the identity. Subsequent physical collar corrections do not inherit that tensor bound automatically.

## The original material clock fails for these new positions

At temperature 2e-7 the new endpoint tangent calibration has maximum discrepancy 3.65688e-8, positive endpoint radial rates 2.81759 to 4.85477, and middle radial rate above .95318. Its two actual cut curves are beyond the required .008 physical return: their minimum signed distances are .0215300478 and .0424413121. During the first complete material layout, however, the projected transverse coordinate crossed behind the original mouth. The physical collar guard rejected the query. No full material layout or physical transverse section was saved.

At temperature 2e-8 the endpoint tangent calibration again has maximum discrepancy 3.65688e-8 and positive radial rates. Its interpolated two-dimensional material map nevertheless has a nonpositive Jacobian during the first cut read. Positive radial rates by themselves do not prove positivity of the coupled radial/angular map. This second trial also has no complete material layout.

The new raw support does not pass through the old boundary positions exactly. A tangent-matched clock anchored at the old raw coordinates 0 and 1 cannot silently be treated as a map anchored at the actual physical feet. The two saved definitions remain valid smooth spatial inputs, while these particular material clocks are rejected. Direct physical donor charts and actual inverse parameter maps are the next reads on the same saved inputs. They do not use either failed clock.

The [convex normal-coordinate lemma](../results/R938-a-convex-normal-chart-finds-the-actual-physical-plane-foot-with-a-direct-residual-bound.md) supplies the actual projected foot when the initial plane mismatch e is below the support radius. It also gives a direct spatial error bound from the plane residual. Its hypotheses concern the raw support before the physical donor return.

## Retained inputs and complete receipt

Artifact 15858141482 is 1046656 bytes, SHA-256 e69d8b931d7401abfcba5b735ba8c53304925583c0b61dae63c5e9006e2191ac. Every successfully produced definition, local diagnostic and cut curve is retained:

| Member | Bytes | SHA-256 |
|---|---:|---|
| fixed-small-support-definition-0.npz | 465468 | f0fbd8fc8c04a6dd5bfe0e250f44e6ca1acc8ce624406b0172d3274988e7dfa2 |
| fixed-small-support-new-local-jets-0.npz | 2235 | bdd7ba383dd2354cc752e54b1a59773bb2e5d58fcb5baac8732998f3e81df007 |
| fixed-small-support-new-material-clock-0.npz | 26332 | c7bd493fde606a2072e0a952697f4656db6e17814f5b7dde93d9d8c33c296a54 |
| fixed-support-cut-0-0.npz | 28131 | ab1205b26d9eac63fce82f6a0f1640a39e0b4f59597eddd009e20240cfe92d99 |
| fixed-support-cut-0-1.npz | 27877 | e442a812646bef1b614dd278f072f1e094c91cadaebdc26309f0c05c2db024d8 |
| fixed-small-support-definition-1.npz | 465467 | 5632693b6894cb98f5a1b56864ecaeeb4c225afca244f5810bf0101a5cfe17e3 |
| fixed-small-support-new-local-jets-1.npz | 2327 | a00c839c6611affdbe594ad7b37655979dcfce90db2b1a67445fe0dfc8d9c1a9 |
| fixed-small-support-new-material-clock-1.npz | 26728 | 788182e51087a6c4e773d321dde12c08b29e3b5ffce60e93c61a1ccbc3799f02 |

Trigger 671e85b227bde50af6b4e6412b4fdba4082630ca; entry cba66d51f575ea6c263a072160adcd2416a10863; source SHA-256 fab4d4303f782551fc916bd74b420f00aa03fa7315e6454a2355189dd5e5e467; config SHA-256 3d8388cc217ca5912f8cddb60301673fcbf8564ffa698bb005c1f45bb0bcf977. The 3783-byte summary has SHA-256 dfef4c7dd7174e9d7bf74ca88f8318498c4ea89ac5c6a015d83586440d265822. Science 11.475542055 seconds, outer 12.193117210 seconds. The wrapper completed the two-trial ledger; both individual geometry constructions are explicitly marked partial. No whole common-metric, full collar or closed normal-tube acceptance follows.
