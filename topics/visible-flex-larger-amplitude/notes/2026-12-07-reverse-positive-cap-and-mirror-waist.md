# Reverse development from a nonround positive polar disk to a free planar mirror waist

This numerical search chooses the positive disk's mixed second form and develops it through a signed-curvature shoulder toward a geodesic mirror waist. Its strongest tested word gives a sampled eight-label displacement of 0.357741276 on a sampled centered diameter of 2.813945087. The resulting ratio 0.127131577 and shoulder Gram error 6.33835707e-4 miss the topic targets.

## Independent inputs and cold entry point

Run Node.js in the directory containing the following four UTF-8 sources. The script uses no third-party packages, checkpoints or generated input.

| File | Bytes | SHA-256 | Responsibility |
|---|---:|---|---|
| `r389_receiver_cold.js` | 1923 | `79c99a08ac6851be6ad3e7fe369c0b19a26db990ab5537306483f8630f756dee` | Input word and continuation driver |
| `r389_receiver_core.js` | 2742 | `d9f8e84958d8cf827d9b85f752575f5dccc7028a6937947c592b7f2a06304523` | Fourier differentiation, projection, Bernstein metric, small linear solve |
| `r389_inner_m_disk.js` | 7613 | `106ef8eaf9167d4173ec3ae31c107cdc6590d9c27ccf071db5f218411eae7842` | Regular positive polar Gauss–Codazzi collocation, boundary mixed data and Cartesian development |
| `r389_free_waist_metric.js` | 10099 | `d4aa33e42b44d6c0c5100a923a4c0a3a05c6eedf73569b8d72cdb98d6559cdad` | Radial metric, reverse material-angle shoulder, waist matching, two junction corrections and whole-surface sampling |

The driver loads the metric module and passes it the public exports of the core and disk modules. All independent scalar controls are literal in the driver or the indicated metric definition. This command carries the full published evaluation budget.

```sh
node r389_receiver_cold.js --j 5 --n 128 --nr 11 --steps 120 --amp 0.03,0.20,0.38,0.54 --worldQ 256 --worldSteps 400 --worldNr 15 --capSteps 100
```

The shoulder coordinate runs from the waist at zero to the cap boundary at `top = W + .02`. Its metric is `ds² + r(s)² dq²`, with `r(0)=.8590125446526646`, `r′(0)=0`, and `r″=−Kr`. The negative part of (K) uses the degree-four Bernstein polynomial with weights `exp(kctrl[j])` in `(1−cos(πs/top))/2`. The last `tail` of the shoulder blends this value into `kedge` by the quintic smoothstep. For the polar metric in conformal radius (x), the positive Bernstein density is in (t=x²). Its terminal weight is `kedge*r(top)^2/2`. The remaining nine positive weights are normalized to make the outward slope at the cap boundary equal to `−r′(top)`. This fixes the full positive radial metric.

```text
initial W = .4383325195312501
kctrl = [-0.4268822795108507, 0.6754177554361278, 0.23884825128277726, 0.7051706994523083, -0.12002190754571004]
kedge = 0.33753240822814407
tail  = 0.03223306583752856
cap relative weights = [0.3921027296262192, 0.6303766563946316, 1.2958162789231944, 1.514031806942788, 1.4983302435963912, 1.881139382684355, 1.5103607851970393, 0.5569855175099743, 0.29657652854160127]
```

The first cap mixed coefficient is the prescribed amplitude. The other four mixed coefficients start at zero. Each stage retains the preceding solve as its seed. Newton adjusts the four coefficients and (W) against five sine coefficients at the waist. Thus the four amplitudes select four metrics. The finer Cartesian evaluation holds the fitted word and polar mixed data fixed, re-solves the polar disk at the indicated order and redevelops the shoulder. The finite-junction and angular errors are measured after this step.

## Cartesian mirror and audit

With positive hoop curvature (n), the shoulder uses (R=1/n) and (V=m/n), with (m) measured toward the pole. At the cap boundary the outward polar mixed form changes sign in this convention. Radial development uses a single polar frame for every meridian. At an exact waist with (r′=0) and the whole mixed function zero, the angular Darboux equation gives (∂_q F_s=0). The waist would lie in a plane with constant meridional normal. The finite solve matches five modes and still has a nonzero mixed tail.

In the numerical surface, a quintic vector correction on the last .07 of approach to the waist imposes (z=z_c), zero horizontal meridional derivative, and zero vertical meridional second derivative. Here (z_c) is the mean waist height in this single Cartesian frame. The correction and its first two derivatives vanish at the other end of this interval. Reflection in that plane supplies the second half. A separate polynomial over the first .02 of the shoulder matches the normal meridional second derivative of the true polar disk while preserving position and first derivative at its rim. Both corrections enter the reported position, first-derivative and second-derivative evaluations. A continuous idealization integrates the material-angle ODE and radial ODE and then applies these polynomial corrections. The implementation approximates them by Fourier differentiation and finite radial RK integration. The calculations below measure the sampled reconstruction. They supply no continuum enclosure or fixed-input refinement to the original tolerance.

At each sampled material point the audit computes the operator norm of the Gram error relative to the selected metric. It recovers the normal from Cartesian first derivatives and both principal curvatures from the generalized eigenvalues of the Cartesian second and first forms. The diameter column uses twice the largest centered radius over the sampled rings, using the half-turn and planar mirror. The material column uses the full-Euclidean eight-orbit formula of R1372 at a single quarter phase. The maximum over sampled rings gives a label witness. The minimum signed support uses the same center throughout.

| First polar mixed mode | Fitted W | Max full waist mixed on solve grid | Eight-label ratio | Cap Gram | Shoulder Gram | Largest sampled curvature × centered diameter |
|---:|---:|---:|---:|---:|---:|---:|
| 0.03 | 0.4383039577 | 1.16478e-9 | 0.00688641 | 7.55456e-9 | 2.82238e-5 | 6.7165484 |
| 0.20 | 0.4383663166 | 1.11764e-4 | 0.04596172 | 6.41561e-8 | 1.91425e-4 | 7.1286652 |
| 0.38 | 0.4385384609 | 2.60623e-3 | 0.08809582 | 1.53791e-6 | 3.52870e-4 | 7.5741895 |
| 0.54 | 0.4387788372 | 2.24522e-2 | 0.12713158 | 1.64246e-5 | 6.33836e-4 | 9.5221156 |

The final fitted width is exactly `0.4387788372200505`. The final fitted cap coefficients are `[0.54, 0.16476404853195908, 0.06934921895220654, 0.030744605342200013, 0.018196673005384745]`. The five retained waist equations have maximum absolute residual 1.52438470e-12. On the finer evaluation the full waist mixed maximum is 0.0210676497 and the normalized total hoop turn is 0.999999676610. The common waist plane is at height 1.3570830225. The three waist jet corrections have peak norms `[1.19489485e-5, 7.95569665e-4, 2.67601489e-4]`. The cap normal second-jet correction peaks at 0.0097885753.

The sampled cap and shoulder principal-curvature maxima are 2.83700906 and 3.38390241. Their minimum signed supports are 0.28803407 and 0.28342633, and the minimum sampled relative Gram determinant is 0.999482997. These measurements leave global injectivity, reach and intersample bounds open. The endpoints of a pure material phase on this single image have zero image-quotient displacement. This construction therefore supplies a bounded numerical closed-position experiment and an all-mode diagnostic for the remaining mixed tail.

## Publication and scope

The complete cold sources are retained in [`computations/reverse_6b811939`](../computations/reverse_6b811939/). Source blobs in filename order core, cold, disk, metric are `355ca08255b835eff922e124cfc0f035774772ef`, `84a8688a85a0cd7ca1b40083fa9432ab002c5233`, `cdd5f724fcc4c70c582a230671eb93135f4df83e`, `76bda496d08faa0537fbe1a3e455df05c1e9c6c5`. This is the complete native returned experiment; a separate public cold reproduction is being set up. A workflow request is not a completed return. No numerical field, observation log or generated mesh is an independent input to this driver.
