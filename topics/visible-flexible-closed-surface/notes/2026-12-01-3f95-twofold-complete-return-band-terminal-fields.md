# Three full-return-band trials on the R395 metric

The complete trials use the R395 marked metric, the twofold incoming shoulder, both full Cartesian return bands and lower-rim yaw π/2. Each row gives an independent sampled supremum over all six charts at the displayed angular, meridional and phase resolution. All trials exceeded both the metric tolerance and the curvature budget for the desired relative normal tube. The measurements are finite-grid observations.

| Trial | True updates per outer/inner band | Spans/modes | Independent meridian/angle/phases | Relative spectral error | Largest absolute principal curvature |
|---|---:|---:|---:|---:|---:|
| Separation shift −.20, projected frame | 7/7 | 52/13 | 67/143/8 | 0.155344189343 | 3.74008970701 |
| Separation shift −.30 | 10/10 | 54/14 | 69/149/7 | 0.234627162104 | 4.20905609305 |
| Lower amplitude .23, shift −.24 | 6/6 | 45/12 | 69/137/7 | 0.16308375916 | 3.98958077749 |
| Further Gauss response at −.30 | 8/0 | 64/16 | 73/157/7 | 0.234660553142 | 4.10766227161 |

The upper input is the literal twofold shoulder archive `bd67d5cd4f1a3239599a57b63613080b218ae4315dddd73364888774e162b189`, using the spherical latitude (3/10)sin(2ξ)+(3/400)sin(6ξ). The first two rows use the same amplitude at the other rim. The third uses the actual single-harmonic lower archive `e990f2c6f38b2aa854fe13ce4b01f572e89ace283bde3c6853d8d011f6c17043`. Position and its first two derivatives join across all six interfaces, with the largest independently measured joining difference below 2.67e−15. In the last row the outer file survived eight accepted updates before the process was killed. The recovered complete position explicitly pairs these coefficients with the unchanged inner band.

**Separation shift −.20, projected frame.** Immediate parent `7f004ffc7f01d1f4ef5d5cadb77d04590d8057abf86d52b1461c18ba050fc286`, complete terminal field `0e03d0d27396efd84ddf7271a7c46624638df739e3c30ca39458dd3edda9d101`. Outer and inner correction tensors are `b258d4dfcca8490e76f2db89cdc5e3abcbbf30fb82d53eb23ab360944c36f647` and `95767944b6cc74bf75b7c09bd3b0982f2c02f5521b47fbaeab85eb7203b47e53`.

**Separation shift −.30.** Immediate parent `d48f37ba9e6d84b04603c490c0ca3106ee1d520fe7eee72d7a3bdb4e4db43953`, complete terminal field `122f0af5c8941236e8d2f10a3d1990c65fd72826cc4363ab3150640a6dc553e7`. Outer and inner correction tensors are `b87d087ddaec0be708077ede5cd73b114e7fb73594a601bbb1931c8ae16469ae` and `93d007daae975e4302990a9df511884e22205af8c7164ff89b9140eeb3c74a95`.

**Lower amplitude .23, shift −.24.** Immediate parent `c13248995862b4cd5992fde97f28e6a025ab923cd8522a7e6482c63470071124`, complete terminal field `7e4f9003e13b1f086d38395fab45f43d471c0e7c2821451aeefb755ba66b18c4`. Outer and inner correction tensors are `7d8485f6657fd06b6935e1cb3de33d33c8490d2d5eff693961fac822a3a48cfc` and `9d877c137ee4b97fbf19293b25ddd0e3f254a940dd306fbcfaa729746b8cdb54`.

**Further Gauss response at −.30.** Immediate parent `122f0af5c8941236e8d2f10a3d1990c65fd72826cc4363ab3150640a6dc553e7`, complete terminal field `b6e9b9a01a4bb3b45713ac5b7aea88875b3204fcd5ffbfeca0e81ad7eb1b9699`. Outer and inner correction tensors are `49755b249f279f1873caea6fea975ba49464396dc54f3662e5fe220685d7259a` and `33ce669162ca08c5bdb1b098a29a92f8f253c23fce8b24c2b26418ff923d4be8`.

The first three production entries are `3f95_strong_waist_twofold_two_form_projection.py`, `3f95_strong_waist_twofold_relocated_projection.py`, and `3f95_strong_waist_twofold_asymmetric_shoulders.py`. They evaluate both actual Gram components and actual signed normal second forms on each candidate before saving its physical coefficients.
