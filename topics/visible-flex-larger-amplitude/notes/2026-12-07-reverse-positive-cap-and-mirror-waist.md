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

The complete cold sources are retained in [`computations/reverse_6b811939`](../computations/reverse_6b811939/). Source blobs in filename order core, cold, disk, metric are `355ca08255b835eff922e124cfc0f035774772ef`, `84a8688a85a0cd7ca1b40083fa9432ab002c5233`, `cdd5f724fcc4c70c582a230671eb93135f4df83e`, `76bda496d08faa0537fbe1a3e455df05c1e9c6c5`. The native returned experiment and its complete public reproduction are recorded below. A workflow request is not a completed return. No numerical field, observation log or generated mesh is an independent input to this driver.


## Complete public cold return and the higher-amplitude design

**Numerical evidence; the construction remains incomplete.** Public [run 47832609003](https://github.com/Rogerhu12/math-research-public/actions/runs/47832609003), workflow source commit 83fb0587d9ed1a7bb26a4f55905f1fe6b316dd7c, completed both cold jobs. J=5 job146675121913 actually pulled/read cdce704764152b4f0ca2d4480c941fd4fe53fc90; J=9 job146675122584 actually pulled/read 236edcc9db4d388ebf01002a31fa8ee02adca0bb. All three rule-file differences were empty. Both jobs actually returned all four amplitudes and succeeded. The four complete source SHA-256 values are the ones in the preceding table.

The J=5 job used the original command above, and reproduces all four native observations to rounding. Its final W was 0.4387788372200186. The J=9 job used

~~~sh
node r389_receiver_cold.js --j 9 --n 256 --nr 17 --steps 240 --amp 0.03,0.20,0.38,0.54 --worldQ 512 --worldSteps 800 --worldNr 21 --capSteps 300
~~~

| Amplitude | Fitted W | Whole waist mixed, finer evaluation | Material witness / sampled diameter | Cap Gram | Shoulder Gram | Sampled C D |
|---:|---:|---:|---:|---:|---:|---:|
| 0.03000000000 | 0.4383584260 | 3.929533771e-8 | 0.006887229472 | 6.756063360e-11 | 2.446478636e-7 | 6.715435441 |
| 0.2000000000 | 0.4384196480 | 0.000001293139670 | 0.04594919010 | 6.100819393e-10 | 0.000001631392086 | 7.130164331 |
| 0.3800000000 | 0.4385850870 | 0.0001760150223 | 0.08809777704 | 5.331457326e-8 | 0.000003664892313 | 7.571728439 |
| 0.5400000000 | 0.4388231214 | 0.003661052794 | 0.1270833625 | 0.000002240299403 | 0.00004928008876 | 8.570708487 |

Its final full independent design has W=0.43882312138799917 and positive-cap mixed coefficients
~~~json
[0.54,0.16712117491471298,0.059707570100507056,0.03439348149777416,0.020714553348848298,0.014988987829369266,0.009099662149990764,0.005647161873001375,0.002537751616996545]
~~~
All other independent radial and cap-density controls are the literal original word above. The final nine retained waist mixed coefficients have maximum below 3.1e-12, while the whole finer waist mixed function has maximum .0036610527943647425. The actual finer sampled centered diameter is 2.814506442817515 and the material witness is .35767694261845745. Cap and shoulder actual curvature maxima are 2.8347680157414836 and 3.045190572873299. The three waist correction peaks are [2.3079779198909023e-7,8.883637319070188e-5,1.9933506375375198e-5], the cap second-jet correction is .0015049635383714843, the common plane is 1.3571522508544838, and the minimum sampled area ratio is .9999507120188665. These are values for the corrected sampled position map.

The J5 four-file artifact16065353655 has ZIP bytes2843 and SHA256 de58c9ef84c7d32c0a21cb1e6fea0e5f70d3f6ccecea79a26c58f916fd7321a5. The J9 four-file artifact16066515591 has ZIP bytes3207 and SHA256 9958002e886bae2f05a82a9da0293106f8e66136ee5bddd3efcde1db3fdc7a52. These generated observations are not stored as Git data and are not required as future inputs.

The subsequent [run47834789779](https://github.com/Rogerhu12/math-research-public/actions/runs/47834789779), workflow source828abdc8a6d486325e502b4a3f76e5537f7116d7, uses the identical four source files and original literal word. Its J13 job146682709882 actually pulled/read71093411e547566de55fb45b39ad887d10e80688 with all three rule-file differences empty. Its command is

~~~sh
node r389_receiver_cold.js --j 13 --n 512 --nr 21 --steps 480 --amp 0.03,0.20,0.38,0.54,0.64,0.72,0.80,0.86 --worldQ 1024 --worldSteps 1600 --worldNr 27 --capSteps 500
~~~

Only seven complete stages returned. The eighth amplitude .86 triggered the actual positive-hoop/curvature guard at the first cap-to-waist evaluation, and the process ended with exit1. It is not a completed eight-stage chain.

| Amplitude | Fitted W | Whole waist mixed, finer evaluation | Material witness / sampled diameter | Cap Gram | Shoulder Gram | Sampled C D |
|---:|---:|---:|---:|---:|---:|---:|
| 0.03000000000 | 0.4383589234 | 1.378256748e-9 | 0.006886622783 | 9.066339738e-12 | 8.806253005e-9 | 6.683366664 |
| 0.2000000000 | 0.4384201214 | 1.066118705e-8 | 0.04595176697 | 9.349159723e-12 | 6.028024080e-8 | 7.114731047 |
| 0.3800000000 | 0.4385854850 | 0.00001417875179 | 0.08809186293 | 2.541615585e-9 | 1.349636671e-7 | 7.578201903 |
| 0.5400000000 | 0.4388230079 | 0.001517354464 | 0.1271064779 | 1.929042754e-7 | 0.000005299111068 | 8.684662033 |
| 0.6400000000 | 0.4390219517 | 0.02264594215 | 0.1526065173 | 5.701468480e-7 | 0.0001034647770 | 12.62260233 |
| 0.7200000000 | 0.4392430954 | 0.09564702634 | 0.1738794936 | 0.000003523203409 | 0.0007347684588 | 23.27171655 |
| 0.8000000000 | 0.4395904816 | 0.6021829467 | 0.1962577998 | 0.00001805547217 | 0.1058768665 | 576.0169905 |

At .80 the retained thirteen-mode Newton residual was below 3.2e-10, but the complete mixed function was .11943415297792433 on the solve grid and .6021829466524162 on the finer world evaluation. The finer total normalized hoop turn was .9894083829136799, the shoulder Gram was .105876866544032 and its actual curvature maximum was 204.910603197797. These whole-function and actual-coordinate tests reject that finite projected solve as an accurate closed isometric surface. The last actually returned design, useful only as a failed test input, has W=0.43959048164844017 and mixed coefficients
~~~json
[0.8,0.3473393266749618,0.1740640242918235,0.12908204224981915,0.08121493479323405,0.07308640687811263,0.05823536798639768,0.05919804816932153,0.04726381697324228,0.04049797545348583,0.03664139794264349,0.024840020831808602,0.010216406945033587]
~~~
The three-file partial artifact16067340487 has ZIP bytes4610 and SHA256 fba2b8b370f0d33faee42c6689d9d77863b9007f7cfa5be3013f45766f6ea89c. The J17 job was still running when the preceding section was written; its subsequently completed return is recorded below.

Every amplitude solve and every J comparison above refits W and the whole cap mixed data. They are design comparisons, not a fixed-entire-metric refinement sequence. They do show which error is hidden by retaining finitely many mixed rows. Pure material phase of an unmarked mirror body still has zero image-quotient displacement; a genuine moving window or a justified fixed grip on this same solved body is required as well.


## Actual J17 return and the fixed-metric continuation input

The same public run47834789779 has now completed J17 job146682710628. Its actual pull/read was7138d860c096bccedf54b57a971c4fd7a4cec9ad, with all three README differences empty. It ran

~~~sh
node r389_receiver_cold.js --j 17 --n 1024 --nr 25 --steps 640 --amp 0.03,0.20,0.38,0.54,0.64,0.72,0.80,0.86 --worldQ 1024 --worldSteps 1600 --worldNr 31 --capSteps 500
~~~

Exactly six stages returned. The initial evaluation for .80 triggered the positive-hoop/curvature guard and the process exited1 at14:20:35 UTC; .86 was not evaluated. The three-file partial artifact16068942411 has ZIP bytes4732 and SHA256 dfbbe26c1e275eadee6a08d4941f92bd2984c43f23810fa668edd21ff06d4009.

| Amplitude | W | Whole finer waist mixed | Material ratio | Cap Gram | Shoulder Gram | Sampled C D |
|---:|---:|---:|---:|---:|---:|---:|
| 0.030000000000 | 0.43835890621 | 9.2838006171e-11 | 0.0068866229722 | 9.1667811574e-12 | 1.7385926496e-10 | 6.6833665024 |
| 0.20000000000 | 0.43842010426 | 2.3335202767e-10 | 0.045951768338 | 9.2470741468e-12 | 1.4242940314e-9 | 7.1147308737 |
| 0.38000000000 | 0.43858546858 | 6.3258537316e-7 | 0.088091842318 | 1.2273811031e-10 | 4.6086557903e-9 | 7.5782011332 |
| 0.54000000000 | 0.43882287331 | 0.00063204883100 | 0.12711156316 | 1.9491716130e-8 | 7.7660426384e-7 | 8.7368459331 |
| 0.64000000000 | 0.43901574382 | 0.0061931627179 | 0.15264033471 | 3.3740861111e-7 | 0.000011211390520 | 12.746584078 |
| 0.72000000000 | 0.43921113291 | 0.059575519132 | 0.17394352639 | 0.0000013167996352 | 0.00033058819760 | 21.114468692 |

At .64 and .72, the retained Newton residual also failed to reach the requested stopping level: its final Euclidean norms were 1.9486239465617617e-6 and 1.4270095518837572e-5. These are not projected zeros. For .54, all seventeen retained rows have magnitude below2.45e-10, while the whole sampled mixed tail is .0006320488309979811. The actual sampled cap/shoulder principal curvatures are2.844428467535535/3.1045132062502785 and the three waist correction peaks are[9.978909254471091e-9,.000010968876881719668,.0000023055590679684745]. The cap second-jet correction is .000023787446447431915. Its sampled shoulder Gram 7.766042638417384e-7 is below1ppm, but this single sampled corrected surface has only .12711156316426056D material witness and a nonzero seam-correction defect. It is not the topic solution.

For the next, different numerical question, freeze the complete radial word with W=0.43882287330679576. The independent source definitions and every other scalar in the original word remain unchanged. Take this actual .54 cap mixed vector as an initial extrinsic iterate:

~~~json
[0.54,0.16706569700221652,0.05997188227419034,0.03395051363540549,0.02191823075519221,0.013314110534301201,0.008181310895897007,0.004900836979687151,0.0032235497863540206,0.002163883956785193,0.001463601175316223,0.0009409100054854511,0.0005220393290653009,0.00026130911845602373,0.00013409028738636184,0.00006462564646995348,0.000022884920644528464]
~~~

With this entire metric fixed, all cap mixed coefficients, including the first one, may be unknown coordinates of the immersion. Their change in a full boundary solve changes the immersion rather than the metric. Testing that solve at increasing angular and radial orders can therefore address a genuine fixed-g closure question. It does not remove the separate macro material and positive image-displacement tasks. The J5/J9/J13/J17 amplitude designs above, where W was itself refitted, remain design comparisons only.
