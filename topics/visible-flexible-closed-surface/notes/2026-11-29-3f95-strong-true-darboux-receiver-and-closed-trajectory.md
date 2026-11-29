# Original R350 input with the actual nonlinear five-control receiver

The [successful public job](https://github.com/Rogerhu12/math-research-public/actions/runs/46285154188/job/141415995069) froze `082359281d3b65a070567cb34be7fe452c28e23a` for the repaired producer. It regenerated the original R350 quartic `924dccf1e8fd76c5eabaa426d679238937d6532fc4c012adfa6aea2b8a4c220d`, coast `03ac2d5f50933a758c7fbfc271c4ba270e0b6430a23011f8f06cc4f745c3b399`, cut `2f1ee3737c666bc1e1987d005b98043a9142bbb27aee2da3df46abf3cb0a948a` and baseline physical rim `20c6abdcf8fdd2f01c68d24394bdfe4af2e03e75438372a0c096fabda6590f87`. Both complete sleeve consumers succeeded. The prior spatial seed was `90b0881c68edaef37f174e71dbfb178bd86bc6595e3318534729863781c1763e`. All four rows below used the original target `38b7991578b8027019ae545e57441936c6a437fa9a7b5a6f9190256df6b0ebac`.

## Four nonlinear closed BVP levels

The observed peak is the greater of the bridge and complete receiver maxima on a common material grid. The bridge used 363 radial levels and 355 angles. Each complete physical disk used 65 material radii and 193 half-sector angles. Actual nonlinear Dirichlet caps were recomputed before each acceptance.

| Bridge bands/modes, Dirichlet controls | Accepted | Whole observed Gram | Bridge $\max\lvert\kappa\rvert$ | Disk observed Gram | Position state |
|---|---:|---:|---:|---:|---|
| 7/7, 2 | 12 | .003563877019 | 8.93873 | $1.662\cdot10^{-9}$ | `7e20a5e2c5a3befd0b75f0319bb3a174374406a2958c82117ddad869379e1ed4` |
| 10/9, 3 | 15 | .002965134771 | 8.72867 | $2.938\cdot10^{-10}$ | `d4564efd2261fd00a2e71a0aa4aceb42d9d515a87ffef8ef4090a3a8621898cf` |
| 13/12, 4 | 18 | .002664953844 | 8.65924 | $2.497\cdot10^{-11}$ | `ecee4f2124193b704586d7e68cbf187cb9f6937bc044e9deade68b45fefdd6b4` |
| 17/16, 5 | 18 | .002628887067 | 8.61945 | $2.136\cdot10^{-11}$ | `f65bf8e24306c7b397236d7e80c4181ae5ad646afc568ba79245ea6cc5960c54` |

The first row exceeds the curvature budget on the common observer. The last raw bridge had sampled $W\cdot N>.74789$, area $>.26735$, norm $<1.41134$ and mixed distance $<3.48296$. The independent polynomial joint solver on this same target gave four common peaks $.003463725589,.002736801192,.002575397950,.002528349881$; its last state was `8e24cd31f39df112ca5a95d1b5a9d83293275d3d7cc65452f98406e84226d33a`. The continuous receiver in the next section belongs to the last **nonlinear** row.

## The terminal complete disk and exact six-jet repair

The actual five Dirichlet amplitudes in increasing threefold frequency were
$[.0015120311170154978,.0013294583829221523,-.00001583517634250918,-.00002480374428910134,-.000001328746314586694]$.
The rigid pole shift was $-.0006784199606016465$. The accepted dense physical cap hash was `6fda4129e466184a837a6567dd1be987e21bcdac0de51b19be485e48f3a59305`, the literal lifted increment `72f0ae5b2741726d80b55383e32afe341859eb5506f1d1c06eb9179a8f1b1f2f`, and the entire finite disk
`8fc45ac32dc4e5dd904a35647cb1ef1e9e7628276034294d359bc290f485d1ef`.
The complete R355 actual-position consumer `723f18c562c91e1dae13ceff11062ce4a44280fb6b65493c39639ae26f0045ab` independently gave whole Gram $<5.868\cdot10^{-12}$, $|\kappa|<1.582$, $W\cdot N>1.01757$, norm $<1.86010$, mixed distance $<3.51246$, positive azimuth numerator $>1.10259$, reference-sphere distance $<.03954$ and positive inner boundary convexity $>.10829$. Its independently certified two-sided reach, including its outer rim, is at least $.59$.

The receiver's true outward arclength jets were obtained from its exact finite radial quintic, with $1/a\in[.9334788190079812,.9334788190079815]$ and $\lambda'\in[-.9177711315219268,-.9177711315219266]$ by directed scalar Taylor integration. Comparing every signed angular coefficient of the parent and dense increment to this recipient gives the following uniform bounds for the actual whole-bridge quintic adjustment:

| derivative | $P$ | $P_u$ | $P_{uu}$ | $P_s$ | $P_{su}$ | $P_{ss}$ |
|---|---:|---:|---:|---:|---:|---:|
| upper bound | $5.974\cdot10^{-13}$ | $2.633\cdot10^{-11}$ | $7.303\cdot10^{-9}$ | $1.299\cdot10^{-11}$ | $5.724\cdot10^{-10}$ | $2.379\cdot10^{-10}$ |

The mathematical lift has all three inlet jets zero and equals the exact disk-minus-old-bridge two-jet at the other end. The final coincident two-jet includes angular and mixed derivatives. Its own complete disk passed. The bridge still has only sampled geometry and exceeds the common metric target by more than three orders of magnitude.

~~~sh
python scripts/3f95_strong_smyth_candidate_production.py "$WORK" --darboux
~~~

This command runs on its current physical input, prints all source hashes and independently consumes both actual sleeves and the terminal disk. A different regenerated field receives its own identities. Regenerable arrays stay in the runner working directory.
