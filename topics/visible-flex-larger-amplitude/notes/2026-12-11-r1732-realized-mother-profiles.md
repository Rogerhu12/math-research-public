# Four fully reoptimized physical mother searches

The fixed source capsule in `scripts/r1732/actual-mother-source.json` contains `actual_mother.py`. Its Git blob is `7e3518536224cf51690224e802509ef02025b58e`. The workflow blob is `953e47a6dee8e36f9035a64abbb4a1a5a97f2677` on scientific trigger `ebc0d330e7abe0d9e27128ccff88445223b3cc65`. All four original jobs of [run 48698708326](https://github.com/Rogerhu12/math-research-public/actions/runs/48698708326) completed. The partial pull compared three unchanged READMEs at `7825ad190ead210cfb361560e6b3207d8f7f0a3e`. The inputs use NumPy 2.2.6, SciPy 1.15.3 and Python 3.12. Recover the original R1680 module at `069dad6f71022e154bc474848ec05d7ccb2aa761` (blob `f512d32a202f6f4c9c7cc9402fe22cbe48bebf21`), the R1720 mixed source at `496aaaf50df28caa340c9871367bc73118581327` (capsule `6cd475e12bc23951172cd9d32ab785ff6544677f`), and the R1724 trace source at `707534e3495296484862bd91ae10eef76ea2ab89` (capsule `60db52b693bb8f29db11461164d7dc706bcb8c5f`). The exact workflow selects the named two modules inside those capsules before importing the new source.

For each word 15 realized reference candidates were fully optimized. The actual initial parameters are the selected dimensionless vector times $(.13,.20,.23,.13)$, in order $(\alpha,\beta,\gamma,\delta)$. A single candidate fixes both exact opposite endpoint positions and all three positive-time first forms. The even words release the normalized odd Gauss equation at the half time. The odd words keep that equation in their objective. Each word uses its own selected metric. The initial and final reduced objective below includes the physical amplitude and tube penalties.

| Word | Job | Selected physical parameters | Reduced score, original to selected | Initial sampled diameter / tube ratio |
|---|---:|---|---|---|
| 0 | 149692499984 | 0.0102730630, -0.00146045780, 0.00000000, 0.0490472962 | 5.281363e-4 to 4.296321e-4 | 3.28592156 / 0.11390678 |
| 1 | 149692499562 | 0.00731452360, -0.00305796072, 0.00000000, 0.0504665493 | 1.782228e-3 to 1.455656e-3 | 3.28807776 / 0.11480283 |
| 2 | 149692500041 | 0.0100394680, 0.00150861596, -0.00173490836, 0.0491594096 | 1.922320e-4 to 1.562315e-4 | 3.28587755 / 0.11352523 |
| 3 | 149692499946 | 0.00837618403, 0.00137801304, -0.00158471499, 0.0500637397 | 4.906789e-4 to 4.001071e-4 | 3.28710342 / 0.11391231 |

| Word | Phase | Independent Gauss sup | Normalized odd sup | Position gap | Normal gap | Maximum waist / polar developed Gram error |
|---|---:|---:|---:|---:|---:|---|
| 0 | 0.1 | 0.1365723 | 0.1261774 | 0.01001230 | 0.008849484 | 0.02294215 / 0.02939764 |
| 0 | 0.27 | 0.1568462 | 0.1973576 | 0.01153905 | 0.01775852 | 0.02111634 / 0.04471923 |
| 0 | 0.5 | 0.1280432 | 3.109037 | 0.004209355 | 0.01338748 | 0.008758346 / 0.01806645 |
| 1 | 0.1 | 0.1459208 | 0.1104884 | 0.009908760 | 0.008652510 | 0.02391467 / 0.03112419 |
| 1 | 0.27 | 0.1569558 | 0.09166756 | 0.01153077 | 0.02575255 | 0.02397152 / 0.05470057 |
| 1 | 0.5 | 0.2687984 | 0.1396270 | 0.01879705 | 0.05787380 | 0.02563656 / 0.08400985 |
| 2 | 0.1 | 0.08303156 | 0.06222974 | 0.01190057 | 0.01191709 | 0.01034557 / 0.02667870 |
| 2 | 0.27 | 0.09916312 | 0.1047220 | 0.01120633 | 0.01081454 | 0.008433597 / 0.02431719 |
| 2 | 0.5 | 0.08750106 | 7076.248 | 0.001455805 | 0.004718950 | 0.004679702 / 0.01482164 |
| 3 | 0.1 | 0.07965318 | 0.05481133 | 0.01161128 | 0.01241680 | 0.01048205 / 0.02640896 |
| 3 | 0.27 | 0.09131688 | 0.06286052 | 0.01088139 | 0.01215646 | 0.009978363 / 0.02440922 |
| 3 | 0.5 | 0.2138017 | 0.09716418 | 0.006912641 | 0.01700435 | 0.01114977 / 0.04162858 |

The large normalized odd value at word two's half time belongs to a variable multiplied by zero in the actual second form. Its magnitude diagnoses a nonidentified column in that finite fit. It gives no lower bound on an actual midpoint stress or infinitesimal clock. In the independent supplied opposite-embedding check the normalized second-form errors for the four words are 2.92406e-7, 2.92430e-7, 3.27336e-8, 3.27798e-8. All calibration, per-step objective, curvature, frames and raw fitted coefficients are in each original ZIP. The original higher-dimensional fields stay in native artifacts.

| Word | Original artifact | ZIP bytes | SHA-256 |
|---|---:|---:|---|
| 0 | 16480751251 | 1707743 | `05678f6367af1d0f14ba3ef410ea6d245e420f4dc90897fbaae9f84f5181d851` |
| 1 | 16480182592 | 1716473 | `01865f6b9aa1d0e54395c601ad83c60ed5b2dff688f5d3a8c56faaed29624de3` |
| 2 | 16480317491 | 3947123 | `968cbc136ef36ea38b26ca06502aa875437790620acaa1ed29c7c2c128614d3b` |
| 3 | 16480128118 | 3840530 | `2db59e8bc591ee38c7fc51bf75d71563c59842788f176ad6480af37acf3d38b6` |

The fit preserves the mean of the even waist turning term and the leading odd cosine moment. Its candidate-by-candidate physical g is exact at both supplied embeddings. Distinct northern/southern developments at the interior interface and the measured full-component Gram errors preclude reporting a complete movie from this budget.
