# Two actual frozen-metric refinements of the selected compact polar material

The exact equations and stable polar/waist split are in the [preceding result](R940-stable-polar-and-waist-equations-expose-a-resolution-failure-in-the-first-compact-finite-darboux-continuation.md). Run 48402228538/J148654763395 used source 0dba7c1eb69f3b4e5dec508788b64a47d0008217 and config 8e6326161cfb8a61a087b2bfbcdbb806df57eaac.

## Known exact kernel resolution

| N | independent scaled linear error | analytic identity roundoff |
|---:|---:|---:|
| 32 | 4.63043991705254 | 6.56558141187702e-14 |
| 48 | 0.024305387084988563 | 6.394884621840902e-14 |
| 64 | 0.001429232106441516 | 8.526512829121202e-14 |
| 96 | 1.6757609491713232e-7 | 9.947598300641403e-14 |
| 128 | 1.3053193942402785e-11 | 9.947598300641403e-14 |
| 192 | 4.0507977831436004e-11 | 9.947598300641403e-14 |

## Same fixed material

Construction selected beta=.09176558865438002 at q=.06. That literal binary64 beta and all other metric coefficients were then fixed. The direct height U was solved with q=1 and without the earlier pole-amplitude normalization. Thus the nonzero pole amplitude below is an output of the same fixed-metric equation.

| K,N | last work residual | independent physical Gauss error | pole twofold height |
|---|---:|---:|---:|
| 10,192 | 9.922587196342647e-10 | 0.00007782268109379764 | 0.06000006016588371 |
| 12,224 | 4.915818863082677e-10 | 0.00001813054661248259 | 0.06000006269116145 |

Both are actual successful nonzero Newton refinements. The independent projection ratios exceed .8886 and sampled height-Hessian principal curvature is about 3.182. Independent unfactored PDE peaks are .000669628 and .000118520. The polar-scaled omitted coefficients remain large; neither a small retained residual nor the observed physical improvement establishes an all-mode inverse or C2 convergence. The q=.08 construction failed independent physical gates or actual Newton closure and is not accepted.

Artifact 16334580345 has 127134 bytes and ZIP SHA256 a1bd2c7afc14079a5b0e4eb89b7dbc2bb882b58e5bcc61c540900d3338d3e1f3. K=10 array: 17477 bytes, SHA256 5d954a4e7c172f15da855098f56224296ea762626897db969766b1cd1426a679. K=12 array: 23753 bytes, SHA256 bdead93bee12fb41fe7c242c0fad9aaf98e5e865dbdd46b9a51dc6658ffeb490. The scientific work took 53.345 seconds. Original source/profile/readme pins and every actual failed trial are preserved in the native receipt.

The next calculation restores the last array, keeps the metric fixed, and increases numerical resolution while reconstructing actual Cartesian position. It must measure both angular and positional monodromy without subtracting either defect to force closure. No original diameter or tube certificate transfers to the beta-modified object. This amplitude is far below the macroscopic requirement, and the closed noncongruent family is still unconstructed.
