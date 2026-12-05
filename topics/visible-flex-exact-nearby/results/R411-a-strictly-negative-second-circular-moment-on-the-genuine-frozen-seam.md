# R411. A strictly negative second circular curvature moment at the genuine frozen R407 seam

**Proved.** Use the fixed [R395 positive metric](R395-spherical-pole-positive-cap-with-complete-finite-budget.md) and the [R407 negative waist](R407-complete-frozen-negative-mixed-curvature-attained-by-a-genuine-positive-cap.md), with its seven-angle reparametrization and $c=2/3-.0000993993685275221$. Write $Q_*$ for the genuine negative primitive and $C_*$ for its continuous circular normal curvature in the positive physical orientation. The R399 positive cap with that entire primitive has classical circular curvature $C[Q_*]\in C^{2/3}$ by [R413](R413-classical-root-curvature-and-strong-continuity-of-the-complete-mixed-chart.md). With $\langle h\rangle=\pi^{-1}\int_0^\pi h(\theta)\,d\theta$,
$$
 -.003517 < \left\langle (C[Q_*]-C_*)\cos(2\theta)\right\rangle < -.001264 .
$$
Consequently $\|C[Q_*]-C_*\|_\infty>.00198$, by $\langle|\cos(2\theta)|\rangle=2/\pi$. Both curvatures are continuous, so they differ on an open arc. This rules out the frozen seam and gives a negative endpoint for a continuation in the positive metric.

## A comparison for the 256-term primitive

Put $Q_{256}=a_*^2\sum_{j=1}^{256} b_{2j}\cos(2j\theta)/(2j)$, where the signed $b_{2j}$ are the first 256 entries of the [dyadic mixed input](../notes/2026-12-05-a95a6ced-exact-384-mixed-cap-input.json) divided by $2^{52}$. R407's physical-weight comparison gives $\|Q_*'\|_\infty<.235228$, $\operatorname{osc}Q_*<.216149$, and $-1.125944<Q_*''<1.035196$ almost everywhere. The 256-term report from the [complete angular endpoint comparison](../notes/2026-12-05-a95a6ced-physical-rim-dyadic-trials.py) bounds the first and second derivatives of $Q_*-Q_{256}$ by $.000031698$ and $.030098$. The [conservative Codazzi estimate](../notes/2026-12-05-a95a6ced-negative-rim-codazzi-primitive.md) gives $\Delta=\operatorname{osc}(Q_*-Q_{256})<7.722884\,10^{-8}$. Thus both primitives satisfy the second box of [R399](R399-finite-amplitude-full-physical-mixed-curvature-chart-on-the-R395-disks.md). In particular $-1.156042<Q_{256}''<1.065294$, $\|Q_{256}'\|_\infty<.235260$, and $\operatorname{osc}Q_{256}<.216150$.

Use the [two fixed trial functions and signed interval equations](../notes/2026-12-05-a95a6ced-root-moment/proof.md). On the inner annulus the signed residual inequalities are strict and the lower radial derivative is positive. The checker covers all 2,394 affine weight segments, splitting at every Hermite knot; the reflection quadrant covers the entire material circle. At the polar end the two comparisons cross the explicit smooth spherical solution on their respective comparison circles, with upper gap greater than $4.2258\,10^{-6}$ and lower gap less than $-3.9946\,10^{-6}$. The minimum of the two upper branches and maximum of the lower branches extend the comparisons to the pole, as in [R403](R403-a-certified-full-circular-curvature-row-on-a-finite-amplitude-strict-positive-cut.md).

On the root collar take $P_s=P+s(.002-.012y)$, $s=\pm1$. Both Hamilton--Jacobi boundary comparisons start with the exact coefficients of $Q_{256}$ and zero Fourier tail. On 132 closed cells the first-exit bounds of [R405](R405-a-full-boundary-primitive-neighborhood-with-a-weak-curvature-band-at-the-true-root.md) apply to both angular jets. The signed residuals stay above $.00784079$, and at $y=.08$ the second jet errors stay below $.004026$. The two crossings against the inner trial, measured between $y=.02$ and $.08$, have surplus greater than $.00004350588$ and $.00004338580$. The comparisons based at a positive cut $y=\epsilon$ with the same fixed polynomial $Q_{256}$ converge to these collar branches on their common interval by the characteristic equations. All crossings and first-exit inequalities are strict. Applying the comparison on the strict cut and then the weak-* trace limit of R399, exactly as in R405, gives
$$
       P(0,\theta)-.002 \le a_* C[Q_{256}](\theta)
                 \le P(0,\theta)+.002\quad\text{almost everywhere}.
$$

The two trial bounds are continuous in $\theta$, and R413 makes $C[Q_{256}]$ continuous. The displayed inequalities therefore hold at every angle.

## Transfer to the common physical seam

The exact dyadic cosine-two coefficient of the trial $P(0,\cdot)$ is `-0x1.d3ba6a4bbdf2ep-4`. The normalized moment of $P(0,\cdot)/a_*$ is this coefficient divided by $2a_*$, within $(-.049657,-.049656)$. Because $\langle|\cos(2\theta)|\rangle=2/\pi$, the width contribution in the moment is at most $2(.002)/(\pi a_*)$. By [R414](R414-interior-energy-transfer-of-the-full-weak-circular-response.md), the change from $C[Q_{256}]$ to the actual $C[Q_*]$ costs at most $232\Delta<.000017918$ on this fixed metric. The earlier R408 constant $6097$ already gave a strictly negative upper bound. The independent [negative physical projection](../notes/2026-12-05-a95a6ced-negative-rim-circular-moments.md) gives
$$
 -.04726647973124\le\langle C_*\cos(2\theta)\rangle\le-.04726533032148 .
$$
The [outward scalar calculation](R411-frozen-root-moment-scalars.cjs), using the exact R395 radius and $\pi>3.14159$, puts the difference between $-.003516512$ and $-.001264833$. This proves the stated moment inequality.

## Reproduction

The trial sources and exact input were on main at `92279321dd644a88bb3a797e076cef13a1feaa8c` before the independent [continuous comparison](https://github.com/Rogerhu12/math-research-public/actions/runs/47472845106) at `0f8ab9ed711cb9b210b146105dbd5368ffe0517d`. The generator produces the same bytes as the independent native generation; the SHA256 values are `d585f000581b03751713e801d7dda2c1633673fbb71db961d652f94de6ae41cd` for the root array and `d7c448a44e45186a8ecc1b99a09d57225d86ed51c00543cd6fde8e2650c89cf7` for the annulus. The individual job and native receipts below use these bytes. The generating job was 145525273449. The polar and root job 145527001688 produced stdout SHA256 `b6444ef46ed044a6bc2d5fa145d93209af0faae79c9b18b54175fc4b9771fb98` and `729bcf7ad17654cc839254386340af6fffe1d6d3b8bc1a90ba1e8e95256e32af`, respectively. The scalar stdout SHA256 was `7fa86eef95a3b91bc63deb15684a09b27fe43905d1add5f59f43ebf80902245e`. The rows below give the continuous outward margins, rounded downward, on the twelve residue classes. Every row used the same annular source and exactly the same input hash.

| Class modulo 12 | Closed cells | Extra splits | Lower margin | Execution | stdout SHA256 |
|---:|---:|---:|---:|---|---|
| 0 | 200 | 0 | 0.0000017001322 | Actions job 145527001674 | `6e584dd3a70c643a0c60b595fb018c4823008eeef94017d6a041d7d1172311a8` |
| 1 | 200 | 0 | 0.0000016994442 | Actions job 145527001707 | `6ee28d78705fe2901189d45c9b9605bd895ec2464810286dd091dba916b55368` |
| 2 | 200 | 0 | 1.548743e-7 | Actions job 145527001743 | `f79184178269c340096f8bde4874a236fc5b0801c3073b04568ea8993ae25ac6` |
| 3 | 200 | 0 | 5.893829e-7 | Actions job 145527001726 | `0bd8fce089a2e2a5455e7808284eeead50226ae81a9e452cacd601549019d7df` |
| 4 | 200 | 0 | 5.029358e-7 | Actions job 145527001675 | `e9c9b5dc103a1bd549a731375e2e71dcde3acbead54877242416e1c640e2f0c8` |
| 5 | 201 | 1 | 0.0000016966663 | Actions job 145527001651 | `d570dac9b481c52a1cf0a6b029f92c7fa4deac898ec367ba77f3ac67fa80f874` |
| 6 | 199 | 0 | 9.271458e-7 | Actions job 145527001661 | `7f435490692e0f692dcf237a8c40c38d8658cda55c7dbd4d0caa58b88f9019eb` |
| 7 | 199 | 0 | 0.0000017035168 | Actions job 145527001697 | `34fc0990d6d625cb97d6958c0918572767b7ff933b5b739312b57beb625d36fa` |
| 8 | 199 | 0 | 0.0000017028418 | native Node | `16cc53aafca30357ba5c3a34f9b7a8f9b08ae7263a5840e8e44593d60f558620` |
| 9 | 199 | 0 | 0.0000017021728 | native Node | `00505cce041550d9cb11e5278c8dcfe5ded0158c7c981bf75b907b1044c015a9` |
| 10 | 199 | 0 | 0.0000017014936 | native Node | `0ab64f161d112a5c2b9b4f519320c3f8c4e442df4e70a0c08021aad2e9c84b32` |
| 11 | 199 | 0 | 0.0000017008098 | native Node | `4229ad93b6f46e1e12433ba6042cb92f89c798970b4bfc5945dadc2ff7e041a5` |

Source and input SHA256 values at the specified revisions are as follows.

```text
ed2cd489b9f6a5269c6cb1b9e7eeab963cbda3243d1e6808ace9b936eb4f92b6  physical-mixed-potential.mjs
6334d08dc30d9c845040e162dadf0673ff20b07086d4d684929122c5e2a62d84  R395-positive-cap-budget.mjs
cd29ea19f53692793f579ce818d22e736e178e759b40ec599d1f8fe2d59388b2  R399-physical-mixed-disk-check.mjs
86b25e04dfc4ce0017eb329df982b905048215da91728ac9b6ff08c85c4e5914  positive-cap/validate.cjs
08c787f9be9250848e0e8878661964a0958759f44903652f7d11f6df3d1fe556  exact-384-mixed-cap-input.json
a2563b1539504d88bc71d49fa9be9fcd3e49c47fa0d7e9492c9708e25a6aa8c3  gauss-design.mjs
e0930d1af1170b36e4095250cba660cc457b8f90a50b304619e503a5df62966a  physical-jets.mjs
e6c0131dcbd9baee2e042b58b735ecae80f224d2775deebaf2bf7fbdbfe47a11  radial-weight.mjs
eb55c08292b5ffbad01b2398dbf50211e0a9e14c68b6d1a81a940ece2b3faa68  select.mjs
e88dca672796962163508ec551bd54b5cac0520170ff9dcec5786f0c04ac362d  annulus-validate.cjs
dbc29572236bebc08ac5ee97394f9f367fbc151b37b1f6c99a479ff6d842b55b  root-validate.cjs
103910433d71e35cd57a197d0c53438079aa5b5266ec2988a65a6d944cbefda8  R411-frozen-root-moment-scalars.cjs
```
