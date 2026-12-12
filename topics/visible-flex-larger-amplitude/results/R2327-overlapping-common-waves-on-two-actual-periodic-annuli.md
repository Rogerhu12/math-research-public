# R2327. Overlapping common waves on two actual periodic R2151 annuli

**Numerical result.** Two noncharacteristic material waves with shared initial energies were applied to the physical initial position and eight positive times. Every azimuth of each annulus is included. At the finest tested radial scale $h=.004597701149425287$ the winding number of the second phase is 174. Reported values are separate finite checks on the actual new positions, including both phase offsets and their true second jets.

| Native annulus | Energy per phase (ppb) | Mixed normal/tangent terms | Actual incremental Gram remainder (ppb) | Actual total Gram peak (ppb) | Largest sampled $|\kappa|$ |
|---|---:|---|---:|---:|---:|
| $[.34,1.42]$ | 1 | no | 2111.98835 | 3196.12878 | 5.5894874 |
| $[.34,1.42]$ | 1 | yes | 226.13653 | 1309.64018 | 5.6462243 |
| $[.34,1.42]$ | 30 | no | 63458.02525 | 95997.92597 | 17.2888220 |
| $[.34,1.42]$ | 30 | yes | 36384.60722 | 67890.44766 | 19.0138237 |
| $[1.04,1.42]$ | 1 | no | 1029.28791 | 1543.20918 | 3.8911801 |
| $[1.04,1.42]$ | 1 | yes | 131.40355 | 575.40541 | 3.9054382 |
| $[1.04,1.42]$ | 30 | no | 30964.16572 | 46620.11589 | 11.2087571 |
| $[1.04,1.42]$ | 30 | yes | 7776.85399 | 20764.41466 | 11.6399123 |

**Actual physical formula.** The phases are $x$ and $x+\delta q$ on the azimuthal cover. Choose $\lambda$ and $h$ so $\lambda\delta/h$ is an integer. Each physical trigonometric term then descends to the complete annulus. The initial energies and radial support are identical at every time, with no azimuthal cutoff. All coefficient fields use genuinely periodic angular cubic splines, and the radial bump has zero two-jet at both ends. Each constituent uses the R2270 first harmonic, second harmonic and slow-derivative correction, as tested independently in R2315. For each mixed covector $k=dx\pm\lambda(dx+\delta dq)$ invert
$$-2u\,II_t+k\otimes z+z\otimes k=-\tfrac12 r_{1t}r_{2t}(\ell_1\otimes\ell_2+\ell_2\otimes\ell_1).$$
If the two normal slope amplitudes are $a_1,a_2$ and the common bump is $B$, add $a_1a_2B^2u n_t\cos(\theta_1\pm\theta_2)+ha_1a_2B^2 dP_t(z^\sharp)\sin(\theta_1\pm\theta_2)$ for each sign. Compare with precisely the same physical waves with these two terms removed. The mixed terms decrease the finest-scale remainder but the tested amplitudes produce excessive actual curvature. On the narrow annulus even one ppb per reference phase produces an ideal peak above $525$ ppb. The transverse ratio and the physical curvature must both be paid before using this route in a frozen global refinement.

[Immutable program](https://github.com/Rogerhu12/math-research-public/blob/fd2d93acb671e4615d21ed18e7105859153d30a1/.github/workflows/larger-6b811939-periodic-mixed-common-waves-on-real-rings.yml) · [Run 48920190559](https://github.com/Rogerhu12/math-research-public/actions/runs/48920190559). SHA-256 of the wide and narrow JSONs:

```
282438d105edc9cf6903ab550a916b7e0c4a9765dece673c2ccfc6fa6d250b81
19a6bac8871d606513e8d8f69efc4c786a89f2090627a28956351baff23b9f42
```
