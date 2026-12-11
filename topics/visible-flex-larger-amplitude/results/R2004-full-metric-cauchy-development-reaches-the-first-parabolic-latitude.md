# R2004. Full-metric Cauchy development reaches the first sampled parabolic latitude

The two sections of [run 48862910084](https://github.com/Rogerhu12/math-research-public/actions/runs/48862910084) evolved the R2000 conservative Codazzi equations from the complete actual framed waist on one fixed balanced metric per section. The shape tensor satisfies Gauss algebraically. The physical position and orthonormal frame were advanced along the same meridians. Two independent angular derivatives of the physical positions give the full relative Gram operator.

All four grids reached $x=1.689837265\ldots$ before the sampled intrinsic curvature changed sign. At that last accepted latitude the minimum of $-n$ still exceeded .2077 on each of the two finer grids. The reported Gram errors are maxima over each sampled material circle and all its sampled phases **at that latitude**.

| Section | Angles × phases | Accepted steps | Fourier error at $x=.2$ | Fourier error at $x=1.6$ | Fourier error at last latitude | Fourth-order error there |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 96 × 9 | 180 | .000002057 | .0141310 | .0143646 | .0096253 |
| 0 | 192 × 17 | 347 | .000002848 | .0008958 | .0009079 | .0009071 |
| 1 | 160 × 13 | 296 | .000004590 | .0012750 | .0012816 | .0011303 |
| 1 | 320 × 25 | 575 | .000000416 | .0002154 | .0002197 | .0002184 |

The fourth-order derivative on the last grid at $x=.2$ gave .000000515. Both independent derivatives there are below one ppm. Each section has its own numerical balancing parameter, so only its two nested grids share exactly the same input. The maximum at $x=.2$ in section 0 does not decrease. These are finite checks on an open annulus. No uniform strip estimate or closure at $x=3.2$ follows. Near the first sampled change of type the two independent derivatives agree much more closely at the finer resolutions. Strict hyperbolicity limits this outward solve even though the angular Gauss chart remains open.

Reproduce with .github/workflows/larger-6b811939-osc-frozen-metric.yml at 687ccd5f883de049277849edf925cb50f585380a. Position and frame use RK4. The conservative increments use a fourth-order periodic derivative and fourth-difference dissipation scaled by each phase's maximum characteristic speed. The radial step has a .35 angular CFL bound and its documented spatial grid cap. The two out-of-tree ZIP SHA256 values are fbc3665103d4e421bdaac715695f531694afe0a27c8b041fc72fb6420dc9d1b8 and ca7692854ed1d9a281f9ff61e554d71a7c0d9d9366d7822716335f3acdca851f.
