# Physical spherical-band controls avoid the observed material-coordinate curvature peaks on a new complete layout

The first radius step in actual spherical coordinates passes its registered finite geometric checks at full amplitude. On a new 17091-point complete spatial layout its maximum absolute principal curvature is **3.9574073730** and its maximum normalized half Lie strain is **.5757241362**, compared with **.5820936587** for the unmodified parent on the same new layout. The two mixed reflected ball defects at radius .249 are negative. The common-metric error is still far above the task requirement, and no continuous whole-surface or circle-period certificate is implied.

The [preceding material-coordinate family](2026-12-04-47349069904-the-new-spatial-grid-rejects-every-unsplit-radius-step-and-its-half-step-parent.md) was stopped after a new layout rejected every fraction and its half-step parent. This run returns to the unmodified complete support from 47334747981, with the saved physical Cartesian field from 47346004343. It does not continue the rejected half-step.

## A genuinely physical scalar family

At each old spatial point set $n=X/|X|$, $z=n_z$, $\phi=\arg(n_x+in_y)$. Both retained rim curves have strictly increasing world longitude on their full stored point sets. Their vertical unit directions define periodic functions $z_-(\phi),z_+(\phi)$. The minimum measured separation is greater than .409099. The new scalar band variable is
$$
t=\frac{z-z_-(\phi)}{z_+(\phi)-z_-(\phi)}.
$$
Three radial Chebyshev factors and nine real angular modes through degree 4 are multiplied by a compact $C^3$ envelope supported in $.04<t<.96$. These 27 controls change the true position $X=n/k$. They are functions of world direction, rather than the preceding material radial and angular labels. The original boundary bands remain unchanged.

For a scalar $f(z,\phi)$ put $a=1-z^2$. In the orthonormal spherical frame $(\sqrt a\,\partial_z,a^{-1/2}\partial_\phi)$ its gradient is $(\sqrt a f_z,f_\phi/\sqrt a)$ and its Hessian is
$$
\begin{pmatrix}
a f_{zz}-z f_z & f_{z\phi}+(z/a)f_\phi\\
f_{z\phi}+(z/a)f_\phi & f_{\phi\phi}/a-z f_z
\end{pmatrix}.
$$
The same scalar is also differentiated through the original material position to obtain all six actual Cartesian derivatives. The two computations agree to $3.26\cdot10^{-8}$ for the largest Hessian entry among all four layouts and to $7.11\cdot10^{-15}$ for gradients. The largest control Hessian-plus-value norm lies between 153.94 and 156.05, with maximum control gradient below 9. The previous material-basis diagnostic included column scales above 70000. These are finite comparisons of the actual control functions, not a continuous bound from angular degree alone.

The complete actual tensor and actual metric-normalization derivative is the same independently checked formula introduced in 47349069904. Its three new centered checks have matrix errors at most $2.59\cdot10^{-11}$. The 25914 points from three paid spatial layouts form the new working constraints. One new convex program has 28 variables, curvature budget 4, support bound .249, origin-radius bound 1.235, relative reciprocal-radius trust 8%, and pointwise gradient trust in [.005,.04].

## New actual position

| Quantity | Combined three paid layouts | Genuinely new layout |
|---|---:|---:|
| Points | 25914 | 17091 |
| Parent half-Lie maximum | .5879339845512386 | .5820936587396239 |
| Changed half-Lie maximum | .5820740607642432 | .5757241362076424 |
| Changed curvature maximum | 3.9599832269510418 | 3.9574073730131993 |
| Changed minimum support | .2753482148680959 | .27600765256244664 |
| Changed maximum origin radius | 1.1470786682772627 | 1.1470727813848927 |

The fourth spatial layout is evaluated once at 73 radial fractions with offset .619, eight additional fractions, and 211 shifted angles. Its height inverse residual is $1.128\cdot10^{-13}$. No old support-height layout is recomputed. The direct actual-position strain agrees with the scalar formula to $5.56\cdot10^{-16}$ and the curvature maxima agree to $2.67\cdot10^{-15}$.

CVXPY/Clarabel reports **optimal_inaccurate** after 55 iterations. The objective is .582018175694412 and the linearized strain term .5820181756172739. The largest reported finite cone violation is $6.235\cdot10^{-9}$ in one curvature cone; the gradient trust violation is $1.014\cdot10^{-11}$. These values do not establish exact feasibility or replace the direct independent check.

Only the full fraction is read; the registered smaller fractions are unused. The 3966-point mixed cloud combines the new annulus subset, original core and rim, pole, and horizontal reflections. Its two ordered ball defects at radius .249 are $-2.2273703433710603\cdot10^{-6}$ and $-3.062879101234372\cdot10^{-8}$. These remain finite tests. The saved field does not have a certified common orbit period, and the parent original hard-Cauchy collars have not been restored. Further continuation must respect any earlier exact obstruction applying to the same full positive-cap input; this calculation does not revoke such a theorem.

## Execution and complete recovery

[Run 47351717497](https://github.com/Rogerhu12/math-research-public/actions/runs/47351717497), job 145105602604, trigger `46dbfa539ac91416203492a0e51443f066735568`. Physical basis kernel `1e437a5b59c5cf0ea743254dde5a4d90eab3a1de`, entry `69cd0b9ee1ffc8100cd792fc6353c1eb3776772c`, configuration `ec241fc0b0b7e4b360829cae6cd700e20446b308`, workflow `c2bc548ef9de413260573fe0dccf41e648d5b830`. Entry SHA-256 `cf13d32d55a057e21f080f75ce6e4273a61388eebe1a4cb8a9c8564ae0ec91a0`, configuration SHA-256 `0562bc27457e3f6d2d836de6d0faa14f2cce5274c29f339feab332ca1ef5d2ab`.

Scientific time **170419417724 ns**, including one new program **68866578400 ns** and the complete new layout **97544052111 ns**. Outer time **171022200348 ns**. No old height layouts, old velocity programs, or old material-radius programs. Summary 8062 bytes, SHA-256 `c832c3cadf77ccc3a8045c61fb616dd221eeb32fd0bec40db69c7e13f8f7f2fb`.

[Artifact 15850766097](https://github.com/Rogerhu12/math-research-public/actions/runs/47351717497/artifacts/15850766097): 154458728 bytes, SHA-256 `f6d9fc521c972f73d0ad66556ad501a3910b105df928b70d78d2b58702c46495`.

| Retained member | Bytes | SHA-256 |
|---|---:|---|
| first-physical-spherical-control-operator.npz | 12031086 | `6b68d2df287ed4469c3944a54573fd89eaa87d983e0fee0c5c6b8941b1e6ff3b` |
| second-physical-spherical-control-operator.npz | 25786898 | `414bdab21d8d5d4be6e32366c0f1c8d24a318fa4fac3b98936fefba66a92bb5a` |
| third-physical-spherical-control-operator.npz | 43105515 | `a4673af2d0c41e6c496e66bf8b220693e7a263a21bec5209016abd163b862bee` |
| new-independent-physical-spherical-control-operator.npz | 54762884 | `d5fc9d5b6d87555a09b3a92e1b97e35bc6538f0e2908bffc426b6595f8ee4604` |
| physical-spherical-band-radius-step.npz | 14492749 | `c3b3e452da7fc8762eaa4a5cf0335de6c716d38aaa8897be4c4bee8f29a3b473` |
| new-physical-spherical-radius-world-0.npz | 4281475 | `a2b33793ecbcfe1c88dff1b24f6485310f56f3e86bc95129bdbc8f434c2951a1` |
