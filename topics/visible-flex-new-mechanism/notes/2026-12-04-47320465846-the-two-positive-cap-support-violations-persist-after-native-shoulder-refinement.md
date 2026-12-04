# The two support violations persist on two native shoulder resolutions

Run [47320465846](https://github.com/Rogerhu12/math-research-public/actions/runs/47320465846), job 144998337661, attempt 1, recovered the original 32,768-angle negative-shoulder spectrum. It carried that spectrum across the short curvature taper in its native turning coordinate. At radius-zero the registered cap support excesses were +0.047784117 for the smaller old cap and +0.193036265 for the larger old cap. Both witnesses therefore survive the change from the earlier sampled material inlet. The independent Gram residual of the resulting fine ruled shoulder was 1.567e−8.

## Physical object

The underlying inlet coefficient array came directly from the final station of `shoulder-32768-restorable-field.npz`, SHA-256 `c1b66f1666114cf1fc118cfdf03653d1e7f45a03058dfea81edf98ac049ad098`. The inverse real Fourier transform gave the three primary spatial traces there. First and second derivatives used the turning-angle density and its derivative to return to the original material coordinates. The new integrations used 8,192 native angles and 32 radial steps, and 16,384 native angles and 64 steps, across length 1/4096. Both read the existing straight ruling at physical distance 0.008. The retained receiving rim has $P=0.8193743055868251$.

For each new finite ruler, the tangent, ruling slope, initial curve and material primitive share the same native trigonometric convention. The radial and angular derivatives through order two in each variable follow by differentiating the same implicit material inverse. All nine mixed derivatives, including fourth total order, can be recovered from the full fine state for any original angle. A real Nyquist mode contributes zero first derivative at its own native nodes; the full off-grid evaluation retains that mode.

| Quantity | 8,192 native angles | 16,384 native angles |
| --- | ---: | ---: |
| Taper inlet relative Gram component maximum | 1.137e−9 | 1.174e−9 |
| Inlet Gauss equation residual | 4.789e−6 | 7.266e−6 |
| Largest of four angular connection residuals at the taper exit | 3.549e−5 | 6.278e−5 |
| Largest relative spectral Gram error on the independent ruled rim | 6.504e−7 | 1.567e−8 |
| Largest absolute Gaussian curvature on that rim | 2.873e−10 | 1.606e−10 |
| Largest absolute principal curvature on that rim | 3.389760 | 3.389781 |

On the fine native rim the spectral Gram error was 6.443e−8 and absolute Gauss curvature was below 8.646e−9. At 193 independent material labels, the changes from the 8,192- to 16,384-angle map were 2.44618e-10, 3.83481e-7, 2.08898e-7, 1.03876e-2, 5.35861e-3, 2.76431e-3, in the order $X,X_s,X_u,X_{ss},X_{su},X_{uu}$. The original angular primitive had a mean-density normalization difference of −1.67e−15. The maximum discrepancy in the fine material lift at native labels was 2.65e−13. The nine-term implicit derivative residual reached 1.20e−7 on the independent grid. The second spatial derivatives and angular connection data still require a directed convergence argument before transfer to the exact smooth shoulder.

## Two fixed physical support tests

For each previous witness the code formed the actual normal $n=(X_u\times X_s)/|X_u\times X_s|$ and evaluated $n\cdot (X_{\rm cap}-X_{\rm shoulder})$ at pole height 1.14. All four evaluations use the previously selected pairs. The true cap parameters were $a=0.46,b=0.77$ and the upright orientation.

| Rim parameter $c$, spindle parameter $h$ | Shoulder angle | Cap angle | Excess at 8,192 | Excess at 16,384 | Necessary pole height on the fine field |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0.075, 0.95 | 3.6611008137537304 | 4.503767593232243 | 0.0477840958 | 0.0477841170 | 3.52584136 |
| 0.15, 0.99 | 5.763677147015649 | 4.920910660780697 | 0.1930362423 | 0.1930362653 | 10.77822154 |

These are finite physical obstructions to an entirely positive, supporting cap with the respective hard data. Their interpretation for exact data uses the [positive-tail support theorem](../results/R938-the-relieved-rim-admits-a-convex-closure-and-forces-support-inequalities-on-a-positive-polar-tail.md) and requires control of the numerical-to-exact donor change. The earlier complete shoulder integration, both earlier uniform-material taper solves, all radial fits and the entire-pair support search had zero executions in this run. The new joint Gauss-area transport test was deferred to a compatible receiving cap.

## Restorable outputs

- Fine native state `native-taper-state-16384.npz`, 1,694,816 bytes, SHA-256 `7203919ed9a517cd47e048475f67c87d735e568c5672c0e6c942afb833f4fb15`. It stores the fourteen physical fields at 16,384 native angles, their material density, taper endpoint values and ruling distance. It can be opened with `NativeRuling.restore` in the [native evaluator](../scripts/r938_continue_the_complete_native_shoulder_spectrum_and_evaluate_all_mixed_ruling_jets_at_original_labels.py).
- Complete nine-jet material samples `native-ruled-left-rim-nine-jets.npz`, 305,152 bytes, SHA-256 `e37efef5a453da8112c808edf88d201b69f9fc558827754267fc984179df9c34`. The two arrays have shapes $(3,3,1536,3)$ and $(3,3,193,3)$. The earlier coarse state `native-taper-state-8192.npz` is 835,821 bytes, SHA-256 `ff218a00998a46a16f5a51c5e8c45fb425be8406d7e660d0cf84d8ce3a077905`.
- Trigger `65a3bbc61e717330a66951255fe64b483e4a11f9`, native evaluator `6d2d42c8b64e3a0f5d1b3e8f4eee6313b99aefc4`, source entry `b4d2f945bf3acb2fb6a1cf6506b0422e4655b10c`, configuration `80f63413c9be102d74e3bf4fb3a7378d443456c9`, workflow `f2888f7040df6f0901778e7326446e72a8ffc3f9`. The unused transport module was pinned at `5d55e7e8eb9297535c0567b7cc9096163146be9a`.
- Archive 15834020473, 2,832,901 bytes, SHA-256 `8861383db62b0ae874a3d9bca45ccc382345126ddd8384a636f7cb95a2fc3c71`. Summary 5,265 bytes, SHA-256 `d3058b8948c0b4109e12cbdc6b62693afa10c9c9c9d1d0b5aae05241da28c5e1`. Outer time was 5,091,890,048 ns including 4,387,938,095 ns of scientific work.
