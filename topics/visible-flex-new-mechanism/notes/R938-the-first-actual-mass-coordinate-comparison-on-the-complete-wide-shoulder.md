# The first actual turning-mass comparison on the whole frozen wide shoulder

**状态：数值证据；系数和矩阵指数使用有限采样，尚不是定向／有向的全区间存在证明。**

[Run 47065501016](https://github.com/Rogerhu12/math-research-public/actions/runs/47065501016), job `144111334832`, completed both new readings of the exact same saved fine single-moment definition `6fd6b36e98672f8184b14464a9ddf545f121216c1fd7fdaf6c6e5171dd5311c3`. No physical PDE, old fit, old position development or existing Gram certificate was repeated. This first computation reads the new angular forcing and the three-scalar turning-mass comparison through the complete original time range, even after the sufficient comparison fails.

## The comparison passes the old cut in both sampled readings

| Angular labels / radial subdivisions per native interval | Last accepted comparison depth | First failed right endpoint | Last accepted U | Last accepted V | Last accepted absolute log-mass difference |
|---|---:|---:|---:|---:|---:|
| 3072 / 6 | .3173193431097693 | .31808581495302957 | .005762938779141063 | .2896303475887982 | .00010195647992121571 |
| 6144 / 12 | .3184690508746597 | .3188522867962899 | .006435427660392713 | .2995909227170159 | .00009725556987686198 |

Both readings pass the original cut68 `.3013154110`. At the first failed fine step, the projected state comparison is `[.006933743902571515,.3137834922104652,.0000978574419084456]`, whereas the allowed V bootstrap is `.30979756808770204`. This is a failure of this sufficient scalar envelope, not a demonstrated blow-up of the exact surface. No new existence theorem through `.318469` follows from a sampled exponential.

All 74 original interval coefficient sets were measured and saved. In the final fine interval ending at `.326517005228893`, the reference L is still sampled above `.26064648795263656`. However `max|w_u|=52.74562216513976`, the maximum source is `2324.413901187071`, the angular total-variation mean is `572.6439272119147`, and the mass-coordinate gradient maximum is `4507.0287385903775`. The failing comparison is driven by sharply varying defects rather than loss of the reference L chart. Merely doubling the same scalar-envelope sampling would not remove the analytic loss.

The exact dyadic first-cell quadratic coefficient was reconstructed before evaluation. The largest initial Ftt cosine coefficient is `1.9078174168893575e-20`; the true quartic q slope is `27.775169384225467`. A bitwise-zero Ftt inlet was not assumed.

## The new immediate proof target

Use the saved cut68 margins to make the existing [turning-mass comparison theorem](../results/R938-a-turning-angle-mass-coordinate-for-comparing-the-whole-true-Cauchy-development-to-the-certified-position.md) directed on the complete original interval up to cut68. The method needs actual continuous spatial and time bounds, including the waist profile, w and w_u, and a validated scalar supersolution. For the remaining terminal interval, exploit the opposite-signed derivative source in the two characteristic fields or change the continuation input; the present positive majorant is not claimed sufficient. The previously proved exact full-circle development to `.18` remains the unconditional existence result.

The complete-cap design is allowed to start a new exterior at an earlier actual latitude of the same waist. Fixing the entire near-terminal prefix is an implementation choice, not part of the task's completion criteria. Any new earlier cut still has to preserve the real waist, correctly match its traces, and pass the same whole closed-surface metric and geometry gates.

## Reproduction and saved data

Source `scripts/r938_measure_a_turning_mass_comparison_on_the_frozen_physical_wide_waist.py`, git blob `06f438ba418de9197a8398864187c3d3b3be5803`, SHA-256 `69ae424219aec85600eb730b2bf766d20a55d5415232a7be0036fc53863698e7`.
Config `computations/measure-the-turning-mass-comparison-on-the-actual-fine-signed-wide-shoulder-20261203.json`; trigger `9cb487e038142d100b4d609d94c14209c0c11f90`.
Summary `75636` bytes, SHA-256 `0d79a29d411024689b1704dade9af56474b95db277e115b2059ba39c50fb3038`.
Artifact `15699488199`, `527307` bytes, ZIP SHA-256 `2c05afe0ff054d58a81b896a8b9ab95723088e872f6cb7fb4bebc0977b4d5405`.
Coarse coefficients `mass-coordinate-3072-6.npz`, `169548` bytes / `636e5ba7bb8b1993bc3bc442689f4487ffec6104909f942cf7f573fe0c2712a9`.
Fine coefficients `mass-coordinate-6144-12.npz`, `336552` bytes / `81a9e9fd6a5d6c91d03667d1f618775fd4932179216b57dfcc9fe87f35502f14`.
Actual entry time `18774036580 ns` contains scientific inner time `18028692544 ns`; these are not additive.

A separate pure summary reader prints the preserved cut records without any repeated coefficient computation. Large coefficient arrays remain outside git, with their original sources and hashes retained.

## Actual small stdout records

```text
2026-12-03T08:20:07.4770341Z NEW_TURNING_MASS_COMPARISON {'angles': 3072, 'waist_quadrature': 64, 'time_parts': 6} {'initial_Ftt_max_cosine_coefficient': 1.9078174168893575e-20, 'first_quartic_q_slope': 27.775169384225467, 'first_failure': {'native_left': 72, 't0': 0.3173193431097693, 't1': 0.31808581495302957, 'detail': {'reason': 'sampled majorant reaches positivity bootstrap limit', 'cap': 0.30980452471811626, 'projected_U_V_logmass': [0.006527231423827213, 0.31455531255666164, 0.00010323722457579932], 'threshold': 0.30980452471811626}}, 'latest_comparison': [0.005762938779141063, 0.2896303475887982, 0.00010195647992121571], 'field': {'name': 'mass-coordinate-3072-6.npz', 'bytes': 169548, 'sha256': '636e5ba7bb8b1993bc3bc442689f4487ffec6104909f942cf7f573fe0c2712a9'}, 'last_accepted_t': 0.3173193431097693, 'completed_coefficients': 74}
2026-12-03T08:20:19.1549780Z NEW_TURNING_MASS_COMPARISON {'angles': 6144, 'waist_quadrature': 96, 'time_parts': 12} {'initial_Ftt_max_cosine_coefficient': 1.9078174168893575e-20, 'first_quartic_q_slope': 27.775169384225467, 'first_failure': {'native_left': 72, 't0': 0.3184690508746597, 't1': 0.3188522867962899, 'detail': {'reason': 'sampled majorant reaches positivity bootstrap limit', 'cap': 0.30979756808770204, 'projected_U_V_logmass': [0.006933743902571515, 0.3137834922104652, 9.78574419084456e-05], 'threshold': 0.30979756808770204}}, 'latest_comparison': [0.006435427660392713, 0.2995909227170159, 9.725556987686198e-05], 'field': {'name': 'mass-coordinate-6144-12.npz', 'bytes': 336552, 'sha256': '81a9e9fd6a5d6c91d03667d1f618775fd4932179216b57dfcc9fe87f35502f14'}, 'last_accepted_t': 0.3184690508746597, 'completed_coefficients': 74}
2026-12-03T08:20:19.1584897Z PERSISTED_MASS_COMPARISON {'angles': 3072, 'waist_quadrature': 64, 'time_parts': 6} 74 {'native_left': 72, 't0': 0.3173193431097693, 't1': 0.31808581495302957, 'detail': {'reason': 'sampled majorant reaches positivity bootstrap limit', 'cap': 0.30980452471811626, 'projected_U_V_logmass': [0.006527231423827213, 0.31455531255666164, 0.00010323722457579932], 'threshold': 0.30980452471811626}} {'index': 74, 't': 0.326517005228893, 'comparison_active': False, 'accepted_steps': 0, 'latest_comparison': [0.005762938779141063, 0.2896303475887982, 0.00010195647992121571], 'positive_L_sample_min': 0.2629842454708623, 'reference_sum_sample_min': 0.6171923644626185, 'maximum_W': 0.08260022454523178, 'maximum_Wu': 52.74562216502041, 'maximum_mean_E': 433.5444956668398, 'maximum_sup_E': 2324.4139011870698, 'maximum_TV': 572.5401843494784, 'maximum_grad': 4164.667272293106} {'initial_Ftt_max_cosine_coefficient': 1.9078174168893575e-20, 'first_quartic_q_slope': 27.775169384225467, 'first_failure': {'native_left': 72, 't0': 0.3173193431097693, 't1': 0.31808581495302957, 'detail': {'reason': 'sampled majorant reaches positivity bootstrap limit', 'cap': 0.30980452471811626, 'projected_U_V_logmass': [0.006527231423827213, 0.31455531255666164, 0.00010323722457579932], 'threshold': 0.30980452471811626}}, 'latest_comparison': [0.005762938779141063, 0.2896303475887982, 0.00010195647992121571], 'field': {'name': 'mass-coordinate-3072-6.npz', 'bytes': 169548, 'sha256': '636e5ba7bb8b1993bc3bc442689f4487ffec6104909f942cf7f573fe0c2712a9'}, 'last_accepted_t': 0.3173193431097693, 'completed_coefficients': 74}
2026-12-03T08:20:19.1595340Z PERSISTED_MASS_COMPARISON {'angles': 6144, 'waist_quadrature': 96, 'time_parts': 12} 74 {'native_left': 72, 't0': 0.3184690508746597, 't1': 0.3188522867962899, 'detail': {'reason': 'sampled majorant reaches positivity bootstrap limit', 'cap': 0.30979756808770204, 'projected_U_V_logmass': [0.006933743902571515, 0.3137834922104652, 9.78574419084456e-05], 'threshold': 0.30979756808770204}} {'index': 74, 't': 0.326517005228893, 'comparison_active': False, 'accepted_steps': 0, 'latest_comparison': [0.006435427660392713, 0.2995909227170159, 9.725556987686198e-05], 'positive_L_sample_min': 0.26064648795263656, 'reference_sum_sample_min': 0.6171923644626187, 'maximum_W': 0.08289742464700887, 'maximum_Wu': 52.74562216513976, 'maximum_mean_E': 433.7402838176597, 'maximum_sup_E': 2324.413901187071, 'maximum_TV': 572.6439272119147, 'maximum_grad': 4507.0287385903775} {'initial_Ftt_max_cosine_coefficient': 1.9078174168893575e-20, 'first_quartic_q_slope': 27.775169384225467, 'first_failure': {'native_left': 72, 't0': 0.3184690508746597, 't1': 0.3188522867962899, 'detail': {'reason': 'sampled majorant reaches positivity bootstrap limit', 'cap': 0.30979756808770204, 'projected_U_V_logmass': [0.006933743902571515, 0.3137834922104652, 9.78574419084456e-05], 'threshold': 0.30979756808770204}}, 'latest_comparison': [0.006435427660392713, 0.2995909227170159, 9.725556987686198e-05], 'field': {'name': 'mass-coordinate-6144-12.npz', 'bytes': 336552, 'sha256': '81a9e9fd6a5d6c91d03667d1f618775fd4932179216b57dfcc9fe87f35502f14'}, 'last_accepted_t': 0.3184690508746597, 'completed_coefficients': 74}
2026-12-03T08:20:19.1601873Z ACTUAL_NUMERIC_RECEIPT {"entry_wall_ns_including_import": 18774036580, "source_sha256": "69ae424219aec85600eb730b2bf766d20a55d5415232a7be0036fc53863698e7", "commit": "9cb487e038142d100b4d609d94c14209c0c11f90", "run": "47065501016", "contained_inner_ns": 18028692544, "status": "complete two new residual and mass-coordinate comparison readings", "error": null, "summary_bytes": 75636, "summary_sha256": "0d79a29d411024689b1704dade9af56474b95db277e115b2059ba39c50fb3038"}
```


## Preserved-cut margins, recovered with zero scientific work

[Run 47066776227](https://github.com/Rogerhu12/math-research-public/actions/runs/47066776227), job `144115688250`, read the already completed original summary after verifying the archive and summary hashes. New and repeated scientific evaluations are both zero. Summary reading time was `2615252 ns`. Artifact `15699339007`, `3687` bytes, ZIP SHA-256 `4269b030c6eec90d1e2c42da468d4f41bd6b23f72696e90ad264b4fca7b69f34`.

At the exact original cut68 `t=.30131541102249393`, the fine saved comparison is `U=.0024641579094379427`, `V=.14284668025870945`, `d=.00007377062396706411`; the reference sum stays sampled above `.6208282910074155`. The coarse comparison is `U=.0026253145101269543`, `V=.15396173412137235`, `d=.00007842267069734317`. These give a concrete positive-margin target for continuous directed enclosures; neither is promoted to a rigorous bound here.

| Fine native cut | Material depth | Saved U | Saved V | Saved absolute log-mass difference | Reference sum sampled minimum |
|---|---:|---:|---:|---:|---:|
| 60 | 0.26673220145458865 | 0.0015216664723462603 | 0.09262294342487457 | 0.00003896680726008481 | 0.6206722314033639 |
| 64 | 0.28512752569283617 | 0.0019894054633490276 | 0.11751321736472295 | 0.000055376236657233896 | 0.6207508008736956 |
| 68 | 0.30131541102249393 | 0.0024641579094379427 | 0.14284668025870945 | 0.00007377062396706411 | 0.6208282910074155 |
| 69 | 0.30352284993108364 | 0.0025388562275194962 | 0.14671839074389584 | 0.00007658563954378589 | 0.620838283075611 |
| 70 | 0.3081216809906455 | 0.002764284732359162 | 0.15836082647641211 | 0.00008268848437183388 | 0.6208475000146976 |
| 71 | 0.31272051205020734 | 0.0033660227240089728 | 0.18818700620436313 | 0.00008899382686848223 | 0.620864811510405 |
| 72 | 0.3173193431097693 | 0.005316212074725899 | 0.2645373910303099 | 0.00009551594593084886 | 0.6208606999729283 |

The last two native intervals still contain their complete forcing records after comparison failure. They are inputs to new analytic control or a different comparison function, not a request to repeat the original two readings.
