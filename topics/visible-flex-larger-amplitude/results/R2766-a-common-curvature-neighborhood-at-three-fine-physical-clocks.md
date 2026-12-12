# R2766. A common curvature neighborhood at three fine physical clocks

Use the three R2634 physical positions at the stored times $.015225383132953851,.972,1$. All have reach greater than $.1D_0$ with $D_0$ for the fixed R2710 initial surface. This holds also after adding any spatial $C^2$ position perturbation at each clock satisfying
$$
 |V|\le10^{-5},\qquad \|dV\|_F\le 3.2\cdot10^{-9},\qquad \|\nabla^2V\|_F\le 3\cdot10^{-6}
$$
in the R2734 frames. This does not assert that any particular optimization of these positions satisfies these sufficient conditions.

**Enclosures.** Use R2734 at time 1. At the other two times use the identical signed expansion of R2710 for the full three layers and both extra moving fields on 1,234 shoulder and 815 disk cells. After the interpolation and arithmetic deductions, the lower singular value exceeds $.210$ on all cells. The signed forms with coefficient $3.02378$ have both eigenvalues above $7.01\cdot10^{-6}$ on the shoulder and $.00079$ on the disk. Thus even the earliest of these clocks has the reach certificate as well as the R2718 whole-sphere error below $.01$ ppb. The .972 map is the original R2634 one and still fails that metric test.

In the scaled jets of R2710, the tangent and Hessian changes are at most $3.4\cdot10^{-9}$ and $3.39\cdot10^{-6}$, since $r/c\le17/16$. The smaller singular value stays above $.209$ through the straight perturbation. With the verified mass bounds of R2734, each signed form changes in norm by at most
$$
 3.02378(50.002+3.4\cdot10^{-9})3.4\cdot10^{-9}
 +150.001(3.4\cdot10^{-9})/.209+3.39\cdot10^{-6}<6.4\cdot10^{-6}.
$$
The positive support estimate of R2734 uses the uniform R2694 family. It applies at either extra clock with the same position bound and a smaller differential perturbation. This proves embedding and the asserted reach via R2155. No time interpolation of the normal or Hessian has been used.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/3649719f4c36803f1ef34fab110687f62166576b/.github/workflows/larger-6b811939-true-curvature-on-the-entire-sphere-from-signed-regular-material-jets.yml) · [Public run 48968642815](https://github.com/Rogerhu12/math-research-public/actions/runs/48968642815) parts 4 through 7. Inputs and proof settings as in R2734. The rows below give part, physical time, side, count, unresolved count, lower singular-value and signed-margin columns, and SHA-256 of coupled-report.json.

```
4 0.972 0 1234 0 0.22387158367171386 0.000007011384704152824 3910ce785e9d746376e668cf62b9fb1ef021c2d28bc747f24b77a778df1fd4ad
5 0.972 1 815 0 0.817844836439554 0.0008092393970650111 459e497a4d429fed2361661d7974dee6c9a075112ae23c29301fccfae2539610
6 0.015225383132953851 0 1234 0 0.210489147738115 0.00001706717426153684 15f5857bd313a71d1c178e76feae90fbcbc5099d180e5bb9f6d96c827fd9dcf9
7 0.015225383132953851 1 815 0 0.8178448472028454 0.0007971881644708043 e449405ea7b77cc91c4dea3b2957798f01e50188c375d06c8ee8300e3f0b757e
```
