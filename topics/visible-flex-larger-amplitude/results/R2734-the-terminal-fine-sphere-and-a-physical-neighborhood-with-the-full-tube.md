# R2734. The terminal fine B sphere and a physical neighborhood retaining the required reach

**The terminal sphere at full resolution.** Use the *fourth* spatial position $X$ at $t=1$ in R2718, with both the $(434,284,83)$ and the $(1229,768,92)$ fields above the three common B layers. This is the R2634 endpoint, before the additional optimization in R2663. With the B initial position of R2710 fixed, the two endpoints meet the thickness and displacement conditions. The relative spectral metric error on this terminal sphere lies strictly between $.01895715$ and $1/48$ ppb by R2718, hence still needs improvement.

Moreover at the terminal time one may add any global spatial $C^2$ field $V$ with
$$
 |V|\le10^{-5},\qquad \|dV\|_F\le4.6\cdot10^{-9},\qquad
 \|\nabla^2V\|_F\le3.5\cdot10^{-6}.
$$
Use the two regular frames of R2710, the flat polar connection on the disk and count the mixed entry twice. The terminal map remains embedded, has reach above $.1D_0$ and with this fixed initial configuration still gives the required material displacement and genuine image change. This allows positional corrections and short continuations to be tested by their jets. Their metric improvements must be verified directly.

**Signed jets on the unperturbed terminal surface.** Repeat R2710 including every knot of both positive-time displacements. The 1,234 shoulder and 815 radial disk cells have no unresolved signs. With the R2710 scaling the lower singular value exceeds $.226$ on both charts. The two curvature forms with coefficient $3.02378$ have least eigenvalues above $9.02\cdot10^{-6}$ and $.00170$ respectively after the interpolation and arithmetic deductions. The same array checks give Frobenius bounds $25.001$ and $150.001$ for the true scaled tangent and Hessian.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/3649719f4c36803f1ef34fab110687f62166576b/.github/workflows/larger-6b811939-true-curvature-on-the-entire-sphere-from-signed-regular-material-jets.yml) · [Public run 48968642815](https://github.com/Rogerhu12/math-research-public/actions/runs/48968642815), parts 2 and 3. R2634 controls, original graded B initial surface and R2710 arithmetic. Column convention of R2710 with SHA-256 of coupled-report.json last.

```
2 1.0 0 1234 0 [0.0, 0.0, 0.0, 0.0025185277058494566, 4.0, 128.0, 0.2269125583363301, 0.0003010407649122193, 7.085284053200437e-11, 6.137748486203928e-05, 9.027759113718976e-06, -1.0, 0.0] [1233.0, 0.0, 3.199370368073538, 3.2, 8.0, 4096.0, 0.40272654627781546, 0.3264294756196424, 0.0003481309976733505, 0.0510260972922309, 0.2915705300911412, 1.0, 1.043106935762236] [] da963c8e39f8a92eba61abc2d79afca532ef3cb85d7d882cdb43720cf4cc01ed
3 1.0 1 815 0 [0.0, 0.0, 0.0, 0.0014242523408303173, 4.0, 128.0, 0.8178448285100015, 0.14407625982087513, 4.290789683820647e-11, 0.0017788105583200955, 0.0017066907751693025, -1.0, 0.0] [801.0, 3.0, 1.1835988627249119, 1.1839549258101194, 4.0, 256.0, 1.000760764921927, 1.936994527155709, 0.005807114126912446, 0.2140366042645999, 1.9351331576400754, 1.0, 1.5707963267948966] [] 89889a6d97774a7ee662a0b8abf301d52f2fa1bface9cda1caa708ccbf576cbd
```

**Perturbation estimate.** The R2710 local scaling factor is at most $1+1/16$. Thus the changes of the scaled tangents and Hessian are less than $5\cdot10^{-9}$ and $4\cdot10^{-6}$. Along the straight homotopy the smallest singular value stays above $.225$. Differentiating the unit normal along this homotopy as in R2710 gives a total change below $5\cdot10^{-9}/.225$. Each signed form changes in norm by at most
$$
 3.02378(2\cdot25.001+5\cdot10^{-9})5\cdot10^{-9}
 +150.001\frac{5\cdot10^{-9}}{.225}+4\cdot10^{-6}
 <8.2\cdot10^{-6}.
$$
This retains strict positivity. The forms also cover the limiting directions at the poles.

For global separation apply R2694 with the terminal selection and this further displacement. The distance to R2151 is below $.000391$, and the normal change below $.0342$. The support surplus is still positive since $.11476-.000391-(1.987947+2\cdot.3308).0342>0$. The R2155 argument gives embedding and reach at least $\min\{.3308,1/3.02378\}>.1D_0$. In the R2694 comparison with both original endpoints, allow $.000782$ for the total position loss. This leaves the material and image lower bounds above $.66287$ and $.06457$ respectively, using $D_0<3.306938$. This argument controls the terminal configuration. The interiors of the actual paths require their own curvature estimates.
