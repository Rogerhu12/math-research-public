# R2646. One common reference for the thirteen full residual quadratics

**A single physical change of initial conditions.** In the 129-dimensional space of R2622 the measured maximum of the complete penalized linear RMS over the thirteen higher positions drops from $.857074$ at zero to below $.336087$ in units of $10^{-11}$. With initial penalty $10^{-6}$ the measured price is below $.337548$ and the coefficient norm is smaller. This uses only **one** common initial position in each test. The physical change of initial conditions would define another input. Results for it cannot be spliced into the unchanged B sequence. A penalty on the moving response is included in this price. The estimate here is for the linear model on the working grid.

**Finite convex problem.** With $v=(1,x)$ minimize
$$
 \max_i v^T R_i v +\mu\|x\|^2.
$$
For $R_i=H_i$ use the full matrices in R2622. If $R_i=C_i$, omit the moving penalty in the evaluation, keeping the same linear response. With a probability vector $p$, put $S=\sum p_i R_i+\mathrm{diag}(0,\mu I)$. Solve $S_{xx}x=-S_{x0}$. In exact arithmetic $v^TSv$ is a lower bound on the minimax value. Differentiating it along the simplex uses $f_i=v^TR_i v$, since the derivative through $x$ cancels. At the very same $x$ the difference between primal and dual values is
$$
 \max_i f_i-\sum_i p_i f_i .
$$
This works at any nonnegative normalized $p$ and needs no active-set conjecture. We use constrained sequential quadratic optimization for $p$ and warm starts as $\mu$ decreases. Small differences in the table are numerical diagnostics, without rigorous lower-bound rounding.

The common initial vector in the stored array is $10^{-11}F^Tx$ with $F$ in the archive convention of R2622. Index 1, in zero-based order, is the $H$ trial with $\mu=10^{-6}$. Test this one on actual higher-resolution positions using the exact induced initial metric, including the quadratic term.

Columns give objective, $\mu$, dual value, gap, coordinate norm, count of weights above $10^{-5}$, a maximizing clock, maximum square-root $H$ and $C$ prices and the eight-test price. Prices omit the initial penalty. The last column gives the largest absolute initial coefficient in units of $10^{-11}$.

```
H 0.0001 0.16421634757357872 2.6381425127786073e-7 11.094887476676998 7 0.622 0.38975243241809077 0.38945018013116606 0.3858229148592694 19.350492453246048
H 0.000001 0.1165595372106826 1.310047237773615e-7 51.2013947736104 10 0.51953125 0.33754716024378606 0.33544131290529833 0.32360264760566615 136.62822014153045
H 1e-8 0.11301451516166436 1.1707374374114732e-7 77.56426163965327 11 0.015225383132953851 0.3360869977975517 0.33605882822065763 0.3145926596843645 197.32411081401474
H 1e-10 0.11295414723279322 1.2314037900473807e-8 78.6425158328199 12 0.951 0.33608561570275713 0.3360498670781814 0.3145040276930055 210.40465341679044
H 1e-12 0.11295353486017976 3.382601904966531e-7 78.6544067944444 12 0.622 0.33608610047702636 0.33604940070616307 0.31450377436681576 210.54753167062074
H 1e-14 0.11295352873551637 3.2154493924407834e-7 78.65451820295077 12 0.622 0.33608607560949455 0.336047594660521 0.31450374036702183 210.54908377602027
C 0.0001 0.16340960623850426 1.3136398219204537e-8 11.429581766700105 7 0.972 0.3984743005358788 0.3877448715827634 0.3836775386992649 20.063813803465106
C 0.000001 0.11258306522951393 4.5133952275566713e-7 57.08371761927853 9 0.622 0.5043808686971092 0.33064326055705306 0.3079548702923099 177.52116935720386
C 1e-8 0.1081253232827056 1.3177132357489185e-7 94.33745102873931 11 0.31640625 0.46531897089498964 0.32868900119621164 0.305225876121575 246.3294593981329
C 1e-10 0.10802989780976444 1.1188692307373405e-7 101.96015730204918 12 0.015225383132953851 0.4411393493798811 0.3286776081653873 0.30558103417655536 256.54834626251966
C 1e-12 0.10802886786287892 2.80911854735888e-7 102.03501994452004 12 1 0.441171909659907 0.328677864121678 0.30558130457232274 257.1667234176767
C 1e-14 0.10802885755574221 0.0000028758719508997777 102.03601808925751 12 0.51953125 0.44117467682573935 0.328681811671379 0.3055817522220702 257.17290336964305
```

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/fa9b6dd0ff46ea4145bc15a3eb2089885bc2bf5c/.github/workflows/larger-6b811939-minimax-cost-for-the-thirteen-higher-spheres.yml) · [Public run 48962488388](https://github.com/Rogerhu12/math-research-public/actions/runs/48962488388). R2622 lists all input identities. The report SHA-256 is ba88b1a17d64190316ddbcf8f1836f662ce60795592da74379f19accacfc70a8. Part, NPZ SHA-256, artifact and ZIP SHA-256 follow.

```
0 e0c1f7c98a5651a7549a7e2bef01c3467d6b4e592d4b841cc80f4ef9b0cad8ec 16612365186 52d12b70220055725d4b5a0c77f7907cc2d721a1a53842fe6447276d948640eb
```
