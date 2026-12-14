# R3524. The full pressure reference and the reoptimized moving positions

Use the base arcs, clocks, mirrors, physical cubic bases and linear time interpolation of increments of R3516. Fix the **initial** position at the B sphere plus the scalar field with columns `init+dh` multiplying the fitted vector at index zero, in nanounits. Use `init` from [49199282370](https://github.com/Rogerhu12/math-research-public/actions/runs/49199282370) and `dh` of the second step of [49200263881](https://github.com/Rogerhu12/math-research-public/actions/runs/49200263881). All levels may use this one map and its actual metric. On the moving arcs now take `moving+dm` using the four consecutive six-row blocks of [49202650035](https://github.com/Rogerhu12/math-research-public/actions/runs/49202650035) in place of the seven-position fit. The fitted vectors are unchanged. Use binary64 sums as in R3516.

The initial map and both complete moving arcs pass the principal curvature test at $3.0238$.

For the initial base use interval zero at its left endpoint in R3442, [49099051183](https://github.com/Rogerhu12/math-research-public/actions/runs/49099051183) part 0, first shoulder table. The base on the two moving intervals is unchanged. Apply R3516 to each with its own table. In [49206787485](https://github.com/Rogerhu12/math-research-public/actions/runs/49206787485) take fraction one. All three tests pass on the 781 affected strips, with remaining margins above $.00015436,.00113760,.00011457$ in this order. Outside the support no additional allowance is needed. The position, differential column and second derivative bounds in R3516 order are

| Map | Position | $x$ | $q$ | $xx$ | $xq$ | $qq$ |
|---|---:|---:|---:|---:|---:|---:|
| Initial | $2.061\cdot10^{-9}$ | $6.475\cdot10^{-7}$ | $1.321\cdot10^{-7}$ | $.00042874$ | $.00005646$ | $.00001486$ |
| Both moving arcs | $3.392\cdot10^{-9}$ | $6.506\cdot10^{-7}$ | $1.884\cdot10^{-7}$ | $.00043082$ | $.00005698$ | $.00001706$ |

The same curvature test holds throughout attenuation of either increment toward zero, by monotonicity of the charge. No price on the whole material-time domain is inferred from the fit.

SHA-256 of the initial base table after serialization in the transfer run, the four moving blocks and the transfer report

    45224a7bed4d4b1f1d0f22cffb0cfe43c25483654d7727aca5b088c541fe89c2
    954495ffddb0c659133e58e6cb3b763a7171d5a4466ec3edecc53d48264a80b6
    8037f9272e9cf38a99363dc34f306443b12973b99b766c67ef3826ed943eb35e
    78606d57cff034352e72b8d16fed10e23e018c0cc80cb07d64633343a54e3c93
    3d7dac06105013c72d055054da9dfea3a5cd54f63215877047d8048be4423992
    8031027e7958c1b4eef02ff63a92ec75e84b1b9e28c2e6606d8ee0acd4712177
