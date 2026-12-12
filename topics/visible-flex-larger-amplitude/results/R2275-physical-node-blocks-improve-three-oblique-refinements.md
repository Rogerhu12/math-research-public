# R2275. Physical node blocks improve three oblique refinements on the fixed R2243 sphere

**Numerical result.** At 33 retained times the independent material grid $(241+171)\times173$ gives the following maximum relative Gram errors (ppb). All entries use the physical R2243 initial sphere with its own pullback metric. The uncut third level reaches $1.26148580$ ppb, and the fourth reaches its worst $2.16947560$ at $t=3/16$.

| Allowed additional Gram budget (ppb) | $h=.15$ | $.085$ | $.05$ | $.029$ |
|---|---:|---:|---:|---:|
| Full ambient budget | 1.49543375 | 1.36383222 | 1.26148580 | 2.16947560 |
| 11.6 | 1.56439313 | 1.56432524 | 1.56527932 | 1.56537191 |
| 300 | 1.49543375 | 1.47049300 | 1.54660501 | 1.55411497 |
| 600 | 1.49543375 | 1.40123212 | 1.52718025 | 1.54240573 |
| 800 | 1.49543375 | 1.38057966 | 1.51423079 | 1.53459985 |
| 840 | 1.49543375 | 1.37883997 | 1.51164093 | 1.53303871 |

The baseline peak is $1.56551243$ ppb at $5/256$. The third-level uncut maximum also occurs at $5/256$. Increased spatial resolution on this fixed input does not reduce all of the held peaks.

**Reproduction.** Use the four R2271 paired oblique Cartesian cardinal spline fields, with the same full value/derivative/Hessian budget $(60000,20000,800000)10^{-9}$. In the restricted weighted physical normal equations, collect the three active world-coordinate columns at each physical node, form their $3\times3$ correlation matrix and scale it to the current weighted diagonal. Invert each regularized block for 160 PCG steps, restarting at 40-step intervals. For a weighted diagonal value $d$, the solve ridge is $10^{-6}+4\cdot10^{-7}d$. Re-evaluate the actual quadratic Gram after every update. The five smaller rows scale the accumulated oblique displacement with the separate shoulder and disk second-order material nets of R2271. The normal-tube inequality for the full ambient caps and the R2194 initial diameter still give reach $>.33068>D_*/10$. The $11.6$ ppb added-Gram guard fits the original R2171/R2195 whole-domain one-ppm budget after paying the R2243 initial derivative.

[Immutable code](https://github.com/Rogerhu12/math-research-public/blob/dc49ced9c921f83ea367d41e2dad693add52cd2a/.github/workflows/larger-6b811939-physical-node-block-preconditioning.yml) · [Run 48910562025](https://github.com/Rogerhu12/math-research-public/actions/runs/48910562025). SHA-256 of the uncompressed JSONs, parts 0 through 9:

```
70baec23bee5e53bb60c058afafad64a2ed7dacc6e02fdb6fe6a7628416bcccb
4da9028badd45a420fac8332790b89d0cf993f305498a1ea8bad2ea70bc8d056
a6365c5d251651d06ce4ff14ca1ca33218d7e7d3f8862a8841ee6bcf34c4fa4f
0e99b1dcb5eb597e65e38ab994dfbf2471d81b75c54750d49fb14df952f59658
55381cbcdeefb4b68a694833669cef517c3767f75cc32b789fe0eedcbcf8b0b1
b2223f7793951fbf890edbc8094db6a4b3967456e019a4bf3418072490718a2b
3855399291a455e8e67c5140832c88b00635a61aa5493b7b42850282f4eab5e2
1f168a46602ceada43fc0d82b6c51af24d4809da6f82068b71c0752035964b6f
a4808d7cfd2b4efbbd00c61e8da831163b0cdaac58b1353699b30e2d9368aa75
4d6182ea046b46ee53849e85bbf7224669580461b063999238e85630c5d84f4e
```
