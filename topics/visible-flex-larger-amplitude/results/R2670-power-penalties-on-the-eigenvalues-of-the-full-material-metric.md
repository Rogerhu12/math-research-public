# R2670. Power penalties on the eigenvalues of the full material metric

**Actual fixed-B physical fields.** On the eight indicated third-mesh positions keep the whole fourth-layer space $(434,284,83)$ and vary the coefficients using the second derivative of a smooth power of the signed principal errors. At the early time $.015225383132953851$ both independent peak measurements are below $9\cdot10^{-12}$, without adding any spatial modes. At $.622$ the measured peak drops from $.079495$ to below $.031101$ ppb. The method has a cost at late clocks. At $.972$ and $1$ the final RMS improves on each grid but the held peak worsens. The errors below are numerical, including at the early clock. R2594 used a distinct additional field.

**Objective and position update.** The three Gram coordinates are the two diagonal entries and $\sqrt2$ times the off-diagonal in a target-orthonormal frame. Let $s$ be the maximum current absolute eigenvalue with floor $10^{-15}$. Use the sum, over points and both signed eigenvalues $\lambda$, of
$$
 s^2\left\{\frac{1+\theta}{p}
 \left(\frac{\theta+z^2}{1+\theta}\right)^{p/2}
 +\frac{f}{2}z^2\right\},\qquad
 z=\lambda/s,\quad \theta=.045,\quad f=4\cdot10^{-6}.
$$
Hold $s$ fixed during a step. For the scalar derivative $b$ with respect to $\lambda$, in the orthonormal matrix basis of the two eigenvectors the Hessian multipliers are
$$
 b'(\lambda_1),\quad b'(\lambda_2),\quad
 \frac{b(\lambda_1)-b(\lambda_2)}{\lambda_1-\lambda_2}.
$$
Indeed a mixed perturbation rotates the eigenframe by the off-diagonal perturbation divided by the gap, so the differentiated gradient has the displayed mixed multiplier. At gaps at most $10^{-6}s$ approximate this multiplier by the mean of the diagonal derivatives. All three multipliers are positive. Use the positive square roots in a constrained weighted normal step with ridge $7\cdot10^{-15}$ and fallback $4\cdot10^{-14}$. This incorporates the spectral Hessian in *strain* coordinates. The solver does not claim a full position Newton step.

Apply the same weighted inverse to the quadratic defect of this position increment for a second increment. Evaluate the true quartic residual along the resulting parabola, including its full quadratic terms, at the thirteen listed step sizes in the program. Keep candidates with training peak at most $1+.36/p$ times the starting training peak and choose the least objective. Use powers $3,4,6,8,12,16,24,32,48,64,96$ and five radial fitting probes. Save the original and the positions after powers $6,16,48,96$. At $.184$ and $.669$ rebuild the complete sphere with eight radial probes and independently measure its actual metric. The table gives the initial and final comparisons in dimensionless units. Each row is time, radial offset, initial peak and RMS, final peak and RMS.

```
0.622 0.184 7.949408740144894e-11 4.347561652562732e-12 3.09324735622661e-11 3.5722198858540174e-12
0.622 0.669 7.949408740144894e-11 4.349951322455531e-12 3.110076023736536e-11 3.5728333996716567e-12
0.972 0.184 3.319115932098206e-11 1.2150963708214487e-11 3.4386290947695723e-11 1.1877195778635793e-11
0.972 0.669 3.434301659640658e-11 1.215260882808525e-11 3.82007774168498e-11 1.187992867631065e-11
1 0.184 3.4318396613945466e-11 9.914435433639797e-12 3.482451455596918e-11 8.34665406014007e-12
1 0.669 3.549250327551676e-11 9.915948742601718e-12 3.862013151013817e-11 8.350711120939016e-12
0.015225383132953851 0.184 1.043737263727008e-11 4.003593575520832e-12 8.976005200234548e-12 3.0860683254890037e-12
0.015225383132953851 0.669 1.0261530875933274e-11 4.003332161015986e-12 8.908207822177e-12 3.0850347143514638e-12
0.5416666666666666 0.184 3.335381270251383e-11 2.719428983592879e-12 2.5648102543836026e-11 2.499041809269891e-12
0.5416666666666666 0.669 3.335381270251383e-11 2.7191508183034057e-12 2.5440214217712514e-11 2.4994102034945326e-12
0.5833333333333334 0.184 2.993186740071571e-11 4.619716943806589e-12 2.6157866194786697e-11 3.7228782966016894e-12
0.5833333333333334 0.669 2.96488079289063e-11 4.6199481969452625e-12 2.617401973310521e-11 3.723209291876823e-12
0.3333333333333333 0.184 5.102093909667875e-11 2.448816709539207e-11 4.0570565954595254e-11 1.4764183199144776e-11
0.3333333333333333 0.669 5.1223912518365476e-11 2.448836410590673e-11 4.030874966017123e-11 1.4763389579306685e-11
0.020833333333333332 0.184 3.198023508981561e-11 1.6965061615416953e-11 2.5883916658474694e-11 1.590003388040866e-11
0.020833333333333332 0.669 3.1529469065688846e-11 1.6962942890078526e-11 2.5948057061921385e-11 1.589569923904902e-11
```

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/6f817faeda49143bc602df14e2a539143de31522/.github/workflows/larger-6b811939-spectral-hessian-for-the-actual-two-by-two-gram-error.yml) · [Public run 48958041587](https://github.com/Rogerhu12/math-research-public/actions/runs/48958041587). The eight rows below list part, NPZ SHA-256, artifact and ZIP SHA-256. Each contains the complete physical coefficient vectors and both independent audits.

```
0 c2d151118de5949c6023e831f892cdd5d48d2e12c0f5fa012925e0782c9d7fab 16610906186 3b8b1bceaf497123b0cd150ce96e9164f65e015662be29ffbf2e28086006a8d7
1 7f0f70bbb80acbc1182d0058c151a4e33260ba0a2a44703f4404df84fe2c643a 16611176228 f4aeaf9e3dcaab77a2f16be68423449c2e066bb231ed3d8782ae8f85640c8bd1
2 bb3beccff001f77ca5ca8ce45c83770350196beef017b0c71a8f8139d9cf5051 16611615819 6e9f8b2def092fffd8ea4d5ee93761c70ed4da188b78dd9c1554b90bf6f645eb
3 dfa8bc71fd4063e77cb9e0bf2985f252e44ff1f455aa403e489a7a7186be7bf8 16611158753 c933803c19f86e8ad334802474dd8c9a1560271cafca0f72a4fbb1be59419e70
4 7b08b9d4f4b390fa2402704a800de2f47c75e32bc9d3167502ff91c1d5e7f27a 16612216107 c6130693c74442963cb990ec0fe27c20e7caca66e0773327abb19b34b1287e13
5 f9cfa00de5b10101e23feeea6acbdf48529fdb84ab24927f3188f8a86ed1b060 16612131324 a256af2861e199e5d952221afb721eb40ee59e0c1d8fc6e050c65eed1bdf7d8b
6 c11dab1b1380de4b3e92d40c3c9aba35f9b21805fb9b72a13475c9ce2d99ad02 16612856370 fcc04bd8d9dd558abee74d857197f9f65e42a19cdb54a82df621ad9f2946c08f
7 434b66dfd13223c394e77ac641faac6f50a9d5aeddc0fda9fcf1762c27c68a9f 16612457939 233ef45286d3b8b943fd9f64ac5d08301d84a058971435fbcc32b228a38cee6f
```
