# Actual negative-cap bridge runs and joint two-end continuation

Session Astra-larger-bbc97128-20261204. The first complete runs used source `6bda2ef9e816917a9b0bb143206e9fbb9f4c6c20`. All three completed as computations; all three failed the mathematical completion conditions.

## Read actual results

[Actions47192585365](https://github.com/Rogerhu12/math-research-public/actions/runs/47192585365) produced a manifest and five material PLY files for each arm. Each PLY is about423KB, and all data remain in Actions artifacts.

|Arm and job|Final actual spectral Gram error|Side curvature peak|Finite full-E3 material lower bound|Sample diameter|Sample reach upper|
|---|---:|---:|---:|---:|---:|
|free /144561827021|.339354485266|19.09723947|.223552661207|2.267641424|.000309384024|
|bent /144561826407|3.41240921078|316388.6270|.234001505925|2.475982632|.000416640139|
|matched /144561827013|1.33761440904|8282.234881|.439019472584|2.232042633|.002107182696|

The free input's sigma0 baseline has measured error1.06764198565e-7, not numerical zero. At sigma.04 its independent error is.00356039332625; this actual whole-surface checkpoint is reused. The subsequent .10/.22/.40/.65/1 stages gave .0147191/.0512606/.0908714/.2517696/.3393545. These are input-changing design stages. They do not prove a residual floor for an arbitrary surface.

The bent and matched arms were already poor at their initial sigma0: respective curvature peaks1310.001 and4158.640; matched Gram1.067495. The matched initial disk had a material end phase of pi/2 while its initial physical rotation was the identity, introducing an unnecessary quarter-turn angular shear even for the flat seed. The corrected pose is the rotation by +beta about N0, cancelling the material rotation of that flat disk. Initial bending controls are zero. The bent arm also activated the full chord goal at sigma0; with the bend ramp, the chord goal is now ramped simultaneously.

## Immutable actual inputs

|Arm|Artifact|ZIP bytes|ZIP SHA256|
|---|---:|---:|---|
|free|15766784632|789852|078ef596a05af95ce394cede41518d31f1e91e0e39c4909995607978e595e512|
|bent|15768329042|786798|9764d987080f9e6244dd5395932775aab34b75a4e775d0b7b627293d56dc28f1|
|matched|15768593147|794305|02d2af1fb6332704d0400ffe4bebd06251a3c4ba2e3224db9d1f9ff7a6bc2328|

The three `solve/audit.jsonl` SHA256 values are respectively
`4e0ed4482f5f0751a3d8c75f7d4edf1964d84131c713bcdd2c84442abfa55da8`,
`3a1df368084a3cce95796255b62f0546e69945b7211165f01f9daece79b9e11d`,
and `1318c23a5c68f3f60238e4647d63b3b201115f16b6ede327304f0157379f88c6`.

The reused free `solve/state_0.04000.npz` is3111B with SHA256
`a3a429a7854727fcb9529a9b507ff951427b5c42632d6c38ed312ea8e90655c6`.
The new runner checks both its original ZIP and file bytes before reading it. The old and new first stage have the same sigma=.04, beta=0 and bending=0. J remains7, so the radial spline space is retained exactly; K4 toK5 adds modes. J7 toJ8 would not be a nested refinement and is not used.

## Joint material objective and free endpoint

The next calculation retains the real front and real developable end disks, but does not demand that the front alone pay the whole material quotient. It adds98 actual material points from both ends. For each determinant parity, nonnegative weights summing to one give a weighted Procrustes RMS lower bound on the material minimax. Different parities may use different weight vectors. Taking the maximum of several such valid lower bounds within one parity, followed by the minimum of the two parities, remains valid.

At every nonlinear iteration the coordinates and their best E3 fit are recomputed from the current true endpoint. Only the weight vectors are held during one stage. End-of-stage reporting reoptimizes feasible weights independently and uses the actual result, not the requested lower bound. SVD and quadrature results are floating computations, not interval certificates.

The new soft and moderate input paths use maximum sigma.10 and.30, respectively. End-disk radius/bend predictors are(.76,.65) and(.80,1.10), with relative offset/tilt predictors(.28,.42) and(.26,.38). Those are predictors only: all15 endpoint pose/radius/bend variables remain free. The artificial meridional gauge penalty and pole-location penalty are both zero. Material goals.435 and.475 are soft and will be checked against the actual full-image diameter. Geometry goals use peak curvature4.55 and sampled direction widths2.15/2.24, also soft.

Each arm reuses the actual.04 checkpoint, employs K5/J7 with29×36 training stations and35 iterations per stage, then independently evaluates the resulting world-coordinate surface and its five material phases. A short sigma0/.02 matched calculation checks the repaired initialization; it does not repeat the failed large-sigma sequence.

Changing sigma changes the actual cap metric. The shape and selected radial metric are also changing during these design solves. No fixed-g precision claim is made. The real outstanding task remains a complete closed family with the required macro material displacement and reach, followed by fixed-input whole-domain convergence and certification.
