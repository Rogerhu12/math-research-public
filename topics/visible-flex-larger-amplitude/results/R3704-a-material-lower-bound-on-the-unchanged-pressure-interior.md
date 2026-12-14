# R3704. A stronger lower bound without using the terminal arc

On each of R3532 and R3608 the true maximum against the fixed pressure metric exceeds $2.09587$ ppb. This witness also applies after the R3632 terminal update if the arc 38 motion is otherwise unchanged.

Use the middle of the moving part of arc 38 (after the frozen chord), including the true rational R2151 background. On the shoulder choose
$$
 x=\mathrm{fl}(.004)+2^{-44},\qquad
 q=\mathrm{fl}(1.0670943046693329),
$$
where $\mathrm{fl}$ means nearest binary64. Evaluate the two old tangent columns at time zero and at this time as in R3442. In [49223695464](https://github.com/Rogerhu12/math-research-public/actions/runs/49223695464), for each native or quintic field centered locally at $x$ use coefficients zero and one in displacement from $x$. Add the spectral polynomials and their derivatives in the material radius with the same Fourier conventions. For moving time use R3438's two endpoint corrections with weights $1/2,1/2$ and the seven degree-eight interior corrections, on this occasion only the central one nonzero.

Add the R3516 pressure differentials of the appropriate maps, using the first row at time zero and the average of the two integer rows for the other time. To evaluate these use the linear forms of the differentiated Bernstein bases at the indicated point, applying the true angular dilation. On each component charge $2\cdot10^{-10}$ nanounits per control times the absolute sum of its weights by R3516, as checked in the run. All subsequent operations and the base evaluations use 640-bit ball arithmetic.

Write $G$ for this initial Gram and $V$ for $10^9$ times the moving minus initial Gram. The run verifies positive definiteness of $G$ and returns
$$
 |p|+\sqrt{p^2-\det(V)/\det(G)}>2.09587,\qquad
 p=\tfrac12\operatorname{tr}(G^{-1}V).
$$
This is the larger absolute generalized eigenvalue. The returned interval is $2.0959\pm.0000221$. At local midpoint of arc 42 the analogous choice $\mathrm{fl}(.005037055411698913)+2^{-44},\mathrm{fl}(1.066134373580736)$ gives $1.97262\pm.00000772$, hence another lower bound above $1.97261$. Each lower bound uses one actual point in the full motion. It includes both the metric change and the full quadratic terms. No extrapolation in space or time is used.

SHA-256

    6493bbe9547e949b0632f9fba805eb06e6c360fff67e59566457e0b4e4f250b7
