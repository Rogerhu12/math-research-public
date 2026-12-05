# Two smooth diameter polytopes fix the displaced polar donors, and short rigid-ended chains force an interior shape change

**Status.** The ambient diameter bounds and the stored-point chain exclusions are proved. Five preimage updates produced two new spatial fields with lower measured curvature. Their independent curvature and ordered ball tests fail the full thickness requirement.

## Diameter and forced movement

The $0.82$ body has pole offset $+0.49$, yaw $0.68$, vertical move $-0.034$. The $0.66$ body uses $-0.29$, $0.78$, $+0.014$. For each body 2,234 rational supporting planes were constructed from the two directed hard-cap enclosures and the full hard-waist bound. The support-net cover exceeded 0.99783986. The corresponding whole diameters are strictly below **3.053953** and **3.051262**. The true donors have strict open identity collars. Each positive-strength proximal map sends every preimage to the same diameter polytope. On the measured original fields, strengths 0.12 and 0.64 were exactly inactive at all four sample arrays of both bodies. The continuous containment guarantee still applies to subsequent signed preimage changes. See the [ambient barrier and normal-curvature formulas](../results/R938-a-convex-barrier-fixes-both-hard-collars-and-controls-the-diameter-of-an-entire-spatial-immersion.md).

Five directed short chains for each parent use true hard endpoint enclosures and the recorded dyadic interior positions. For the first parent one chain is shorter than 1.339931, while the one-ppm lower meridian requirement exceeds 1.6072325. Every interior chain point can move independently by 0.01772 and the conflict persists. For the second parent the corresponding upper and lower bounds are 0.918399 and 1.3902190. The admissible independent movement exceeds 0.03228. These statements assume the two hard endpoints stay fixed and the desired whole normal tube is present. Any nonexpansive ambient map fixing the endpoints can only shorten the chain chords. Thus the same obstructions hold for maps of every indicated preimage neighborhood. They apply to the archived marks, with a positive-position tolerance available for a continuous reconstruction; no unchecked rounding assertion about the old Cartesian model is needed.

## Whole physical returns

| Nonround parameter / pole offset | Layout | Initial maximum curvature | Final maximum curvature | Relative metric error | Sampled diameter | Penetration at sampled diameter/10 (two signs) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 0.82 / 0.49 | work | 12.975535 | 7.516393 | 0.892090 | 2.912515 | 0.049446 / 0.017790 |
| 0.82 / 0.49 | independent | 17.957997 | 11.461308 | 0.902996 | 2.912862 | 0.049534 / 0.018681 |
| 0.66 / -0.29 | work | 15.974535 | 11.672730 | 0.854599 | 2.915129 | 0.099737 / 0.017905 |
| 0.66 / -0.29 | independent | 16.217405 | 12.603497 | 0.856128 | 2.916094 | 0.098750 / 0.017207 |

The first body accepted amplitudes 0.43, 0.43, 0.15. The second accepted 0.15, 0.15, and rejected the third proposed direction, with three full candidate amplitudes checked at each stage. The actual constrained diameter is a global statement about positions. The two hard six-jet comparisons gave all zeros on every complete layout. The independent curved end probes reached 4.090882 / 6.377767 and 4.772610 / 10.369037 respectively. The sampled short-chain costs after these shape changes were 1.345459 and 0.934266 on the independent grids. Those final costs are distinct from the preceding directed exclusion for the parent preimages.

## Record

- [Run 47472990039, job 145525753558](https://github.com/Rogerhu12/math-research-public/actions/runs/47472990039/job/145525753558), trigger `29a334ac3e1f38c6b687785de826ee6daf767fc0`; science 51.534181276 seconds and wrapper 52.733892247 seconds.
- Configuration SHA-256 `6d2e5d27dde7d3f435315a72c85bdd5eb1561375d4baf65ae91d344205146b05`; summary 54350 bytes, SHA-256 `993b376b7c0982211b75cda4f9602e09f00eefd63a99d5138a53947ebe0ee965`.
- Artifact 15913233421, 10345216 bytes, ZIP SHA-256 `8622c7723a1c4a62f43e951e225183fcc7180e107b26e90917569381584c49d1`. It stores the preimages, actual images, all six position components and selected control coefficients.

| Field | Bytes | SHA-256 |
| --- | ---: | --- |
| proximal-crown-0-3-0.npz | 1041292 | `861d746880d989773e4b4c6dde4d3ec9bcfbcc392a4bd6fe094d26e0ebfe2450` |
| proximal-collar-0-3-0.npz | 1041856 | `3934aa9239c786cfa52a80fd3fb96d4c899d4631aa60fa8433a4557416e00afe` |
| proximal-crown-0-3-1.npz | 2004651 | `22684b78ba4989c863a9733913cab3d7d7f26d31d3f89c6a9cb9d1cc0f5836fd` |
| proximal-collar-0-3-1.npz | 1062456 | `fbda55fb279e33c58c73249fdd0905245fad1ea6573854193a9ccdc6c92fb2b6` |
| proximal-crown-1-1-0.npz | 1042734 | `3d3f95f7d71695e5b02085ff5d40cae406d01c2fac95dcec1ee97b7c134c0b11` |
| proximal-collar-1-1-0.npz | 1042878 | `7da591cf7330867d29abc553c88add925e11fa9c15abc5a19fc154df75790845` |
| proximal-crown-1-1-1.npz | 2006092 | `5b1d40895e947d6c739d4b18685f4b1c1c33046ec37c4823c005d33197e0fa8e` |
| proximal-collar-1-1-1.npz | 1063820 | `479a7f6074703a6375aa3d611f6459c75a61c08d7cd0bac54adabb294e8e0d38` |
