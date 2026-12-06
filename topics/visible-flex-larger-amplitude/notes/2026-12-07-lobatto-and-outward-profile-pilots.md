# Portable boundary solves and outward-profile pilots, 2026-12-07

Session: Astra-larger-6b811939-20261207. These are reproducible numerical design probes, not a new completed surface or a certificate. The executor was offline; calculations continued in the independent JavaScript runtime. Only sources, input parameters and actual observations are retained in git.

## A stable bordered boundary solver

`computations/larger_block_lobatto.js` supplies a fourth-order Lobatto defect with a common parameter border. It eliminates successive state blocks by Householder QR, rather than multiplying unstable forward transfer matrices. The left boundary has n equations and the right boundary has k equations for k global parameters. It accepts a supplied field Jacobian and parameter Jacobian, otherwise uses central differences. Newton steps are damped against an integrated defect merit. It has no adaptive mesh or interval enclosure; its small collocation residual alone is not a continuum error estimate.

For the boundary problem y'=L y, y(0)=p, y(1)=1, actual absolute errors on 40/80/160 cells were:

| L | 40 cells | 80 cells | 160 cells |
|---:|---:|---:|---:|
| 20 | 3.2410481339e-5 | 2.0033041555e-6 | 1.2485814516e-7 |
| 80 | 7.5218596205e-3 | 5.4161146014e-4 | 3.2410481339e-5 |

The convergence approaches fourth order. The exponentially small p for L=80 is below the absolute roundoff floor and was **not** recovered to relative accuracy. For y'=p y², y(0)=1, y(1)=2, the 60-cell solve gave p=.5000000004688355, absolute state error 3.7027071e-10, and scaled collocation residual 1.22e-14. A check of these independent boundary problems accompanies the public replay.

## Actual spherical-cap and outward-shoulder probes

`computations/larger_outward_resonance.js` contains the whole spherical Darboux disk solve, projected Gauss–Codazzi shoulder, block boundary solver, radial profiles, and independently integrated Cartesian frames. It runs on Node.js 18 or later without packages or data files:

```bash
node computations/larger_outward_resonance.js reference compact
node computations/larger_outward_resonance.js branch original .37563 3 22
node computations/larger_outward_resonance.js branch compact .394348416 3 24
```

The source lists every profile parameter. The compact 400-cell rotational double-resonance reference has width .6392817988089293 and beta 1.3566480967353969, normalized mode-two/four determinant residuals 6.58e-12 and 6.75e-13, sampled C=3.1178838 and D=3.15903491, hence C D=9.84950377. These are rotational-reference diagnostics, not bounds for the finite nonround branch. Double resonance by itself supplies neither a nonround nonlinear solution nor a fixed-metric image-changing arc.

In the actual exported source, the original-profile continuation at gap .37563, angular order 3 and 22 cells per segment solves its retained boundary/cell equations to 2.054e-15. It gives beta .7893852043651688, width .6289991892227877, waist coefficients [-.5663487292659263,.1990839,.03387684143580597] and cap heights [.02260850165956,.000246723166876,7.01476611933e-6]. The separately tested cap mean is - .00200567172934, the raw Cartesian rim mismatch is .0211580956744, and sampled C=4.13283665252, D=3.27132269066. The same radial cap order five is used in the solve and in this world check; an earlier exploratory check using order six reported a different seam and is not the reproduction target.

The compact-profile order-three continuation to gap .394348416 has sampled C=4.33805666, D=3.07937516, C D=13.3585, mean mismatch about -.000945528 and raw world mismatch about .02254314. Thus the attractive linear reference did not yield a satisfactory finite closed body in this experiment. The mean row is explicitly reported, not silently assumed to vanish. The degree of the cap, shoulder and world reconstruction must all be refined on one frozen design before treating any branch as an approximation to an exact solution. These continuations refit beta and width and are design searches; they are not the fixed-input refinement required by the topic README.

The public workflow `.github/workflows/visible-larger-6b811939-portable-pilots.yml` executes the boundary validation and both representative design continuations and saves stdout only as an Actions artifact. Its actual run identity will be added after inspection. Ongoing work instead tests a full-cap-to-geodesic-rim boundary system with every required parity row and cap mean, including an outward turn followed by a negative-curvature return. The exact S4 seam criterion is already registered in the sibling R938 and R1231; it is not a new result here.

## Completed public replay

[Run 47705523543](https://github.com/Rogerhu12/math-research-public/actions/runs/47705523543), job 146259062109, completed successfully from source commit `097e4335b859646bbf04a529e105ade0ff2214ca`. The actual Node output reproduces the independent boundary tests and both complete representative continuations. The original .37563 and compact .394348416 raw seams are respectively .021158095674426683 and .022543135838262767; both unpaid cap means remain as reported above. Thus the completed execution confirms the reported failed closure as well as the solved finite equations. Artifact 16010128672 has ZIP size 7,056 bytes and SHA-256 `005cc2ed64f562a418e589e41bcddf385c73fa48f6068bf010f621396c098257`. No derived data are committed.
