# Full physical meridional control transfer with the actual two caps and two waist collars

The original [four-word run](https://github.com/Rogerhu12/math-research-public/actions/runs/48701812917) used trigger `cccd3cbe43b6d707fa471bf9381edc7b0b163068`, workflow `66908c774e2d2ec141bce7ca8c832786660b80b2`, and source capsule `2742c32e551599c10e1e027c3692877d224ee06f` at `scripts/r1744/relative-annular-transfer-source.json`. Restore `actual_mother.py` from R1732 commit `115ac6f4ef1f20d87b6ede4ca25032aa9f80eeec` and source `7e3518536224cf51690224e802509ef02025b58e`, together with the R1680, R1720 and R1724 pinned dependency closure in its note. The environment used Python 3.12, NumPy 2.2.6 and SciPy 1.15.3. All original jobs completed on the same two true metrics identified in R1736. Their shared native pull was `5ddac513d009cf97c9570c7e08b1936b268426a0`, with three unchanged READMEs.

The Cauchy waist was integrated to $x=.17$ in the lower words and $.34$ in the upper words. The strict polar-germ construction of R1740 was tested numerically to $x=4.5$ and $3.15$, respectively. The polar computation solves for a height on the disk using true metric Hessians with a fixed Dirichlet trace. The transfer solves two radial linear Codazzi equations for mixed and angular second forms from the waist, with the meridional second form free. The right-hand angular boundary rows for both transferred components are imposed before middle Gauss fitting, using the control-to-boundary nullspace. A separate reference transfers the nonzero second-form difference from the actual plus to the actual minus realization. In the fine words its maximum developed Gram error is less than $9.1\times10^{-9}$.

| Word | Job | Full transfer rank / midpoint rank | Artifact / bytes | SHA-256 |
|---|---:|---|---|---|
| 0 | 149703012311 | 21 / 11 | 16482137690 / 2226845 | `29b293cd3ecbb8a9a989f4e7b38f534f8cb2d5de9d0d4bd2aea428fb80981da0` |
| 1 | 149703012828 | 21 / 11 | 16480938636 / 2225723 | `b7a564dfc78eeb6b050a384aa4b2ad364d4c6665cd5cf0ee77eed5394500eb9b` |
| 2 | 149703012717 | 29 / 15 | 16481158298 / 5035860 | `595364ee974303fa171b41c00d71496cd30c96936fc42a3ebdd0cd70f4755db4` |
| 3 | 149703012563 | 29 / 15 | 16480748363 / 5043083 | `bcc3324c897ac12a1b76694156663e8ff7d4b9b0523c64a30fb3c1e1df0f046e` |

| Word | Phase | Independent waist / middle / polar Gauss | Full right interface II | Position gap | Waist / polar maximum Gram |
|---|---:|---|---:|---:|---|
| 0 | 1 | 6.4825e-16 / 5.4130e-7 / 4.5299e-16 | 6.661e-16 | 1.2923e-8 | 2.6058e-8 / 1.3657e-8 |
| 0 | 0.1 | 4.1570e-8 / 0.22619 / 9.2767e-7 | 8.717e-13 | 0.0093659 | 0.018249 / 0.034238 |
| 0 | 0.27 | 1.9334e-12 / 0.44257 / 0.0000017795 | 1.916e-12 | 0.021648 | 0.046687 / 0.075085 |
| 0 | 0.46 | 1.9272e-12 / 0.53021 / 0.0000020335 | 2.415e-12 | 0.027619 | 0.059029 / 0.079940 |
| 0 | 0.5 | 1.9271e-12 / 0.53062 / 0.0000020133 | 2.447e-12 | 0.027780 | 0.058114 / 0.075883 |
| 1 | 1 | 4.1793e-16 / 5.3959e-7 / 4.5157e-16 | 4.718e-16 | 1.2934e-8 | 2.6156e-8 / 1.3678e-8 |
| 1 | 0.1 | 4.1519e-8 / 0.22615 / 9.3471e-7 | 9.060e-13 | 0.0093768 | 0.018243 / 0.034327 |
| 1 | 0.27 | 1.9292e-12 / 0.44259 / 0.0000017929 | 1.950e-12 | 0.021676 | 0.046681 / 0.075274 |
| 1 | 0.46 | 1.9237e-12 / 0.53056 / 0.0000020487 | 2.440e-12 | 0.027631 | 0.059023 / 0.080173 |
| 1 | 0.5 | 1.9236e-12 / 0.53072 / 0.0000020284 | 2.405e-12 | 0.027790 | 0.058107 / 0.076121 |
| 2 | 1 | 1.0759e-15 / 2.2762e-9 / 2.4749e-14 | 5.496e-15 | 8.5922e-9 | 4.0037e-10 / 1.2828e-8 |
| 2 | 0.1 | 1.6806e-7 / 0.26117 / 0.045998 | 1.721e-10 | 0.0065417 | 0.018505 / 0.022606 |
| 2 | 0.27 | 1.0043e-11 / 0.50995 / 0.062591 | 2.185e-10 | 0.014991 | 0.045804 / 0.035850 |
| 2 | 0.46 | 1.8252e-12 / 0.59721 / 0.053861 | 1.816e-10 | 0.018636 | 0.059064 / 0.027322 |
| 2 | 0.5 | 1.8250e-12 / 0.59985 / 0.050673 | 1.701e-10 | 0.018571 | 0.058703 / 0.027504 |
| 3 | 1 | 1.2596e-15 / 2.2703e-9 / 2.2946e-14 | 3.858e-15 | 8.6064e-9 | 3.9250e-10 / 1.2849e-8 |
| 3 | 0.1 | 1.8249e-7 / 0.26108 / 0.046745 | 1.744e-10 | 0.0065472 | 0.018501 / 0.022665 |
| 3 | 0.27 | 1.0341e-11 / 0.50959 / 0.063503 | 2.210e-10 | 0.015014 | 0.045794 / 0.035911 |
| 3 | 0.46 | 1.8218e-12 / 0.59711 / 0.054599 | 1.834e-10 | 0.018646 | 0.059061 / 0.027312 |
| 3 | 0.5 | 1.8216e-12 / 0.59974 / 0.051360 | 1.717e-10 | 0.018572 | 0.058701 / 0.027493 |

The broad polar numerical inputs have an unfavorable vertical chart factor near the cut. The independent physical normalized second-form Gauss errors for those caps exceed the height-equation residuals and are both retained in the artifacts. The numerical feasibility test concerns one mirror-preserving choice of genuine boundary data. It does not exclude the additional angular clocks in R1744. The raw artifacts include all original coefficients, seam transfer matrices, polar cap fits, physical frames and calibration histories.
