# Full Cartesian position Jacobian on the clamped toroidal bridge

A physically reachable regression problem on the original 175 by 278 position tensor reduced its actual sampled normalized Gram error from $0.004864068862695192$ to $0.00016042303634757635$ in 50 LSMR iterations. This computation uses the physical basis shared with the R369/R372 torus. The input surface in this regression is a perturbed circular cylinder. The quoted reduction measures that cylinder.

## Position and metric operators

Write $V=X_s$, $U=X_u$ in the rotating cylindrical frame, and $g=e(s)\,ds^2+g_2(s)\,du^2$. For a clamped position increment, let $v=\delta X_s$ and $w=\delta X_u$. The three Frobenius coordinates of the relative metric derivative are

$$
\left(2V\cdot v/e,\quad \sqrt{2/(eg_2)}(U\cdot v+V\cdot w),\quad 2U\cdot w/g_2\right).
$$

A field has 175 free quintic radial controls for the constant radial and height terms and for all the radial, tangential and height frequencies $3k$, $1\le k\le92$. Each added position fixes the original two endpoint jets. For the three cylindrical coefficients $(R_k,T_k,Z_k)$, the angular derivative has coefficients $(-(3kR_k+T_k),R_k+3kT_k,-3kZ_k)$ multiplying sine, cosine, sine respectively. Midpoint DCT and DST transforms apply these formulas and their transposes across a material sector. The nonlinear acceptance program uses its original full-angle grids.

A positive banded $H^2$ form for each mode gives lower Cholesky factor $C$. Forward coordinates apply $C^{-T}$ before differentiating, and the transpose applies $C^{-1}$ after the quadrature-weighted physical adjoint. The least-squares norm uses the same row weights on both sides. A quadratic evaluation of $V+v,U+w$ gives the resulting nonlinear Gram error.

## Executed regression

Run 46348934318, job 141617719514, used science commit `65f70c644c116a5869cd6c54b21a12991a214de3`, workflow `fc849a609bc00c178f82e97b9f9a23aa6e41de6f`, trigger `494627fda598b0a0844a2728cd910805ee6bc4b8`, Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. The measured material grid was 176 by 128. The largest proposed coefficient was $0.00011937226640823909$. The weighted linear residual norm decreased from $0.0009237548865361884$ to $4.132242187125377\times10^{-6}$. The physical forward/adjoint dot-product discrepancy was $1.3806637040245096\times10^{-19}$. Original tensor-basis tangent evaluations at 63 independent sites differed by at most $1.691355389077387\times10^{-17}$. The centered finite difference of the nonlinear physical metric differed from the analytic weighted derivative by $7.338621457210742\times10^{-16}$.

```sh
python -u scripts/3f95_short_toroidal_full_metric_lsmr.py
```

## Independent replay of the R372 input

Run 46348769771, job 141617198180, used the separately frozen science commit `6db3072e7d14b8c7fea6f8dd0ab50155378ab0c0`. Its common-inward fixture took amplitude $0.75$, with relative Gram peak $0.006007083252222323$ decreasing to $0.001500084387830558$. Each of the three active nonlinear area/capacity quantities decreased. Independent localization returned physical curvature-limit excess $0.5$ at $(0,0)$, low-height radial excess $0.541057692143776$ at $(1/3,0)$ and upper-half height excess $0.2$ at $(0,0)$. The actual 96-span torus reconstruction then returned target `37adc59c61a222d9572860cd533021652ee3b4351ba036b1138be3ea77ef969b` and field `3a9f581b9f1cb0f9d06e8bd24e2adf2135385a151ad0464eb47670e85ce1a89d`. The R372 input requires target `62eabbfcd016381b674b153533fcc02f152a2925734613baa148cad80261edc5`. The strict identity check ended the calculation before the new physical optimization.

The two independently recovered metric tuples and their exact native, local and stress archives are in `scripts/3f95_short_full_metric_parents.py`. For physical positions the new driver records the full metric hash, reconstructed candidate, actual seven-grid final audit, integral and marked-energy tests, and its own whole-domain proof when available.
