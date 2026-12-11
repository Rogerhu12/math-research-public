# Original full angular control transfer and the fixed axial speed discrepancy

The original [four-word run](https://github.com/Rogerhu12/math-research-public/actions/runs/48702755570) used trigger `28a82e9b52e344393bb58db1d5df6548dae1bc06`, workflow `a2d5cb8320750dcf7d4b6893aa0233371ecb056c`, and source capsule `c9940f657c538f475c6e6a65d0c7d3a63323b5ec` at `scripts/r1748/open-angular-physical-source.json`. Restore the R1744 relative core `2742c32e551599c10e1e027c3692877d224ee06f` at `46570e7fce19a8c80f1ec67f1c4ec51c3d05772b` and its R1732/R1724/R1720/R1680 dependency closure. Python 3.12, NumPy 2.2.6 and SciPy 1.15.3 were pinned. All original jobs returned successfully. Their real partial pull compared three unchanged READMEs at `f93754a3b84796216e5184f2d8b0e47e912c880b`.

Words zero and two used the R1732 physical word two with $\epsilon=.55$. Words one and three used physical word three with $\epsilon=.95$. The inner numerical waist cut was $.15$ or $.24$, and the actual moving polar Dirichlet graph was taken to $x=4.5$. All sine, cosine and constant rows were included in both mixed and angular second forms, including at the half turn. The actual finite transfer has a genuine nonzero endpoint calibration against the opposite physical immersion. Each artifact also retains the original cap coefficients, free control coefficients and decimated developed frames.

| Word | Job | Full boundary rank | Exact endpoint transfer II max | Original wrong-speed waist xx Gram | Artifact / bytes | SHA-256 |
|---|---:|---:|---:|---:|---|---|
| 0 | 149706170359 | 34 | 5.230360e-6 | 0.091516509 | 16481902207 / 2237129 | `b47900a2333a665a12329813a615d6173fd901f34a8f0d510ca813c75f8276ba` |
| 1 | 149706170726 | 34 | 5.232969e-6 | 0.093080633 | 16482815067 / 2233454 | `c426661d0891b3fc804245a523ced21b845522932d69e506163a12a0d4d993e6` |
| 2 | 149706170754 | 46 | 1.355163e-8 | 0.091516509 | 16481264397 / 5049659 | `4787b5a69d43af6063748486d21a373513295e4b2b94f8550e8f478a637e7ff2` |
| 3 | 149706170827 | 46 | 1.356876e-8 | 0.093080633 | 16482555495 / 5068673 | `c01a3b90e25be2cdeadc944d068eb91dee3457cce060113273b232d044080708` |

| Word | Phase | Independent middle Gauss | Right interface II | Original wrong-speed world gap | Original wrong-speed waist / polar maximum Gram |
|---|---:|---:|---:|---:|---|
| 0 | 1 | 0.0000108037 | 7.4940e-16 | 0.00151695 | 0.0915165 / 4.29384e-8 |
| 0 | 0.1 | 0.336670 | 2.8247e-12 | 0.0164482 | 0.0915165 / 0.0350850 |
| 0 | 0.27 | 0.656312 | 6.0540e-12 | 0.0394674 | 0.0915165 / 0.0864095 |
| 0 | 0.46 | 0.694160 | 7.5300e-12 | 0.0527273 | 0.0915165 / 0.108734 |
| 0 | 0.5 | 0.686249 | 7.5764e-12 | 0.0531105 | 0.0915165 / 0.106885 |
| 1 | 1 | 0.0000107524 | 5.6899e-16 | 0.00153809 | 0.0930806 / 4.32761e-8 |
| 1 | 0.1 | 0.497499 | 4.3469e-12 | 0.0229349 | 0.0930806 / 0.0376451 |
| 1 | 0.27 | 0.931966 | 9.4983e-12 | 0.0536656 | 0.0930806 / 0.104484 |
| 1 | 0.46 | 1.06934 | 1.1800e-11 | 0.0699252 | 0.0930806 / 0.153420 |
| 1 | 0.5 | 1.02022 | 1.1859e-11 | 0.0703291 | 0.0930806 / 0.155718 |
| 2 | 1 | 3.24331e-8 | 7.2164e-16 | 0.00151106 | 0.0915165 / 1.28278e-8 |
| 2 | 0.1 | 0.355354 | 2.8243e-12 | 0.0165786 | 0.0915165 / 0.0358797 |
| 2 | 0.27 | 0.699534 | 6.0224e-12 | 0.0400342 | 0.0915165 / 0.0881314 |
| 2 | 0.46 | 0.734894 | 7.5583e-12 | 0.0536184 | 0.0915165 / 0.110424 |
| 2 | 0.5 | 0.717233 | 7.6050e-12 | 0.0540669 | 0.0915165 / 0.108285 |
| 3 | 1 | 3.24029e-8 | 6.2450e-16 | 0.00153209 | 0.0930806 / 1.28489e-8 |
| 3 | 0.1 | 0.545591 | 4.2999e-12 | 0.0231683 | 0.0930806 / 0.0386747 |
| 3 | 0.27 | 1.02742 | 9.4075e-12 | 0.0545884 | 0.0930806 / 0.107339 |
| 3 | 0.46 | 1.13752 | 1.1986e-11 | 0.0706743 | 0.0930806 / 0.156382 |
| 3 | 0.5 | 1.07396 | 1.2061e-11 | 0.0711728 | 0.0930806 / 0.158542 |

The off-diagonal polar seed extension used `inspect.getsource` to incorporate the missing sine term. It made its copy of the base developer's global namespace outside `actual_input`. Thus the old waist $F_x=.2415e_z$ entered that function only. Its stored arrays and summaries have been kept as initially returned. The original transfer, its control-to-boundary rank, the independently sampled actual second form and Gauss equations, and the computed polar graph all used the selected physical $L$ in their own modules. The polar-side pure Gram is invariant under the subsequent rigid alignment. The joint world pose and waist-side quantitative geometry require the physical-speed correction described in the result.
