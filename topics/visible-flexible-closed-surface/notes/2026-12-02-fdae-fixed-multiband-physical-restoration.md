# Physical restoration of the missed elliptic bands on the fixed 53d trajectory

The target is the original rotational 53d metric and the true quadratic Bernstein-time field cbc58607. Use original material labels on the registered 53cc meridian maps. An independent interval calculation with all three native time blocks first reconfirms that the six previously reported negative-Gaussian-curvature witnesses persist at every time of cbc58607. The positive target bound and negative physical bound apply at the same material radius and at longitude $u=\theta+\pi t/3$, with the same fixed body longitude $\theta$ as the original witness. None can be removed by choosing a different time on this particular trajectory.

## An affine shape operator numerator in a physical axial displacement

Write $V=X_x$, $U=X_u$, $n=-V\times U$ in each body chart. For $Y=X+z(x,u)e_3$, set
\[
n_z=n-z_x(e_3\times U)-z_u(V\times e_3).
\]
Because $(n_z-n)\cdot e_3=0$, each unnormalised second form entry is exactly affine,
\[
n_z\cdot Y_{ij}
=n\cdot X_{ij}+(n_z-n)\cdot X_{ij}+n_3 z_{ij}.
\]
Congruence by the positive diagonal matrix with entries $1/|V|,1/|U|$, followed by division by the original $|n|$, preserves the signature. The nonlinear map $Y$ is always applied to the actual native controls. For a fixed sampled material radius with $K_g>0$, positivity of the entire oriented $2\times2$ second form is equivalent to positive directional values on the circle of rays. Each negative eigenvalue supplies a violating direction.

In the first update, price these rays on 46 flat and 48 curved base radial samples with the six marked radii inserted, 60 longitudes per cyclic sector with the marked longitudes inserted, and both time endpoints. Give all three Bernstein slots the same axial displacement. Keep the third and sixth harmonic unchanged and release both polarizations at frequencies 9 and 12 plus the constant. The finite search covers four flat/curved chart windows. Differentiate the actual native B-spline control polygons to bound the complete meridian derivatives of the correction. A second linear program minimizes total coefficient amplitude while retaining 83 percent of the predicted improvement. An unregularized preliminary run stopped with normalized curvature margin −.25108 and wrote no physical position. Its fourteenth exchange iterate is not a predecessor.

The first regularized field is **96ae8298**. Twenty-eight active meridian rows are listed in the receipt. Its largest scalar increment is .00004540630834. The minimum signed second-form margin on the generation samples increased from −.62175591833 to −.01372745160, and the number of negative samples fell from 2252 to 644. The sufficient horizontal-projection curvature estimates were checked only where that sufficient estimate was already positive on the incoming field. Their final minimum there was .0000081229. On the independent retained **nine phases and eleven complete spatial grids**, the actual full relative Gram peak increased from 1337.27563205 to **1365.16319804 ppm**, and the largest observed absolute principal curvature was **2.721150283**. Thus the initial curvature pricing did not protect the actual sampled curvature gate everywhere.

A separate whole-radius audit at $t=0$ used 501 base radial values plus the marked radii, 96 longitudes per cyclic sector and threshold $K_g>10^{-5}$. It found a single sampled positive component on each of the four charts, flat $v=.024$ through $.474$ and curved $.015$ through $.814$. Both flat outer ends still contained indefinite matrices, with $K_X$ down to −.00033066. Both curved inner ends still contained indefinite matrices, with $K_X$ down to −.02978091. These finite component limits do not locate the continuous parabolic curves.

On the actual 96ae field, an independent interval consumer enclosed the Gaussian curvature over the complete Bernstein time interval at each of the original six witness body angles. **One of the six obstructions is physically crossed.** Flat chart 1 at $v=23/50$, $u/(2\pi)=124/381$ in the body frame, has $K_X>.0002560737162$ for every time. The other five remain strictly negative. In the original order their upper bounds are −.0005241130818, −.0003825977046, −.01500683475, −.02816989849 and −.0001496939311. The chart-1 statement is for the specified ray, not its full latitude. The Gaussian sign is invariant under the positive meridian map and the rigid exterior rotation.

## Full physical curvature in the independently varied low harmonics

The next update adds both cyclic axial polarizations at frequencies 3 and 6. The cosine-3 controls touching the former shoulders have a lower bound preserving their original sign. The sine-3 and both sixth-harmonic controls are free. For the candidate $Y$, price both full matrices
\[
  \kappa |n_z| I_Y \mathbin{\pm} [n_z\cdot Y_{ij}]_{ij}.
\]
These tests use the actual $|n_z|$, the full first fundamental form including its mixed term and both curvature signs. Linearized ray constraints guide the search. Every accepted ray-exchange step re-evaluates the full nonlinear matrices on the complete generation sample. The strict curvature search cap was 2.684. The wider radial mesh includes all four full material chart intervals with added density at the atlas's erroneous edges. The signed branch guard extends to $K_g>10^{-7}$.

The actual **58788677** field reduced the least oriented branch margin from −.02894105981 to −.00647972916 on its own expanded sample. The minimum actual curvature-cap margin improved from −.02956057206 to +.00001402564, and 1094 negative branch samples became 294. Its largest native increment is .00010437832722. The maximum difference between genuine temporal slots remains 6.125788976e−9. The nine-time and eleven-grid Gram maximum was 1704.87968395 ppm, and the largest observed absolute principal curvature was 2.708079179. The first field 96ae has a separate all-time embedding and visibility verification, with $D<3.694797284$, $\delta_{\rm mat}/D>.05012995784$ and an endpoint image witness above .15837656648. Neither field establishes the full positive-curvature branch, its own reach, or continuous Gram accuracy. Geometric properties of the incoming cbc58607 require separate verification on either successor.

## Reproduce the two physical changes

Place the native, fixed metric and original position files from R436 in $P$. Use the Cartesian 4492 base, the 53cc four-chart map and the genuine cbc time controls with their recorded identities. Reuse the eleven-grid cache from the time run or let the observer recreate it. With one BLAS thread, execute the following commands from the work directory.

```sh
export MALLOC_ARENA_MAX=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
P=../vf-input/R436/positions
S=../math-research-public/topics/visible-flexible-closed-surface/scripts
COMMON=(--scripts "$S" --native "$P/native.npz" --reference "$P/metric.npz" --overlay r474-xyz01/step-1.npz --warp r474-warp02/step-3.npz)
python -u "$S/fdae-r476-allband-regularized.py" "${COMMON[@]}" --warm r476-time02/step-1.npz --allow-warm cbc58607eeae84a1f51b35854af7b137f47d46fe9ccb7247b94030240f79ceda --out r476-band02 --times 2 --angles 60 --curved-lines 48 --flat-lines 46 --rounds 18 --cuts 220 --coefficient-cap .002 --second-trust .9
python -u "$S/fdae-r476-allband-shape-pricing.py" "${COMMON[@]}" --warm r476-band02/restored.npz --allow-warm 96ae8298f0cd253f5b02bde7ff78b6458fd3546e2edd5ff7d26b6128b6c31606 --out r476-band03 --times 2 --angles 45 --curved-lines 34 --flat-lines 31 --rounds 22 --cuts 150 --coefficient-cap .001 --second-trust .65 --extra-modes 3 6 9 12 --target-floor .0000001 --curvature-cap 2.684
python -u "$S/fdae-r476-time-audit.py" "${COMMON[@]}" --field r476-band02/restored.npz --allow-field 96ae8298f0cd253f5b02bde7ff78b6458fd3546e2edd5ff7d26b6128b6c31606 --out r476-band02/audit.json --cache r476-grids --times 9 --new-grid 1069 211 .6289
python -u "$S/fdae-r476-band-atlas.py" "${COMMON[@]}" --field r476-band02/restored.npz --allow-field 96ae8298f0cd253f5b02bde7ff78b6458fd3546e2edd5ff7d26b6128b6c31606 --out r476-band02/atlas.json --radial 501 --angular 96
```

| Item | SHA-256 |
|---|---|
| First regularized producer | f568a70798c5efb2e52d0280934c60abd978243ab8bf03a9a94eb712b50e5ce9 |
| Full-curvature producer | f11563c1086e362b82c0705f39c242c71b281c6ad03f058cc62c1b9f0280faac |
| Dense radial component observer | 30260dace1d7282132214b9d7afb98058629fa0587cbd6b7797c1d93c38407e7 |
| Eleven-grid time observer | 1d0cc600453f200ca8668c27c1af16ff585fef7efc7a36262bd6fd0451b6a4f5 |
| First new native tensor | 96ae8298f0cd253f5b02bde7ff78b6458fd3546e2edd5ff7d26b6128b6c31606 |
| First new physical archive | a76e0066c47d1ff1fde98cfd1b831d8e997c4f600156a868c331fbce7a19dec5 |
| Second new native tensor | 58788677eee2d463a0822e4800e16d5e1d7d774235d60cb3594bcbd31c16a990 |
| Second new physical archive | 4ce735b83b78af198e24ab2304df05dc2e0b025d80250f6c8a5fad698b1d43e4 |
