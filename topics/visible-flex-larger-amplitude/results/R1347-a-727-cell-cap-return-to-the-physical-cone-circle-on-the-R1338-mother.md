# R1347 · A 727-cell cap return to the physical cone circle on the R1338 mother

For the R1338 common spatial curve **a240**, one Fourier–quintic height field on \(9/500\le r\le59/200\) gives a closed-phase Cartesian development with continuous relative spectral Gram error at most \(1.884216567\times10^{-9}\). The interval includes the mixed-curvature collar from \(r=.2566\) to the physical cone circle at the stored radius \(R\). A single polar elevation and both physical Dirichlet traces enter the same nonlinear solve. The observed Cartesian position and derivative mismatches at both endpoints still require a joining construction.

## Fixed input and return

The canonical spatial words have SHA256 `a2405cc3525649c5f408922e3d88d1edbb488ea5f5ee74311781b0bbfea17258`. R1338 run 47566135873 supplied control artifact 15952201452 and earlier annulus artifact 15952141810. The cap control file has SHA256 `c8a0af04fc92e4dae1dff27b4f5951301bb375f82b0b7b3b44c0cc77ca817987`. The earlier 626-cell field has SHA256 `7fcabf6849012e81d61bd60357ed082c5fa51244796874336a29df85c0619c31`. The constructor uses its radial cuts and the R1338 cone height words. The last exact rational cut is \(59/200\), whereas the physical radius word is \(R=5314247560297185/18014398509481984\). Their difference \(59/200-R=7/450359962737049600\) is positive. Restriction to \(r=R\) lies inside the certified last cell. The Dirichlet words are imposed at the rational endpoint, and the endpoint readback evaluates the radius in binary64.

With \(M=32\), the height has angular frequencies \(0,2,\ldots,64\). Endpoint values and two radial derivatives determine a quintic on each of 727 cells. The Newton equations use 256 angular evaluations and the two Gauss collocation nodes per cell, plus the physical inner-turn equation. The mean inner height is free. From the rotational field the solver accepted six continuation steps to the prescribed data. The final translation is \(-2.643036566963219\times10^{-5}\), the projected residual \(8.967678876\times10^{-11}\), and the unprojected sampled angular residual \(1.179478068\times10^{-6}\).

## Continuous development bound

For the mathematical Cartesian development, write \(a_0=9/500\), \(s=z_r\), \(\tau=z_\theta/r\), \(l=\sqrt{1-\tau^2}\), \(L=rl\), \(a=-s\tau/l\), and \(b=\sqrt{E(1-\tau^2)-s^2}/l\). With \(T=(\cos\phi,\sin\phi)\) and \(U=(\sin\phi,-\cos\phi)\), the two connection coefficients obey \(L_r=a_\theta+b\omega\) and \(c=(a\omega-b_\theta)/L\). These are the `omega` and `c` in `common_cap_cartan_full_jet.cjs`. For the initial circle take
\[
 \phi_0=\tfrac{\pi}{2}+\theta+\partial_\theta^{-1}
   (\omega_0-\langle\omega_0\rangle),\qquad P_0'=L_0T_0 .
\]
Choose the zero-mean periodic primitive. An additive constant in \(P_0\) fixes the planar translation used for the interface comparison. All height modes are even, so \(L_0\) and \(\omega_0\) have period \(\pi\), and \(L_0T_0\) changes sign after \(\pi\). Its integral over the full circle vanishes exactly. Now set
\[
 \phi(r,\theta)=\phi_0(\theta)+\int_{a_0}^{r} c(u,\theta)\,du,\qquad
 P(r,\theta)=P_0(\theta)+\int_{a_0}^{r}(aT+bU)(u,\theta)\,du,\qquad X=(P,z).
\]
Thus \(X\) is exactly periodic in \(\theta\) on every latitude. Its position, first and second derivatives agree across the angular seam. The field is \(C^2\) through the radial knots by the shared quintic jets. For \(D=P_\theta-LT\) and \(\eta=\phi_\theta-\omega\), direct differentiation gives \(D_r=(bT-aU)\eta\), \(\eta_r=c_\theta-\omega_r\), \(D_0=0\), and \(\eta_0=1-\langle\omega_0\rangle\). The guard integrates these last two identities. A nonzero outer connection turn therefore contributes to the metric defect of this periodic map. The finite Fourier initialization and RK4 evaluation used for the six endpoint observations approximate these definite integrals.

The signed residual and tangential-support calculation covers every radial cell and every angle. All 727 lower support bounds are positive, with minimum \(B\ge .08521043506\). The directed bound on the actual graph gradient gives \(\lvert\nabla z\rvert<.094447058853\). With the radial metric factor \(E\le1.004205897634\), the verified curvature conversion factor is \(1.014\). The Cartan propagation starts at the enclosed inner turn and integrates the defect of each successive cell. The recorded upper numerator for the relative spectral Gram error is
\[
3329122509091049204530348503861814385908920038810662525756682155
\]
at scale \(2^{240}\). The two independently enclosed endpoint turn defects are respectively within \([-1.248, .753]\,10^{-15}\) and \([-3.661,-3.457]\,10^{-14}\). The latter residual is resolved away from zero. The fitted turning equation and its floating residual do not establish exact endpoint holonomy.

## Physical interfaces

The Cartesian readback uses 512 angles and two RK4 radial substeps per cell. Each entry is a sampled maximum Euclidean mismatch. The polar comparison uses the translated true polar data. The outer comparison uses the same canonical cone as the shoulder.

| Side | \(X\) | \(X_r\) | \(X_\theta\) | \(X_{rr}\) | \(X_{r\theta}\) | \(X_{\theta\theta}\) |
|---|---:|---:|---:|---:|---:|---:|
| Polar cut | 1.660e-8 | 5.141e-4 | 2.476e-8 | .057658 | 8.475e-4 | 5.115e-8 |
| Cone circle | 4.680e-5 | .007409 | 6.743e-5 | .012276 | .015374 | 2.080e-4 |

The result supplies the full annular piece of the R1338 shoulder design. A common physical two-jet across both endpoints, a closed embedding, the global reach bound, and the required motion remain open on this branch.

## Public reproduction

Run [47575409845](https://github.com/Rogerhu12/math-research-public/actions/runs/47575409845), job 145847474330, used commit `98065352762fe1ff346a3a085df065f437a86285`. Its workflow `larger-199e704e-full-rim-mother.yml` executes `199e704e_full_rim_seed.cjs`, `199e704e_full_rim_newton.py`, `199e704e_full_rim_six.cjs`, and `199e704e_full_rim_guard.cjs` in that order. Artifact **15956281584** contains all inputs produced by the seed, the accepted continuation path, the field, both endpoint comparisons, and every continuous row. Its ZIP is 1,476,420 bytes with SHA256 `423312c4c9e88043576cad82a7aa2b264eea7e3700fe1a47a71dbdf27f8500ed`.

| Artifact member | SHA256 |
|---|---|
| `turn/field.json` | `96c6468c490334d98d943d89860c7dbe0cdff5036e97b91dee213ec982c1685e` |
| `turn/path.json` | `e3e5fcd014c607f94b54a4bc5188bb65f108b3f04a07a2a5abea28f0a0fe9e88` |
| `continuous/continuous-rows.json` | `4abc554b66516c3246876a9d5769213c957774285f913efa7822d98c548be357` |
| `continuous/continuous-spins.json` | `19a38b342ed987a55f78af713315f62355b85ed3491e83ea72cdf347c0c76e2b` |
| `continuous/direct-gram.json` | `d22be58abc359092945a805f01f3f8b9bc646be706b7074d2d375d1caa67dc66` |
| `turn/six.json` | `7166f2b4048e1b722fb67279a87f7ec9feb43a79384133040266790ae844885d` |

The separate local field `a380734b994e3077d80757811b1eb6e15e8b61e5f01451f2b832acd8a43061ee` has identical numerical jet words, identical rational cuts after reduction, and byte-identical continuous rows and spin reports. Its field encoding and metadata give it a different file identity.
