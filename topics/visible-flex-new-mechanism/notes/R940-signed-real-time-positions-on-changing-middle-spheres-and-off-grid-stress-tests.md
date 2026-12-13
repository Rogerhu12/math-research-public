# Signed real-time positions on changing middle spheres and off-grid stress tests

## Simultaneous central geometry and velocity

**Numerical evidence.** [Parity-separated Cartesian fields and joint metric derivative solve](https://github.com/Rogerhu12/math-research-public/blob/7ffe197985f0968cb496c676a085260a3047ef9c/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/7ffe197985f0968cb496c676a085260a3047ef9c/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49142453407, archive 16688856509 SHA-256 9449393eaf112c47c8eeed722b59f7ee1da44c677a70c459ee3d15f4577e43d6. The seventeen-position source fields are pivot-3.npz SHA-256 3ad625aa350f0408b60da92c38245fff10f91a4bc0d835a37107c69ffc2c0f6a and local-0.npz SHA-256 d49334e13657a16d52481af53c673f65d2dce29f1f09031d466fa5e3111db0f6. Use only the central pose to initialize these new movements.

The central correction is invariant under axis exchange and meridian angle complementation. The velocity is anti-invariant, with unit velocity of the difference of the two intercepts. Use opposite parities also for the Cartesian polar columns. In every iteration form the joint differential of the symmetric cross product of the two first jets. Retain a quadratic lift of the residual from the product of the two increments, eliminate the velocity normalization by a rank-one correction and keep the curvature rows active near the old focal limit. The fitted tensor changes with the proposed new central pose. For each evaluated trial form its actual induced tensor once, and hold that tensor fixed while computing the higher position coefficients and testing the full interval in the signed time variable. Use the same pointwise absolute coefficient bounds as in [the previous velocity solve](./R940-time-derivatives-and-the-real-strain-cost-of-joining-large-closed-positions.md).

On 371592 test points, with focal products taken against .298699, the fifth-degree trials give

| angular spans | step | center moved | first spectral coefficient | largest first differential of velocity | central focal product | accepted time radius |
|---|---|---|---|---|---|---|
| 80 | 0 | 0.000000 | 0.001469900 | 3.34827 | 0.984331 | 0.000266329 |
| 80 | 2 | 0.001791 | 0.001128547 | 3.53057 | 1.185671 | 0.000000000 |
| 80 | 5 | 0.003612 | 0.000997506 | 4.30498 | 1.160040 | 0.000000000 |
| 80 | 9 | 0.009441 | 0.000893120 | 8.65283 | 1.181354 | 0.000000000 |
| 80 | 15 | 0.018891 | 0.000887145 | 24.60352 | 1.120749 | 0.000000000 |
| 80 | 20 | 0.024293 | 0.001996989 | 55.55106 | 1.088085 | 0.000000000 |
| 120 | 0 | 0.000000 | 0.001491661 | 2.25731 | 0.984331 | 0.000437777 |
| 120 | 2 | 0.001383 | 0.001031737 | 2.24212 | 1.548217 | 0.000000000 |
| 120 | 5 | 0.003724 | 0.000848525 | 3.06308 | 1.423193 | 0.000000000 |
| 120 | 9 | 0.007188 | 0.000750965 | 5.63992 | 1.332171 | 0.000000000 |
| 120 | 15 | 0.014192 | 0.000643393 | 13.62356 | 1.240734 | 0.000000000 |
| 120 | 20 | 0.018525 | 0.000532867 | 22.33226 | 1.173704 | 0.000000000 |

On 120 spans each changed center has the same worst focal witness at $v=.1319$, $\theta=\pi/4$. A nearly threefold improvement in the first coefficient comes with an increase of about a factor of ten in the maximum differential of the velocity, and even the central focal condition is lost. The next solve must include actual changed-center curvature at trial steps, with the velocity differential controlled in addition to its marked normalization. This experiment gives no accepted extension of the closed movie.

The position fields use step-{level}-{step}.npz. SHA-256 values for the respective evaluation files and the last position fields are

- velocity-0.json 1699fc920b8bd3f0e7d4f4ff24f677d7e1904f728840d1bc9b8567d88eeadf06
- step-0-20.npz 64c5a8b2bf494c7e987c5fb09848276f339a0679cc6859d773ea5d296ae306ea
- velocity-1.json 7182184af1b2ba3f9dcd1c650f9d0db81395ccfbd717c3b21b08a7d1d9704aa0
- step-1-20.npz 442d59660168803ec5a590aaaa767ddba007e29882a340dc26257f01ec4a65d6
