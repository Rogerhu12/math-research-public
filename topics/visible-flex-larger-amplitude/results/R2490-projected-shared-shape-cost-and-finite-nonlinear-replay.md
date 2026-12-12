# R2490. A lower shared quadratic cost and higher actual metric errors at two step sizes

For R2386 section 1 at the finest level, keep the moving grid $(252,189,79)$ at .831. At the initial position take a new $(28,20,12)$ grid with grading .83. For every radial control fit its nearest sampled normal times $\cos(2jq)$ for $0\le j\le4$ to its three angular spans, apply the admissible control map and project off the waist constraint. All six jobs report **264** nonzero columns. They form $T$.

At the same 18 clocks compute the full reduced cost
$$
 c_t(v)=\min_{b^Ty=0}\big\{\|r_t+J_ty-J_0Tv\|_2^2+y^TD_ty\big\}.
$$
The Jacobians use the initial whitening, $y$ is an independent moving field, and $D_t$ is the R2518 diagonal penalty. Retain the quadratic in $v$ including the moving penalty. Factor once per time. In nine iterations solve for the weighted mean plus the positive shared diagonal in the program. Update weights by blending .61 old and .39 times the normalized costs raised to 1.35. Use the tested vector with the lowest maximum cost plus shared penalty. The largest of the square roots of the reduced costs per sample decreases from .128612 to .070324 ppb (rounded up). The latter maximum is at .916.

**Physical replay.** Change the initial surface by $\alpha Tv$ and recompute its actual metric. Add the same displacement times the zero cardinal function on R2386's fine time list to the R2482 A predictor before its last fit. Use a separate complete ten-step fit for every time and amplitude. Train with five radial probes at .5 and check independently with seven at .247, using $3L+5$ and $4L+9$ interior angular probes and axes. Here are measured relative spectral peaks in ppb for a selection of the 26 positive clocks. The two columns use different initial metrics.

Time|Full step|.45 step
---:|---:|---:
.015225383132953851|.053920|.027347
.31640625|.538744|.118941
.51953125|.948843|.217222
.703125|1.492554|.356942
.776|1.585498|.204418
.8535533905932737|2.246903|.632538
.856|2.262644|.635749
.916|2.377768|.346446
.934|2.583089|.427126
.995|3.192517|.627718
1|3.328040|.707508

The endpoint is the worst measured peak in both columns, with respective measured principal-curvature norms 3.097558 and 3.042392. Both steps regress against R2386. The decrease in the projected quadratic objective fails to predict the actual nonlinear replay. This tests a specific solve, without excluding other shared displacements.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/89ea05ce84bcad1e9b00c9c363a161e7cacd3617/.github/workflows/larger-6b811939-free-coupled-shoulder.yml) · [Public run 48939041747](https://github.com/Rogerhu12/math-research-public/actions/runs/48939041747). The following rows give response (p) or replay (r) part, artifact, ZIP SHA-256 and inner NPZ SHA-256.

~~~text
p0 16603021834 5379faea1a8123bdd31a8134934a6c86b02c25fabc918c79416489ca7fe1356f 6eab6c1995ac0ef629976a11d25c75aaffad4c5816a085993229f184f13e82fc
r0 16604049959 a8f0d37d09f5196c64f6a1dc809ae80ab4c60e6e41b6684d055d441224ba13db f0480a4144e2ac25937e48972685ebe652f00ad8a9c43470b1c495ed4f4ba84f
p1 16602826177 54669d6d273fa15423faccd72a5cf1f89b010c5b2aafa609caaffbb3dd0d2f1c b7227cf1a9003bcb3a5c85bc96417b4f964d12f3e52272a6ee0e745c960c9025
r1 16605435361 589cbdf20ed471d6dd9a7deb75deea7914c3e9e3dabdfcf1058e61f4062c3ef7 a487999cccc7669b60402384f5dce50f59fce977ae577a073d7bf299044e0a01
p2 16602314583 7c5a5da5ab71c41ae5f074a04a39adc18f348fa5f9f81cafbf4264ed2ebfd238 9a0bec373df34b7c84e9c9ad62e5f1cfe7d1d0300105d6dd63e711c1c6c0a220
r2 16603479291 a6b006495497c7001d794ea5eca847205e7b02b7720f57aeac7af00e325fa150 51d602de4cc8a15bfe528877d7cd551d3d5304e0b51e11a69adbed8acb5b8c10
p3 16602767191 79fca3027621312153f00c50073fed130f578338fad1c7489396eb8c2ac31af0 c689692f82912521138111d4c204620c27f634e9606adb14e422c0c59ddd7cf1
r3 16605531646 3885517e3222ed6b918de446a2035a49b916c33f2335be7e98d4e065154cbf9e d6faf1d7ca735b3ffdcec0eb8651cbfa63590c5e6363fd051bb2934b41bbdd86
p4 16602517568 8632b179d5cb65f1516feae3a56184db9a3a0958b4685946e3d400d8aada9541 a13df81d4e86f1f62681e8de827b0442ed68227560ba81658afc458c6b2912c5
p5 16602906767 4f81a27be3092a2ce4a4180af2c3da26624194721d8ca5366fe19542e2bdc7ab 83dc065f40828aa29fb10cbc5416a66f2bd877f36a460f3e79f3407509bee6ad
~~~
