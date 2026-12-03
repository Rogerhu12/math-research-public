# The 1,536-label negative shoulder crosses its original slope cutoff

[Actions run 47017112459, job 143949229691](https://github.com/Rogerhu12/math-research-public/actions/runs/47017112459/job/143949229691) restored the actual \(t=0.5\) field on the single material \(p=1+0.07t^4\) and reached all twelve requested outlets through \(t=1.05\). There were zero integrations of the previously computed shoulder. The rescued state contains all 1,536 material angles, the three shape traces, the physical position and the transported frame. The old waist slope cutoff \(p'=0.30\) occurs at \(t_b=1.0232641080938132\). At that outlet the measured effective minimum is \(\beta=0.369547708\), rising to 0.386158437 at the last outlet, where \(p'=0.324135\).

| \(t\) | \(p'\) | Effective \(\beta\) | \(A+\pi p'^2\) | Accumulated work from waist | \(\max|\kappa_i|\) from positions | Horizontal curvature margin at radius 0.32 |
|---:|---:|---:|---:|---:|---:|---:|
| 0.650000 | 0.076895 | 0.299956 | 2.368435 | 0.156125 | 3.117214 | 0.157479 |
| 0.800000 | 0.143360 | 0.299918 | 2.558101 | 0.345791 | 3.098203 | 0.070370 |
| 0.900000 | 0.204120 | 0.312030 | 2.733431 | 0.521121 | 3.072533 | 0.068600 |
| 0.940000 | 0.232564 | 0.327083 | 2.810529 | 0.598219 | 3.056574 | 0.036455 |
| 0.970000 | 0.255548 | 0.340662 | 2.869843 | 0.657533 | 3.044093 | 0.000340 |
| 1.000000 | 0.280000 | 0.356340 | 2.929896 | 0.717585 | 3.030415 | -0.043314 |
| 1.010000 | 0.288484 | 0.361662 | 2.949991 | 0.737681 | 3.022669 | -0.060189 |
| 1.020000 | 0.297138 | 0.367544 | 2.970093 | 0.757783 | 3.020703 | -0.078101 |
| 1.023264 | 0.300000 | 0.369548 | 2.976653 | 0.764343 | 3.017543 | -0.083047 |
| 1.024000 | 0.300648 | 0.369846 | 2.978132 | 0.765822 | 3.016618 | -0.084465 |
| 1.030000 | 0.305964 | 0.373737 | 2.990184 | 0.777873 | 3.014946 | -0.096491 |
| 1.050000 | 0.324135 | 0.386158 | 3.030249 | 0.817938 | 3.002565 | -0.137930 |

The last outlet's accumulated work is 0.8179384972 and its instantaneous work rate is 1.9973972463. Its \(A+\pi p'^2\) reading is 3.0302488109, still below the round-disk target \(\pi\). The difference between the new area increment and the integrated work on the continuation is \(1.9984\,10^{-5}\). The area primitive closes to \(1.74\,10^{-16}\). The independently differentiated physical positions give the three Gram errors \((9.68\,10^{-12},1.222\,10^{-5},6.299\,10^{-4})\) at radial stride 1 and \((1.48\,10^{-10},1.222\,10^{-5},6.299\,10^{-4})\) at stride 2. The corresponding principal-curvature peaks are 3.00256523555 on both checks. At stride 1 the principal Gauss product ranges from −1.01892 to −0.68813 across the ring and the minimum agreement of the geometric normal with the transported one is 0.9999999941. These actual-position discrepancies matter for interpreting the long integration.

The signed sufficient test \(k_h-0.32|K|\) on horizontal slices has minimum +0.0003397 at \(t=0.97\), then −0.0433138 at the next sampled outlet \(t=1\), and −0.1379300 at \(t=1.05\). Thus this reading cannot establish that sufficient global tube estimate on the longer shoulder. The computation uses one angular discretization, with two independent radial strides. It supplies new finite boundary states and work readings on one shoulder. Global reach, a matching far cap and a closed isometry remain open.

## Exact inputs and return

- Scientific source `fd75d54e7368e29ea87c7cd8a676ffa8d7f67172`, SHA-256 `1827705f6310a510914c65c3bed2af6d835a2cabf85bc4f6031e87cb8d01f772`; [source](../scripts/r938_resume_the_true_negative_shoulder_across_its_minimum_curvature_slope.py). [Configuration](../computations/run-resume-the-true-shoulder-past-its-minimum-curvature-slope-20261203.json) `4f0c77c06cf4c0c167dd141e656d51cd0bbe0ee4` and [workflow](../../../.github/workflows/visible-resume-the-true-shoulder-past-its-minimum-curvature-slope-20261203.yml) `a8f98a01b33e16cc540e5a546cb2ef0538906919` at official commit `78ac95cdd0fc2b3a0b322d64fe418f418f0d3ff6`.
- Parent run 47002297778, job 143897931885, artifact 15676225836, 21,459,593 bytes, ZIP SHA-256 `e4166adc5104fc89e3b3ba226ea78b21254f80af1bbb998cb34b712e3da1cfec`. Parent summary `90de27a2954046c6139ff49edc1382615427904b79d1073b2c2d82498379bfb6`, 70,805 bytes. Restored `physical-shoulder-2.npz`, 1,874,830 bytes, SHA-256 `900a18cbc68050572ecd7605ebdd2c69a1d50ae06ff7c22500ac4e3496f9559b`.
- Returned summary 28,393 bytes, SHA-256 `0b4fec7dbee0b0c584e645cb09186fa297079e5014efbb52a6ab0dd5c45bcfbd`. [Artifact 15679403592](https://github.com/Rogerhu12/math-research-public/actions/runs/47017112459/artifacts/15679403592), 2,103,735 bytes, ZIP SHA-256 `a0a4ac1b315c81fe7518b37e26d6b6d1f792778a3146bccdd615a4801133e7f7`. The final state `slope-restart-2-1050000000.npz` has 175,473 bytes, SHA-256 `a9acdd34d7b7a4957f76cf727f86060d0beaddb7446cbfe03b7074a489a2b939`. All twelve outlet files have individual hashes in the summary.
- The outer entry took 5,227,632,026 ns, including the script's 4,060,317,087 ns. Both exclude package setup and parent retrieval.
