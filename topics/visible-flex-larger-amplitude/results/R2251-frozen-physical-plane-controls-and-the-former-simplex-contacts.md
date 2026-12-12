# R2251. Frozen physical plane controls and the former simplex contacts

On the R2151 initial metric and full physical interval, fit the R2235 mirror-equivariant bivariate cubic displacements at 33 control times. The emitted controls are the **actual coefficients after** chart and derivative acceptance, for each of the first three resolutions. On the independent $(241,171,173,.683)$ material grid the 33-time peaks below all occur at $5/256$. The fourth column tests only R2179's three registered material points at this time, using the entire two-dimensional tangent plane at each.

| Position word | Independent peak (ppb) | Original rationally weighted signed test (ppb) | Maximum of the three contact-plane norms (ppb) |
|---|---:|---:|---:|
| R2195 input | 1.635641229 | 1.516500769 | 1.637636998 |
| Add spacing .14 | 1.458572278 | 1.112159878 | 1.371009924 |
| Add .07 | 1.340359187 | .891171041 | 1.089964696 |
| Add .035 | 1.333037473 | .863668873 | 1.081873428 |
| Add .018 | 1.434289467 | .859416066 | 1.082593382 |

The fourth correction improves the original signed witness while worsening the independent peak. At the third correction the three individually signed strains are $.735549637,.523842450,1.001137752$ ppb. At time $.015225383132953851$ the two-contact weighted test decreases from $1.002896463$ to $.891270710$ ppb by this level; at $t=1$ the single signed value changes from $.549749040$ to $.539093040$ ppb. All contact readbacks here are binary64 diagnostics. The directed simplex bounds in R2179 and R2317 apply to their specified positions.

Each plane field is a tensor product of two cardinal cubic coordinate splines with two transverse trigonometric bands, parity-selected by the output coordinate. At each level fit the full signed metric on two design grids and apply the two-chart guard of R2231 to the increment from the last accepted shape. The positive normalized blend is continuous when evaluated at arbitrary time, giving the R2235 all-material Gram bound $<.998$ ppm, reach $>.330796$, $\delta_{\rm mat}>.6633335$ and $\delta_E>.0650335$. At a contact reconstruct the unchanged original tangent direction in its whitened coordinates, divide by its actual initial squared length, and evaluate the linear and quadratic contributions of the accumulated physical fields. The 33 sets of accepted controls permit a separate interpolation in physical time; the table evaluates the controls at their own times.

[Immutable solver, material directions and contact evaluation](https://github.com/Rogerhu12/math-research-public/blob/96a82a809c3266fc389bd75e9d294a125d2da036/.github/workflows/larger-6b811939-actual-projected-controls-and-contacts.yml) · [Run 48907750862](https://github.com/Rogerhu12/math-research-public/actions/runs/48907750862) · [Certified contact selection](R2179-three-certified-material-contacts-bound-every-convex-fourth-level-correction-from-below.md). ZIP SHA-256 for the controls and held readbacks in section order:

```
ae601bae502346912ea580e391c95e89a3a7d7562a7355c49c7d1c92324e9665
40a66de14e6e2adb070fd2f6aa2acc496dbcbdece513082090b5a5161b6b5a94
725ad20005d7f6f3d3de0bfadfceedcd5cdbca75bea6ed1c112b620b3c4680ef
7fea9d44c4753fed025fae52921ca28d85e298b6909d2a8cc25851a20616a83b
ff3eca932bf1f5004ac830aea418afc74dfd6a1e01aad3356e94561b86236d29
32ebfdac04219f97579d2125e27686e66db14328407689f0eb8c279dbfb3046a
9b7cf32193439e4f457a0bd41f589a965d90df12318be327a321206a3389b638
d2f7d37c8502ba9678e27cc61ecd5d1527ceeafffe5b7e82f3dc61a065a607c3
4d53c31042ded2acbc132412d602115ce3906d88072f9ef5e1aaa9f3ff575004
e1a2627cb801f2e70971cfacadfa9038f6b4839c4e253d2db62b15363d5bf480
b3277c17469bacb9861bfa07ea15a5d949c000dc2a5f8f830f0b5402b2938e05
1815ab4d94de0fad0957ecbb3987d0f871bba87d18b577ee0fd833534aa02cd4
```
