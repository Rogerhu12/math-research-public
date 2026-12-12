# R2794. Strict joint refinement through the entire late peak on three embedded paths

For three full motions on one B input, the true whole-sphere maxima in ppb restricted to the **entire** interval $[5/8,2/3]$ satisfy
$$
 E_1>566.448>520>E_2>321.785>8.90>E_3>.78190.
$$
Use the dyadic conventions and three space-time grids of R2738. Take R2586, R2714 and the R2774 extension respectively. R2782 supplies the first two columns and R2758 the lower end of the third.

**Charts priced separately.** On both third-mesh intervals 36 and 37 use R2758 verbatim up to the final price. Both have $d_9=12$ by R2618. On the common $41$ time nodes per interval use $72,480$ subdivisions as there. Across all $1234+812$ cells on either interval, the mass, frame and transformed correction bounds remain $.013,4.8,.00176$. On the shoulder $\|H\|<1.314$ ppb with extended defect below $.0423$. On the disk use $.657$ ppb and $.078$. Thus the simultaneous price is
$$
 1.415\left(\max\left\{\frac{1.62(1.314+.5)}{.9577},\frac{1.266(1.62)(.657+.5)}{.922}\right\}+.013\right)+.013+4.51<8.90.
$$
On interval 37 alone the degree-eight peak exceeds $.30860185$ ppb and the quartic exceeds $29.02456$ ppb. Use R2758 with the two lines below, perturbing the quartic shoulder coordinate up by $2^{-40}$ and the octic down by that amount. The point calculation costs below $10^{-10}$ ppb.

**Full-time geometry of the middle refinement.** Sets 1 and 2 of R2694 contain the endpoint corrections. For all $38\cdot7$ interior vectors, apply the six R2774 control bounds. In that order the upper limits in millionths are $(16,70,406,.864,4.38,1.24)$. Four times these entries fit the R2694 row 4 budget including $\sqrt{32}$. Thus the middle motion and its continuous time-dependent convex mixtures with the first and last paths obey the R2774 embedding, displacement and focal reduction on $[0,1]$. No reach assertion beyond that reduction is needed for the error comparison.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/d9e3db0aef8cb8dc00675b0c592e08ff38f75fb6/.github/workflows/larger-6b811939-the-full-physical-time-and-sphere-on-the-third-b-grid-at-both-peaks.yml) · [Public run 48971834449](https://github.com/Rogerhu12/math-research-public/actions/runs/48971834449) parts 2–3 supplement R2758. [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/014bce08e52de59add6266163490515dda3caa5b/.github/workflows/larger-6b811939-verify-the-residual-at-the-new-common-clock-on-both-of-its-closed-neighboring-pieces.yml) · [Public run 48974316131](https://github.com/Rogerhu12/math-research-public/actions/runs/48974316131) part 0 gives the following witnesses. [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/60e7d016a0cf9c45e884b0e8255ad52f6c6a7ed7/.github/workflows/larger-6b811939-inner-geometry-on-the-second-and-third-b-time-grids.yml) · [Public run 48972098514](https://github.com/Rogerhu12/math-research-public/actions/runs/48972098514) parts 2–6 verify the second-mesh interior estimates. All inputs are hash checked. SHA-256 values of coupled-report.json follow in that order.

```
[37, 4, 0.6524677083333333, 0, 0.0006012085423534918, 1.0211143476743445, 29.024563189479185]
[37, 8, 0.6458333333333334, 0, 1.9660873090711375, 0.3163288989951095, 0.30860185342389174]
a6f4293411532808a12a5822c225d1be45f6a975a9762c465da00461762ad085
e26840f7e2c5797e076c135a3b9aaa56f8602fcc5c8ffe8c71f50ef4102b0819
99392175e75fc00939119893eccee0cf07904d2137ca7091e8e81490dd20ef45
e2e76a7a339881af7ba956f0618ae32ae294acd6d9a009e2b8e3ea45a4dbea52
cdfd32842c010a39f65273f65aa81744dd16c5fe84949ed6c23b5af9e5f5e48d
1c6cb9e81a9c44a716bfff95222ea9af7781d5c68330187901874123856d1875
38e4fcfbc673adeea98677240433062d127ee48727e62df2b8a5f577eac1e695
3101b05c2823d23052f2e5929d2279123f2ece2791a31a895ac2df3ae042cad9
```
